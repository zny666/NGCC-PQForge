#include "ntt_2s3t.h"
#include <malloc.h>

#include <arm_neon.h>
/* Preserve low-half signed Montgomery correction and the scalar truncations. */
static inline int16x8_t pqf_mont8(int16x8_t a, int16_t z) {
    int16x8_t zv = vdupq_n_s16(z);
    int16x8_t t = vmulq_n_s16(vmulq_s16(a, zv), MontQinv);
    int32x4_t lo = vmull_s16(vget_low_s16(a), vget_low_s16(zv));
    int32x4_t hi = vmull_high_s16(a, zv);
    lo = vmlsl_n_s16(lo, vget_low_s16(t), Q);
    hi = vmlsl_high_n_s16(hi, t, Q);
    return vcombine_s16(vshrn_n_s32(lo, 16), vshrn_n_s32(hi, 16));
}
static inline int32x4_t pqf_bar4(int32x4_t a) {
    int32x4_t t = vshrq_n_s32(vmulq_n_s32(a, BarrF), 16);
    return vmlsq_n_s32(a, t, Q);
}
static inline int16x8_t pqf_bar_sum2(int16x8_t a, int16x8_t b) {
    return vcombine_s16(vmovn_s32(pqf_bar4(vaddl_s16(vget_low_s16(a), vget_low_s16(b)))),
                       vmovn_s32(pqf_bar4(vaddl_high_s16(a, b))));
}
static inline int16x8_t pqf_bar_sum3(int16x8_t a, int16x8_t b, int16x8_t c) {
    int32x4_t lo = vaddw_s16(vaddl_s16(vget_low_s16(a), vget_low_s16(b)), vget_low_s16(c));
    int32x4_t hi = vaddw_high_s16(vaddl_high_s16(a,b), c);
    return vcombine_s16(vmovn_s32(pqf_bar4(lo)), vmovn_s32(pqf_bar4(hi)));
}



static inline int16x8_t pqf_mont_vec8(int16x8_t a,int16x8_t z) {
    int16x8_t t=vmulq_n_s16(vmulq_s16(a,z),MontQinv);
    int32x4_t lo=vmlsl_n_s16(vmull_s16(vget_low_s16(a),vget_low_s16(z)),vget_low_s16(t),Q);
    int32x4_t hi=vmlsl_high_n_s16(vmull_high_s16(a,z),t,Q);
    return vcombine_s16(vshrn_n_s32(lo,16),vshrn_n_s32(hi,16));
}

/* Sixteen adjacent coefficients, eight butterflies with lane-specific zetas. */
static inline void pqf_small_r2(int16_t *f,int len,const int16_t *zs,int inverse) {
    int16x8_t x,y,z;
    if(len==2) {
        int16x8x2_t a=vld2q_s16(f), b=vld2q_s16(zs);
        x=a.val[0]; y=a.val[1]; z=b.val[inverse?1:0];
        if(inverse) { z=vrev64q_s16(z); z=vextq_s16(z,z,4); }
    } else if(len==4) {
        int32x4x2_t a=vld2q_s32((const int32_t*)f);
        x=vreinterpretq_s16_s32(a.val[0]); y=vreinterpretq_s16_s32(a.val[1]);
        int16x4x2_t b=vld2_s16(zs);
        int16x4_t t=b.val[inverse?1:0];
        if(inverse) t=vrev64_s16(t);
        int16x8_t w=vcombine_s16(t,t);
        z=vzip1q_s16(w,w);
    } else {
        x=vcombine_s16(vld1_s16(f),vld1_s16(f+8));
        y=vcombine_s16(vld1_s16(f+4),vld1_s16(f+12));
        z=vcombine_s16(vdup_n_s16(zs[inverse?3:0]),vdup_n_s16(zs[inverse?1:2]));
    }
    if(inverse) {
        int16x8_t d=vsubq_s16(x,y);
        x=pqf_bar_sum2(x,y); y=pqf_mont_vec8(d,z);
    } else {
        int16x8_t t=pqf_mont_vec8(y,z);
        y=vsubq_s16(x,t); x=vaddq_s16(x,t);
    }
    if(len==2) {
        int16x8x2_t a={{x,y}}; vst2q_s16(f,a);
    } else if(len==4) {
        int32x4x2_t a={{vreinterpretq_s32_s16(x),vreinterpretq_s32_s16(y)}};
        vst2q_s32((int32_t*)f,a);
    } else {
        vst1_s16(f,vget_low_s16(x)); vst1_s16(f+4,vget_low_s16(y));
        vst1_s16(f+8,vget_high_s16(x)); vst1_s16(f+12,vget_high_s16(y));
    }
}

