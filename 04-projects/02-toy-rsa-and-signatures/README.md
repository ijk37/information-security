# 🧾 Project 02: Toy RSA & Signatures

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_02-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 02">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Modules:** 01 Cryptography, 02 Hashing, Signatures & PKI · **Difficulty:** ⭐⭐ · **Time:** 2–3 hours

---

## 🎯 Objective

Build RSA from its arithmetic: key generation, encryption, decryption, and hash-then-sign signatures. Then attack your own implementation to see **why real RSA needs padding and large keys**: textbook RSA is deterministic and malleable, and small moduli fall to factoring.

> ⚠️ For learning only. There is no OAEP/PSS padding, the primes are tiny, and the random generator is seeded so results are reproducible. Real systems use a vetted library.

## 📚 Background

| Step | Formula |
|------|---------|
| Key generation | pick primes *p, q*; *n = pq*; *φ = (p−1)(q−1)*; choose *e* with gcd(*e, φ*) = 1; *d = e⁻¹ mod φ* |
| Encrypt / decrypt | *c = mᵉ mod n*, *m = cᵈ mod n* |
| Sign / verify | *s = H(doc)ᵈ mod n*; valid if *sᵉ mod n = H(doc)* |

Read first: [01-05 RSA & Public-Key Cryptography](../../01-notes/01-05-rsa-public-key.md) and [02-02 HMAC & Digital Signatures](../../01-notes/02-02-hmac-and-digital-signatures.md).

## 🧩 Tasks

### Part A: The classroom example by hand

Work the *p = 7, q = 13, e = 5* example on paper first (find *φ*, *d*, encrypt *m = 10*, sign *m = 9*), then check yourself:

```bash
python toy_rsa.py classroom
```

```text
N = p*q = 91
phi(N) = (p-1)(q-1) = 72
d = e^-1 mod phi = 29   check: e*d mod phi = 1
encrypt m = 10:  c = 10^5 mod 91 = 82
decrypt c = 82:  m = 82^29 mod 91 = 10
sign m = 9:      s = 9^29 mod 91 = 81
verify:          s^5 mod 91 = 9  (matches 9)
```

### Part B: A real-looking key pair and its weaknesses

```bash
python toy_rsa.py keygen --bits 64 --seed 2026
python toy_rsa.py demo
```

Read the demo section by section and answer:

1. **Deterministic:** why does encrypting the same message twice giving the same ciphertext help an eavesdropper?
2. **Malleable:** the attacker turned *c* into a ciphertext of *2m* without knowing *d*. What could that do to an encrypted bid or payment amount?
3. **Hash-then-sign:** why sign *H(doc)* instead of the document itself? Why does changing "$1,200" to "$9,200" in the payment order break verification?
4. **Key size:** each extra 8 bits of *n* multiplies the trial-division work by about 16. Estimate how long a 64-bit *n* would take on your machine.

## ▶️ Expected output (`python toy_rsa.py demo`, seed 2026)

```text
== Key pair (two 64-bit primes, seed 2026) ==
n = 174405925416955301265067779408327505141  (128 bits)
e = 65537

== Encrypt / decrypt ==
message 'MEET AT 9' as integer m = 1425390781935157256249
ciphertext c = 35772249195741833374334366375851951649
decrypted: 'MEET AT 9'

== Textbook RSA is deterministic ==
encrypting the same message again gives the same c: True

== Textbook RSA is malleable ==
victim decrypts to 2850781563870314512498 = 2 x m: True

== Hash-then-sign ==
signature = 106749087457477084585795709926909505160
verify original document: True
verify altered document:  False

== Why key size matters: factoring a small modulus ==
 32-bit n = 2232122027: factored in 0.001 s -> recovered d correct: True
 40-bit n = 571229248409: factored in 0.013 s -> recovered d correct: True
 48-bit n = 92973278388971: factored in 0.168 s -> recovered d correct: True
```

Factoring times depend on your machine; every other number is fixed by the seed.

## ✅ Checkpoints

- [ ] Your hand calculation matches `classroom`
- [ ] You can explain determinism and malleability, and name the fix (OAEP for encryption, PSS for signatures)
- [ ] You can explain why an altered document fails verification
- [ ] You have a timing table for the factoring attack and an extrapolation

## 📦 Deliverables

1. The hand-worked classroom example (photo or typed).
2. Answers to the four Part B questions, with your factoring timings.

## 🚀 Extensions

- Implement the Chinese Remainder Theorem speed-up for decryption and time it against plain `pow(c, d, n)`.
- Show the **common-modulus** problem: two users share *n* with different *e*; recover a message sent to both.
- Replace trial division with Pollard's rho and compare how far each gets in 10 seconds.

---

<div align="center" markdown>

[← Previous: 01 · Classical Cipher Cracker](../01-classical-cipher-cracker/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 03 · File Integrity Monitor →](../03-file-integrity-monitor/README.md)

</div>
