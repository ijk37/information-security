---
hide:
  - navigation
---

# Information Security

A complete, general-purpose **information security** course that runs from **ciphers to controls**. It starts with how cryptography, hashing, PKI, and authentication actually work, moves through the threats and the technical defenses (firewalls, VPNs, segmentation, incident response), and finishes with how an organization **manages** security: governance, risk, policy, access control, and defense in depth. Every module comes with worked numbers, real breach case studies, exercises with full solutions, and a quiz, and twelve hands-on projects (nine in plain Python) put the ideas to work.

It's built to be used in more than one way: on your own, as a full course or a few modules within one, for team training, or as a refresher and reference. No prior security background is assumed; some networking basics and a little Python help with the projects.

<div class="isec-hero-grid" markdown>

[:octicons-book-16: Notes](01-notes/README.md){ .isec-card .isec-card-notes }

[:octicons-pencil-16: Exercises](02-exercises/README.md){ .isec-card .isec-card-exercises }

[:octicons-checklist-16: Quiz Hub](03-quiz/index.html){ .isec-card .isec-card-quiz }

[:octicons-tools-16: Projects](04-projects/README.md){ .isec-card .isec-card-projects }

[:octicons-archive-16: Resources](05-resources/README.md){ .isec-card .isec-card-resources }

</div>

## Learning Flow

1. Read the module notes: the concept, how it works, and a real case.
2. Work through the matching exercise set (every question has a full solution).
3. Test yourself in the Quiz Hub; each attempt draws a fresh random set.
4. Build the module's project to see the idea run end to end.

## Ways to Use It

| If you're... | Try this |
| --- | --- |
| **Learning on your own** | Follow the modules in order and use the learning flow above; the projects show you the expected output, so you can check your own work. |
| **Teaching a course** | Use the 10 modules as the term plan, the exercise sets as practice or homework, the mixed quizzes as reviews, and the projects (several with rubrics) as assignments. Modules also stand alone, so you can lift just the ones you need. |
| **Training a team** | Pick the modules that match the audience: 03 Authentication and 04 Threats for all staff, 06 Incident Response with the ransomware tabletop for responders, 07–08 for managers and policy owners. |
| **Refreshing or reviewing** | Read each note's Quick Reference table, then take the module quizzes or the comprehensive review quiz to find the gaps. |

## Ways to Use It

| If you're... | Try this |
| --- | --- |
| **Learning on your own** | Follow the modules in order and use the learning flow above; the projects show you the expected output, so you can check your own work. |
| **Teaching a course** | Use the 10 modules as the term plan, the exercise sets as practice or homework, the mixed quizzes as reviews, and the projects (several with rubrics) as assignments. Modules also stand alone, so you can lift just the ones you need. |
| **Training a team** | Pick the modules that match the audience: 03 Authentication and 04 Threats for all staff, 06 Incident Response with the ransomware tabletop for responders, 07–08 for managers and policy owners. |
| **Refreshing or reviewing** | Read each note's Quick Reference table, then take the module quizzes or the comprehensive review quiz to find the gaps. |

## Modules

