// GPU screening for the two default six-byte profiles. One CUDA block per
// tile. All full-size raster intermediates stay on the device.
typedef unsigned char byte;
extern "C" __global__ void enlarge(const byte *src,byte *dst,int w,int n) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i<n) dst[i]=src[i/(4*w)*w+(i%(2*w))/2];
}

// Pillow L conversion and two-pass, fixed-point Lanczos upsampling.
extern "C" __global__ void gray(const byte *rgb, byte *out, int n) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i<n) out[i]=(19595*rgb[3*i]+38470*rgb[3*i+1]+7471*rgb[3*i+2]+32768)>>16;
}

extern "C" __global__ void weights(int *table,int n,int m) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=m) return;
    double center=(i+0.5)*((double)n/m);
    int start=max(0,(int)(center-2.5)), stop=min(n,(int)(center+3.5));
    // Reserve the seventh support point for roundoff at a half pixel.
    double coeff[7],sum=0;
    for(int j=0;j<stop-start;j++) {
        double x=start+j+0.5-center;
        double a=3.141592653589793*x,b=3.141592653589793*(x/3.0);
        coeff[j]=x==0 ? 1. : (x>=3 || x< -3 ? 0. : (sin(a)/a)*(sin(b)/b));
        sum+=coeff[j];
    }
    table+=9*i;
    table[0]=start;
    table[1]=stop-start;
    for(int j=0;j<stop-start;j++) {
        double v=coeff[j]/sum*4194304.;
        table[j+2]=(int)(v+(v<0 ? -0.5 : 0.5));
    }
}

extern "C" __global__ void scale(const byte *src,byte *dst,const int *table,
                                  int w,int h,int channels,int vertical,int input_w) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=w*h*channels) return;
    int stride=vertical ? w*channels : channels;
    int pos=vertical ? i/stride : i/channels%w;
    table+=9*pos;
    int j=vertical ? i%stride : (i/(w*channels))*input_w*channels+i%channels;
    int acc=1<<21;
    for(int k=0;k<table[1];k++)
        acc+=table[k+2]*src[j+(table[0]+k)*stride];
    dst[i]=min(255,max(0,acc>>22));
}

// Return only the border measurements needed to estimate rotation.
extern "C" __global__ void edges(const byte *src,int *out,int w,int h) {
    int k=threadIdx.x;
    if(k>=16) return;
    int r=k/4, a=r%2 ? h:w, b=r%2 ? w:h;
    int d=a/((k&2)?4:8), col=(k&1)?a-1-d:d;
    out[k]=0;
    for(int i=0;i<b/6;i++) {
        int y=r==0?i:r==1?col:r==2?h-1-i:h-1-col;
        int x=r==0?col:r==1?w-1-i:r==2?w-1-col:i;
        if(src[y*w+x]>12) {out[k]=i;break;}
    }
    if(k<4) out[16+k]=src[((k&1)?h-1:0)*w+((k&2)?w-1:0)];
}

// Sliding 16x16 phase estimator. Both passes use only complete patches.
extern "C" __global__ void align_grid(const byte *src,float *tmp,double *energy,
                                        const double *kernel,int w,int h,int pass) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=w*(h-15)) return;
    int x=i%w,y=i/w;
    if(pass && x>=w-15) return;
    double s=0;
    #pragma unroll
    for(int k=0;k<16;k++)
        s+=kernel[k+16*pass]*(pass ? tmp[i+k] : (float)src[i+w*k]);
    if(!pass) tmp[i]=(float)s;
    else {
        float v=sinf(3.141592653589793f*(float)s/36.f);
        atomicAdd(energy+16*(y%16)+x%16,(double)(v*v));
    }
}

