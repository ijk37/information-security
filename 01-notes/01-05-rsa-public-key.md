# 01-05: RSA & Public-Key Cryptography

Symmetric cryptography has one problem it cannot solve on its own: **how do two strangers agree on a secret key before they have a secure channel?** Public-key (asymmetric) cryptography, introduced by Diffie and Hellman in 1976 and made practical by RSA in 1977, solved it, and it underpins every HTTPS connection today.

---

## The Idea: Two Linked Keys

Each party generates a **key pair**:

- a **public key**, which can be published to the world;
- a **private key**, which never leaves its owner.

The keys are mathematically linked, but computing the private key from the public key is infeasible.

| Operation | Key used | Who can do it | Goal |
|-----------|----------|---------------|------|
| **Encrypt** a message to Bob | Bob's **public** key | Anyone | Confidentiality |
| **Decrypt** that message | Bob's **private** key | Only Bob | Confidentiality |
| **Sign** a message | Alice's **private** key | Only Alice | Authentication, integrity, non-repudiation |
| **Verify** Alice's signature | Alice's **public** key | Anyone | Authentication, integrity, non-repudiation |

> [!TIP]
> Always ask **"whose key?"** Encryption uses the **recipient's** public key. Signing uses the **sender's** private key. Most exam errors come from swapping these.

---

## RSA

Proposed by **Rivest, Shamir, and Adleman** (MIT, 1977). Its security rests on the **difficulty of factoring** the product of two large primes. Multiplying two 1,024-bit primes is instant; factoring their 2,048-bit product is beyond any known classical computer.

### Key generation, step by step

```text
1. Pick two distinct primes p and q.
2. Compute the modulus      N = p × q
3. Compute Euler's totient  φ(N) = (p − 1)(q − 1)
4. Choose public exponent e with 1 < e < φ(N) and gcd(e, φ(N)) = 1
5. Compute private exponent d with  e × d ≡ 1 (mod φ(N))
       (d is the modular inverse of e)

Public key  = (N, e)          Private key = d   (keep p, q, φ(N) secret too)
```

### Encrypt, decrypt, sign, verify

```text
Encrypt:  c = m^e mod N          Decrypt:  m = c^d mod N
Sign:     s = m^d mod N          Verify:   m = s^e mod N   (check it matches)
```

---

## Worked Example (toy numbers)

Real RSA uses primes hundreds of digits long. Tiny primes make the arithmetic visible.

```text
p = 11, q = 3
N    = 11 × 3        = 33
φ(N) = 10 × 2        = 20
e    = 3              gcd(3, 20) = 1 ✓
d    : 3 × d ≡ 1 (mod 20)  →  d = 7       (3 × 7 = 21 = 20 + 1 ✓)

Public key  (N, e) = (33, 3)
Private key d      = 7
```

**Encrypt `m = 4`:**

```text
c = 4^3 mod 33 = 64 mod 33 = 31
```

**Decrypt `c = 31`:**

```text
m = 31^7 mod 33
  31 ≡ −2 (mod 33)
  (−2)^7 = −128
  −128 mod 33 = −128 + 132 = 4   ✓  recovered m = 4
```

**Sign `m = 4`** with the private key: `s = 4^7 mod 33 = 16384 mod 33 = 16`. **Verify** with the public key: `16^3 mod 33 = 4096 mod 33 = 4` ✓, which matches `m`.

### Finding `d` by the extended Euclidean algorithm

For larger numbers, trial and error is too slow. Solve `e·d ≡ 1 (mod φ)`:

```text
Find d with 3d ≡ 1 (mod 20)
20 = 6·3 + 2
 3 = 1·2 + 1
Back-substitute:  1 = 3 − 1·2 = 3 − 1·(20 − 6·3) = 7·3 − 1·20
So 3·7 ≡ 1 (mod 20)  →  d = 7
```

---

## Why Textbook RSA Is Not Enough

