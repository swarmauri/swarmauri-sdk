// Separable reflect-mode Gaussian. Preserve scipy's symmetric summation order.
__device__ int reflect(int i, int n) {
    return i < 0 ? -i - 1 : (i >= n ? 2*n-1-i : i);
}
extern "C" __global__ void blur(float *estimate, float *scratch, const unsigned char *src,
                               unsigned char *out, const double *weights,
                               int w, int h, int radius, int pass) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= w*h) return;
    bool hor = pass % 2;
    int stride = hor ? 1 : w;
    int pos = hor ? i%w : i/w;
    int n = hor ? w : h;
    float *line = (hor ? scratch : estimate) + i - pos * stride;
    double sum = line[pos*stride] * weights[0];
    for (int j = radius; j > 0; --j) {
        double a = line[reflect(pos-j,n)*stride];
        double b = line[reflect(pos+j,n)*stride];
        sum += (a+b)*weights[j];
    }
    if (!hor) {
        scratch[i] = (float)sum;
    } else {
        float value = estimate[i] + ((float)src[i] - (float)sum);
        estimate[i] = value;
        if (pass == 1 || pass == 5)
            out[(pass/4)*w*h+i] = (unsigned char)fminf(255.f,fmaxf(0.f,rintf(value)));
    }
}