// zeta = zeta_6
static inline void split(int16_t* f, int32_t len, int16_t zeta) {
    int32_t offset = len >> 1;

    int16_t X, Y, Z;
    int16_t* pX = f;
    int16_t* pY = f + offset;

    int32_t i = 0;
    for (; i + 8 <= offset; i += 8) {
        int16x8_t x=vld1q_s16(pX), y=vld1q_s16(pY), z=pqf_mont8(y,zeta);
        vst1q_s16(pX,vaddq_s16(x,z)); vst1q_s16(pY,vsubq_s16(vaddq_s16(x,y),z));
        pX += 8; pY += 8;
    }
    for (; i < offset; i++) {
        X = *pX;
        Y = *pY;

        Z = montgomery_reduce((int32_t)zeta * Y);
        *pX = X + Z;
        *pY = X + Y - Z;

        pX++;
        pY++;
    }
}

// zeta = zeta_6^5
static inline void compose(int16_t* f, int32_t len, int16_t zeta) {
    int32_t offset = len >> 1;

    int16_t X, Y, Z;
    int16_t* pX = f;
    int16_t* pY = f + offset;

    int32_t i = 0;
    for (; i + 8 <= offset; i += 8) {
        int16x8_t x=vld1q_s16(pX), y=vld1q_s16(pY);
        int16x8_t z=vaddq_s16(pqf_mont8(vsubq_s16(x,y),zeta),y);
        x=vaddq_s16(x,y); y=vsubq_s16(vaddq_s16(x,x),z);
        vst1q_s16(pX,y); vst1q_s16(pY,vsubq_s16(vaddq_s16(x,z),y));
        pX += 8; pY += 8;
    }
    for (; i < offset; i++) {
        X = *pX;
        Y = *pY;

        Z = X - Y;
        X = X + Y;  // 2X+Y

        Z = montgomery_reduce((int32_t)zeta * Z);
        Z += Y;  // X+2Y

        Y = 2 * X - Z;  // 3X
        *pX = Y;
        *pY = X + Z - Y;  // 3Y

        pX++;
        pY++;
    }
}

// zeta^{j}
static inline void radix2(int16_t* f, int32_t len, int16_t zeta) {
    int32_t offset = len >> 1;

    int16_t X, Y, Z;
    int16_t* pX = f;
    int16_t* pY = f + offset;

    int32_t i = 0;
    for (; i + 8 <= offset; i += 8) {
        int16x8_t x=vld1q_s16(pX), y=vld1q_s16(pY), z=pqf_mont8(y,zeta);
        vst1q_s16(pX,vaddq_s16(x,z)); vst1q_s16(pY,vsubq_s16(x,z));
        pX += 8; pY += 8;
    }
    for (; i < offset; i++) {
        X = *pX;
        Y = *pY;

        Z = montgomery_reduce((int32_t)zeta * Y);
        *pX = X + Z;
        *pY = X - Z;

        pX++;
        pY++;
    }
}

// zeta^{-j}
static inline void radix2inv(int16_t* f, int32_t len, int16_t zeta) {
    int32_t offset = len >> 1;

    int16_t X, Y, Z;
    int16_t* pX = f;
    int16_t* pY = f + offset;

    int32_t i = 0;
    for (; i + 8 <= offset; i += 8) {
        int16x8_t x=vld1q_s16(pX), y=vld1q_s16(pY);
        vst1q_s16(pX,pqf_bar_sum2(x,y)); vst1q_s16(pY,pqf_mont8(vsubq_s16(x,y),zeta));
        pX += 8; pY += 8;
    }
    for (; i < offset; i++) {
        X = *pX;
        Y = *pY;
        Z = X - Y;

        *pX = barrett_reduce(X + Y);                 // 2X
        *pY = montgomery_reduce((int32_t)zeta * Z);  // 2Y

        pX++;
        pY++;
    }
}

