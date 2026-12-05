/*
The software is provided by the Institute of Commercial Cryptography Standards
(ICCS), and is used for algorithm submissions in the Next-generation Commercial
Cryptographic Algorithms Program (NGCC).

ICCS doesn't represent or warrant that the operation of the software will be
uninterrupted or error-free in all cases. ICCS will take no responsibility for
the use of the software or the results thereof, if the software is used for any
other purposes.
*/

#include "CryptHash_AlgorithmInstance.h"
#include <string.h>


/* --- 1. Permutation Declaration and Definition -*/

#define TOTAL_ROUNDS 12
/* Round Constants */
static const u64 RC[12] = {
    0x0001ULL, 0x0003ULL, 0x000AULL, 0x0088ULL, 
    0x8081ULL, 0x8002ULL, 0x0009ULL, 0x0083ULL, 
    0x800AULL, 0x0089ULL, 0x8083ULL, 0x800BULL
};


/* PHO Constants */
static const int pho_rotc[25] = {
    // y = 0: x=0,1,2,3,4
    45, 33, 13,  1, 27, 
    // y = 1: x=0,1,2,3,4
    40, 52, 19, 47,  9, 
    // y = 2: x=0,1,2,3,4
    34,  5,  0,  2, 37, 
    // y = 3: x=0,1,2,3,4
    48, 30, 61,  8, 38, 
    // y = 4: x=0,1,2,3,4
     6, 18, 49, 17, 43  
};
	
/* PI Constants */
static const int pi_piln[25] = {
	// y = 0: x=0,1,2,3,4
    4,  5, 11, 17, 23, 
    // y = 1: x=0,1,2,3,4
    2,  8, 14, 15, 21, 
    // y = 2: x=0,1,2,3,4
    0,  6, 12, 18, 24, 
    // y = 3: x=0,1,2,3,4
    3,  9, 10, 16, 22, 
    // y = 4: x=0,1,2,3,4
    1,  7, 13, 19, 20
};
	
/* THETA Constants */
static const int theta_rotc[5] = {41, 50, 6, 10, 27};
static const int u = 26, r = 1, s = 36; 


/* Right Rotation Function */
static u64 ROTR64(u64 x, int shift) {
    if (shift == 0) return x;
    return ((x >> shift) | (x << (64 - shift)));
}

// 1. Iota step: \u02b5\xcf\u05b7\xbd\u02bd\u04bb \xd2\xec\xbb\xf2\xc2\u05b3\xa3\xca\xfd\xa3\xac\u05b1\xbd\u04f5\xf7\xd3\xf4\xe6\xba\xf5\xc4\xca\xfd\xd7\xe9\xb5\u0137\xbd\u02bd 
void iota_step(u64 state[25], int round) {
    state[0] ^= RC[round];
}

// 2. Pho step: lane\u046d\xbb\xb7\xd2\xc6\u03bb
void pho_step(u64 state[25]);


// 3. Theta step: \u02eb\xc1\xd0\xc6\xe6\u017c\u0423\xd1\xe9\xc0\xa9\u0262
void theta_step(u64 state[25]) {
    u64 P[5], Q[5], E[5], F[5];
    
    // \xbc\xc6\xcb\xe3 P \xba\xcd Q (\xc1\u0435\xc4\xd2\xec\xbb\xf2\xd3\xeb\xd0\xfd\u05ea\xd2\xec\xbb\xf2)
    for(int x = 0; x < 5; x++) {
        P[x] = state[x] ^ state[x+5] ^ state[x+10] ^ state[x+15] ^ state[x+20];
        
        Q[x] = ROTR64(state[x], theta_rotc[0]) ^ 
               ROTR64(state[x+5], theta_rotc[1]) ^ 
               ROTR64(state[x+10], theta_rotc[2]) ^ 
               ROTR64(state[x+15], theta_rotc[3]) ^ 
               ROTR64(state[x+20], theta_rotc[4]);
    }
    
    // \xbc\xc6\xcb\xe3\xd6\u043c\xe4\xb1\xe4\xc1\xbf E \xba\xcd F
    for(int x = 0; x < 5; x++) {
        E[x] = ROTR64(P[(x) % 5], u) ^ ROTR64(P[(x + 4) % 5], (u + r) % 64);
        F[x] = Q[(x + 1) % 5] ^ ROTR64(Q[(x + 3) % 5], s);
    }
    
    // \xb8\xfc\xd0\xc2\u05f4\u032c
    for(int x = 0; x < 5; x++) {
        for(int y = 0; y < 5; y++) {
            state[x + 5 * y] ^= E[x] ^ ROTR64(F[x], (theta_rotc[y] + u) % 64); 
        }
    }
}


