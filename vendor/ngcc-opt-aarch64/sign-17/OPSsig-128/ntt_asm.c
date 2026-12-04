#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-128/params.h"
#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-128/ntt.h"
#define ntt pqf_ops_reference_ntt
#define invntt_tomont pqf_ops_reference_invntt
#include "../../../ngcc/sign-17/Implementations and Test_Vectors/Implementations/Reference_Implementation/OPSsig-128/ntt.c"
#undef ntt
#undef invntt_tomont
#include "../ntt_bridge.inc"
