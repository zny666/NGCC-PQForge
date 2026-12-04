#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-256/params.h"
#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-256/ntt.h"
#define ntt pqf_ops_reference_ntt
#define invntt_tomont pqf_ops_reference_invntt
#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-256/ntt.c"
#undef ntt
#undef invntt_tomont
#include "../ntt_bridge.inc"
