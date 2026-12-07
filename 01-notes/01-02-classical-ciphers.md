# 01-02: Classical Ciphers & How They Were Broken

Classical ciphers are worth studying because each one failed in an instructive way. Together they show the lesson that shaped modern design: **complexity alone cannot survive systematic analysis.**

---

## Substitution Ciphers

A **monoalphabetic substitution cipher** replaces each letter with another letter according to one fixed mapping.

```text
Plain : A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Cipher: Q W E R T Y U I O P A S D F G H J K L Z X C V B N M

ATTACK  →  QZZQEA
```

- **Key space:** any permutation of 26 letters, so 26! ≈ 4 × 10^26 keys. Brute force is hopeless.
- **Weakness:** the mapping is fixed, so the **letter frequencies of the language survive encryption**. In English, `E` is about 12.7% of letters, then `T`, `A`, `O`, `I`, `N`. If `Q` is the most common ciphertext letter, it probably stands for `E`.

This attack is **frequency analysis**, first described by the Arab scholar Al-Kindi in the 9th century. Common pairs (`TH`, `HE`, `IN`) and short words (`THE`, `AND`) finish the job.

---

## The Shift (Caesar) Cipher

A special case of substitution: shift every letter by the same amount `k`.

```text
Encrypt:  C = (P + k) mod 26
Decrypt:  P = (C − k) mod 26          (A=0, B=1, …, Z=25)

k = 3:   HELLO  →  KHOOR
```

**Worked example:** the ciphertext `VSRQJHEREVTXDUHSDQWV` shifted back by 3 decrypts to `SPONGEBOBSQUAREPANTS`.

With only **25 useful keys**, a Caesar cipher can be brute-forced by hand in minutes: write out all 25 shifts and read off the one that makes sense. (ROT13, a shift of 13, is still used online to hide spoilers. It is not encryption in any meaningful sense.)

---

## Polyalphabetic Ciphers: Vigenère

The **Vigenère cipher** uses a repeating **keyword** to pick a different shift for each letter position.

```text
Plaintext :  H  E  L  L  O
Key       :  K  E  Y  K  E        (keyword KEY, repeated)
Shift     : 10  4 24 10  4
Ciphertext:  R  I  J  V  S

C_i = (P_i + K_(i mod m)) mod 26      m = keyword length
```

The same plaintext letter (`L`) became two different ciphertext letters (`J`, `V`). That flattens the frequency distribution and defeats simple frequency analysis. Vigenère was called *le chiffre indéchiffrable* and resisted attack for roughly three centuries.

### The Kasiski method: breaking Vigenère

Friedrich Kasiski published the attack in 1863 (Charles Babbage had found it earlier but never published it).

| Stage | What you do | Why it works |
|-------|-------------|--------------|
| 1 | Find **repeated sequences** in the ciphertext (3+ letters) and measure the distances between them | The same plaintext encrypted under the same part of the key produces the same ciphertext |
| 2 | Take the **common factors** of those distances | The key length almost certainly divides them |
| 3 | Split the ciphertext into `m` groups (every m-th letter) and **frequency-analyze each group** | Each group was encrypted with one shift, so it is just a Caesar cipher |

```text
Repeats found 18 and 30 letters apart  →  common factors: 2, 3, 6
Try key length 6 → six Caesar ciphers → solve each by frequency analysis
```

The insight is to turn one hard polyalphabetic problem into several easy monoalphabetic ones. It is Kerckhoffs's principle in action: assume the method is known, then break it anyway. (The later **Friedman test**, using the index of coincidence, estimates the key length statistically.)

---

## Famous Cipher Machines

| Machine | Used by | How it worked | How it was broken |
|---------|---------|---------------|-------------------|
| **Enigma** | German military, WWII | Electromechanical rotors that stepped with every key press, plus a plugboard, giving an enormous key space | Polish Cipher Bureau (Marian Rejewski, 1932) reconstructed the wiring mathematically; Alan Turing's team at Bletchley Park built the **Bombe** to search settings, helped by operator habits and predictable phrases ("cribs") |
| **Lorenz SZ40/42** ("Tunny") | German High Command, strategic traffic | A teleprinter stream cipher with 12 wheels | Bletchley Park reconstructed the machine's logic from intercepted ciphertext alone after an operator re-sent a long message with the same settings; Tommy Flowers built **Colossus** (1944), an early programmable electronic computer, to speed up the attack |

> [!IMPORTANT]
> Neither machine was beaten by brute force against its key space. **Operational mistakes** (reused settings, predictable message openings) and **pattern analysis** did the work. That theme repeats throughout this course: systems usually fail where humans use them.

---

## Real-World Failure: the Zimmermann Telegram (1917)

Germany sent a coded telegram proposing a military alliance with Mexico against the United States. British codebreakers in **Room 40** intercepted it and partly reconstructed the codebook. Its publication helped bring the US into World War I. The cipher was sound on paper; it failed because the codebook had been partly captured and because messages were routed over cables the British controlled.

---

## The Arc So Far

```text
Substitution  ─► defeated by letter frequencies
Caesar        ─► defeated by tiny key space (25 keys)
Vigenère      ─► defeated by key repetition (Kasiski / Friedman)
Enigma/Lorenz ─► defeated by operator mistakes + machine-assisted search
Lesson        ─► structure that leaks patterns is fatal, however big the key space
```

Modern ciphers answer these failures with two properties Claude Shannon named in 1949, **confusion** and **diffusion** (see [01-04](01-04-block-ciphers-des-aes.md)).

---

## Quick Reference

| Cipher | Key space | Main weakness | Attack |
|--------|-----------|---------------|--------|
| Caesar / shift | 25 | Tiny key space | Brute force all shifts |
| Monoalphabetic substitution | 26! ≈ 4×10^26 | Frequencies survive | Frequency analysis |
| Vigenère | 26^m | Key repeats every m letters | Kasiski, Friedman, then frequency analysis per column |
| Enigma | ~10^20+ settings | Operator habits, structural quirks (no letter maps to itself) | Bombe + cribs |

## Common Mistakes

- Assuming a large key space makes a cipher secure. Substitution has 26! keys and still falls by hand.
- Forgetting the `mod 26` wrap-around when shifting near `Z` (for example `Y + 3 = B`).
- In Vigenère, advancing the keyword over spaces and punctuation. Convention: the key advances only on letters.
- Thinking Kasiski gives the key directly. It gives the **key length**; frequency analysis then recovers each key letter.

---

> **Exercises:** [01 · Cryptography exercises](../02-exercises/01-cryptography-exe.md) · **Project:** [01 · Classical Cipher Cracker](../04-projects/01-classical-cipher-cracker/README.md)

---

⬅️ Previous: [01-01: Cryptography Vocabulary, Goals & Kerckhoffs's Principle](01-01-crypto-vocabulary-and-goals.md)
➡️ Next: [01-03: XOR, Stream Ciphers & the One-Time Pad](01-03-stream-ciphers-xor-otp.md)
