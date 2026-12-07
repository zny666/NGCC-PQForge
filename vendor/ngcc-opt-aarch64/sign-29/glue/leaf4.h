void tins_commit4(const unsigned char *[4], size_t, unsigned char *[4], unsigned);

static void tins_leaf_commit(node *tree, unsigned char *salt,
                             commitment coms[TAU][N], node seeds[TAU][N],
                             const int *excluded, commitment *proof)
{
    for (int e = 0; e < TAU; ++e)
        for (int i = 0; i < N; i += 4) {
            unsigned char msg[4][SALT_SIZE+NODE_SIZE+5];
            const unsigned char *in[4] = {msg[0],msg[1],msg[2],msg[3]};
            unsigned char *out[4];
            int skip = excluded && excluded[e]/4 == i/4 ? excluded[e]%4 : -1;
            for (int lane = 0; lane < 4; ++lane) {
                int idx = N_LEAVES-1 + (i+lane)*TAU + e;
                out[lane] = coms[e][i+lane];
                if (lane == skip) {
                    memset(seeds[e][i+lane], 0, NODE_SIZE);
                    memcpy(out[lane], proof[e], COMMIT_SIZE);
                    continue;
                }
                memcpy(seeds[e][i+lane], tree[idx], NODE_SIZE);
                msg[lane][0] = 3;
                memcpy(msg[lane]+1, salt, SALT_SIZE);
                memcpy(msg[lane]+1+SALT_SIZE, seeds[e][i+lane], NODE_SIZE);
                memcpy(msg[lane]+1+SALT_SIZE+NODE_SIZE, &idx, 4);
                if (skip >= 0) {
#if COMMIT_SIZE == 32
                    sm3hash(256, msg[lane], sizeof(msg[lane])*8, out[lane]);
#else
                    pseudohash(COMMIT_SIZE*8, msg[lane], sizeof(msg[lane])*8, out[lane]);
#endif
                }
            }
            if (skip < 0) tins_commit4(in, sizeof(msg[0]), out, COMMIT_SIZE*8);
        }
}