// 4. Pi step: xy\u01bd\xc3\xe6\xd6\xfb\xbb
//{D}[y][(2x+3y+2)][z] = {D}[x][y][z]
void pi_step(u64 state[25]) {
    u64 tmp[25];
    for(int i = 0; i < 25; i++) {
        tmp[i] = state[pi_piln[i]];
    }
    for(int i = 0; i < 25; i++) {
        state[i] = tmp[i];
    }
}


void chi_step(u64 state[25]) {
    for(int j = 0; j < 5; j++) {
        u64 t0 = state[j];
        u64 t1 = state[j+5];
        u64 t2 = state[j+10];
        u64 t3 = state[j+15];
        u64 t4 = state[j+20];
        
        state[j]    = t3 ^ ((~t1) & t2 & (~t4));
        state[j+5]  = t4 ^ ((~t2) & t3 & (~t0));
        state[j+10] = t0 ^ ((~t3) & t4 & (~t1));
        state[j+15] = t1 ^ ((~t4) & t0 & (~t2));
        state[j+20] = t2 ^ ((~t0) & t1 & (~t3));
    }
}


// --- \xb5\xa5\xc2\u05ba\xaf\xca\xfd ---
void Thunder_round(u64 state[25], int round_index) {
	//\xb3\xa3\xca\xfd\xbc\u04e1\xa2z\xd6\xe1\u046d\xbb\xb7\xd2\xc6\u03bb\xa1\xa2\u02eb\xc1\xd0\xc6\xe6\u017c\u0423\xd1\u9862xy\xc3\xe6\xd6\xfb\xbb\xa1\xa2y\xc9\xcf5\xb1\xc8\xcc\u0637\xc7\xcf\xdf\xd0\u0532\xd9\xd7\xf7 
    iota_step(state, round_index);
    pho_step(state);
    theta_step(state);
    pi_step(state);
    chi_step(state);
}


//* Update */  Thunder_12r
void permutation(u64 state[25]) {

    // 12\xc2\xd6\u046d\xbb\xb7
    for(int round = 0; round < 12; round++) {
		Thunder_round(state, round);
    }
    
}


//\xbc\xd3\xd4\u0635\xc4\u02b1\xba\xf2\xca\u01f4\xf3\xb6\u02fc\xd3\xd4\u0623\xacb[0]\xca\xc7\xd7\xee\xb8\xdf\xd3\xd0\u0427\xd7\u05bd\xda 
static u64 load64_be(const unsigned char *b) {
    return ((u64)b[0] << 56) | ((u64)b[1] << 48) | ((u64)b[2] << 40) | ((u64)b[3] << 32) |
           ((u64)b[4] << 24) | ((u64)b[5] << 16) | ((u64)b[6] << 8)  | ((u64)b[7]);
}

//\xca\xe4\xb3\xf6\xb5\xc4\u02b1\xba\xf2\xca\u01f4\xf3\xb6\xcb\xca\xe4\xb3\xf6\xa3\xacb[0]\xca\xc7\xd7\xee\xb8\xdf\xd3\xd0\u0427\xd7\u05bd\xda 
static void store64_be(unsigned char *b, u64 w) {
    b[0] = (unsigned char)(w >> 56); b[1] = (unsigned char)(w >> 48);
    b[2] = (unsigned char)(w >> 40); b[3] = (unsigned char)(w >> 32);
    b[4] = (unsigned char)(w >> 24); b[5] = (unsigned char)(w >> 16);
    b[6] = (unsigned char)(w >> 8);  b[7] = (unsigned char)w;
}

