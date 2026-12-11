# 01-04: Block Ciphers: DES & AES

A **block cipher** splits plaintext into fixed-length blocks (64 or 128 bits) and encrypts each block through many **rounds** of substitution and permutation under a shared key. DES and AES are the two standards that defined the computer age of cryptography, and the story of DES's retirement is the clearest lesson in why key length matters.

---

## Confusion and Diffusion

Claude Shannon's 1949 paper *Communication Theory of Secrecy Systems* named the two properties every modern cipher is judged against:

| Property | Definition | Achieved by |
|----------|------------|-------------|
| **Confusion** | The relationship between the **key** and the ciphertext should be as complex as possible | Non-linear **substitution** (S-boxes) |
| **Diffusion** | Changing **one plaintext bit** should change about half the ciphertext bits | **Permutation** and mixing across the block |

Classical ciphers failed on both counts: a substitution cipher has confusion but no diffusion, so letter patterns survive. Repeating rounds of substitution **and** permutation layers both properties. More rounds strengthen both, which is why longer AES keys get more rounds.

---

## The Data Encryption Standard (DES)

| Attribute | Value |
|-----------|-------|
| Designed by | IBM (based on Lucifer), with NSA input |
| Adopted | 1977, the first US federal encryption standard (FIPS 46) |
| Block size | **64 bits** |
| Key size | **56 bits** (64 bits with 8 parity bits) |
| Structure | **16 rounds** of a **Feistel network** |
| Round function | Expands the 32-bit half-block to 48 bits, XORs a **48-bit subkey**, and passes it through **eight S-boxes** (6 bits in, 4 bits out) |

### How a Feistel round works

```text
   L_i            R_i
    │              │──────────────┐
    │              ▼              │
    │        F(R_i, K_i)          │
    │              │              │
    └────► ⊕ ◄─────┘              │
           │                      │
           ▼                      ▼
        R_(i+1)                L_(i+1)

L_(i+1) = R_i
R_(i+1) = L_i ⊕ F(R_i, K_i)
```

The elegant property: decryption uses the **same structure** with the subkeys in reverse order, and the round function `F` never has to be invertible.

### Why DES fell

DES's design held up well; no shortcut attack ever made it practically weak. Its **56-bit key** was the problem:

| Year | Event |
|------|-------|
| 1977 | 2^56 ≈ 7.2 × 10^16 keys looked comfortably out of reach |
| 1997 | DESCHALL distributed project found a key in 96 days |
| 1998 | EFF's **Deep Crack** machine (~$250,000) found a key in **56 hours** |
| 1999 | Deep Crack + distributed.net: about **22 hours** |
| 2001 | AES published as the replacement |

The stopgap was **Triple DES (3DES)**: encrypt-decrypt-encrypt with three independent keys (about 112 bits of effective strength) or two (only about 80). It was slow and kept DES's small 64-bit block. NIST deprecated it and disallowed it after 2023.

> **Lesson:** DES's downfall was key length, not algorithm design. Hardware gets faster every year; a key size has to allow for that.

---

## The Advanced Encryption Standard (AES)

NIST ran an **open, public competition** (1997–2000). Fifteen candidates were analyzed by cryptographers worldwide; **Rijndael**, by Belgian researchers Joan Daemen and Vincent Rijmen, won and was published as **FIPS 197** in 2001.

| Key length | Rounds | Block size |
|------------|--------|------------|
| AES-128 | **10** | 128 bits |
| AES-192 | **12** | 128 bits |
| AES-256 | **14** | 128 bits |

AES is **not** a Feistel network. It is a **substitution–permutation network** operating on a 4×4 grid of bytes called the **state**.

### The four steps of each round

| Step | What it does | Property it adds |
|------|--------------|------------------|
| **SubBytes** | Replaces each byte using a fixed S-box | Confusion (non-linearity) |
| **ShiftRows** | Cyclically shifts row *r* of the state left by *r* bytes | Diffusion across columns |
| **MixColumns** | Mixes the four bytes of each column with finite-field arithmetic (**skipped in the final round**) | Diffusion within columns |
| **AddRoundKey** | XORs the round key into the state | Brings in the key |

```text
plaintext ─► AddRoundKey ─► [ SubBytes → ShiftRows → MixColumns → AddRoundKey ] × (N−1)
                         ─► SubBytes → ShiftRows → AddRoundKey  (final round) ─► ciphertext
```

After two rounds every output byte depends on every input byte. AES is the default symmetric cipher behind **TLS, full-disk encryption (BitLocker, FileVault), Wi-Fi (WPA2/WPA3), and VPNs**, and modern CPUs include dedicated AES instructions (AES-NI). No practical attack has ever broken full-strength AES.

### DES vs. AES

| | DES | AES |
|---|---|---|
| Key | 56 bits | 128 / 192 / 256 bits |
| Block | 64 bits | 128 bits |
| Structure | Feistel network | Substitution–permutation network |
| Rounds | 16 | 10 / 12 / 14 |
| Selection | Closed design with NSA input | Open international competition |
| Status | Broken by brute force; retired | Current worldwide standard |

---

## Modes of Operation

A block cipher alone encrypts one block. A **mode of operation** defines how successive blocks are chained.

| Mode | How it works | Verdict |
|------|--------------|---------|
| **ECB** (Electronic Codebook) | Each block encrypted independently | **Avoid.** Identical plaintext blocks give identical ciphertext blocks, so patterns leak (the famous "ECB penguin" image stays recognizable) |
| **CBC** (Cipher Block Chaining) | Each block XORed with the previous ciphertext block; needs a random IV | Legacy; needs padding, and padding-oracle attacks have hurt it |
| **CTR** (Counter) | Encrypts a counter to make a keystream, XORed with plaintext | Fast and parallel; never reuse a nonce |
| **GCM** (Galois/Counter) | CTR encryption **plus an authentication tag** | **Preferred.** Authenticated encryption (AEAD): confidentiality **and** integrity |

---

## Quick Reference

| Fact | DES | AES |
|------|-----|-----|
| Year | 1977 | 2001 |
| Key | 56 bits | 128/192/256 |
| Block | 64 bits | 128 bits |
| Rounds | 16 (Feistel) | 10/12/14 (SPN) |
| S-box | 8 boxes, 6→4 bits | 1 box, 8→8 bits |
| Broken? | Brute force, 1998 | No practical attack |

## Common Mistakes

- Saying DES was broken by a flaw in its design. It was broken by **brute force** against a short key.
- Mixing up rounds: AES-128 = **10**, AES-192 = **12**, AES-256 = **14**.
- Forgetting that **MixColumns is skipped in the last AES round**.
- Thinking AES-256 has a 256-bit **block**. All AES variants use a **128-bit** block.
- Using ECB mode, or using CBC/CTR without authentication, in new code. Prefer AES-GCM or ChaCha20-Poly1305 from a vetted library.

---

> **Exercises:** [01 · Cryptography exercises](../02-exercises/01-cryptography-exe.md)

---

⬅️ Previous: [01-03: XOR, Stream Ciphers & the One-Time Pad](01-03-stream-ciphers-xor-otp.md)
➡️ Next: [01-05: RSA & Public-Key Cryptography](01-05-rsa-public-key.md)
