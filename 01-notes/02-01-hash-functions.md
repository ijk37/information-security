# 02-01: Hash Functions & Their Properties

Encryption keeps data secret. It does **not** prove that a file wasn't corrupted, or that a message came from who it claims. Downloaded software, signed contracts, and the browser padlock all depend on tools that answer a different question: **"has anything changed, and whom do I trust?"** The first of those tools is the cryptographic hash function.

---

## Vocabulary

| Term | Meaning |
|------|---------|
| **Hash function** | An algorithm that maps input of any size to a **fixed-length** output |
| **Digest** (hash value, fingerprint) | That fixed-length output |
| **Collision** | Two different inputs that produce the same digest |
| **Avalanche effect** | A tiny input change scrambles the whole output |

```text
"hello"  ──► SHA-256 ──► 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
"hellp"  ──► SHA-256 ──► fdd7585e08c4e2af…            (one letter changed: a completely different digest)
a 4 GB ISO ─► SHA-256 ──► still exactly 64 hex characters (256 bits)
```

> [!IMPORTANT]
> **A hash is not encryption.** It is one-way and uses **no key**. There is nothing to "decrypt." If you see "decrypt the hash" in a question, the honest answer is that it can't be done; an attacker can only **guess inputs** and compare digests.

---

## Four Properties of a Secure Hash

| Property | Attacker's task that must be infeasible | Why it matters |
|----------|----------------------------------------|----------------|
| **Preimage resistance** (one-way) | Given a digest `h`, find **any** `x` with `H(x) = h` | Stored password hashes can't be reversed |
| **Second-preimage resistance** | Given `x`, find a **different** `x'` with `H(x') = H(x)` | Nobody can swap a signed document for a forged one with the same digest |
| **Collision resistance** | Find **any** two different inputs with the same digest | Prevents attackers from preparing a benign/malicious pair in advance |
| **Avalanche effect** | (Design goal) flipping one input bit flips about half the output bits | No partial information leaks from similar inputs |

**Example of the avalanche effect:**

```text
SHA-256("password") = 5e884898da280471…
SHA-256("Password") = e7cf3ef4f17c3999…
```

One letter changed case, and the digests share no visible pattern. That is deliberate: if similar inputs produced similar digests, an attacker could home in on the input.

All four properties exist for one reason: to make the digest a **trustworthy stand-in for the original data**.

---

## The Birthday Paradox and the Birthday Bound

In a room of just **23 people** there is about a **50% chance** two share a birthday, far fewer than the 366 needed to guarantee it. The reason: you are not looking for one specific match but for **any** pair, and the number of pairs grows quadratically (23 people form 253 pairs).

Applied to hashes:

```text
For an n-bit digest:
  finding a preimage (one specific target)  ≈ 2^n       attempts
  finding ANY collision                      ≈ 2^(n/2)   attempts   ← birthday bound
```

| Hash | Digest size | Collision resistance (birthday bound) |
|------|-------------|---------------------------------------|
| MD5 | 128 bits | 2^64 (and far less in practice: broken) |
| SHA-1 | 160 bits | 2^80 (broken in practice in 2017) |
| SHA-256 | 256 bits | **2^128**, the modern target security level |

**Worked example:** a (deliberately weak) 40-bit hash gives collisions after about `2^(40/2) = 2^20 ≈ 1,048,576` attempts. That's about a million, trivial for a laptop.

This is why collision resistance always needs a digest **twice as long** as the security level you want, and why SHA-256 targets 256 bits to deliver 128-bit collision security.

---

## Common Hash Algorithms

| Algorithm | Year | Digest | Status |
|-----------|------|--------|--------|
| **MD5** | 1992 | 128 bits | **Broken.** Practical collisions demonstrated in 2004 (Wang et al.); used in the 2012 Flame malware to forge a Microsoft certificate |
| **SHA-1** | 1995 | 160 bits | **Broken.** Deprecated by NIST in 2011; first public collision in 2017 (SHAttered) |
| **SHA-2** family (SHA-224/256/384/512) | 2001 | 224–512 bits | **Current default.** No practical collision attack known |
| **SHA-3** (Keccak) | 2015 | 224–512 bits | Standardized after an open NIST competition; a different internal design (sponge construction), a hedge in case SHA-2 is ever weakened |

---

## Case Spotlight: the SHAttered Attack on SHA-1

In **February 2017**, researchers from **Google and CWI Amsterdam** published two different PDF files with the **same SHA-1 digest**.

- Cost: about **$110,000** of cloud computing, well within reach of a funded attacker.
- About **100,000 times faster** than brute force, but still roughly **6,500 CPU-years and 110 GPU-years** of computation.
- Consequences: Git, legacy TLS certificates, and software-update systems all accelerated their migration off SHA-1.

NIST had warned since 2011. SHAttered turned a theoretical warning into an unavoidable deadline, and it illustrates the rule that **cryptographic attacks only get better** over time.

---

## Hashes Beyond Security

Not every hash needs to resist an attacker. Context decides.

| Use | Hash type | Needs to resist a deliberate attacker? |
|-----|-----------|----------------------------------------|
| **Hash tables** (dictionaries, sets) | Fast, evenly distributed | No; it just needs speed and spread |
| **Checksums** (CRC-32 in Ethernet, ZIP) | Error-detecting code | No; catches accidental corruption but is trivial to forge |
| **File download verification** | SHA-256 | Yes, if the published digest comes from a trusted channel |
| **Blockchains / Git** | SHA-256 / SHA-1→SHA-256 | Yes; each block includes the previous block's hash, so altering old data breaks every later hash |
| **Password storage** | **Slow** password hashes (bcrypt, scrypt, Argon2) | Yes, and speed is the enemy (see [03-01](03-01-factors-and-password-storage.md)) |

> [!WARNING]
> A checksum only needs to catch accidents. A cryptographic hash must also defeat a deliberate attacker. And **never use a fast general-purpose hash (SHA-256) for passwords**: its speed lets attackers test billions of guesses per second.

---

## Quick Reference

| Concept | Key fact |
|---------|----------|
| Output size | Fixed, regardless of input size |
| Reversible? | No: one-way, no key |
| Preimage / second-preimage / collision | `2^n` / `2^n` / `2^(n/2)` work for an ideal n-bit hash |
| Birthday bound | Collisions after about `2^(n/2)` attempts |
| Use today | SHA-256 or SHA-3 |
| Never use | MD5, SHA-1 for anything security-related |

## Common Mistakes

- Saying hashes are "encrypted" or can be "decrypted."
- Using `2^n` instead of `2^(n/2)` for collision attacks.
- Treating CRC-32 or MD5 as proof that a file wasn't tampered with.
- Forgetting the digest must come from a **trusted** source: if an attacker can replace both the file and the published hash, the check proves nothing (that's what signatures fix).

---

> **Exercises:** [02 · Hashing, Signatures & PKI exercises](../02-exercises/02-hashing-signatures-pki-exe.md) · **Project:** [03 · File Integrity Monitor](../04-projects/03-file-integrity-monitor/README.md)

---

⬅️ Previous: [01-05: RSA & Public-Key Cryptography](01-05-rsa-public-key.md)
➡️ Next: [02-02: HMAC & Digital Signatures](02-02-hmac-and-digital-signatures.md)