int CryptHash(int digest_len_bits, const unsigned char *msg, unsigned long long msg_len_bits, unsigned char *digest)
{   

	//\u052d\u02bc\xcf\xfb\u03e2\xb3\xa4\xb6\xc8 \xb0\xb4\xd5\xd5bit 
	//rem_bits \xbb\xb9\u02a3\xb6\xe0\xc9\xd9 bit \xfb\xd3\u0431\xbb\xce\xfc\xca\u0574\xa6\xc0\xed 
    unsigned long long rem_bits = msg_len_bits;
    int i;
    u64 S[IV_LANE_NUM];
    
    /* --- 1. Initialize Phase --- */
    u64 X[25] = {0};
    
    // X[0]\xca\xc7\xd7\xee\xb5\xcd\u03bb\xa3\xacIV\xb5\xc4\xd7\xee\xb8\xdf\u03bb\xb7\u0175\xbdX[0] 
    for (i = 0; i < IV_LANE_NUM; i++) {
        X[i] = IV[IV_LANE_NUM - 1 - i];
    }
	
	//RATE_BITS  \u04bb\xb4\xce\xce\xfc\xca\u0576\xe0\xc9\xd9\xcf\xfb\u03e2   rate\xb2\xbf\xb7\u05b5\u0133\xa4\xb6\xc8 
    /* --- 2. Absorbing Phase --- */
    while (rem_bits >= RATE_BITS) {
    	
    	//\xb4\xa2\xb4\xe6\xcf\xb0\ubcbf\xb7\u05b5\xc4\u05f4\u032c\u05b5\xa3\xac\u03aa\u01f0\xc0\xa1\xd7\xf6\u05fc\xb1\xb8\xa3\xacX[0] -> S[-1] 
        for (i = 0; i < IV_LANE_NUM; i++) {
            S[IV_LANE_NUM - 1 - i] = X[i];
        }
        
        //\xc9\u03f0\ubcbf\xb7\u05a3\xac\xb4\xd3X[24]\xbf\xaa\u02bc\xb7\xc5\xcf\xfb\u03e2\u05b5 
        for (i = 0; i < MSG_LANE_NUM; i++) {
           int idx = 24 - i;
            X[idx] ^= load64_be(msg + (i * 8));
        }

		//\xd6\xfb\xbb 
        permutation(X);
		
		//\u01f0\xc0\xa1 X[0]^ S[-1]  (\u05ae\u01f0\xb5\xc4S[0])
        for (i = 0; i < IV_LANE_NUM; i++) {
            X[i] ^= S[IV_LANE_NUM - 1 - i];
        }
        msg += RATE_BYTES;
        rem_bits -= RATE_BITS;
    }


    /* 
     * \xcc\xd8\xca\xe2\xc7\xe9\xbf\xf6\xb1\xea\u05be\xa3\xba
     * \xc8\xe7\xb9\xfb\u02a3\xd3\xe0\xcf\xfb\u03e2\u05bb\xb2\xee 1 bit \xbe\xcd\xc2\xfa\u04bb\xb8\xf6 rate block\xa3\xac
     * \xc4\xc7\xf4\xb2\xb9\u04bb\xb8\xf6 1 \xba\xf3\xb8\u057a\xc3\xc2\xfa block\xa1\xa3
     * \xb0\xb4\xc4\xe3\xb5\xc4\xd0\xc2\u04aa\xc7\xf3\xa3\xac\xd5\xe2\xd6\xd6\xc7\xe9\xbf\xf6\xcf\xbb\xb9\u04aa\xb6\xee\xcd\xe2\xd4\xd9\xce\xfc\xca\xd5\u04bb\xb8\xf6 r-bit \u022b 0 block\xa1\xa3
     */
    int need_extra_zero_block = (rem_bits == RATE_BITS - 1ULL);
    
    

    /* --- 3. Padding pd10* --- */  
    //RATE_BYTES \xb0\xb4\xd5\xd5\xd7\u05bd\u06b5\xc4\xce\xfc\xca\u0573\xa4\xb6\xc8 
    // \u02a3\xcf\xb5\u0132\xbb\xd7\xe3rate\xb3\xa4\xb6\xc8 \xb2\xb90 
    //\xc9\xfa\xb3\xc9\u04bb\xb8\xf6m\xd7\u05bd\u06b5\xc4\xca\xfd\xd7\xe9 
    unsigned char pad_block[RATE_BYTES] = {0};
    
    //\xbc\xc6\xcb\xe3\u02a3\xd3\xe0\xd7\u05bd\xda/\xb1\xc8\xcc\xd8\xca\xfd 
    unsigned int full_bytes = (unsigned int)(rem_bits / 8);
    unsigned int partial_bits = (unsigned int)(rem_bits % 8);
    
	//pad_block \xb4\xd3[0]\xcb\xf7\xd2\xfd\u03bb\xd6\xff\xaa\u02bc\xb7\u0177\xc70\xd7\u05bd\xda 
    if (full_bytes > 0) {
        memcpy(pad_block, msg, full_bytes);
    }
	
	//\xb0\xb4\xd5\u0578\xdf\u03bb\xb7\u0171\xc8\xcc\xd8eg  111 \xd4\xf2\xca\xc7 11100000 
    if (partial_bits > 0) {
        pad_block[full_bytes] = msg[full_bytes] & (0xFFU << (8 - partial_bits));
        pad_block[full_bytes] |= (0x80U >> partial_bits);
    } else {
    	
    	//\xd5\xfd\xba\xf1\u07fd\xe7\xb5\u013b\xb0\xb2\xb9\u04bb\xb8\xf61 
        pad_block[full_bytes] = 0x80U;
    }

    /* --- 4. last block --- */
    for (i = 0; i < MSG_LANE_NUM; i++) {
        int idx = 24 - i;
        
        //\xb4\xd3X[24]\xbf\xaa\u02bc\xce\xfc\xca\xd5\xcf\xfb\u03e2 
        X[idx] ^= load64_be(pad_block + (i * 8));
    }
    
	
	X[0] ^= !need_extra_zero_block;
	 
    for (i = 0; i < IV_LANE_NUM; i++) {
        S[IV_LANE_NUM - 1 - i] = X[i];
    }

    permutation(X);

    for (i = 0; i < IV_LANE_NUM; i++) {
        X[i] ^= S[IV_LANE_NUM - 1 - i];
    }
    
    
    
        /*
     * --- 4.1 Extra all-zero block ---
     *
     * \xbd\xf6\xb5\xb1 rem_bits = RATE_BITS - 1 \u02b1\u05b4\xd0\u0421\xa3
     * \xd5\xe2\xb8\xf6\xb6\xee\xcd\xe2 block \xca\xc7 r bit \u022b 0\xa1\xa3
     * \xd2\xf2\u03aa XOR \u022b 0 \xb2\xbb\xb8\u0131\xe4 rate \xc7\xf8\xa3\xac\xcb\xf9\xd2\xd4\xd5\xe2\xc0\ufcbb\xd0\xe8\u04aa\xd4\u0676\xd4 X[24], X[23], ... \xd7\xf6\xd2\xec\xbb\xf2\xa1\xa3
     * \xb5\xab\xcb\xfc\xc8\xd4\u023b\xd7\xf7\u03aa\u04bb\xb8\xf6\xce\xfc\xca\u057f\u98ec\xd0\xe8\u04aa\u05b4\xd0\xd0 permutation \xba\xcd feed-forward\xa1\xa3
     */
    if (need_extra_zero_block) {


	    X[0] ^= 0x01ULL;

        // \xb1\xa3\xb4\xe6\u01f0\xc0\xa1\u05f4\u032c
        for (i = 0; i < IV_LANE_NUM; i++) {
            S[IV_LANE_NUM - 1 - i] = X[i];
        }
        // \xce\xfc\xca\xd5\u022b 0 block\xa3\xbaX[idx] ^= 0\xa3\xac\xcb\xf9\xd2\xd4\xd5\xe2\xc0\xef\u02b2\xf4\xb6\xbc\xb2\xbb\xd3\xc3\xd7\xf6
        permutation(X);
        // \u01f0\xc0\xa1
        for (i = 0; i < IV_LANE_NUM; i++) {
            X[i] ^= S[IV_LANE_NUM - 1 - i];
        }
    }
    
    
    /* --- 5. Squeezing Phase --- */ 
    for (i = 0; i < DIGEST_LANE_NUM; i++) {
        int idx = DIGEST_LANE_NUM - 1 - i;
        store64_be(digest + (i * 8), X[idx]);
    }

    return 0;
}
