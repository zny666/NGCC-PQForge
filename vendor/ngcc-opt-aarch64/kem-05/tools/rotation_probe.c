/* Expose only the internal rotation to the independent coefficient oracle.
 * Public ntl_* calls in poly_oracle.c link to the actual per-level glue. */
#define ntl_add rotation_private_add
#define ntl_mod_mul rotation_private_mul
#define ntl_mod_inv rotation_private_inv
#define ntl_split_polynomial rotation_private_split
#include "../poly/ntl_core.inc"

void bike_rotation(uint8_t *out, const uint8_t *in, uint32_t shift)
{
    xor_cyclic_shift(out, in, shift);
}
