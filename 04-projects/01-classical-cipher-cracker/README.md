# 🔑 Project 01: Classical Cipher Cracker

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_01-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 01">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Module:** 01 Cryptography · **Difficulty:** ⭐⭐ · **Time:** 2–3 hours

---

## 🎯 Objective

Implement the Caesar and Vigenère ciphers, then break them **without the key**: brute force plus frequency scoring for Caesar, and Kasiski examination plus the index of coincidence for Vigenère. The point is to *feel* why "secret algorithm + small key space" fails and why modern ciphers need huge key spaces and no statistical leakage.

## 📚 Background

| Idea | One-line reminder |
|------|-------------------|
| Caesar | shift every letter by *k*; only 25 useful keys, so try them all |
| Frequency scoring | rank each candidate plaintext by how English-like its letter frequencies are |
| Vigenère | a repeating keyword picks a different Caesar shift for each position |
| Kasiski | repeated ciphertext fragments sit a multiple of the key length apart |
| Index of coincidence (IoC) | the chance two random letters match: English ≈ 0.067, random ≈ 0.038 |

Read first: [01-02 Classical Ciphers](../../01-notes/01-02-classical-ciphers.md) and [01-01 Vocabulary & Goals](../../01-notes/01-01-crypto-vocabulary-and-goals.md).

## 📁 Files

| File | Purpose |
|------|---------|
| `ciphers.py` | encrypt/decrypt, the Caesar cracker, Kasiski, IoC, and the Vigenère cracker |
| `plaintext_original.txt` | an original paragraph used to build the sample (so you can check your result) |
| `sample_vigenere.txt` | that paragraph encrypted with an unknown key: your target |

## 🧩 Tasks

### Part A: Caesar

1. Encrypt and decrypt a message:
   ```bash
   python ciphers.py caesar --shift 3 "ATTACK AT DAWN"
   python ciphers.py caesar --shift 3 --decrypt "DWWDFN DW GDZQ"
   ```
2. Crack one without the key: `python ciphers.py crack-caesar "Tlla tl ulhy aol vsk zahapvu hmaly aol tllapun lukz"`
3. Try the short pangram `"YMJ VZNHP GWTBS KTC"`. The scorer gets it **wrong**. Explain why short, unusual text defeats frequency analysis, and how a human (or a dictionary check) would still pick the right answer from the top five.

### Part B: Vigenère

1. Round-trip a message: `python ciphers.py vigenere --key KEY "HELLO"` → `RIJVS`.
2. Run `python ciphers.py kasiski --file sample_vigenere.txt` and read the factor counts. Which key lengths are plausible?
3. Run `python ciphers.py crack-vigenere --file sample_vigenere.txt`. Compare the column-IoC bar chart with the Kasiski factors: both should point at the same length.
4. Once you have the key, decrypt and compare with `plaintext_original.txt`.

### Part C: Write-up questions

- Why does the IoC jump at L = 6 **and** L = 12?
- How long would brute-forcing a 6-letter Vigenère key take at 10⁹ keys/s? Why is that still not "secure"?
- Which property of a one-time pad defeats every technique in this lab?

## ▶️ Expected output (`python ciphers.py demo`)

```text
== Caesar ==
encrypt 'ATTACK AT DAWN' shift 3 -> DWWDFN DW GDZQ
ciphertext with unknown shift: Tlla tl ulhy aol vsk zahapvu hmaly aol tllapun lukz
   shift  7  score  2.65  Meet me near the old station after the meeting ends
   shift 19  score  3.27  Assh as bsof hvs czr ghohwcb othsf hvs asshwbu sbrg
   shift 18  score  3.28  Btti bt ctpg iwt das hipixdc puitg iwt bttixcv tcsh
limitation: a pangram-like phrase full of rare letters fools frequency scoring:
   'YMJ VZNHP GWTBS KTC' -> best guess 'DRO AESMU LBYGX PYH'; the true shift 5 ranks #4

== Breaking the sample ciphertext (sample_vigenere.txt) ==
ciphertext letters: 689
IoC of whole ciphertext: 0.0432 (English ~0.0667, random ~0.0385)
Kasiski top factors: 2(38), 3(36), 6(33), 4(23), 12(21)
avg column IoC by key length:
   L= 5  0.0450  ##################
   L= 6  0.0659  ##########################
   L= 7  0.0450  ##################
   ...
   L=12  0.0660  ##########################
guessed key length: 6   recovered key: SHIELD
```

(Lower scores are better: the score is the average negative log-likelihood per letter.)

## ✅ Checkpoints

- [ ] Caesar round-trip works and the cracker finds shift 7 for the sample sentence
- [ ] You can explain the pangram failure in two sentences
- [ ] Kasiski and IoC agree on key length 6
- [ ] Recovered key and plaintext match `plaintext_original.txt`

## 📦 Deliverables

1. Your output from Parts A and B (screenshots or pasted text).
2. A one-page write-up answering the Part C questions.

## 🚀 Extensions

- Encrypt your own paragraph (200+ letters) with a key of length 4–9 and crack it. How short can the text get before the cracker fails?
- Add an affine cipher (`E(x) = ax + b mod 26`) and a brute-force cracker. How many valid keys are there?
- Replace the frequency scorer with a bigram scorer and re-test the pangram.

---

<div align="center" markdown>

[← All Projects](../README.md) &nbsp;|&nbsp; [Next: 02 · Toy RSA & Signatures →](../02-toy-rsa-and-signatures/README.md)

</div>
