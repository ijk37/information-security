# 03-01: Authentication Factors & Password Storage

Modules 01 and 02 gave us secrecy (encryption), integrity and origin (hashing and signatures), and trust in a key (PKI). **Authentication** asks a narrower, high-stakes question: when a specific person logs in, how does the system know it's really them? It's the moment attackers target hardest, because a stolen login is usually faster than breaking any cryptography.

---

## Vocabulary

| Term | Meaning |
|------|---------|
| **Authentication factor** | A *category* of evidence used to prove identity |
| **Credential** | The specific secret or object presented, e.g. a password, a security key |
| **Session** | The period after login during which the system keeps trusting you, usually via a token in a cookie |
| **Identity provider (IdP)** | A trusted service that verifies who you are on behalf of other applications (Google, Microsoft Entra ID, Okta) |

---

## The Three Factors

| Factor | Examples | Typical weakness |
|--------|----------|------------------|
| **Something you know** | Password, PIN, security-question answer | Guessed, reused, phished, leaked |
| **Something you have** | Phone with authenticator app, hardware security key, smart card | Lost or stolen; SIM swapped |
| **Something you are** | Fingerprint, face, iris | Can't be changed if compromised; false matches |

Some frameworks add context signals such as **somewhere you are** (location) and **something you do** (typing rhythm), but they're used as risk signals, not as primary factors.

> [!IMPORTANT]
> **Multi-factor** means combining **different categories**. A password plus a security question is still **one** factor (both are things you know). Two passwords is still single-factor.

---

## How Password Storage Should Work

A password should **never** be stored as typed. Only a derived, irreversible value belongs in the database.

```text
REGISTRATION
  password ──► + random salt ──► slow password hash ──► store (username, salt, hash)

LOGIN
  typed password ──► + stored salt ──► same slow hash ──► compare with stored hash
                                                          match → logged in
                                                          no match → rejected
```

Correct storage means even the company holding your account **cannot recover your password**; it can only verify a guess against it.

### The password storage ladder

| Storage method | What a database thief gets | Verdict |
|----------------|----------------------------|---------|
| **Plaintext** | Every password, immediately | Unacceptable |
| **Reversible encryption** | Every password, once they find the key (usually on the same server) | Unacceptable |
| **Fast hash, no salt** (MD5, SHA-256) | Precomputed lookup tables crack common passwords instantly; identical passwords share a hash | Unacceptable |
| **Fast hash + salt** | No precomputation, but billions of guesses/second per hash | Weak |
| **Slow, salted password hash** (bcrypt, scrypt, Argon2) | Each guess is expensive and must be done per user | **Correct** |

---

## Salt: Defeating Precomputation

A **salt** is a random value, unique per user, mixed in before hashing and stored alongside the hash (it isn't secret).

```text
Alice:  "password123" + salt_A ──► bcrypt ──► $2b$12$Kq9…   (Hash A)
Bob:    "password123" + salt_B ──► bcrypt ──► $2b$12$Xm4…   (Hash B, completely different)
```

What salt does:

- Two users with the same password get **different** stored hashes, so cracking one doesn't reveal the other.
- It defeats **rainbow tables** and other precomputed hash→password tables. The attacker would need a separate table **for every possible salt**.
- It forces the attacker to attack **each account separately**.

What salt does **not** do: make a weak password strong. `123456` with a salt is still guessed in the first few tries of a dictionary attack. Salt prevents **reuse of precomputed work**; slowness limits **live guessing**.

> Some systems also add a **pepper**: a secret value kept outside the database (for example in an HSM or app config), so a stolen database alone isn't enough to start guessing.

---

## Why Fast Hashes Are Wrong for Passwords

SHA-256 is **fast**, which is exactly what you want for integrity checks and exactly the wrong property for passwords. A single modern GPU computes **billions** of SHA-256 hashes per second, so a thief with a stolen hash file can test billions of guesses per second.

Purpose-built password hashes are **deliberately slow and tunable**:

| Algorithm | Year | Key feature |
|-----------|------|-------------|
| **PBKDF2** | 2000 | Repeats HMAC many times (iteration count); widely supported, FIPS-approved |
| **bcrypt** | 1999 | **Cost factor**: `2^cost` rounds; each +1 doubles the work; salt built in |
| **scrypt** | 2009 | **Memory-hard**: needs lots of RAM, which blunts GPU/ASIC rigs |
| **Argon2** (Argon2id) | 2015 | **Winner of the Password Hashing Competition**; tunable time, memory, and parallelism; current first choice |

The one property that makes SHA-256 great for integrity checks is the same property that makes it dangerous for passwords.

---

## bcrypt in Practice

A bcrypt hash string carries everything needed to verify it:

```text
$2b$12$R9h/cIPz0gi.URNNX3kh2OPST9/PgBkqquzi.Ss7KIUgO2t0jWMUW
 │  │  └──────── 22-char salt ───────┘└────── 31-char hash ──────┘
 │  └ cost factor 12 → 2^12 = 4,096 rounds
 └ algorithm version
```

| Cost | Rounds (`2^cost`) | Relative work |
|------|-------------------|---------------|
| 10 | 1,024 | 1× |
| 12 | 4,096 | 4× |
| 14 | 16,384 | 16× |

### Login verification

1. The user submits a password.
2. The server reads the stored bcrypt string for that account.
3. `bcrypt.verify(entered, stored)` re-runs bcrypt with the **stored salt and cost** and compares the result.
4. Match → log in; no match → reject.

The server **never decrypts** anything, because there is nothing to decrypt. **The database stores evidence of the password, not the password itself.** And because the cost is stored per hash, you can raise it over time and re-hash each user's password at their next successful login.

---

## Quick Reference

| Concept | Key fact |
|---------|----------|
| Three factors | Know / have / are, and MFA needs **two different** ones |
| Never store | Plaintext, encrypted, or fast-hashed passwords |
| Salt | Random per user, stored with the hash; defeats rainbow tables |
| Pepper | Secret kept outside the database |
| Slow hashes | bcrypt (cost), scrypt (memory-hard), Argon2id (PHC winner), PBKDF2 (iterations) |
| bcrypt cost | `2^cost` rounds; +1 doubles the work |

## Common Mistakes

- Calling bcrypt "encryption" or saying the server "decrypts" stored passwords.
- Thinking salt must be secret. It is stored in the clear; its job is uniqueness.
- Reusing one salt for all users ("a site-wide salt") defeats the purpose.
- Believing salt makes weak passwords safe. It only stops precomputation.
- Counting a password plus security question as MFA.

---

> **Exercises:** [03 · Authentication exercises](../02-exercises/03-authentication-exe.md) · **Project:** [04 · Password Storage Lab](../04-projects/04-password-storage-lab/README.md)

---

⬅️ Previous: [02-04: PKI Failures & the TLS Handshake](02-04-pki-failures-and-tls.md)
➡️ Next: [03-02: Password Cracking, Entropy & Credential Stuffing](03-02-password-cracking-and-entropy.md)
