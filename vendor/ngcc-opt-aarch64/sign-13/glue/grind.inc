    uint32_t counter = 0;
    uint8_t messages[4][m_len + 5];
    uint8_t candidates[4][SECURITY_PARAM / 8];
    const void *inputs[4];
    void *outputs[4];
    for (size_t lane = 0; lane < 4; ++lane) {
        memcpy(messages[lane], message, m_len);
        messages[lane][m_len + 4] = 2;
        inputs[lane] = messages[lane];
        outputs[lane] = candidates[lane];
    }
    do {
        for (size_t lane = 0; lane < 4; ++lane) {
            uint32_t value = counter + (uint32_t)lane;
            for (unsigned byte = 0; byte < 4; ++byte)
                messages[lane][m_len + byte] = value >> (8 * byte);
        }
        gw_pseudoXOF4(SECURITY_PARAM / 8, inputs, m_len + 5, outputs);
        /* Consume in scalar search order, including the uint32 wrap boundary. */
        for (size_t lane = 0; lane < 4; ++lane) {
            uint8_t *delta_candidate = candidates[lane];
            bool eligible = true;
            GW_STATIC_ASSERT(ZERO_BITS_IN_CHALLENGE_3 <= 64, "");
#if ZERO_BITS_IN_CHALLENGE_3 > 0
            uint64_t last_bits = 0;
            for (unsigned i = 0; i < 8; ++i)
                last_bits |= (uint64_t)delta_candidate[i + (SECURITY_PARAM - 64) / 8] << (8 * i);
            eligible = (last_bits >> (64 - ZERO_BITS_IN_CHALLENGE_3)) == 0;
#endif
            if (eligible) {
                uint8_t delta_bytes[SECURITY_PARAM];
                for (size_t i = 0; i < SECURITY_PARAM; ++i)
                    delta_bytes[i] = expand_bit_to_byte(delta_candidate[i / 8], i % 8);
#if USE_IMPROVED_VECTOR_COMMITMENTS == 0
                vector_open(forest, hashed_leaves, delta_bytes, opening);
                bool accepted = true;
#else
                bool accepted = batch_vector_open(forest, hashed_leaves, delta_bytes, opening);
#endif
                if (accepted) {
                    *out_counter = counter;
                    memcpy(delta_out, delta_candidate, sizeof(block_secpar));
                    return true;
                }
            }
            if (++counter == 0)
                return false;
        }
    } while (counter != 0);
    return false;
