#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-128/poly.h"
#define poly_pointwise_montgomery pqf_ops_reference_poly_pointwise_montgomery
#define poly_reduce pqf_ops_reference_poly_reduce
#define poly_caddq pqf_ops_reference_poly_caddq
#define poly_add pqf_ops_reference_poly_add
#define poly_sub pqf_ops_reference_poly_sub
#define poly_shiftl pqf_ops_reference_poly_shiftl
#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-128/poly.c"
#undef poly_pointwise_montgomery
#undef poly_reduce
#undef poly_caddq
#undef poly_add
#undef poly_sub
#undef poly_shiftl
#include "../poly_bridge.inc"
