# 02-02: HMAC & Digital Signatures

A plain hash proves nothing by itself. Anyone, including an attacker who altered the message, can recompute it. To bind a digest to **who produced it**, we need a secret: either a **shared key** (HMAC) or a **private key** (digital signature).

---

## Message Authentication Codes (HMAC)

An **HMAC** (Hash-based Message Authentication Code) combines a hash function with a **shared secret key**.

```text
HMAC(K, m) = H( (K ⊕ opad) ‖ H( (K ⊕ ipad) ‖ m ) )

Sender:   tag = HMAC(K, message)        → sends message + tag
Receiver: recompute HMAC(K, message)    → accept only if it equals tag
```

- Only someone holding `K` can produce a valid tag, so HMAC gives **integrity + authentication** together.
- The nested construction (inner and outer hash) blocks **length-extension attacks** that break the naive `H(K ‖ m)`.

> A hash answers **"what is this data?"** An HMAC answers **"who could have produced this data?"**

### Where HMAC is used

| Use | How |
|-----|-----|
| **API request signing** | AWS Signature v4 and many webhooks sign each request with HMAC-SHA256 |
| **Session tokens / JWTs** | `HS256` JWTs are HMAC-signed |
| **TOTP authenticator codes** | `HMAC(secret, time)` (see [03-03](03-03-multi-factor-authentication.md)) |
| **TLS / IPsec** | Integrity checks and key derivation (HKDF is built on HMAC) |

### What HMAC cannot do

Both parties hold the same key, so either one could have created a given tag. HMAC therefore provides **no non-repudiation**: the receiver can't prove to a third party that the sender, and not the receiver, made it. For that you need asymmetric signatures.

---

## How Digital Signatures Work

```text
SIGNING (sender, Alice)                       VERIFYING (receiver, Bob)
─────────────────────                         ────────────────────────
1. digest = H(message)                        3. digest₁ = H(message received)
2. signature = Sign(Alice's PRIVATE key,      4. digest₂ = Verify(Alice's PUBLIC key,
                    digest)                                       signature)
   send: message + signature                  5. digest₁ == digest₂ ?  → valid
                                                                     → otherwise reject
```

Step by step:

1. **Hash** the message to a short, fixed-length digest. (Signing the digest is faster than signing a large file, and the hash's collision resistance makes it safe.)
2. **Sign** the digest with the sender's **private key**. In RSA terms this is `s = digest^d mod N`. The result is the signature.
3. The receiver **hashes the received message** independently.
4. The receiver applies the sender's **public key** to the signature (`s^e mod N`) to recover the digest the sender signed.
5. If the two digests **match**, the message is intact and was signed by the holder of that private key.

> [!TIP]
> Notice the **reversal** from RSA encryption. Encryption uses the recipient's public key first; signing uses the sender's **private** key first, and **anyone** with the public key can check it.

---

## What a Valid Signature Guarantees

| Guarantee | Why |
|-----------|-----|
| **Integrity** | Any change to the message changes its digest, and the check fails |
| **Authentication** | Only the private-key holder could have produced a signature that verifies under the matching public key |
| **Non-repudiation** | The signer can't credibly deny signing, since only they hold the private key (assuming it wasn't stolen) |
| ~~Confidentiality~~ | **Not provided.** The message travels in the clear unless you also encrypt it |

Encryption from Module 01 plus signatures from this lesson cover all four goals: **confidentiality, integrity, authentication, non-repudiation.** A system that needs both secrecy and proof of origin uses both, for example **sign, then encrypt** (as in S/MIME or PGP email).

### HMAC vs. digital signature

| | HMAC | Digital signature |
|---|---|---|
| Key | One shared secret | Private key signs, public key verifies |
| Integrity | ✓ | ✓ |
| Authentication | ✓ (between key holders) | ✓ |
| Non-repudiation | ✗ | ✓ |
| Speed | Very fast | Slower |
| Who can verify | Only key holders | Anyone with the public key |

---

## Signature Algorithms in Practice

| Algorithm | Basis | Notes |
|-----------|-------|-------|
| **RSA signatures** (PKCS#1 v1.5, **PSS**) | Factoring | Same math as RSA encryption, applied in reverse; large keys and signatures |
| **DSA** | Discrete logarithm | Designed by NIST for **signing only**; cannot encrypt; being phased out |
| **ECDSA** | Elliptic curves | Much smaller keys for the same strength; used in TLS, Bitcoin, Ethereum |
| **EdDSA (Ed25519)** | Edwards curves | Fast, deterministic, hard to misuse; popular in SSH and modern protocols |

Smaller elliptic-curve keys are not a shortcut: the curve math packs the same hardness into far fewer bits.

> [!WARNING]
> ECDSA needs a **fresh, secret random nonce** for every signature. Sony reused one to sign PlayStation 3 software, and in 2010 attackers recovered Sony's private signing key from two signatures. EdDSA derives its nonce deterministically to avoid this class of failure.

---

## Digital Signatures in the Real World

| Where | What is signed | What it proves |
|-------|----------------|----------------|
| **Code signing** | OS updates, app-store packages, drivers | The software came from the named publisher and wasn't modified |
| **Document signing** | Contracts and PDFs (DocuSign, Adobe) | Who signed and that the text didn't change afterward |
| **Package managers / Git** | `apt`/`dnf` repositories, signed Git commits and tags | Authorship and integrity of source and binaries |
| **Cryptocurrency** | Every transaction | The owner of the private key authorized moving the funds |
| **TLS certificates** | The certificate itself, signed by a CA | That a public key belongs to a domain (next lesson) |

Wherever you see "verified publisher" or "verified commit," a digital signature is doing the work.

---

## Quick Reference

| Tool | Provides | Key type |
|------|----------|----------|
| Hash | Integrity (if digest is trusted) | None |
| HMAC | Integrity + authentication | Shared secret |
| Digital signature | Integrity + authentication + non-repudiation | Private (sign) / public (verify) |
| Encryption | Confidentiality | Recipient's public key or shared key |

## Common Mistakes

- Signing with the **public** key or verifying with the **private** key. Sign with private; verify with public.
- Claiming a signature keeps a message secret.
- Claiming HMAC gives non-repudiation. Both parties hold the key.
- Using `H(key ‖ message)` instead of a real HMAC.
- Forgetting that a signature is only as trustworthy as your belief about **whose** public key you used. That question is what PKI answers.

---

> **Exercises:** [02 · Hashing, Signatures & PKI exercises](../02-exercises/02-hashing-signatures-pki-exe.md) · **Project:** [02 · Toy RSA & Signatures](../04-projects/02-toy-rsa-and-signatures/README.md)

---

⬅️ Previous: [02-01: Hash Functions & Their Properties](02-01-hash-functions.md)
➡️ Next: [02-03: PKI: Certificates, CAs & the Chain of Trust](02-03-pki-certificates.md)
