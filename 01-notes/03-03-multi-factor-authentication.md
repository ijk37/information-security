# 03-03: Multi-Factor Authentication & TOTP

A stolen password, whether from a breach, credential stuffing, or phishing, is common. **Multi-factor authentication (MFA)** makes it survivable: the attacker now also needs your phone, your hardware key, or your fingerprint. It remains one of the highest-impact controls an individual or organization can turn on, but **the method matters as much as whether MFA is enabled at all.**

---

## How MFA Changes the Attack

```text
Password only:     stolen password ─────────────────────────────► account taken
Password + MFA:    stolen password ──► second factor required ──► blocked
                                        (unless the attacker also has it)
```

MFA doesn't make passwords strong. It makes a **compromised** password survivable. Microsoft has reported that MFA blocks well over 99% of automated account-compromise attacks.

---

## MFA Methods Compared (weakest to strongest)

| Method | How it works | Main weakness | Phishing-resistant? |
|--------|--------------|---------------|---------------------|
| **SMS one-time code** | Code texted to your phone number | **SIM swapping**, SS7 interception, phishable | ✗ |
| **Email code / link** | Code sent to your inbox | Only as strong as the email account | ✗ |
| **Authenticator app (TOTP)** | Six-digit code generated **locally** on your device every 30 s | A fake login page can still relay a code in real time | ✗ |
| **Push notification** | "Approve this sign-in?" on your phone | **MFA fatigue**: attackers spam requests until someone taps Approve | ✗ (better with **number matching**) |
| **Hardware security key / passkey (FIDO2, WebAuthn)** | Device signs a challenge **bound to the real site's domain** | Losing the key (keep a backup) | **✓** |

The strongest option is **phishing-resistant** because the key checks the website's **real identity** (its origin), not just a code a human might type into the wrong page.

> [!NOTE]
> In September 2022, an attacker who had a contractor's password bombarded them with **push requests** and then messaged them pretending to be IT. The contractor approved one, and the attacker gained access to Uber's internal systems. Number matching (typing a number shown on the login screen into the app) and hardware keys counter this.

---

## How TOTP Actually Works

**TOTP** (Time-based One-Time Password, **RFC 6238**) produces the six-digit code in apps like Google Authenticator and Microsoft Authenticator.

```text
SETUP (once)
  Server generates a random shared secret K ──► shows it as a QR code ──► your app stores K

EVERY 30 SECONDS (both sides, independently)
  T    = floor( current Unix time / 30 )          ← the "time step"
  mac  = HMAC-SHA1( K, T )                        ← 20 bytes
  code = dynamic_truncate(mac) mod 10^6           ← six digits

  Server compares your code with its own (usually allowing ±1 step for clock drift)
```

- Both sides run the **same calculation** from the **same secret** and the **same clock**, so they arrive at the same code **without ever transmitting it** in advance.
- **Dynamic truncation** (from HOTP, RFC 4226) uses the last 4 bits of the HMAC as an offset, takes 4 bytes from that position, and clears the top bit.
- It's HMAC from [02-02](02-02-hmac-and-digital-signatures.md), applied to time instead of to a message.

**Why it beats SMS:** the code is generated on your device, so there is nothing to intercept on the phone network and nothing a SIM swap can redirect. **Why it isn't phishing-proof:** a real-time phishing proxy can capture the code you type and replay it within its 30-second window.

---

## Case Spotlight: the FTX SIM Swap (2022)

| | |
|---|---|
| **When** | November 2022, the day the FTX exchange collapsed into bankruptcy |
| **How** | Attackers used a fake ID to convince an **AT&T retail store** to move an FTX employee's phone number to a SIM card they controlled |
| **Why it worked** | With the phone number, they received the **SMS codes** that protected access to FTX's systems |
| **Loss** | More than **$400 million** in cryptocurrency drained in under a day, one of the largest SIM-swap thefts on record |
| **Aftermath** | The US Department of Justice **unsealed charges** against three people in early 2024 |

The lesson: a phone number is an account at a carrier, protected by a store clerk. **SMS-based MFA inherits the security of the weakest phone-company employee.** For high-value accounts, use an authenticator app or, better, a hardware key, and set a carrier account PIN or "number lock."

---

## Deploying MFA Well

- **Prioritize** administrators, remote access (VPN, email), finance systems, and anything touching sensitive data.
- **No exceptions** for "inactive" or legacy accounts; attackers look for exactly those (Colonial Pipeline's breach used an old VPN account without MFA, see [05-05](05-05-segmentation-and-monitoring.md)).
- Offer **phishing-resistant** options and steer people toward them.
- Plan **recovery**: backup codes, a second key, and an identity-verified help-desk process. Recovery that bypasses MFA undoes MFA.
- Use **number matching** for push, and alert on repeated declined prompts.

> MFA supports **authentication**, not **authorization**. A correctly authenticated user can still have far more access than they need (see [09-02](09-02-access-control-principles.md)).

---

## Quick Reference

| Method | Strength | Key risk |
|--------|----------|----------|
| SMS | Weakest | SIM swap |
| TOTP app | Good | Real-time phishing relay |
| Push | Good with number matching | MFA fatigue |
| FIDO2 key / passkey | Strongest | Loss (keep a backup) |

| TOTP fact | Value |
|-----------|-------|
| Standard | RFC 6238 (built on HOTP, RFC 4226) |
| Time step | 30 seconds |
| Core | `HMAC(secret, floor(time/30))`, truncated to 6 digits |
| Shared at setup | The secret, via QR code |

## Common Mistakes

- Treating all MFA as equal. SMS and hardware keys are worlds apart.
- Saying TOTP codes are "sent" to the app. They are **computed** locally.
- Forgetting that TOTP depends on **synchronized clocks**.
- Leaving a recovery path that skips the second factor.

---

> **Exercises:** [03 · Authentication exercises](../02-exercises/03-authentication-exe.md) · **Project:** [05 · TOTP Authenticator](../04-projects/05-totp-authenticator/README.md)

---

⬅️ Previous: [03-02: Password Cracking, Entropy & Credential Stuffing](03-02-password-cracking-and-entropy.md)
➡️ Next: [03-04: OAuth, OpenID Connect, Passkeys & Sessions](03-04-oauth-oidc-passkeys-sessions.md)
