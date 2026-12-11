# 📱 Project 05: TOTP Authenticator

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_05-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 05">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Module:** 03 Authentication · **Difficulty:** ⭐⭐ · **Time:** 2 hours

---

## 🎯 Objective

Implement the one-time-password algorithms behind Google Authenticator, Microsoft Authenticator and every "6-digit code" app: **HOTP** (RFC 4226) and **TOTP** (RFC 6238). Prove your implementation is correct against the **official RFC test vectors**, then pair it with a real authenticator app on your phone.

## 📚 Background

```text
HOTP(K, C) = Truncate( HMAC-SHA1(K, C) ) mod 10^digits      C = an 8-byte counter
TOTP(K, T) = HOTP(K, floor((T - T0) / 30))                   T = Unix time
```

- **Dynamic truncation** takes the low 4 bits of the last HMAC byte as an offset, reads 4 bytes from there, and clears the top bit.
- The shared secret is exchanged once, usually as a QR code of an `otpauth://totp/...` URI with the secret in Base32.
- Servers accept a small **window** (±1 step) to tolerate clock drift.
- TOTP is "something you have", but it **can be phished** in real time; that's why phishing-resistant MFA (FIDO2/passkeys) is preferred for high-risk accounts.

Read first: [03-03 Multi-Factor Authentication](../../01-notes/03-03-multi-factor-authentication.md).

## 🧩 Tasks

### Part A: Prove correctness

```bash
python totp.py --selftest
```

Every HOTP vector (RFC 4226 Appendix D) and every TOTP vector (RFC 6238 Appendix B, SHA-1/256/512) must print `ok` / match, ending in `ALL VECTORS PASS`.

### Part B: Fixed-time check

```bash
python totp.py code --secret JBSWY3DPEHPK3PXP --time 1700000000
```

must print `324550`, valid for 10 more seconds. Now try `--time 1700000009`, `1700000010` and `1700000040`. Why does the code change after 10 seconds rather than 30?

### Part C: Pair with a real app

1. `python totp.py new --account you@example.com` prints a fresh Base32 secret and an `otpauth://` URI.
2. Turn the URI into a QR code with any offline QR generator, or type the secret into your authenticator app manually.
3. Compare `python totp.py code --secret <yours>` with the app: the codes should match.
4. `python totp.py verify --secret <yours> --code <code from the app>` should accept it, including a code from the previous 30-second step.

### Part D: Questions

1. Why does a TOTP code stop a password-stuffing attack but not a real-time phishing proxy?
2. What happens if the server doesn't record used codes? (Replay within the window.)
3. Where must the server store the shared secret, and what happens if its database leaks?

## ▶️ Expected output (`python totp.py --selftest`)

```text
RFC 4226 HOTP vectors
  counter 0: 755224  ok
  counter 1: 287082  ok
  ...
  counter 9: 520489  ok
RFC 6238 TOTP vectors (8 digits)
  T=59          counter=1          SHA1 94287082  SHA256 46119246  SHA512 90693936
  T=1111111109  counter=37037036   SHA1 07081804  SHA256 68084774  SHA512 25091201
  T=1111111111  counter=37037037   SHA1 14050471  SHA256 67062674  SHA512 99943326
  T=1234567890  counter=41152263   SHA1 89005924  SHA256 91819424  SHA512 93441116
  T=2000000000  counter=66666666   SHA1 69279037  SHA256 90698825  SHA512 38618901
  T=20000000000 counter=666666666  SHA1 65353130  SHA256 77737706  SHA512 47863826
ALL VECTORS PASS
```

## ✅ Checkpoints

- [ ] `--selftest` passes every vector
- [ ] The fixed-time code is `324550`
- [ ] Your phone app and the script produce the same codes
- [ ] `verify` accepts the current and previous step and rejects a code from five minutes ago (make one with `code --time`)

## 📦 Deliverables

1. Self-test output and a screenshot of the matching codes (blur the secret).
2. Answers to the Part D questions.

## 🚀 Extensions

- Add replay protection: remember the last accepted time step per user and reject reuse.
- Add rate limiting: lock verification for a minute after five wrong codes. Why is this essential for a 6-digit code?
- Generate 10 single-use **backup codes**, store only their hashes, and verify them.

---

<div align="center" markdown>

[← Previous: 04 · Password Storage Lab](../04-password-storage-lab/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 06 · Firewall Rule Analyzer →](../06-firewall-rule-analyzer/README.md)

</div>