// zeta1, zeta2, zeta3, zeta1^2, zeta2^2, zeta3^2
static inline void radix3(int16_t* f, int32_t len, int16_t z1, int16_t z2, int16_t z3) {
    int32_t offset = len / 3;

    int16_t X, Y, Z;
    int16_t* pX = f;
    int16_t* pY = f + offset;
    int16_t* pZ = f + 2 * offset;

    int16_t w1 = montgomery_reduce((int32_t)z1 * z1);
    int16_t w2 = montgomery_reduce((int32_t)z2 * z2);
    int16_t w3 = montgomery_reduce((int32_t)z3 * z3);

    int32_t i = 0;
    for (; i + 8 <= offset; i += 8) {
        int16x8_t x=vld1q_s16(pX), y=vld1q_s16(pY), z=vld1q_s16(pZ);
        vst1q_s16(pX,vaddq_s16(x,vaddq_s16(pqf_mont8(y,z1),pqf_mont8(z,w1))));
        vst1q_s16(pY,vaddq_s16(x,vaddq_s16(pqf_mont8(y,z2),pqf_mont8(z,w2))));
        vst1q_s16(pZ,vaddq_s16(x,vaddq_s16(pqf_mont8(y,z3),pqf_mont8(z,w3))));
        pX += 8; pY += 8; pZ += 8;
    }
    for (; i < offset; i++) {
        X = *pX;
        Y = *pY;
        Z = *pZ;

        *pX = X + montgomery_reduce((int32_t)z1 * Y) + montgomery_reduce((int32_t)w1 * Z);
        *pY = X + montgomery_reduce((int32_t)z2 * Y) + montgomery_reduce((int32_t)w2 * Z);
        *pZ = X + montgomery_reduce((int32_t)z3 * Y) + montgomery_reduce((int32_t)w3 * Z);

        pX++;
        pY++;
        pZ++;
    }
}

// zeta1^{-1}, zeta2^{-1}, zeta3^{-1}, zeta1^{-2}, zeta2^{-2}, zeta3^{-2}
static inline void radix3inv(int16_t* f, int32_t len, int16_t z1, int16_t z2, int16_t z3) {
    int32_t offset = len / 3;

    int16_t X, Y, Z;
    int16_t* pX = f;
    int16_t* pY = f + offset;
    int16_t* pZ = f + 2 * offset;

    int16_t w1 = montgomery_reduce((int32_t)z1 * z1);
    int16_t w2 = montgomery_reduce((int32_t)z2 * z2);
    int16_t w3 = montgomery_reduce((int32_t)z3 * z3);

    int32_t i = 0;
    for (; i + 8 <= offset; i += 8) {
        int16x8_t x=vld1q_s16(pX), y=vld1q_s16(pY), z=vld1q_s16(pZ);
        vst1q_s16(pX,pqf_bar_sum3(x,y,z));
        vst1q_s16(pY,vaddq_s16(pqf_mont8(x,z1),vaddq_s16(pqf_mont8(y,z2),pqf_mont8(z,z3))));
        vst1q_s16(pZ,vaddq_s16(pqf_mont8(x,w1),vaddq_s16(pqf_mont8(y,w2),pqf_mont8(z,w3))));
        pX += 8; pY += 8; pZ += 8;
    }
    for (; i < offset; i++) {
        X = *pX;
        Y = *pY;
        Z = *pZ;

        *pX = barrett_reduce(X + Y + Z);                                                                                     // 3X
        *pY = montgomery_reduce((int32_t)z1 * X) + montgomery_reduce((int32_t)z2 * Y) + montgomery_reduce((int32_t)z3 * Z);  // 3Y
        *pZ = montgomery_reduce((int32_t)w1 * X) + montgomery_reduce((int32_t)w2 * Y) + montgomery_reduce((int32_t)w3 * Z);  // 3Z

        pX++;
        pY++;
        pZ++;
    }
}

// m = 2^s * 3^t
// split + (t-1) * radix-3 + (s-1) * radix-2
void ForwardNTT(int16_t* f) {
    int32_t p = 2;
    split(f, N, forward_zetas[0]);

    int32_t blocknum = 1;
    int32_t blocksize = N >> 1;

    int16_t* f0 = f;
    int16_t* f1 = f + blocksize;

    for (int32_t i = 1; i < T; i++) {
        for (int32_t j = 0; j < blocknum; j++) {
            radix3(f0 + j * blocksize, blocksize, forward_zetas[p], forward_zetas[p + 1], forward_zetas[p + 2]);
            p += 3;
        }

        for (int32_t j = 0; j < blocknum; j++) {
            radix3(f1 + j * blocksize, blocksize, forward_zetas[p], forward_zetas[p + 1], forward_zetas[p + 2]);
            p += 3;
        }

        blocknum *= 3;
        blocksize /= 3;
    }

    for (int32_t i = 1; i < S; i++) {
        if(blocksize<=8) {
            int batch=16/blocksize;
            for(int j=0;j<blocknum;j+=batch) {
                pqf_small_r2(f0+j*blocksize,blocksize,forward_zetas+p,0);
                p+=2*batch;
            }
        } else {
        for (int32_t j = 0; j < blocknum; j++) {
            radix2(f0 + j * blocksize, blocksize, forward_zetas[p]);
            p += 2;
        }
        }

        if(blocksize<=8) {
            int batch=16/blocksize;
            for(int j=0;j<blocknum;j+=batch) {
                pqf_small_r2(f1+j*blocksize,blocksize,forward_zetas+p,0);
                p+=2*batch;
            }
        } else {
        for (int32_t j = 0; j < blocknum; j++) {
            radix2(f1 + j * blocksize, blocksize, forward_zetas[p]);
            p += 2;
        }
        }

        blocknum <<= 1;
        blocksize >>= 1;
    }
}

