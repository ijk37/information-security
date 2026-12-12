# 🔐 Project 04: Password Storage Lab

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_04-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 04">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Module:** 03 Authentication · **Difficulty:** ⭐⭐ · **Time:** 2–3 hours

---

## 🎯 Objective

See, with numbers from your own machine, why passwords must be stored with a **unique salt** and a **slow, purpose-built hash** (PBKDF2, scrypt, bcrypt or Argon2), never with a fast hash like SHA-256. You will crack a leaked *unsalted* table in a fraction of a second, then measure how much slower the same attack becomes against salted, slow hashes.

> Everything is offline. The "leaked database" is a fake table the script builds itself; nothing real is attacked.

## 📚 Background

| Storage | What the attacker can do |
|---------|--------------------------|
| Plain SHA-256 | hash each guess **once** and compare against every user at the same time; identical passwords show identical hashes |
| Salted SHA-256 | must attack each user separately, but each guess is still very fast |
| PBKDF2 / scrypt | each guess is deliberately expensive (600,000 iterations for PBKDF2, a large block of memory for scrypt), and the cost is paid again for every user |

Read first: [03-01 Factors & Password Storage](../../01-notes/03-01-factors-and-password-storage.md) and [03-02 Password Cracking & Entropy](../../01-notes/03-02-password-cracking-and-entropy.md).

## 📁 Files

| File | Purpose |
|------|---------|
| `password_lab.py` | storage schemes, the dictionary attack, speed tests, and the entropy estimator |
| `wordlist.txt` | 87 common base words (original list); mangling rules expand it to 46,184 guesses |

## 🧩 Tasks

1. Run the whole lab: `python password_lab.py demo` (about 10 seconds; it times each scheme).
2. Measure raw guess rates on your machine: `python password_lab.py speed`.
3. Estimate the strength of a few passwords:
   ```bash
   python password_lab.py entropy "sunshine" "Tr0ub4dor&3" "correct horse battery staple"
   ```
4. Answer:
    - Why did alice and dave fall together in the unsalted table?
    - Which accounts survived the dictionary attack, and why? Would they survive a bigger wordlist?
    - The character-pool estimate says `Tr0ub4dor&3` has about 72 bits. Why is that an overestimate for a human-chosen password?
    - PBKDF2 at 600,000 iterations takes roughly 0.1 s per login on one core. Is that an acceptable cost for a website? For an attacker?

## ▶️ Expected output (`python password_lab.py demo`)

```text
== 2. Dictionary attack on the leaked UNSALTED table ==
87 base words x mangling rules = 46,184 guesses
  alice  CRACKED -> sunshine
  bob    CRACKED -> Football2024
  carol  CRACKED -> dragon!
  dave   CRACKED -> sunshine
  erin   CRACKED -> Purple77
  frank  not found
  grace  not found
cracked 5/7 accounts in 0.02 s (2,078,207 guesses/s, one CPU core)

== 3. The same guess list against slow, salted hashes ==
scheme                                   guesses/s (1 CPU core)
SHA-256 (fast, unsalted)                            2,941,773.4
PBKDF2-SHA256 (600,000 iters)                               7.9
scrypt (N=16384, r=8)                                      27.9
  PBKDF2-SHA256 (600,000 iters)          1.6 hours per user, x 7 users (no sharing: each salt is unique)
  scrypt (N=16384, r=8)                  27.6 min per user, x 7 users (no sharing: each salt is unique)

== 4. Strength of the passwords that survived ==
  frank  12 chars  ~ 78.8 bits (character-pool estimate)
  grace  28 chars  ~164.7 bits (character-pool estimate)
```

Rates and times are from one run and **will differ on your machine**; the cracked accounts will not. Note how the slow hashes turn 0.02 seconds into hours, for a *tiny* wordlist; real attackers use billions of guesses, which is exactly why the work factor matters.

> [!NOTE]
> The lab's scrypt setting (N = 2^14, about 16 MiB per hash) keeps runs quick and stays inside Python's default scrypt memory limit. OWASP's minimum for production is N = 2^17 (about 128 MiB per hash), which makes every guess roughly 8 times slower again.

`entropy` output for the three examples:

```text
'sunshine'                          8 chars  ~ 37.6 bits  (~20.88 s at 10^10 guesses/s)
'Tr0ub4dor&3'                      11 chars  ~ 72.3 bits  (~18,024.2 years at 10^10 guesses/s)
'correct horse battery staple'     28 chars  ~164.7 bits  (~1.2e+32 years at 10^10 guesses/s)
```

## ✅ Checkpoints

- [ ] 5 of 7 accounts crack against the unsalted table
- [ ] You have your own speed table and can state the slowdown factor (SHA-256 ÷ PBKDF2)
- [ ] You can explain what the salt prevents (precomputation and cross-user sharing) and what it does *not* prevent (guessing one user's password)
- [ ] You can explain why length beats complexity rules

## 📦 Deliverables

1. Your `demo` and `speed` output.
2. Answers to the four questions in Task 4.
3. A one-paragraph password-storage recommendation for a developer team.

## 🚀 Extensions

- Add bcrypt or Argon2 (via a third-party package) and add them to the speed table.
- Add a **pepper**: a secret key mixed into every hash and stored outside the database. What attack does it stop?
- Check candidate passwords against a breached-password list, as NIST SP 800-63B recommends.

---

<div align="center" markdown>

[← Previous: 03 · File Integrity Monitor](../03-file-integrity-monitor/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 05 · TOTP Authenticator →](../05-totp-authenticator/README.md)

</div>