The formulas above are **"textbook RSA."** Used raw, they are insecure:

- **Deterministic:** the same message always gives the same ciphertext, so an attacker can guess-and-check short messages.
- **Malleable:** an attacker can multiply ciphertexts to produce predictable changes in the plaintext.

Real implementations add randomized **padding**: **OAEP** for encryption and **PSS** for signatures. Current guidance is **2048-bit keys minimum** (3072-bit for long-term protection).

---

## Diffie-Hellman and Elliptic Curves

- **Diffie-Hellman (1976)** lets two parties agree on a shared secret over a public channel without ever sending it. Its security rests on the **discrete logarithm problem**. TLS uses the ephemeral elliptic-curve version, **ECDHE**, which gives **forward secrecy**: stealing the server's key later does not decrypt past sessions.
- **Elliptic-curve cryptography (ECC)** reaches the same security with much smaller keys: a 256-bit ECC key is roughly as strong as 3072-bit RSA. That is why TLS, SSH, and cryptocurrencies have shifted to ECDHE, ECDSA, and EdDSA.

| Security level | Symmetric | RSA / DH | ECC |
|----------------|-----------|----------|-----|
| 112-bit | 3DES | 2048-bit | 224-bit |
| 128-bit | AES-128 | 3072-bit | 256-bit |
| 256-bit | AES-256 | 15360-bit | 512-bit |

> [!NOTE]
> A large enough **quantum computer** running Shor's algorithm would break RSA, DH, and ECC. NIST standardized the first **post-quantum** algorithms in 2024 (ML-KEM for key exchange, ML-DSA and SLH-DSA for signatures). Symmetric AES-256 is considered quantum-resistant.

---

## Putting It Together: Hybrid Encryption

```text
1. Alice generates a random AES session key K.
2. Alice encrypts the bulk data with AES using K.            (fast)
3. Alice encrypts K with Bob's RSA public key.                (small, slow, fine)
4. Bob decrypts K with his private key, then decrypts the data with K.
```

RSA solved cryptography's oldest practical problem (agreeing on a secret before you have one), and AES does the heavy lifting. **The arc of cryptography:** classical ciphers showed complexity alone fails; the OTP showed theoretical and practical security differ; DES showed key length must keep pace with hardware; RSA and AES, designed and reviewed in the open, remain the backbone of modern security.

---

## Quick Reference

| Item | Formula / fact |
|------|----------------|
| Modulus | `N = p·q` |
| Totient | `φ(N) = (p−1)(q−1)` |
| Public exponent | `gcd(e, φ) = 1`; real systems use `e = 65537` |
| Private exponent | `d = e⁻¹ mod φ(N)` |
| Encrypt / decrypt | `c = m^e mod N`, `m = c^d mod N` |
| Sign / verify | `s = m^d mod N`, check `s^e mod N = m` |
| Hardness | Factoring `N` (RSA); discrete log (DH, ECC) |
| Minimum key | RSA 2048-bit; ECC 256-bit |

## Common Mistakes

- Encrypting with your **own** public key, or signing with the **recipient's** key. Encrypt to the recipient's public key; sign with your own private key.
- Computing `d` modulo `N` instead of modulo `φ(N)`.
- Choosing an `e` that shares a factor with `φ(N)`; then no inverse exists.
- Using RSA to encrypt large files directly. Use hybrid encryption.
- Believing "public key" means "anyone can decrypt." The public key **encrypts and verifies**; only the private key **decrypts and signs**.

---

> **Exercises:** [01 · Cryptography exercises](../02-exercises/01-cryptography-exe.md) · **Project:** [02 · Toy RSA & Signatures](../04-projects/02-toy-rsa-and-signatures/README.md)

---

⬅️ Previous: [01-04: Block Ciphers: DES & AES](01-04-block-ciphers-des-aes.md)
➡️ Next: [02-01: Hash Functions & Their Properties](02-01-hash-functions.md)
