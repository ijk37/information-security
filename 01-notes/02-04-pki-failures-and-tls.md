# 02-04: PKI Failures & the TLS Handshake

Two famous incidents show where PKI breaks in practice. In both, **the cryptography worked exactly as designed** and the system failed anyway. We then put every tool from Modules 01 and 02 together in the single most common secure protocol on Earth: the TLS handshake behind the browser padlock.

---

## Case Spotlight: the DigiNotar Breach (2011)

| | |
|---|---|
| **Victim** | DigiNotar, a small Dutch Certificate Authority trusted by every major browser |
| **When** | Attackers were inside from **mid-June 2011** and issued the first fraudulent certificate on **July 10**; the breach became public in late August |
| **What happened** | Attackers took over DigiNotar's CA servers and issued **more than 500 fraudulent certificates**, including one for **`*.google.com`**, valid for any Google subdomain |
| **Impact** | The fake Google certificate was used for man-in-the-middle interception of Gmail and other Google services, affecting an estimated **300,000 users, mostly in Iran**, for weeks |
| **How it was caught** | Google Chrome had **pinned** Google's certificates, so a Chrome user in Iran got an error and reported it |
| **Outcome** | Browsers **removed DigiNotar from their trust stores** worldwide; the Dutch government took over its operations; the company was **bankrupt by September 2011** |

### Why one small CA could hurt everyone

In the hierarchical model, **any trusted CA can issue a certificate for any domain.** Google never did business with DigiNotar, but browsers trusted DigiNotar, so they trusted DigiNotar's forged Google certificate. The system is only as strong as its **weakest** trusted CA.

**Lasting changes:** Certificate Transparency logging, certificate pinning in apps, CAA DNS records (letting a domain name which CAs may issue for it), and stricter CA audits.

---

## Case Spotlight: Heartbleed (2014)

| | |
|---|---|
| **Bug** | **CVE-2014-0160**, a missing bounds check in OpenSSL's TLS **heartbeat** extension |
| **Disclosed** | **April 2014**; the flawed code had shipped about **two years** earlier |
| **What it allowed** | A remote attacker could ask a server to "echo back" more bytes than it sent, leaking up to 64 KB of **server memory** per request, including session cookies, passwords, and sometimes **private keys** |
| **Scope** | OpenSSL powered a large share of the web's HTTPS servers; affected sites had to patch, **revoke** old certificates, and **reissue** new keys |
| **Hidden damage** | The attack **left no trace in logs**, so nobody could know which keys had actually been stolen |

### The revocation failure

A study three weeks after disclosure found that about **87% of vulnerable certificates had not been revoked** and **73% had not even been reissued**. Every unrevoked certificate whose key might have leaked remained usable by an attacker until it expired.

> The cryptography worked exactly as designed. The failure was a **coding bug** plus how **slowly humans revoked and replaced** what may have leaked.

### What the two cases teach

| | DigiNotar | Heartbleed |
|---|---|---|
| Layer that failed | CA operations (trust anchor) | Software implementation |
| Cryptography broken? | No | No |
| Key lesson | One compromised CA undermines everyone | Revocation and key rotation lag badly behind disclosure |

---

## Bringing It Together: the TLS Handshake

TLS (Transport Layer Security; the "S" in HTTPS) protects one connection between your browser and one server. A simplified **TLS 1.3** handshake:

```text
Client (browser)                                      Server (example.com)
──────────────────                                    ────────────────────
1. ClientHello ─────────────────────────────────────►
   supported ciphers + ECDHE key share
                                    ◄──────────────── 2. ServerHello
                                                         chosen cipher + ECDHE key share
                                    ◄──────────────── 3. Certificate chain
                                                         + CertificateVerify (signature)
                                                         + Finished
4. Verify chain to a trusted root CA          (PKI)
   Verify the server's signature              (digital signatures)
   Both sides compute the same shared secret  (ECDHE, public-key crypto)
   Derive symmetric session keys              (HKDF, built on HMAC)
5. Finished ────────────────────────────────────────►
6. Application data  ◄═══════ AES-GCM or ChaCha20-Poly1305 ═══════►
```

| Step | Module concept at work |
|------|------------------------|
| Server proves its identity with a certificate chain | **PKI** (02-03) |
| Server signs the handshake transcript with its private key | **Digital signatures** (02-02) |
| ECDHE agrees a shared secret over an open network | **Public-key cryptography** (01-05) |
| Session keys derived from the shared secret | **Hashing / HMAC** (HKDF) |
| Data encrypted and authenticated | **Symmetric cryptography**, AES-GCM (01-04) |
| Fresh ephemeral keys each session | **Forward secrecy**: a later key theft doesn't decrypt recorded traffic |

One padlock icon quietly combines almost everything from both modules.

### TLS versions

| Version | Status |
|---------|--------|
| SSL 2.0 / 3.0 | Broken (POODLE etc.); disabled everywhere |
| TLS 1.0 / 1.1 | Deprecated (2021); disabled by browsers |
| TLS 1.2 | Still widely used; safe when configured with modern ciphers |
| **TLS 1.3** (2018) | Current: faster 1-RTT handshake, forward secrecy mandatory, legacy ciphers removed |

---

## Practical Takeaways

- Use **SHA-256 or SHA-3** for new work. Never use MD5 or SHA-1 for anything security-related.
- **Never** hash passwords with a general-purpose hash; use bcrypt, scrypt, or Argon2.
- Always verify a certificate's **full chain, expiration, and hostname**, not just that a certificate is present.
- Use established libraries for signing, verification, and TLS. Heartbleed shows that subtle implementation bugs break "correct" algorithms.
- Automate certificate renewal and have a plan to **revoke and reissue quickly**.

A secure algorithm used carelessly protects nothing. That is Kerckhoffs's lesson again.

---

## Quick Reference

| Item | Fact |
|------|------|
| DigiNotar | 2011 CA breach; 500+ fake certs incl. `*.google.com`; CA distrusted and bankrupt |
| Heartbleed | CVE-2014-0160 (2014); OpenSSL memory leak; 87% of affected certs unrevoked after 3 weeks |
| TLS 1.3 key exchange | ECDHE (ephemeral), giving forward secrecy |
| TLS 1.3 bulk cipher | AES-GCM or ChaCha20-Poly1305 (AEAD) |
| Server authentication | Certificate chain + signature over the handshake |

## Common Mistakes

- Saying DigiNotar or Heartbleed "broke RSA" or "broke TLS cryptography." Neither did.
- Thinking HTTPS protects data **after** it reaches the server. TLS protects data **in transit** only.
- Assuming only CAs a site uses can harm it. Any trusted CA can mis-issue for any domain.
- Confusing TLS with a VPN: TLS protects **one connection to one service** (see [05-04](05-04-traffic-encryption-and-wifi.md)).

---

> **Exercises:** [02 · Hashing, Signatures & PKI exercises](../02-exercises/02-hashing-signatures-pki-exe.md)

---

⬅️ Previous: [02-03: PKI: Certificates, CAs & the Chain of Trust](02-03-pki-certificates.md)
➡️ Next: [03-01: Authentication Factors & Password Storage](03-01-factors-and-password-storage.md)
