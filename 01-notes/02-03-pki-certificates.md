# 02-03: PKI: Certificates, CAs & the Chain of Trust

Public-key cryptography leaves one question open: **how do you know a public key really belongs to the person or website it claims?** If an attacker can hand you their own public key labelled "yourbank.com," every signature check and every encryption step is worthless. **Public Key Infrastructure (PKI)** is the system of certificates, authorities, and rules that lets strangers establish that trust over an open network.

---

## Certificates

A **certificate** binds an **identity** (such as a domain name) to a **public key**, and is itself **digitally signed** by a trusted issuer. The standard format is **X.509**.

| Field | What it holds |
|-------|---------------|
| **Subject** | Who the certificate belongs to, e.g. `CN=www.example.com`; modern certs list names in the **Subject Alternative Name (SAN)** extension |
| **Issuer** | The Certificate Authority that verified the subject and signed it |
| **Validity period** | `Not Before` and `Not After` dates; an expired certificate is untrusted even if nothing else changed |
| **Subject public key** | The key being vouched for |
| **Serial number** | Unique ID from the issuer, used for revocation |
| **Extensions** | Key usage, SANs, whether it may sign other certificates (`CA:TRUE`) |
| **Signature** | The issuer's digital signature over **all** of the above |

A certificate is really just a **structured, signed message** that says: *this public key belongs to this identity.*

---

## Certificate Authorities (CAs)

A **CA** is an organization whose job is to **verify identities before signing certificates**. Validation levels:

| Level | What the CA checks | Typical use |
|-------|--------------------|-------------|
| **DV** (Domain Validated) | You control the domain (DNS record or file on the web server) | Most websites; Let's Encrypt issues free DV certificates automatically |
| **OV** (Organization Validated) | Domain control **plus** the organization's legal existence | Business sites |
| **EV** (Extended Validation) | Rigorous legal and operational vetting | Banks; browsers no longer show special UI for it |

---

## The Chain of Trust

```text
┌───────────────────────────────┐
│ Root CA certificate            │  self-signed; PRE-INSTALLED in your OS/browser trust store
│  (kept offline, rarely used)   │
└──────────────┬────────────────┘
               │ signs
┌──────────────▼────────────────┐
│ Intermediate CA certificate    │  does the day-to-day signing
└──────────────┬────────────────┘
               │ signs
┌──────────────▼────────────────┐
│ Leaf (end-entity) certificate  │  www.example.com + its public key
└───────────────────────────────┘
```

When you connect to a website, your browser:

1. Receives the leaf certificate (and usually the intermediates).
2. Checks the leaf's signature using the intermediate's public key.
3. Checks the intermediate's signature using the root's public key.
4. Confirms the root is in its **trust store**.
5. Checks every certificate's **validity dates**, that the **name matches** the site you asked for, the **key usage**, and (ideally) **revocation status**.

If any link is invalid, expired, mismatched, or untrusted, the browser refuses the connection and shows a warning.

**Why intermediates?** Root keys are so valuable they're kept in offline hardware security modules. If an intermediate is compromised, it can be revoked without replacing the root in billions of devices.

> [!IMPORTANT]
> Trust in PKI is **not proven mathematically**. It is **inherited** from a short list of root CAs that your OS or browser vendor chose to trust in advance. The cryptography proves "this CA signed it"; the trust store decides whether that CA counts.

---

## Certificate Revocation

A certificate can become untrustworthy **before** it expires, for example when its private key is stolen or it was mis-issued.

| Mechanism | How it works | Weakness |
|-----------|--------------|----------|
| **CRL** (Certificate Revocation List) | The CA publishes a signed list of revoked serial numbers; clients download it | Lists grow large; clients cache stale copies |
| **OCSP** (Online Certificate Status Protocol) | The client asks the CA in real time, "is serial #X still valid?" | Adds latency, leaks browsing history to the CA, and many clients **fail open** if the responder is unreachable |
| **OCSP stapling** | The server fetches a fresh signed OCSP response and "staples" it to the handshake | Better privacy and speed, but only if the server is configured for it |
| **Short-lived certificates** | Certificates valid for days or weeks, so a stolen one expires quickly | Needs automated renewal (ACME/Let's Encrypt) |

Revocation is the part of PKI **most likely to fail quietly**. Many clients don't check at all, which is why the industry keeps shortening maximum certificate lifetimes: in 2025 the CA/Browser Forum voted to cut the limit for public TLS certificates in stages, from 398 days to **200 days (2026)**, **100 days (2027)**, and **47 days (2029)**. OCSP is fading too. Public CAs must now publish CRLs but may skip OCSP, and Let's Encrypt, the largest CA, switched its OCSP service off in 2025.

---

## Trust Models

| | Hierarchical PKI | Web of Trust |
|---|---|---|
| **Used by** | Browsers, HTTPS, code signing, enterprise PKI | PGP / GPG email and file encryption |
| **Trust anchor** | A small set of pre-installed root CAs | Individual users, who sign each other's keys |
| **Scales?** | Very well, with no user effort | Poorly; you must build your own web of signatures |
| **Single point of failure** | Yes: one compromised CA can mint trusted certificates for **any** domain | No central authority to compromise |
| **Main risk** | CA compromise (see DigiNotar, next lesson) | Users trusting keys they never really verified |

Neither model eliminates trust. They only decide **whom** you're trusting: a handful of institutions, or your own social network.

> [!NOTE]
> **Certificate Transparency (CT)** adds a safety net to hierarchical PKI. CAs must log every certificate they issue to public, append-only logs, and browsers reject certificates that aren't logged. Domain owners can monitor the logs and spot certificates they never requested.

---

## Quick Reference

| Term | Meaning |
|------|---------|
| Certificate (X.509) | Identity + public key + validity, signed by an issuer |
| CA | Organization that verifies identity and signs certificates |
| Root CA | Self-signed, pre-installed trust anchor |
| Intermediate CA | Signs leaf certificates on the root's behalf |
| Chain of trust | Leaf → intermediate → root, each signature checked |
| CRL / OCSP | Download a revocation list / ask in real time |
| OCSP stapling | Server attaches a fresh signed status response |
| Certificate Transparency | Public logs of every issued certificate |

## Common Mistakes

- Believing the padlock means the **site** is trustworthy. It means the connection is encrypted to whoever controls that domain name, and phishing sites get certificates too.
- Checking only that "a" certificate is present instead of validating the **full chain, dates, name, and revocation**.
- Disabling certificate validation in code (`verify=False`) "just for testing" and shipping it.
- Assuming revocation reliably works. Many clients skip it or fail open.

---

> **Exercises:** [02 · Hashing, Signatures & PKI exercises](../02-exercises/02-hashing-signatures-pki-exe.md)

---

⬅️ Previous: [02-02: HMAC & Digital Signatures](02-02-hmac-and-digital-signatures.md)
➡️ Next: [02-04: PKI Failures & the TLS Handshake](02-04-pki-failures-and-tls.md)
