// Pixel-centred bicubic sampling for Pillow L-mode perspective maps.
// Use --fmad=false to preserve the order of double-precision operations.
template<typename T>
__device__ T cubic(T a, T b, T c, T d, T t) {
    T linear = c - a;
    T quadratic = 2 * (a - b) + c - d;
    T cubic_term = (b - a) - c + d;
    return b + t * (linear + t * (quadratic + t * cubic_term));
}

template<typename T>
__device__ T interpolate(const unsigned char *src,int w,int h,int col,int row,T dx,T dy) {
    T samples[4];
    #pragma unroll
    for (int j = 0; j < 4; ++j) {
        const unsigned char *line = src + w * min(h-1, max(0, row+j-1));
        samples[j] = cubic<T>(line[max(0,col-1)], line[max(0,col)],
                              line[min(w-1,col+1)], line[min(w-1,col+2)], dx);
    }
    return cubic<T>(samples[0], samples[1], samples[2], samples[3], dy);
}

extern "C" __global__ void warp(const unsigned char *src, unsigned char *out,
                                const double *coeff, int w, int h) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= w * h) return;
    int k = blockIdx.y;
    double x = i % w + 0.5, y = i / w + 0.5;
    const double *m = coeff + 8*k;
    double denom = m[6] * x + m[7] * y + 1.0;
    if (m[6] || m[7]) {
        x /= denom;
        y /= denom;
    } else {
        double old_x=x;
        x = m[0]*x + m[1]*y + m[2];
        y = m[3]*old_x + m[4]*y + m[5];
    }
    out += k * w * h + i;
    if (x >= w || y >= h || x < 0 || y < 0) {
        *out = 0;
        return;
    }
    x -= 0.5;
    y -= 0.5;
    int col = (int)floor(x), row = (int)floor(y);
    double dx=x-col,dy=y-row;
    float approx=interpolate<float>(src,w,h,col,row,(float)dx,(float)dy);
    // Only the truncated byte matters. Repeat near a byte boundary in
    // double precision, including exactly integral interpolation results.
    if (fabsf(approx-rintf(approx)) < 0.004f) {
        double v=interpolate<double>(src,w,h,col,row,dx,dy);
        *out = (unsigned char)fmin(255., fmax(0., v));
    } else {
        *out=(unsigned char)fminf(255.f,fmaxf(0.f,approx));
    }
}
