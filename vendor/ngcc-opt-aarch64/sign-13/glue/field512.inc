inline poly576_vec poly64x512_mul(poly64_vec x, poly512_vec y)
{
    uint64_t a[8], p[10] = {0};
    poly512_words(a, y);
    for (size_t i = 0; i < 8; ++i) {
        uint64_t product[2];
        REF_CLMUL64(product, x.data[0], a[i]);
        p[i] ^= product[0];
        p[i + 1] ^= product[1];
    }
    poly576_vec out = {{{0}}};
    memcpy(&out, p, 72);
    return out;
}

inline poly512_vec poly1024_reduce512(poly1024_vec x)
{
    uint64_t p[16];
    poly1024_words(p, x);
    /* x^512 = x^8 + x^5 + x^2 + 1; fold high words in descending order. */
    for (int i = 15; i >= 8; --i) {
        uint64_t high = p[i];
        p[i] = 0;
        p[i - 8] ^= high ^ (high << 2) ^ (high << 5) ^ (high << 8);
        p[i - 7] ^= (high >> 62) ^ (high >> 59) ^ (high >> 56);
    }
    return poly512_from_words(p);
}

inline poly512_vec poly576_reduce512(poly576_vec x)
{
    poly1024_vec wide = {{{0}}};
    memcpy(&wide, &x, 72);
    return poly1024_reduce512(wide);
}
