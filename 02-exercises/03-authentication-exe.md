# 03 · Exercises: Authentication

> **Notes reference:** [03-01](../01-notes/03-01-factors-and-password-storage.md) · [03-02](../01-notes/03-02-password-cracking-and-entropy.md) · [03-03](../01-notes/03-03-multi-factor-authentication.md) · [03-04](../01-notes/03-04-oauth-oidc-passkeys-sessions.md)

---

## Q1: Classify the factor

Label each as **know**, **have**, or **are**:

1. A 6-digit PIN
2. A code from an authenticator app
3. A fingerprint scan
4. The answer to "What was your first pet's name?"
5. A YubiKey
6. A one-time code texted to your phone

**Solution**

```text
1. know    2. have (the enrolled device)    3. are    4. know (and often public!)
5. have    6. have (the phone number/SIM), the weakest form of "have"
```

---

## Q2: Is it MFA?

Decide whether each login is true multi-factor authentication.

1. Password + security question
2. Password + push approval on a registered phone
3. Fingerprint that unlocks a passkey stored on the phone
4. Two different passwords

**Solution**

1. **No.** Both are knowledge factors.
2. **Yes:** know + have. (Watch for push-fatigue attacks; number matching helps.)
3. **Yes:** are (the local biometric) + have (the device holding the private key).
4. **No.** Two of the same category is still single-factor.

---

## Q3: Keyspace and cracking time

An offline attacker with GPUs tests **10¹⁰ fast-hash guesses per second**. Compute the keyspace, entropy in bits, and worst-case time for:

1. 8 lowercase letters
2. 8 characters from all 94 printable symbols
3. 12 lowercase letters
4. 12 characters from 94 symbols

**Solution**

```text
              keyspace          bits     time at 10^10/s
1. 26^8   =  2.09 × 10^11      37.6     21 seconds
2. 94^8   =  6.10 × 10^15      52.4     6.1 × 10^5 s ≈ 7 days
3. 26^12  =  9.54 × 10^16      56.4     9.5 × 10^6 s ≈ 110 days
4. 94^12  =  4.76 × 10^23      78.7     4.8 × 10^13 s ≈ 1.5 million years
```

Entropy = `length × log₂(alphabet)`. **Length beats complexity:** 12 lowercase letters (#3) beat 8 fully complex characters (#2). These figures assume truly random passwords; human-chosen ones fall to dictionaries far faster.

---

## Q4: Passphrases

A passphrase is built from words chosen **at random** from a 7,776-word list. How many bits of entropy do 4 words give? 6 words?

**Solution**

```text
bits per word = log₂(7776) ≈ 12.9
4 words ≈ 51.7 bits        6 words ≈ 77.5 bits
```

Six random words (≈77.5 bits) roughly match a random 12-character complex password (78.7 bits) and are far easier to remember. The words must be chosen **randomly**, not as a favourite quote.

---

## Q5: Storing passwords

A database stores `SHA-256(password)` with no salt.

1. Name two attacks this enables.
2. What should it store instead?
3. A team raises its bcrypt cost factor from 10 to 12. How much slower does each guess become?

**Solution**

1. **Rainbow tables** (precomputed hash→password lookups), and spotting **identical passwords** across users because equal passwords give equal hashes. On top of that, SHA-256 is **fast**, so brute force runs at billions of guesses per second.
2. A **unique random salt per user** plus a **deliberately slow** password hash: **Argon2id** or scrypt (both memory-hard), or bcrypt. Store the algorithm, parameters, salt, and hash together.
3. bcrypt's cost is a power of two: `2^12 / 2^10 = 4×` slower. Legitimate logins barely notice; an attacker's billion-guess workload becomes four times as expensive.

---

## Q6: Name the attack

1. An attacker tries `Spring2026!` against 5,000 accounts, once each.
2. An attacker takes 2 million email/password pairs leaked from a gaming site and tries them on a bank.
3. An attacker tries every 6-digit PIN against one account.
4. An attacker uses a list of the most common real-world passwords against a stolen hash file.

**Solution**

```text
1. Password spraying: one common password, many accounts; stays under lockout thresholds
2. Credential stuffing: reuses breached pairs; succeeds because people reuse passwords
3. Brute force (online): stopped by rate limiting and lockout
4. Dictionary attack (offline): stopped only by slow, salted hashing and strong passwords
```

**One defence helps against all four: MFA.** Breached-password screening (rejecting known-leaked passwords at sign-up) is the specific counter to #2 and #4.

---

## Q7: How TOTP works

1. TOTP uses 30-second steps. What's the time-step counter `T` at Unix time 1,700,000,000?
2. What two inputs go into the HMAC?
3. Why can a TOTP code still be phished, while a FIDO2 key can't?

**Solution**

```text
1.  T = floor(1,700,000,000 / 30) = 56,666,666
2.  HMAC-SHA1(shared secret K, counter T) → dynamic truncation → 6 digits
```

3. The code is just a number. A fake login page can relay it to the real site within its 30-second window (an adversary-in-the-middle). FIDO2/WebAuthn signs a challenge **bound to the website's origin**, so a key registered to `bank.com` won't answer `bank-login.evil.com`. That's why FIDO2 and passkeys are called **phishing-resistant**.

---

## Q8: OAuth, OIDC, and sessions

1. A photo-printing site asks for permission to read your cloud photos. Is that OAuth or OpenID Connect?
2. "Sign in with Google" on a news site: which protocol identifies you, and what token proves it?
3. Which three cookie flags protect a session cookie, and what does each block?

**Solution**

1. **OAuth 2.0**: delegated **authorization**. The site gets an **access token** scoped to photos, never your password.
2. **OpenID Connect** (identity layer on OAuth). The **ID token** (a signed JWT) tells the site who you are.
3. **`HttpOnly`**: JavaScript can't read the cookie (limits XSS theft). **`Secure`**: sent only over HTTPS. **`SameSite=Lax/Strict`**: not sent on most cross-site requests (limits CSRF). Also regenerate the session ID at login and expire idle sessions.

---

⬅️ Previous: [02 · Exercises: Hashing, Signatures & PKI](02-hashing-signatures-pki-exe.md)
➡️ Next: [04 · Exercises: Threats & Attacks](04-threats-and-attacks-exe.md)