| # | Part | Module | Covers | Start |
| --- | --- | --- | --- | --- |
| 01 | <span class="isec-part isec-part-fund">Fundamentals</span> | **Cryptography** | Kerckhoffs, classical ciphers, XOR and the OTP, DES and AES, RSA | [Crypto Vocabulary](01-notes/01-01-crypto-vocabulary-and-goals.md) |
| 02 | <span class="isec-part isec-part-fund">Fundamentals</span> | **Hashing, Signatures & PKI** | Hash properties, HMAC, signatures, certificates, TLS | [Hash Functions](01-notes/02-01-hash-functions.md) |
| 03 | <span class="isec-part isec-part-fund">Fundamentals</span> | **Authentication** | Factors, salted slow hashing, entropy, MFA and TOTP, OAuth/OIDC, passkeys | [Factors & Storage](01-notes/03-01-factors-and-password-storage.md) |
| 04 | <span class="isec-part isec-part-fund">Fundamentals</span> | **Threats & Attacks** | CIA, threat actors, kill chain, social engineering, MITM, DDoS, SQLi, XSS, insiders | [Threat Landscape](01-notes/04-01-threat-landscape.md) |
| 05 | <span class="isec-part isec-part-tech">Technical</span> | **Network Security** | Ports and subnets, firewalls, cloud security groups, VPNs, WPA3, zero trust | [Networking for Security](01-notes/05-01-networking-for-security.md) |
| 06 | <span class="isec-part isec-part-tech">Technical</span> | **Malware & Incident Response** | Malware behavior, detection, NIST IR lifecycle, a ransomware case | [Malware Types](01-notes/06-01-malware-types-and-behavior.md) |
| 07 | <span class="isec-part isec-part-mgmt">Management</span> | **Governance & Risk** | Roles, risk assessment, SLE/ARO/ALE, treatment, NIST CSF 2.0, ISO 27001 | [Security Governance](01-notes/07-01-security-governance.md) |
| 08 | <span class="isec-part isec-part-mgmt">Management</span> | **Security Policies** | Policy hierarchy, EISP/ISSP/SysSP, writing policy, lifecycle, AI-use policy | [Policy Foundations](01-notes/08-01-policy-foundations.md) |
| 09 | <span class="isec-part isec-part-mgmt">Management</span> | **Access Control & Identity** | IAAA, least privilege, SoD, DAC/MAC/RBAC/ABAC, joiner–mover–leaver, PAM | [IAAA](01-notes/09-01-iaaa.md) |
| 10 | <span class="isec-part isec-part-mgmt">Management</span> | **Security Controls** | Control types, defense in depth, effectiveness, NIST SP 800-53, control plans | [Classifying Controls](01-notes/10-01-control-classification.md) |

## Twelve Hands-On Projects

| # | Project | Module | You build |
| --- | --- | --- | --- |
| 01 | [Classical Cipher Cracker](04-projects/01-classical-cipher-cracker/README.md) | 01 | Caesar brute force, Vigenère, Kasiski key-length recovery |
| 02 | [Toy RSA & Signatures](04-projects/02-toy-rsa-and-signatures/README.md) | 01–02 | Key generation, encrypt/decrypt, hash-then-sign, verify |
| 03 | [File Integrity Monitor](04-projects/03-file-integrity-monitor/README.md) | 02 | SHA-256 baseline with an HMAC-protected manifest |
| 04 | [Password Storage Lab](04-projects/04-password-storage-lab/README.md) | 03 | Fast vs slow hashes, salting, a dictionary attack, entropy |
| 05 | [TOTP Authenticator](04-projects/05-totp-authenticator/README.md) | 03 | RFC 6238 codes, checked against the official test vectors |
| 06 | [Firewall Rule Analyzer](04-projects/06-firewall-rule-analyzer/README.md) | 05 | First-match evaluation, shadowed and risky rules |
| 07 | [Auth-Log Triage](04-projects/07-auth-log-triage/README.md) | 03–06 | Detect brute force, spraying, stuffing, impossible travel |
| 08 | [Ransomware Tabletop](04-projects/08-ransomware-tabletop/README.md) | 06 | A facilitated incident-response exercise with injects |
| 09 | [Quantitative Risk Register](04-projects/09-quantitative-risk-register/README.md) | 07 | SLE/ALE, control cost-benefit, ROSI ranking |
| 10 | [Access-Control Engine](04-projects/10-access-control-engine/README.md) | 09 | RBAC + ABAC decisions, SoD conflicts, leaver review |
| 11 | [Security Policy Suite](04-projects/11-security-policy-suite/README.md) | 08 | EISP, two ISSPs, a standard, and a procedure |
| 12 | [Capstone: Security Program](04-projects/12-capstone-security-program/README.md) | all | Risk register, control plan, and executive briefing |

## Quick Links

- [All 43 notes](01-notes/README.md)
- [All 10 exercise sets](02-exercises/README.md)
- [Interactive quizzes](03-quiz/index.html)
- [12 hands-on projects](04-projects/README.md)
- [Course resources](05-resources/README.md)

---

Companion course: **[Network Security](https://ijk37.com/network-security/)** · More in the **[Cyber Security hub](https://ijk37.com/cyber-security/)**