// Compute both selected Haar LL / DCT coefficients on the same pixel tile.
extern "C" __global__ void project_tiles(const byte *pixels,float *phase,
        const float *basis,int w,int h,int nx,int ny,int left,int top) {
    int k=blockIdx.y, tile=blockIdx.x, t=threadIdx.x;
    int p=k*w*h+(top+16*(tile/nx)+t/16)*w+left+16*(tile%nx)+t%16;
    float a=pixels[p]*basis[2*t],b=pixels[p]*basis[2*t+1];
    __shared__ float part[16];
    for(int j=16;j;j>>=1) {
        a+=__shfl_down_sync(0xffffffff,a,j);
        b+=__shfl_down_sync(0xffffffff,b,j);
    }
    if(!(t%32)) {part[t/32]=a;part[8+t/32]=b;}
    __syncthreads();
    if(t<2) {
        float sum=0;
        for(int j=0;j<8;j++) sum+=part[t*8+j];
        phase[(2*k+t)*nx*ny+tile]=sum/36.f;
    }
}

__device__ double neural(float phase,const double *params) {
    float x=phase+1.f;
    x=(x-2.f*floorf(x/2.f))-1.f;
    double hidden[16];
    #pragma unroll
    for(int i=0;i<16;i++) hidden[i]=tanh(params[i]*x+params[16+i]);
    double out=params[320];
    for(int i=0;i<16;i++) {
        double v=0;
        #pragma unroll
        for(int j=0;j<16;j++) v+=params[32+i*16+j]*hidden[j];
        out+=params[304+i]*tanh(v+params[288+i]);
    }
    return tanh(out/2.);
}

// Fold votes over the 16x16 polarity period. For registration, evaluate
// all four gain/weight combinations exactly as in Hybrid._recover.
extern "C" __global__ void vote(const float *phase,const double *params,
         double *cells,double *mass,int nx,int ny,int recovery,double *debug) {
    int i=blockIdx.x*blockDim.x+threadIdx.x,k=blockIdx.y,n=nx*ny;
    if(i>=2*n) return;
    int pos=(i/n)*256+((i/nx%ny)&15)*16+(i%nx&15);
    float p=phase[2*n*k+i];
    double s=sinf(3.141592653589793f*p);
    double *dst=cells+k*2048+pos;
    atomicAdd(dst,s);
    if(!recovery) {
        double v=neural(p,params);
        atomicAdd(dst+512,v);
        if(debug) {debug[i]=s;debug[2*n+i]=v;}
        // Phase wrapping is discontinuous. Bound a possible change by two.
        if(fabsf(p-(2*floorf(p/2)+1))<0.0002f)
            atomicAdd(mass+2*k+1,2.);
    } else {
        float q=p/2.5f, rel=1.f/(1.f+q*q);
        atomicAdd(mass+2*k,(double)rel);
        atomicAdd(dst+512,s*rel);
        atomicAdd(dst+1024,(double)(sinf(3.64424747816416f*p)*rel));
        atomicAdd(dst+1536,(double)(sinf(4.14690230273853f*p)*rel));
    }
}

// Since the gate uses the L1 norm, the final permutation of 64 bits
// does not change it. Screen every possible shifted synchronization.
extern "C" __global__ void reduce_votes(const double *cells,const double *mass,
        const int *signs,double *ratios,int nx,int ny,int recovery,int shifted) {
    int t=threadIdx.x,k=blockIdx.y,plane=blockIdx.z,shift=blockIdx.x;
    int y=shifted ? shift/16 : ny/2, x=shifted ? shift%16 : nx/2;
    double s=0;
    for(int j=0;j<4;j++) {
        int r=(t/8)%8+8*(j/2),c=t%8+8*(j%2);
        s+=cells[k*2048+plane*512+(t/64)*256+r*16+c]*
            signs[((r-y)&15)*16+((c-x)&15)];
    }
    __shared__ double accum[128];
    accum[t]=fabs(s);
    __syncthreads();
    for(int m=64;m;m>>=1) {
        if(t<m) accum[t]+=accum[t+m];
        __syncthreads();
    }
    if(t==0) {
        double denom=recovery && plane ? mass[2*k] : 2.*nx*ny;
        double extra=!recovery && plane ? mass[2*k+1] : 0.;
        ratios[(k*gridDim.z+plane)*gridDim.x+shift]=(accum[0]+extra)/denom;
    }
}