// m = 2^s * 3^t
// (s-1) * inv-radix-2 + (t-1) * inv-radix-3 + compose
void InverseNTT(int16_t* f) {
    int32_t p = 0;
    int32_t blocknum = N >> 1;
    int32_t blocksize = 1;

    int16_t* f0 = f;
    int16_t* f1 = f + (N >> 1);

    for (int32_t i = 1; i < S; i++) {
        blocknum >>= 1;
        blocksize <<= 1;

        if(blocksize<=8) {
            int batch=16/blocksize;
            for(int j=blocknum-1;j>=0;j-=batch) {
                pqf_small_r2(f1+(j-batch+1)*blocksize,blocksize,inverse_zetas+p,1);
                p+=2*batch;
            }
        } else {
        for (int32_t j = blocknum - 1; j >= 0; j--) {
            radix2inv(f1 + j * blocksize, blocksize, inverse_zetas[p + 1]);
            p += 2;
        }
        }

        if(blocksize<=8) {
            int batch=16/blocksize;
            for(int j=blocknum-1;j>=0;j-=batch) {
                pqf_small_r2(f0+(j-batch+1)*blocksize,blocksize,inverse_zetas+p,1);
                p+=2*batch;
            }
        } else {
        for (int32_t j = blocknum - 1; j >= 0; j--) {
            radix2inv(f0 + j * blocksize, blocksize, inverse_zetas[p + 1]);
            p += 2;
        }
        }
    }

    for (int32_t i = 1; i < T; i++) {
        blocknum /= 3;
        blocksize *= 3;

        for (int32_t j = blocknum - 1; j >= 0; j--) {
            radix3inv(f1 + j * blocksize, blocksize, inverse_zetas[p + 2], inverse_zetas[p + 1], inverse_zetas[p]);
            p += 3;
        }

        for (int32_t j = blocknum - 1; j >= 0; j--) {
            radix3inv(f0 + j * blocksize, blocksize, inverse_zetas[p + 2], inverse_zetas[p + 1], inverse_zetas[p]);
            p += 3;
        }
    }

    compose(f, N, inverse_zetas[p + 1]);

    int16_t F1, F2, F3, F4;
    int32_t i = 0;
    for (; i + 8 <= N; i += 8) {
        int16x8_t a = pqf_mont8(vld1q_s16(f+i), InvFactor);
        a = vaddq_s16(a, vandq_s16(vshrq_n_s16(a,15), vdupq_n_s16(Q)));
        vst1q_s16(f+i, a);
    }
    for (; i < N; i += 4) {
        F1 = montgomery_reduce((int32_t)f[i] * InvFactor);
        f[i] = F1 + ((F1 >> 15) & Q);

        F2 = montgomery_reduce((int32_t)f[i + 1] * InvFactor);
        f[i + 1] = F2 + ((F2 >> 15) & Q);

        F3 = montgomery_reduce((int32_t)f[i + 2] * InvFactor);
        f[i + 2] = F3 + ((F3 >> 15) & Q);

        F4 = montgomery_reduce((int32_t)f[i + 3] * InvFactor);
        f[i + 3] = F4 + ((F4 >> 15) & Q);
    }
}

void NTTMul(int16_t* r, const int16_t* a, const int16_t* b) {
    for (int32_t i = 0; i < N; i += 4) {
        r[i] = (int32_t)a[i] * b[i];
        r[i + 1] = (int32_t)a[i + 1] * b[i + 1];
        r[i + 2] = (int32_t)a[i + 2] * b[i + 2];
        r[i + 3] = (int32_t)a[i + 3] * b[i + 3];
    }
}

void NTTAdd(int16_t* r, const int16_t* a, const int16_t* b) {
    for (int32_t i = 0; i < N; i += 4) {
        r[i] = a[i] + b[i];
        r[i + 1] = a[i + 1] + b[i + 1];
        r[i + 2] = a[i + 2] + b[i + 2];
        r[i + 3] = a[i + 3] + b[i + 3];
    }
}

void NTTMod(int16_t* r, const int16_t* a) {
    int16_t x0, x1, x2, x3;
    for (int32_t i = 0; i < N; i += 4) {
        r[i] = barrett_reduce(a[i]);
        r[i + 1] = barrett_reduce(a[i + 1]);
        r[i + 2] = barrett_reduce(a[i + 2]);
        r[i + 3] = barrett_reduce(a[i + 3]);
    }
}