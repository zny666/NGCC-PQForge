/*
 * PQForge kem-10: hot q-polynomial kernels with the GF(2^m) product inlined.
 * The reference versions call the exported rbc_elt_mul/rbc_elt_sqr once per
 * coefficient; this keeps identical arithmetic and aliasing semantics while
 * letting the PMULL kernel stay in the loop.
 */

int8_t rbc_qpoly_scalar_mul(rbc_qpoly o, const rbc_qpoly p, const rbc_elt e)
{
    if (o->max_degree < p->degree) {
        return 1;
    }

    rbc_elt tmp;
    for (int32_t i = 0; i <= p->degree; ++i) {
        pqf_mul_low(tmp, p->values[i], e);
        pqf_copy(o->values[i], tmp);
    }

    for (int32_t i = p->degree + 1; i <= o->max_degree; ++i) {
        rbc_elt_set_zero(o->values[i]);
    }

    o->degree = p->degree;
    return 0;
}

int8_t rbc_qpoly_qexp(rbc_qpoly o, const rbc_qpoly p)
{
    if (o->max_degree < p->degree + 1) {
        return 1;
    }

    rbc_elt tmp;
    rbc_elt_set_zero(o->values[0]);
    for (int32_t i = 0; i <= p->degree; ++i) {
        pqf_sqr_low(tmp, p->values[i]);
        pqf_copy(o->values[(i + 1) % PQF_FIELD_M], tmp);
    }

    for (int32_t i = p->degree + 2; i <= o->max_degree; ++i) {
        rbc_elt_set_zero(o->values[i]);
    }

    rbc_qpoly_update_degree(o, p->degree + 1);
    return 0;
}

int8_t rbc_qpoly_add(rbc_qpoly o, const rbc_qpoly p1, const rbc_qpoly p2)
{
    int32_t degree = p1->degree > p2->degree ? p1->degree : p2->degree;
    if (o->max_degree < degree) {
        return 1;
    }

    o->degree = degree;

    for (int32_t i = 0; i <= o->degree; ++i) {
        for (int j = 0; j < PQF_L; ++j) {
            o->values[i][j] = p1->values[i][j] ^ p2->values[i][j];
        }
    }

    for (int32_t i = o->degree + 1; i <= o->max_degree; ++i) {
        rbc_elt_set_zero(o->values[i]);
    }

    rbc_qpoly_update_degree(o, o->degree);
    return 0;
}
