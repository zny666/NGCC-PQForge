#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/blas.h"
#include "binary_field_asm.h"
#undef gf16v_madd
#undef gf256v_madd
#define gf16v_madd pqf_vdoo_madd16
#define gf256v_madd pqf_vdoo_madd256
#define batch_trimat_madd_gf16 pqf_ref_trimat16
#define batch_trimat_madd_gf256 pqf_ref_trimat256
#define batch_trimatTr_madd_gf16 pqf_ref_trimatTr16
#define batch_trimatTr_madd_gf256 pqf_ref_trimatTr256
#define batch_2trimat_madd_gf16 pqf_ref_2trimat16
#define batch_2trimat_madd_gf256 pqf_ref_2trimat256
#define batch_matTr_madd_gf16 pqf_ref_matTr16
#define batch_matTr_madd_gf256 pqf_ref_matTr256
#define batch_bmatTr_madd_gf16 pqf_ref_bmatTr16
#define batch_bmatTr_madd_gf256 pqf_ref_bmatTr256
#define batch_mat_madd_gf16 pqf_ref_mat16
#define batch_mat_madd_gf256 pqf_ref_mat256
#include "../../ngcc/sign-33/Implementation/Reference_Implementation/vdoo_128/parallel_matrix_op.c"
#undef batch_trimat_madd_gf16
#undef batch_trimat_madd_gf256
#undef batch_trimatTr_madd_gf16
#undef batch_trimatTr_madd_gf256
#undef batch_2trimat_madd_gf16
#undef batch_2trimat_madd_gf256
#undef batch_matTr_madd_gf16
#undef batch_matTr_madd_gf256
#undef batch_bmatTr_madd_gf16
#undef batch_bmatTr_madd_gf256
#undef batch_mat_madd_gf16
#undef batch_mat_madd_gf256

enum layout { TRI, TRI_TRANSPOSE, TRI_SYMMETRIC, RECT, RECT_TRANSPOSE };

static void batch(uint8_t *c, const uint8_t *a, unsigned height,
                  const uint8_t *b, unsigned inner, unsigned bstride,
                  unsigned width, unsigned bytes, enum layout layout, int packed)
{
    if (!inner || !height || !width || !bytes) return;
    uint8_t tables[(size_t)inner * 32];
    uint8_t selected[(size_t)inner * 32];
    const uint8_t *sources[inner];
    for (unsigned j = 0; j < width; ++j) {
        for (unsigned k = 0; k < inner; ++k) {
            unsigned scalar = packed ? gf16v_get_ele(b + (size_t)j * bstride, k)
                                     : b[(size_t)j * bstride + k];
            if (packed) pqf_vdoo_table16(tables + (size_t)k * 32, scalar);
            else pqf_vdoo_table256(tables + (size_t)k * 32, scalar);
        }
        for (unsigned i = 0; i < height; ++i) {
            unsigned count = 0;
            for (unsigned k = 0; k < inner; ++k) {
                size_t index;
                if (layout == TRI && k < i) continue;
                if (layout == TRI_TRANSPOSE && k > i) continue;
                if (layout == TRI_SYMMETRIC && k == i) continue;
                if (layout == TRI) index = idx_of_trimat(i, k, inner);
                else if (layout == TRI_TRANSPOSE) index = idx_of_trimat(k, i, inner);
                else if (layout == TRI_SYMMETRIC) index = idx_of_2trimat(i, k, inner);
                else if (layout == RECT_TRANSPOSE) index = i + (size_t)k * height;
                else index = (size_t)i * inner + k;
                sources[count] = a + index * bytes;
                if (layout == TRI_SYMMETRIC)
                    memcpy(selected + (size_t)count * 32, tables + (size_t)k * 32, 32);
                ++count;
            }
            pqf_vdoo_reduce(c + ((size_t)i * width + j) * bytes,
                            sources, layout == TRI_SYMMETRIC ? selected :
                            tables + (layout == TRI ? (size_t)i * 32 : 0), count, bytes);
        }
    }
}

#define STANDARD_ARGS (unsigned char *c, const unsigned char *a, \
 const unsigned char *b, unsigned inner, unsigned stride, unsigned width, unsigned bytes)
/* Explicit wrappers retain the exported reference signatures. */
#define TRI_PAIR(name, kind) \
void name##_gf16 STANDARD_ARGS { batch(c,a,inner,b,inner,stride,width,bytes,kind,1); } \
void name##_gf256 STANDARD_ARGS { batch(c,a,inner,b,inner,stride,width,bytes,kind,0); }
TRI_PAIR(batch_trimat_madd, TRI)
TRI_PAIR(batch_trimatTr_madd, TRI_TRANSPOSE)
TRI_PAIR(batch_2trimat_madd, TRI_SYMMETRIC)
#undef TRI_PAIR
#undef STANDARD_ARGS
#define RECT_PAIR(name, kind) \
void name##_gf16(unsigned char *c, const unsigned char *a, unsigned height, \
 const unsigned char *b, unsigned inner, unsigned stride, unsigned width, unsigned bytes) \
{ batch(c,a,height,b,inner,stride,width,bytes,kind,1); } \
void name##_gf256(unsigned char *c, const unsigned char *a, unsigned height, \
 const unsigned char *b, unsigned inner, unsigned stride, unsigned width, unsigned bytes) \
{ batch(c,a,height,b,inner,stride,width,bytes,kind,0); }
RECT_PAIR(batch_mat_madd, RECT)
RECT_PAIR(batch_bmatTr_madd, RECT_TRANSPOSE)
#undef RECT_PAIR

static void mat_transpose(uint8_t *c, const uint8_t *a, unsigned inner, unsigned stride,
                          unsigned height, const uint8_t *b, unsigned width,
                          unsigned bytes, int packed)
{
    size_t rowbytes = (size_t)width * bytes;
    if (!rowbytes || !inner || !height) return;
    uint8_t tables[(size_t)inner * 32];
    const uint8_t *sources[inner];
    size_t bulk = rowbytes & ~(size_t)63;
    for (unsigned i = 0; i < height; ++i) {
        for (unsigned k = 0; k < inner; ++k) {
            unsigned scalar = packed ? gf16v_get_ele(a + (size_t)i * stride, k)
                                     : a[(size_t)i * stride + k];
            if (packed) pqf_vdoo_table16(tables + (size_t)k * 32, scalar);
            else pqf_vdoo_table256(tables + (size_t)k * 32, scalar);
            sources[k] = b + (size_t)k * rowbytes + bulk;
        }
        pqf_vdoo_reduce64(c, b, rowbytes, tables, inner, bulk);
        pqf_vdoo_reduce(c + bulk, sources, tables, inner, rowbytes - bulk);
        c += rowbytes;
    }
}
#define MATTR_PAIR(field, packed) \
void batch_matTr_madd_##field(unsigned char *c, const unsigned char *a, \
 unsigned inner, unsigned stride, unsigned height, const unsigned char *b, \
 unsigned width, unsigned bytes) \
{ mat_transpose(c,a,inner,stride,height,b,width,bytes,packed); }
MATTR_PAIR(gf16, 1)
MATTR_PAIR(gf256, 0)
