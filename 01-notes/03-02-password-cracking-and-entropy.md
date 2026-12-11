# 03-02: Password Cracking, Entropy & Credential Stuffing

To defend passwords you need to think like the attacker who has just stolen a hash file, or who holds a list of usernames and passwords leaked from somebody else's breach. This lesson covers the attacks, the arithmetic of password strength, and the weakest link most systems forget: account recovery.

---

## Case Spotlight: the RockYou Breach (2009)

In **December 2009**, an **SQL injection** flaw exposed the entire user database of RockYou, a social-app developer: about **32 million accounts**. RockYou had stored every password in **plaintext**, with no hashing and no salting.

The leak became **`rockyou.txt`**, a wordlist of about **14.3 million unique real passwords**. It still ships with Kali Linux and is the most-used wordlist in password-cracking tools, more than fifteen years later. Real people's choices, it turns out, are very predictable: `123456`, `12345`, `123456789`, `password`, and `iloveyou` topped the list.

---

## Password Cracking Techniques

| Technique | How it works | Defeated or slowed by |
|-----------|--------------|------------------------|
| **Brute force** | Try every possible combination | Length; slow hashing |
| **Dictionary attack** | Try real words and known leaked passwords first (`rockyou.txt`) | Not using common or leaked passwords |
| **Rule-based / hybrid** | Mutate dictionary words: `Password` → `P@ssw0rd!`, `summer` → `Summer2026` | Truly random passwords; passphrases |
| **Rainbow tables** | Huge **precomputed** hash→password tables (trading storage for time) | A **unique salt per user** defeats them outright |
| **Mask attack** | Brute force a known pattern, e.g. one capital + 6 lowercase + 2 digits | Length, randomness |

### A precomputation attack, step by step

```text
Attacker knows the site uses unsalted SHA-256.
In advance, they compute:
    password → Hash A
    123456   → Hash B
    qwerty   → Hash C
    admin    → Hash D
    … billions more
Later they steal the database and see Hash B.
One lookup: the password was 123456.
```

With a per-user salt, the attacker would need a separate table for every salt value, which is impossible. With a slow hash, even live guessing becomes expensive. Salt and slowness work together.

---

## Password Entropy: the Arithmetic of Strength

The **keyspace** is the number of passwords an attacker might have to try:

```text
keyspace = (character set size) ^ (length)

entropy (bits) = length × log2(character set size)
```

| Character set | Size |
|---------------|------|
| Digits | 10 |
| Lowercase | 26 |
| Upper + lowercase | 52 |
| Upper + lower + digits | 62 |
| All printable ASCII | ~94 |

### Worked comparison

```text
8 chars, lowercase only        26^8  ≈ 2.09 × 10^11   (≈ 209 billion)
8 chars, all 94 printable      94^8  ≈ 6.10 × 10^15   (≈ 6.1 quadrillion, ~29,000× larger)
12 chars, lowercase only       26^12 ≈ 9.54 × 10^16   (≈ 95 quadrillion, larger than 94^8)
```

**Length beats complexity.** Four extra lowercase letters out-do mixing every character type, for far less typing effort. That is why modern guidance (NIST SP 800-63B) favors **long passphrases** over forced complexity rules.

> [!NOTE]
> **What current guidance says.** NIST SP 800-63B-4 (final in 2025) tells sites to require at least **15 characters** when a password is the only factor (8 when it is one factor of MFA); to accept at least 64 characters, spaces included; to **screen** new passwords against breached and common-password lists; to drop **composition rules** ("one symbol, one digit"); and to stop **forced periodic changes**, requiring a change only when there is evidence of compromise.

### Time to crack: the hash function decides

At **10 billion guesses/second** (a fast, unsalted hash on GPU hardware):

| Password | Keyspace | Worst-case time |
|----------|----------|-----------------|
| 8 lowercase | 2.09 × 10^11 | **~21 seconds** |
| 8 from all 94 | 6.10 × 10^15 | **~7 days** |
| 12 from all 94 | 4.76 × 10^23 | **~1.5 million years** |

Now protect the **same** 8-lowercase password with **bcrypt** at cost 12. The same GPU that computed 10 billion fast hashes per second now manages only about **1,000 guesses per second**:

```text
2.09 × 10^11 guesses ÷ 10^3 per second ≈ 2.09 × 10^8 s ≈ 6.6 years
```

Same password, same hardware: about **21 seconds versus 6.6 years**, a ten-million-fold slowdown. **The hash function alone makes that difference**, and each +1 on the bcrypt cost doubles it again (cost 14 → about 26 years).

> [!NOTE]
> These are **worst-case** times for random passwords. Human-chosen passwords fall much faster, because dictionaries and rules try the likely ones first. Entropy math assumes the password was chosen randomly.

---

## Credential Stuffing

People reuse passwords across sites, and attackers count on it.

```text
Breach at Site A  ──► list of (email, password) pairs
                      │
                      ▼  automated login attempts (bots, proxies, millions/hour)
                Site B  Site C  Site D  …   ──► any reused password = account takeover
```

- It needs **no cracking at all**, only the assumption that some fraction of users reused the same password.
- Even a 0.5% success rate on a 100-million-pair list is half a million accounts.
- **Defenses:** MFA; checking new passwords against known-breached lists (e.g. the Have I Been Pwned "Pwned Passwords" API); bot detection and rate limiting; and alerts for logins from new devices.

Credential stuffing doesn't break your cryptography. It exploits a **habit**, at massive scale.

**Password spraying** is the mirror image: one common password (`Spring2026!`) tried against **many** accounts, staying under per-account lockout thresholds.

---

## Account Recovery: the Weakest Link

Attackers increasingly skip the login form and go straight for **"Forgot password?"**

| Recovery method | Weakness |
|-----------------|----------|
| **Security questions** (mother's maiden name, first pet) | Guessable or findable on social media; answers never change |
| **Email reset link** | Only as strong as the email account; compromise the inbox and every linked account follows |
| **SMS reset code** | Vulnerable to SIM swapping (see [03-03](03-03-multi-factor-authentication.md)) |
| **Help-desk reset** | Social engineering: a confident caller with a sad story |

Well-designed recovery flows **re-verify a second factor**, notify the user through existing channels, and delay sensitive changes. A system with excellent login security can be broken entirely through a weak recovery flow.

---

## Quick Reference

| Concept | Key fact |
|---------|----------|
| RockYou | 2009; 32M plaintext passwords; `rockyou.txt` = 14.3M unique |
| Keyspace | `charset ^ length` |
| Entropy | `length × log2(charset)` bits |
| Length vs complexity | `26^12 > 94^8`, so length wins |
| Credential stuffing | Reused pairs from one breach tried on other sites |
| Password spraying | One common password tried on many accounts |
| Rainbow tables | Precomputed lookups; killed by per-user salt |

## Common Mistakes

- Confusing credential stuffing (many pairs, many sites) with brute force (many guesses, one account).
- Forgetting that entropy figures assume **random** choice.
- Believing complexity rules (one symbol, one digit) produce strong passwords; users respond with `Password1!`.
- Securing the login form while leaving recovery on security questions.

---

> **Exercises:** [03 · Authentication exercises](../02-exercises/03-authentication-exe.md) · **Project:** [04 · Password Storage Lab](../04-projects/04-password-storage-lab/README.md)

---

⬅️ Previous: [03-01: Authentication Factors & Password Storage](03-01-factors-and-password-storage.md)
➡️ Next: [03-03: Multi-Factor Authentication & TOTP](03-03-multi-factor-authentication.md)
