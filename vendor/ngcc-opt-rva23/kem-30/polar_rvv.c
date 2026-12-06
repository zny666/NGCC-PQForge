/* PolarLAC polar overlay: reference polar.c included under renamed public
 * symbols for its parameter-specific tables (lambda_offset, llr/bit_layer_vec,
 * node_type_matrix, psi_vec, data_pos_sorted, polar control block) and encode
 * helpers. R1_SC_arr/decode_polar are redefined verbatim except the f/g beta
 * loops call the RVV min-sum/g kernels (asm/polar.S). Decoder bodies are
 * byte-identical across all five parameter variants (verified by diff). */

#include <stdint.h>
#include <stddef.h>

extern void pqf_pl_polar_f(int64_t *dst, const int64_t *a, const int64_t *b, size_t n);
extern void pqf_pl_polar_g(int64_t *dst, const uint8_t *c, size_t cstride,
                           const int64_t *a, const int64_t *b, size_t n);

#define R1_SC_arr pqf_pl_ref_R1_SC_arr
#define decode_polar pqf_pl_ref_decode_polar
#define encode_polar_opt pqf_pl_ref_encode_polar_opt
#define encode_polar_ref pqf_pl_ref_encode_polar_ref
#define encode_polar_N2 pqf_pl_ref_encode_polar_N2
#define encode_polar_N4 pqf_pl_ref_encode_polar_N4
#define encode_polar_N8 pqf_pl_ref_encode_polar_N8
#define encode_polar_N16 pqf_pl_ref_encode_polar_N16
#include "polar.c"
#undef R1_SC_arr
#undef decode_polar
#undef encode_polar_opt

/* poly.c calls encode_polar_opt externally; keep the public name. */
void encode_polar_opt(uint64_t *u_64) { pqf_pl_ref_encode_polar_opt(u_64); }

void R1_SC_arr(int64_t *llr, int N, int n, int K, uint8_t *msg_cap);

void R1_SC_arr(int64_t *llr, int N, int n, int K, uint8_t *msg_cap) // llr refers to channel LLR
{
    uint8_t C[2 * N - 1][2]; // internal bit vector
    int64_t P[N - 1]; // internal LLR vector, P[0] is used for decision
    int msg_index = 0;
    (void)K;

    for (int i = 0; i < N; i++) // decode each source bit
    {
        if (i == 0) // for decoding 1st bit
        {
            int index_1 = lambda_offset[n - 1];
            int beta = 0;
            int end_beta = index_1 - 1;
            
            pqf_pl_polar_f(P + index_1 - 1, llr, llr + index_1, index_1);

            for (int i_layer = n - 2; i_layer >= 0; i_layer--)
            {
                int index_1 = lambda_offset[i_layer];
                int index_2 = lambda_offset[i_layer + 1];
                int beta = index_1 - 1;
                int end_beta = index_2 - 2;
                
                pqf_pl_polar_f(P + index_1 - 1, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);
            }
        }
        else if (i == N / 2) // for decoding the middle bit
        {
            int index_1 = lambda_offset[n - 1];
            int beta = 0;
            int end_beta = index_1 - 1;
            
            pqf_pl_polar_g(P + index_1 - 1, &C[index_1 - 1][0], 2, llr, llr + index_1, index_1);

            for (int i_layer = n - 2; i_layer >= 0; i_layer--)
            {
                int index_1 = lambda_offset[i_layer];
                int index_2 = lambda_offset[i_layer + 1];
                int beta = index_1 - 1;
                int end_beta = index_2 - 2;
                
                pqf_pl_polar_f(P + index_1 - 1, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);
            }
        }
        else
        {
            int llr_layer = llr_layer_vec[i];
            int index_1 = lambda_offset[llr_layer];
            int index_2 = lambda_offset[llr_layer + 1];
            int beta = index_1 - 1;
            int end_beta = index_2 - 2;
            
            pqf_pl_polar_g(P + index_1 - 1, &C[index_1 - 1][0], 2, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);

            for (int i_layer = llr_layer - 1; i_layer >= 0; i_layer--)
            {
                int index_1 = lambda_offset[i_layer];
                int index_2 = lambda_offset[i_layer + 1];
                int beta = index_1 - 1;
                int end_beta = index_2 - 2;
                
                pqf_pl_polar_f(P + index_1 - 1, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);
            }
        }

        int i_mod_2 = i & 1;
        int u_i = (P[0] < 0); // decision
        C[0][i_mod_2] = u_i; // store internal bit values
        msg_cap[msg_index] = u_i; // store decoding results
        msg_index++;
        if (i_mod_2 == 1) // bit recursion
        {
            int bit_layer = bit_layer_vec[i];
            int index_1;
            int index_2;
            for (int i_layer = 0; i_layer <= bit_layer - 1; i_layer++)
            {
                index_1 = lambda_offset[i_layer];
                index_2 = lambda_offset[i_layer + 1];
                for (int beta = index_1 - 1; beta <= index_2 - 2; beta++)
                {
                    C[beta + index_1][1] = C[beta][0] ^ C[beta][1];
                    C[beta + index_2][1] = C[beta][1];
                }
            }

            index_1 = lambda_offset[bit_layer];
            index_2 = lambda_offset[bit_layer + 1];
            for (int beta = index_1 - 1; beta <= index_2 - 2; beta++)
            {
                C[beta + index_1][0] = C[beta][0] ^ C[beta][1];
                C[beta + index_2][0] = C[beta][1];
            }
        }
    }
}

