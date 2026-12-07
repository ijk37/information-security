# 01-01: Cryptography Vocabulary, Goals & Kerckhoffs's Principle

Almost everything you do online (banking, messaging, signing in, installing updates) relies on cryptography that you never see. As a practitioner you will pick the libraries, protocols, and key sizes, and those choices decide whether a system is actually secure. This lesson sets out the vocabulary and the single design rule the rest of the module depends on.

---

## Four Terms You Must Not Confuse

| Term | Meaning | Example |
|------|---------|---------|
| **Plaintext** | The original, readable data before any transformation | `MEET AT NOON` |
| **Ciphertext** | The scrambled output of an encryption algorithm | `PHHW DW QRRQ` |
| **Encryption** | Turning plaintext into ciphertext with an **algorithm** and a **key** | `E(k, P) = C` |
| **Decryption** | Recovering plaintext from ciphertext with a key | `D(k, C) = P` |

Two more words you will see constantly:

- **Cipher**: the algorithm itself (Caesar, DES, AES, RSA).
- **Key**: the secret parameter that selects one particular transformation out of all the ones the cipher can perform.

```text
            key k                         key k (or matching private key)
              │                                     │
 plaintext ──►[ Encrypt ]──► ciphertext ──►[ Decrypt ]──► plaintext
```

**Cryptanalysis** is the study of breaking ciphers. **Cryptology** covers both sides: making ciphers (cryptography) and breaking them (cryptanalysis).

---

## What Cryptography Protects

Every tool in this course serves one or more of four goals:

| Goal | Question it answers | Typical tool |
|------|---------------------|--------------|
| **Confidentiality** | Can only authorized parties read it? | Encryption (AES, RSA) |
| **Integrity** | Has it been altered, by accident or on purpose? | Hashes, MACs, signatures |
| **Authentication** | Is the sender or party who they claim to be? | MACs, signatures, certificates |
| **Non-repudiation** | Can the sender later deny having sent it? | Digital signatures |

> [!NOTE]
> Encryption alone gives you **confidentiality only**. It does not tell you whether a ciphertext was tampered with or who produced it. The next module (hashing, signatures, PKI) covers the other three goals.

---

## Symmetric vs. Asymmetric: the Big Split

| | Symmetric (secret-key) | Asymmetric (public-key) |
|---|---|---|
| **Keys** | One shared secret key, used to encrypt **and** decrypt | A key pair: a **public** key and a **private** key |
| **Speed** | Fast, suited to bulk data | Slow (hundreds to thousands of times slower) |
| **Main problem** | How do two parties agree on the key in the first place? | Large keys, heavy math |
| **Examples** | DES, 3DES, AES, ChaCha20 | RSA, Diffie-Hellman, ECC |
| **Typical job** | Encrypting files, disks, network sessions | Key exchange, digital signatures |

Real systems use **both together**. In a TLS session, asymmetric cryptography agrees on a fresh symmetric key, and that symmetric key (usually AES) then encrypts the traffic. This pattern is called **hybrid encryption**.

---

## Kerckhoffs's Principle

> A cryptosystem should remain secure even if **everything** about it, **except the key**, is public knowledge.

Auguste Kerckhoffs stated it in 1883 for military ciphers. Claude Shannon later restated it as "the enemy knows the system." In practice it means:

- **Security must live in the key, not in secrecy about the algorithm.** Algorithms leak through reverse engineering, insiders, captured devices, and published patents.
- **Public algorithms get stronger with scrutiny.** AES and RSA have been studied in the open for decades. No practical attack exists on full-strength AES.
- **"Security through obscurity" is a design smell.** Hiding how something works can add a small delay for an attacker, but it must never be the main defense.

### What goes wrong when the principle is ignored

| System | What was secret | What happened |
|--------|-----------------|---------------|
| **DVD CSS** (Content Scramble System) | The proprietary algorithm | Reverse-engineered in 1999 (DeCSS); a weak 40-bit design was exposed immediately |
| **MIFARE Classic** (transit smart cards) | The proprietary Crypto-1 cipher | Researchers recovered it from the chip in 2008 and broke it in seconds |
| **GSM A5/1** (2G phone encryption) | The cipher design | Leaked and reverse-engineered; practical real-time attacks followed |

In every case the algorithm was the secret, and once it leaked there was nothing left protecting the data.

---

## Keys, Key Space, and Brute Force

The **key space** is the number of possible keys. An attacker who knows the algorithm (Kerckhoffs assumes they do) can always try every key, which is a **brute-force** attack.

```text
key length n bits  →  key space = 2^n  →  on average 2^(n-1) tries to find the key

  40-bit key   2^40  ≈ 1.1 × 10^12      broken in seconds-to-hours today
  56-bit key   2^56  ≈ 7.2 × 10^16      DES: broken in days in 1998
 128-bit key   2^128 ≈ 3.4 × 10^38      AES-128: infeasible
 256-bit key   2^256 ≈ 1.2 × 10^77      AES-256: infeasible, even with large quantum margins
```

Each extra bit **doubles** the work. That is why key length matters so much, and why DES's 56-bit key, not its design, ended its career (see [01-04](01-04-block-ciphers-des-aes.md)).

A huge key space is **necessary but not sufficient**. The substitution cipher in [01-02](01-02-classical-ciphers.md) has 26! ≈ 4 × 10^26 keys and still falls to a pencil-and-paper attack, because its structure leaks information.

---

## Practical Takeaways

- **Individuals:** use a password manager and a unique password per site. The cryptography is rarely what fails; reused credentials are.
- **Developers:** use vetted, standard algorithms through well-maintained libraries. Never invent your own cipher, and never "improve" a standard one.
- **Match the tool to the goal:** symmetric for bulk data, asymmetric for key exchange and signatures, hashes and MACs for integrity.
- **Plan key management first:** where keys are generated, stored, rotated, and destroyed matters more than which cipher you pick.

The right cryptographic choice is rarely the newest one. It is the most thoroughly reviewed one.

---

## Quick Reference

| Concept | One-line definition |
|---------|---------------------|
| Plaintext / ciphertext | Readable input / scrambled output |
| Key | Secret that selects one transformation of the cipher |
| Symmetric | Same key encrypts and decrypts |
| Asymmetric | Public key and private key, mathematically linked |
| Hybrid encryption | Asymmetric crypto to agree a key, symmetric crypto for the data |
| Kerckhoffs's principle | Only the key is secret; the algorithm may be public |
| Key space | Number of possible keys, `2^n` for an n-bit key |
| Brute force | Trying every key; defeated by a large enough key space |

## Common Mistakes

- Saying encryption provides integrity. It does not; a ciphertext can be modified without the key.
- Treating a secret algorithm as a security feature.
- Assuming a big key space alone makes a cipher strong (the substitution cipher disproves this).
- Confusing **encoding** (Base64, hex: no key, anyone can reverse it) with **encryption**.
- Forgetting that hybrid systems exist: "RSA or AES?" is usually "RSA **and** AES".

---

> **Exercises:** [01 · Cryptography exercises](../02-exercises/01-cryptography-exe.md)

---

➡️ Next: [01-02: Classical Ciphers & How They Were Broken](01-02-classical-ciphers.md)
