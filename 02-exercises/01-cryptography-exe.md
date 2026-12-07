# 01 · Exercises: Cryptography

> **Notes reference:** [01-01](../01-notes/01-01-crypto-vocabulary-and-goals.md) · [01-02](../01-notes/01-02-classical-ciphers.md) · [01-03](../01-notes/01-03-stream-ciphers-xor-otp.md) · [01-04](../01-notes/01-04-block-ciphers-des-aes.md) · [01-05](../01-notes/01-05-rsa-public-key.md)

---

## Q1: Vocabulary

Match each term to its definition: **plaintext, ciphertext, key, cipher, cryptanalysis**.

1. The algorithm that transforms readable data into unreadable data and back
2. The secret value that selects one transformation out of many
3. The scrambled output an eavesdropper sees
4. The study of breaking ciphers without the key
5. The original readable message

**Solution**

```text
1. cipher        2. key        3. ciphertext        4. cryptanalysis        5. plaintext
```

**Kerckhoffs's principle** ties these together: assume the attacker knows the **cipher**; only the **key** must stay secret.

---

## Q2: Caesar cipher both ways

1. Encrypt `ATTACK AT DAWN` with a shift of 3.
2. The ciphertext `YMJ VZNHP GWTBS KTC` was made with an unknown shift. Recover the plaintext and the shift.
3. How many keys must a brute-force attacker try, at most?

**Solution**

```text
1.  A→D  T→W  T→W  A→D  C→F  K→N          →  DWWDFN DW GDZQ

2.  Try shifts until English appears. Shift back by 5:
    Y→T  M→H  J→E    V→Q Z→U N→I H→C P→K   ...
    → THE QUICK BROWN FOX            (key = 5)

3.  25 meaningful shifts (26 including the identity), trivial by hand.
```

The key space is the weakness: even a lookup by eye beats it. That's why the notes call Caesar a lesson, not a cipher.

---

## Q3: Vigenère

Encrypt `SECURITY` with the key `KEY`. Then explain why frequency analysis on the whole ciphertext fails but still works on parts of it.

**Solution**

```text
Plain : S  E  C  U  R  I  T  Y
Key   : K  E  Y  K  E  Y  K  E          (K=10, E=4, Y=24)
Shift : +10 +4 +24 +10 +4 +24 +10 +4
Cipher: C  I  A  E  V  G  D  C          → CIAEVGDC
```

The same plaintext letter maps to different ciphertext letters depending on its position, which flattens the overall letter frequencies. But every **third** letter uses the same shift. Once the attacker learns the key length (Kasiski examination finds it from repeated fragments), they split the ciphertext into 3 columns, and each column is just a Caesar cipher open to frequency analysis.

---

## Q4: XOR and the one-time pad

1. Compute `10110110 ⊕ 11001010`.
2. Show that XOR-ing the result with the second value returns the first.
3. Two messages were encrypted with the **same** pad: `C1 = P1 ⊕ K` and `C2 = P2 ⊕ K`. What does an eavesdropper learn from `C1 ⊕ C2`?

**Solution**

```text
1.   10110110
   ⊕ 11001010
   ----------
     01111100

2.   01111100 ⊕ 11001010 = 10110110   ✓   (x ⊕ k ⊕ k = x)

3.   C1 ⊕ C2 = (P1 ⊕ K) ⊕ (P2 ⊕ K) = P1 ⊕ P2      (the key cancels!)
```

`P1 ⊕ P2` contains no key at all. With guesses at common words ("crib dragging"), both plaintexts unravel. This is exactly how **Project VENONA** broke reused Soviet pads. A one-time pad is perfectly secret **only** if the key is truly random, as long as the message, kept secret, and **never reused**.

---

## Q5: Brute-forcing DES vs AES

An attacker can test **10¹² keys per second**. Estimate the worst-case and average time to brute-force:

1. a 56-bit DES key
2. a 128-bit AES key

**Solution**

```text
1.  2^56 = 7.2 × 10^16 keys
    worst case = 7.2 × 10^16 / 10^12 = 72,058 s ≈ 20 hours
    average    = half the space       ≈ 10 hours

2.  2^128 = 3.4 × 10^38 keys
    worst case = 3.4 × 10^26 s ≈ 1.1 × 10^19 years
    (the universe is ~1.4 × 10^10 years old)
```

Every added bit **doubles** the work. 72 extra bits multiply it by 2⁷² ≈ 4.7 × 10²¹. This is why DES was retired (the EFF's Deep Crack broke it in 1998) and AES-128 remains safe against brute force.

---

## Q6: Modes of operation

A developer encrypts a bitmap image with AES in **ECB** mode, and the outline of the image is still visible in the ciphertext. Explain why, and name a better mode.

**Solution**

ECB encrypts each 16-byte block **independently** with the same key, so **identical plaintext blocks produce identical ciphertext blocks**. Large single-colour regions repeat, and the pattern survives encryption (the famous "ECB penguin").

Use a mode that mixes in an IV or counter so equal blocks encrypt differently. **AES-GCM** is the usual choice: it encrypts (counter mode) **and** authenticates (detects tampering). CBC hides patterns but provides no integrity on its own.

---

## Q7: RSA with toy numbers

Let `p = 7`, `q = 13`, `e = 5`.

1. Compute `N`, `φ(N)`, and the private exponent `d`.
2. Encrypt `m = 10`.
3. Decrypt your ciphertext.
4. Sign `m = 9` and verify the signature.

**Solution**

```text
1.  N    = 7 × 13          = 91
    φ(N) = (7−1)(13−1)     = 72
    d    = e⁻¹ mod 72      → 5 × 29 = 145 = 2·72 + 1      d = 29

2.  c = m^e mod N = 10^5 mod 91 = 100000 mod 91 = 82

3.  m = c^d mod N = 82^29 mod 91 = 10        ✓

4.  sign:    s = m^d mod N = 9^29 mod 91 = 81        (uses the PRIVATE key)
    verify:  s^e mod N   = 81^5 mod 91 = 9   ✓       (anyone with the PUBLIC key)
```

Real RSA uses primes of 1024+ bits each (N ≥ 2048 bits) and **padding** (OAEP for encryption, PSS for signatures). Textbook RSA like this is deterministic and malleable.

---

## Q8: Key distribution

A company has **100 employees** who must all be able to communicate privately in pairs.

1. How many keys are needed with symmetric cryptography only?
2. How many with public-key cryptography?
3. How do real systems get the best of both?

**Solution**

```text
1.  One shared key per pair:  n(n−1)/2 = 100 × 99 / 2 = 4,950 keys
2.  One key pair per person:  100 public + 100 private = 200 keys
```

3. **Hybrid encryption.** Public-key crypto (RSA or ECDH) is slow, so it's used only to agree on or transport a fresh random **session key**. The bulk data is then encrypted with fast symmetric AES. TLS, PGP, and Signal all work this way.

---

⬅️ Previous: [All exercise sets](README.md)
➡️ Next: [02 · Exercises: Hashing, Signatures & PKI](02-hashing-signatures-pki-exe.md)
