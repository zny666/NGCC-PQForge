#include <pqforge/ngcc.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static PQF_BUFFER buffer(size_t n)
{
    PQF_BUFFER b = {calloc(n + 1, 1), n + 1, 0};
    if (!b.data) abort();
    return b;
}
static void clear(PQF_BUFFER *b)
{
    pqf_cleanse(b->data, b->capacity);
    free(b->data);
}
#define REQUIRE(x) do { if (!(x)) { fprintf(stderr, "control failed at line %d: %s\n", __LINE__, #x); failed = 1; goto done; } } while (0)

int main(int argc, char **argv)
{
    if (argc != 2) return 2;
    PQF_NGCC *c = NULL;
    if (pqf_ngcc_open(argv[1], NULL, &c)) return 2;
    PQF_NGCC_INFO i;
    if (pqf_ngcc_info(c, &i)) { pqf_ngcc_close(c); return 2; }
    PQF_BUFFER pk = buffer(i.pk_bytes), sk = buffer(i.sk_bytes);
    PQF_BUFFER ct = buffer(i.ct_bytes), ss = buffer(i.ss_bytes), recv = buffer(i.ss_bytes);
    PQF_BUFFER sig = buffer(i.signature_bytes), message = buffer(56);
    PQF_BUFFER snapshot = buffer(i.signature_bytes), digest = buffer(i.digest_bytes);
    PQF_BUFFER state = buffer(i.state_a_bytes), outgoing = buffer(i.message_bytes);
    int failed = 0, checks = 0;
    uint8_t seed[48];
    for (unsigned n = 0; n < sizeof(seed); ++n) seed[n] = (uint8_t)(n + 73);
    REQUIRE(pqf_ngcc_seed(c, seed, sizeof(seed)) == PQF_OK);
    message.length = 56;
    for (size_t n = 0; n < message.length; ++n) message.data[n] = (uint8_t)n;
    printf("CONTROLS %s %s type=%u\n", i.id, i.instance, i.type);
    fflush(stdout);
    if (i.type == PQF_NGCC_KEM || i.type == PQF_NGCC_SIGNATURE) {
        pk.capacity = i.pk_bytes - 1;
        REQUIRE(pqf_ngcc_keygen(c, &pk, &sk) == PQF_ERR_BUFFER); ++checks;
        pk.capacity = i.pk_bytes + 1;
        REQUIRE(pqf_ngcc_keygen(c, &pk, &sk) == PQF_OK);
        REQUIRE(pk.length == i.pk_bytes && sk.length == i.sk_bytes);
        if (i.type == PQF_NGCC_KEM) {
            pk.length = i.pk_bytes - 1;
            REQUIRE(pqf_ngcc_encaps(c, &pk, &ct, &ss) == PQF_ERR_BUFFER); ++checks;
            pk.length = i.pk_bytes + 1;
            REQUIRE(pqf_ngcc_encaps(c, &pk, &ct, &ss) == PQF_ERR_BUFFER); ++checks;
            pk.length = i.pk_bytes;
            REQUIRE(pqf_ngcc_encaps(c, &pk, &ct, &ss) == PQF_OK);
            REQUIRE(pqf_ngcc_decaps(c, &sk, &ct, &recv) == PQF_OK);
            REQUIRE(ss.length && ss.length == recv.length && !memcmp(ss.data, recv.data, ss.length));
            size_t cn = ct.length;
            ct.length = i.ct_bytes - 1;
            REQUIRE(pqf_ngcc_decaps(c, &sk, &ct, &recv) == PQF_ERR_BUFFER); ++checks;
            ct.length = i.ct_bytes + 1;
            REQUIRE(pqf_ngcc_decaps(c, &sk, &ct, &recv) == PQF_ERR_BUFFER); ++checks;
            ct.length = cn;
            sk.length = i.sk_bytes - 1;
            REQUIRE(pqf_ngcc_decaps(c, &sk, &ct, &recv) == PQF_ERR_BUFFER); ++checks;
            sk.length = i.sk_bytes;
            memset(ct.data, 0, ct.length);
            int rc = pqf_ngcc_decaps(c, &sk, &ct, &recv);
            REQUIRE(rc != PQF_OK || recv.length != ss.length || memcmp(recv.data, ss.data, ss.length));
            ++checks;
            puts("zero_ciphertext_distinct_or_rejected PASS");
        } else {
            sk.length = i.sk_bytes - 1;
            REQUIRE(pqf_ngcc_sign(c, &sk, &message, &sig) == PQF_ERR_BUFFER); ++checks;
            sk.length = i.sk_bytes;
            REQUIRE(pqf_ngcc_sign(c, &sk, &message, &sig) == PQF_OK);
            memcpy(snapshot.data, sig.data, sig.length); snapshot.length = sig.length;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_OK);
            REQUIRE(!memcmp(snapshot.data, sig.data, sig.length)); ++checks;
            pk.length = i.pk_bytes - 1;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_ERR_BUFFER); ++checks;
            pk.length = i.pk_bytes;
            sig.length = i.signature_bytes + 1;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_ERR_BUFFER); ++checks;
            sig.length = snapshot.length;
            message.data[0] ^= 0x80;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) != PQF_OK); ++checks;
            message.data[0] ^= 0x80;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_OK); ++checks;
            sig.data[0] ^= 1;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) != PQF_OK); ++checks;
            memcpy(sig.data, snapshot.data, snapshot.length);
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) == PQF_OK);
            memset(sig.data, 0, sig.length);
            puts("checking_zero_signature"); fflush(stdout);
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) != PQF_OK); ++checks;
            sig.length = 0;
            REQUIRE(pqf_ngcc_verify(c, &pk, &message, &sig) != PQF_OK); ++checks;
            puts("signature_mutation_and_zero_rejections PASS");
        }
    } else if (i.type == PQF_NGCC_HASH) {
        digest.capacity = i.digest_bytes - 1;
        REQUIRE(pqf_ngcc_hash(c, &message, 448, &digest) == PQF_ERR_BUFFER); ++checks;
        digest.capacity = i.digest_bytes + 1;
        REQUIRE(pqf_ngcc_hash(c, &message, 449, &digest) == PQF_ERR_BUFFER); ++checks;
        REQUIRE(pqf_ngcc_hash(c, &message, 448, &digest) == PQF_OK);
        REQUIRE(digest.length == i.digest_bytes); ++checks;
    } else if (i.type == PQF_NGCC_KEX) {
        int finished = 0;
        REQUIRE(pqf_ngcc_kex_pass(c, 0, &sk, &pk, &message, &state, &outgoing, &finished) == PQF_ERR_ARGUMENT); ++checks;
        REQUIRE(pqf_ngcc_kex_pass(c, 17, &sk, &pk, &message, &state, &outgoing, &finished) == PQF_ERR_ARGUMENT); ++checks;
        outgoing.capacity = i.message_bytes ? i.message_bytes - 1 : 0;
        if (i.message_bytes) {
            REQUIRE(pqf_ngcc_kex_pass(c, 1, &sk, &pk, &message, &state, &outgoing, &finished) == PQF_ERR_BUFFER); ++checks;
        }
    } else { failed = 1; }
done:
    printf("RESULT %s %s %s scope=parameter-controls checks=%d\n", i.id, i.instance, failed ? "FAIL" : "PASS", checks);
    clear(&pk); clear(&sk); clear(&ct); clear(&ss); clear(&recv); clear(&sig);
    clear(&message); clear(&snapshot); clear(&digest); clear(&state); clear(&outgoing);
    pqf_ngcc_close(c);
    return failed;
}
