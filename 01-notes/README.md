# 📘 Notes

<div align="center" markdown>

![Information Security](../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/01_%C2%B7_Notes-10_modules_%C2%B7_43_lessons-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Notes">

[Home](../index.md) &nbsp;|&nbsp; [Exercises](../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../03-quiz/) &nbsp;|&nbsp; [Projects](../04-projects/README.md) &nbsp;|&nbsp; [Resources](../05-resources/README.md)

</div>

Structured information security notes: **43 lessons across 10 modules**, grouped into three parts. Part I covers the security **fundamentals** (cryptography, hashing, authentication, threats). Part II covers **technical controls** (networks, malware, incident response). Part III covers **managing information security** (governance, risk, policy, access control, controls). Every lesson follows the same shape:

```text
Concept  →  How it works (diagrams, worked numbers)  →  Real-world example or case
         →  Quick Reference table  →  Common Mistakes  →  link to Exercises / Project
```

Each file links to its matching exercise set at the bottom, and to the previous and next lesson.

---

## Part I · Security Fundamentals

### 01 · Cryptography

| File | Topic |
|------|-------|
| [01-01-crypto-vocabulary-and-goals.md](01-01-crypto-vocabulary-and-goals.md) | Plaintext, ciphertext, keys; what cryptography protects; symmetric vs asymmetric; Kerckhoffs's principle; key space and brute force |
| [01-02-classical-ciphers.md](01-02-classical-ciphers.md) | Substitution and Caesar ciphers, Vigenère, frequency analysis and Kasiski, Enigma, the Zimmermann telegram |
| [01-03-stream-ciphers-xor-otp.md](01-03-stream-ciphers-xor-otp.md) | XOR, stream ciphers, the one-time pad, why key reuse broke it (Project VENONA) |
| [01-04-block-ciphers-des-aes.md](01-04-block-ciphers-des-aes.md) | Confusion and diffusion, DES and 3DES, AES, modes of operation (ECB vs CBC vs GCM) |
| [01-05-rsa-public-key.md](01-05-rsa-public-key.md) | RSA key generation, encryption and signing with toy numbers, why textbook RSA needs padding, Diffie-Hellman and ECC, hybrid encryption |

### 02 · Hashing, Signatures & PKI

| File | Topic |
|------|-------|
| [02-01-hash-functions.md](02-01-hash-functions.md) | Preimage, second-preimage and collision resistance, the birthday bound, MD5/SHA-1/SHA-2/SHA-3, the SHAttered attack |
| [02-02-hmac-and-digital-signatures.md](02-02-hmac-and-digital-signatures.md) | MACs vs HMAC, hash-then-sign, what signatures prove (and don't) |
| [02-03-pki-certificates.md](02-03-pki-certificates.md) | X.509 certificates, CAs, chain of trust, validation, revocation |
| [02-04-pki-failures-and-tls.md](02-04-pki-failures-and-tls.md) | The DigiNotar breach, Heartbleed, the TLS handshake end to end |

### 03 · Authentication

| File | Topic |
|------|-------|
| [03-01-factors-and-password-storage.md](03-01-factors-and-password-storage.md) | Three factor categories, salted slow hashing (bcrypt, scrypt, Argon2) |
| [03-02-password-cracking-and-entropy.md](03-02-password-cracking-and-entropy.md) | The RockYou breach, cracking techniques, entropy and keyspace math, credential stuffing, account recovery |
| [03-03-multi-factor-authentication.md](03-03-multi-factor-authentication.md) | MFA methods weakest to strongest, how TOTP works, the FTX SIM swap, MFA fatigue, deploying MFA well |
| [03-04-oauth-oidc-passkeys-sessions.md](03-04-oauth-oidc-passkeys-sessions.md) | OAuth 2.0 vs OpenID Connect, SSO, passkeys, session cookies and hijacking |

### 04 · Threats & Attacks

| File | Topic |
|------|-------|
| [04-01-threat-landscape.md](04-01-threat-landscape.md) | Threat, vulnerability, risk; CIA triad; threat actors; the cyber kill chain |
| [04-02-malware-and-social-engineering.md](04-02-malware-and-social-engineering.md) | Malware at a glance, anatomy of a ransomware attack, social engineering, defending the human layer |
| [04-03-network-and-credential-attacks.md](04-03-network-and-credential-attacks.md) | MITM, spoofing, DoS/DDoS, password spraying and stuffing |
| [04-04-web-advanced-insider-threats.md](04-04-web-advanced-insider-threats.md) | Injection, SQL injection, XSS, zero-days and APTs, insider threats |

## Part II · Technical Controls

### 05 · Network Security

| File | Topic |
|------|-------|
| [05-01-networking-for-security.md](05-01-networking-for-security.md) | The TCP/IP model, ports to know, CIDR and subnetting for segmentation, the TCP handshake |
| [05-02-firewalls.md](05-02-firewalls.md) | Packet-filter, stateful, proxy, NGFW, WAF; rule order, implicit deny, misconfigurations |
| [05-03-cloud-security-and-vpns.md](05-03-cloud-security-and-vpns.md) | Cloud security groups, the Capital One breach, IPsec and TLS VPNs |
| [05-04-traffic-encryption-and-wifi.md](05-04-traffic-encryption-and-wifi.md) | TLS, HSTS and pinning, DNS spoofing and DNSSEC, network-layer MITM, WEP to WPA3 |
| [05-05-segmentation-and-monitoring.md](05-05-segmentation-and-monitoring.md) | Segmentation and VLANs, the Target breach, zero trust, 802.1X, IDS/IPS and SIEM, DDoS mitigation |

### 06 · Malware & Incident Response

| File | Topic |
|------|-------|
| [06-01-malware-types-and-behavior.md](06-01-malware-types-and-behavior.md) | Viruses, worms, trojans, ransomware, rootkits, spyware, fileless malware |
| [06-02-malware-entry-and-detection.md](06-02-malware-entry-and-detection.md) | Infection vectors, attack chain, signature vs behavioral detection, IOCs |
| [06-03-incident-response-process.md](06-03-incident-response-process.md) | Events vs incidents, the IR lifecycle, NIST SP 800-61r3, roles and communication |
| [06-04-ransomware-case-study.md](06-04-ransomware-case-study.md) | A ransomware incident walked from alert to lessons learned |

## Part III · Managing Information Security

### 07 · Governance & Risk

| File | Topic |
|------|-------|
| [07-01-security-governance.md](07-01-security-governance.md) | Governance vs management, board/CISO/data-owner/custodian roles |
| [07-02-risk-assessment.md](07-02-risk-assessment.md) | Assets, threats, vulnerabilities, likelihood × impact, risk matrices |
| [07-03-quantitative-risk.md](07-03-quantitative-risk.md) | AV, EF, SLE, ARO, ALE; cost-benefit of controls; ROSI |
| [07-04-risk-treatment.md](07-04-risk-treatment.md) | Avoid, transfer, mitigate, accept; residual risk; risk appetite and tolerance |
| [07-05-nist-csf-and-iso-27001.md](07-05-nist-csf-and-iso-27001.md) | NIST CSF 2.0's six Functions, ISO/IEC 27001 ISMS and Annex A |

### 08 · Security Policies

| File | Topic |
|------|-------|
| [08-01-policy-foundations.md](08-01-policy-foundations.md) | What a policy is; policy vs control; policy, standard, procedure, guideline |
| [08-02-policy-types.md](08-02-policy-types.md) | EISP, ISSP and SysSP; classifying policy statements |
| [08-03-writing-effective-policies.md](08-03-writing-effective-policies.md) | The seven components, bad vs improved policies, a quality checklist |
| [08-04-policy-lifecycle-and-ai-policy.md](08-04-policy-lifecycle-and-ai-policy.md) | The six-step lifecycle, a generative-AI use policy, a remote-work case |

### 09 · Access Control & Identity

| File | Topic |
|------|-------|
| [09-01-iaaa.md](09-01-iaaa.md) | Subject, object, action; identification, authentication, authorization, accountability |
| [09-02-access-control-principles.md](09-02-access-control-principles.md) | Least privilege, need-to-know, separation of duties, default deny, privilege creep |
| [09-03-access-control-models.md](09-03-access-control-models.md) | DAC, MAC, RBAC, ABAC, and how real systems combine them |
| [09-04-identity-lifecycle-and-privileged-access.md](09-04-identity-lifecycle-and-privileged-access.md) | Access matrix, joiner–mover–leaver, PAM, service accounts, the XYZ University case |

### 10 · Security Controls

| File | Topic |
|------|-------|
| [10-01-control-classification.md](10-01-control-classification.md) | Risk → control → evidence; administrative/technical/physical; preventive to compensating |
| [10-02-defense-in-depth-layers.md](10-02-defense-in-depth-layers.md) | Why single layers fail, the six layers, a phishing-to-theft walkthrough |
| [10-03-control-effectiveness-and-selection.md](10-03-control-effectiveness-and-selection.md) | Design vs operating effectiveness, ownership roles, risk-based selection, residual risk |
| [10-04-control-frameworks-and-planning.md](10-04-control-frameworks-and-planning.md) | CSF mapping, NIST SP 800-53 families, the GreenTech control register and briefing |