void decode_polar(uint8_t *m_cap, const int64_t *llr)
{
    int l = NONZERO / 3;
    uint8_t C[2 * polar.N - 1][2]; // bit vector
    int64_t P[2 * polar.N - 1]; // LLR vector(includes channel LLR)
    // LLR initialization
    memcpy(P + (polar.N - 1), llr, polar.N * sizeof(int64_t));

    for (int i_node = 0; i_node < l; i_node++)
    {
        int M = node_type_matrix[i_node][1]; // length of subcode
        // reduced_layer denotes where to stop  LLR calculation
        // reduced_layer also denotes where to start Internal Bits calculation
        int reduced_layer = 0;
        int M_temp = M;
        /* log function */
        while (M_temp >>= 1)
            reduced_layer++;
        // llr_layer denotes where to start LLR calculation
        int llr_layer = llr_layer_vec[node_type_matrix[i_node][0]];
        // bit_layer denotes where to stop Internal Bits calculation
        int bit_layer = bit_layer_vec[node_type_matrix[i_node][0] + M - 1];
        // psi is used for bits recursion
        int psi = psi_vec[i_node];
        int psi_mod_2 = psi & 1;

        // the first subcode
        if (i_node == 0) // first LLR calculation only uses f function
        {
            for (int i_layer = polar.n - 1; i_layer >= reduced_layer; i_layer--)
            {
                int index_1 = lambda_offset[i_layer];
                int index_2 = lambda_offset[i_layer + 1];
                pqf_pl_polar_f(P + index_1 - 1, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);
            }
        }
        else // non-first subcode
        {
            int index_1 = lambda_offset[llr_layer];
            int index_2 = lambda_offset[llr_layer + 1];
            
            pqf_pl_polar_g(P + index_1 - 1, &C[index_1 - 1][0], 2, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);

            for (int i_layer = llr_layer - 1; i_layer >= reduced_layer; i_layer--)
            {
                index_1 = lambda_offset[i_layer];
                index_2 = lambda_offset[i_layer + 1];
                pqf_pl_polar_f(P + index_1 - 1, P + 2 * index_1 - 1, P + index_1 + index_2 - 1, index_1);
            }
        }

        switch (node_type_matrix[i_node][2])
        {
        case -1: // RATE 0
        {
            for (int j = M - 1; j <= 2 * M - 2; j++)
            {
                C[j][psi_mod_2] = 0;
            }
            break;
        }
        case 1: // RATE 1 is decoded using SC decoding
        {
            if (M == 1)
            {
                C[0][psi_mod_2] = (P[0] < 0);
            }
            else
            {
                uint8_t sub_u[M]; // source sequence of the R1 subcode
                R1_SC_arr(P + M - 1, M, reduced_layer, M, sub_u);

                // compute the codeword sequence of the R1 subcode
                // encode(sub_u, M, reduced_layer);
                // perform targeted optimization for encoding with different code lengths
                switch (M)
                {
                case 2:
                    encode_polar_N2(sub_u);
                    break;
                case 4:
                    encode_polar_N4(sub_u);
                    break;
                case 8:
                    encode_polar_N8(sub_u);
                    break;
                case 16:
                    encode_polar_N16(sub_u);
                    break;
                default:
                    encode_polar_ref(sub_u, reduced_layer);
                    break;
                }

                for (int j = M - 1; j <= 2 * M - 2; j++)
                {
                    C[j][psi_mod_2] = sub_u[j - M + 1];
                }
            }
            break;
        }
        case 2: // REP
        {
            int64_t sum_llr = 0;
            for (int j = M - 1; j <= 2 * M - 2; j++)
            {
                sum_llr += P[j];
            }
            uint8_t rep_bit = (sum_llr < 0); // decision
            for (int j = M - 1; j <= 2 * M - 2; j++)
            {
                C[j][psi_mod_2] = rep_bit;
            }
            break;
        }
        case 3: // Type-I
        {
            int64_t sum_even_llr = 0; // sum of the values at even indices in the LLR vector
            int64_t sum_odd_llr = 0; // sum of the values at odd indices in the LLR vector
            for (int j = M - 1; j <= 2 * M - 2; j++)
            {
                if(j % 2 == 0)
                {
                    sum_even_llr += P[j];
                }
                else
                {
                    sum_odd_llr += P[j];
                }
            }
            uint8_t even_bit = (sum_even_llr < 0); // make decisions on the bit values at even positions
            uint8_t odd_bit = (sum_odd_llr < 0); // make decisions on the bit values at odd positions
            for (int j = M - 1; j <= 2 * M - 2; j++)
            {
                if(j % 2 == 0)
                {
                    C[j][psi_mod_2] = even_bit;
                }
                else
                {
                    C[j][psi_mod_2] = odd_bit;
                } 
            }
            break;
        }
        }

        // bit recursion
        if (psi_mod_2 == 1)
        {
            int index_1;
            int index_2;
            for (int i_layer = reduced_layer; i_layer <= bit_layer - 1; i_layer++)
            {
                index_1 = lambda_offset[i_layer];
                index_2 = lambda_offset[i_layer + 1];
                for (int beta = index_1 - 1; beta <= index_2 - 2; beta++)
                {
                    C[beta + index_1][1] = C[beta][0] ^ C[beta][1];
                    C[beta + index_2][1] = C[beta][1];
                }
            }
            index_1 = lambda_offset[bit_layer];
            index_2 = lambda_offset[bit_layer + 1];
            for (int beta = index_1 - 1; beta <= index_2 - 2; beta++)
            {
                C[beta + index_1][0] = C[beta][0] ^ C[beta][1];
                C[beta + index_2][0] = C[beta][1];
            }
        }
    }

    // SSC decoding estimates the codeword sequence
    uint64_t x_cap[polar.N/64];
    memset(x_cap, 0, (polar.N/64)*sizeof(uint64_t));
    for(unsigned int i = 0; i < polar.N/64; i++)
    {
        for(int j = 0; j < 64; j++)
        {
            x_cap[i] |= ((uint64_t)C[64*i+j+polar.N-1][0] << j);
        }
    }
    encode_polar_opt(x_cap); // u=xG,compute the corresponding source sequence
    memset(m_cap, 0, (polar.K/8)*sizeof(uint8_t)); // estimated message(each element stores 8-bit)
    for(unsigned int i = 0; i < polar.K/8; i++)
    {
        for(int j = 0; j < 8; j++)
        {
            int pos = data_pos_sorted[8*i+j];
            m_cap[i] |= (((x_cap[pos/64] >> (pos%64)) & 0x0000000000000001) << j);
        }
    }
}
