# 🔐 Information Security

<div align="center">

![Information Security](assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

[![Notes](https://img.shields.io/badge/%F0%9F%93%98_Notes-43_lessons-A8321C?style=for-the-badge&labelColor=6B1E10)](https://ijk37.com/information-security/01-notes/)
[![Exercises](https://img.shields.io/badge/%E2%9C%8F%EF%B8%8F_Exercises-10_sets-3F6C8C?style=for-the-badge&labelColor=6B1E10)](https://ijk37.com/information-security/02-exercises/)
[![Quizzes](https://img.shields.io/badge/%F0%9F%A7%AA_Quizzes-10_modules-A8321C?style=for-the-badge&labelColor=6B1E10)](https://ijk37.com/information-security/03-quiz/)
[![Projects](https://img.shields.io/badge/%F0%9F%9B%A0%EF%B8%8F_Projects-12_labs-A8321C?style=for-the-badge&labelColor=6B1E10)](https://ijk37.com/information-security/04-projects/)

[![Python](https://img.shields.io/badge/Python-standard_library_only-3F6C8C?style=flat-square&labelColor=6B1E10)](#)
[![NIST CSF](https://img.shields.io/badge/NIST_CSF-2.0-3F6C8C?style=flat-square&labelColor=6B1E10)](#)
[![ISO 27001](https://img.shields.io/badge/ISO%2FIEC-27001%3A2022-3F6C8C?style=flat-square&labelColor=6B1E10)](#)

</div>

A complete, general-purpose **information security** course organized into **notes, exercises, quizzes, and projects**, built for self-study, classroom teaching, team training, or a refresher. It runs from the technical foundations (cryptography, hashing and PKI, authentication, threats, network defenses, malware and incident response) to the management of security: governance, risk, policy, access control, and security controls. Browsable here on GitHub, and published as a polished site at **[ijk37.com/information-security](https://ijk37.com/information-security/)**.

> [!TIP]
> Every project runs on the **Python standard library alone**: no `pip install` needed to run the labs.

---

## Explore

| Section | What's inside |
|---------|---------------|
| 📘 [**Notes**](01-notes/README.md) | 43 lessons across 10 modules, each with a Quick Reference table, Common Mistakes, and real breach case studies |
| ✏️ [**Exercises**](02-exercises/README.md) | 10 practice sets mirroring the modules, every question with a full worked solution |
| 🧪 [**Quiz Hub**](03-quiz/) | Interactive multiple-choice quizzes for every module, plus 3 cumulative mixed quizzes |
| 🛠️ [**Projects**](04-projects/README.md) | 12 hands-on labs: cipher cracking, toy RSA, integrity monitoring, TOTP, log triage, risk registers, access engines, policy writing |
| 📦 [**Resources**](05-resources/README.md) | Standards, frameworks, a companion textbook, and tools |

---

## Repository Structure

```
information-security/
├── 01-notes/          — 43 topic notes (Markdown), one file per concept
├── 02-exercises/      — 10 practice sets with full solutions, one per module
├── 03-quiz/           — Static interactive quiz app (HTML + JS, no server)
├── 04-projects/       — 12 standalone labs (Python standard library + written deliverables)
└── 05-resources/      — References; original course files stay local and untracked
```

---

## Modules

| # | Part | Module | Focus |
|---|------|--------|-------|
| 01 | Fundamentals | **Cryptography** | Kerckhoffs's principle, classical ciphers, XOR and the one-time pad, DES and AES, modes of operation, RSA, hybrid encryption |
| 02 | Fundamentals | **Hashing, Signatures & PKI** | Hash properties, birthday bound, HMAC, digital signatures, X.509, chain of trust, revocation, DigiNotar, Heartbleed, TLS 1.3 |
| 03 | Fundamentals | **Authentication** | Factor categories, salted slow hashing, cracking and entropy, credential stuffing, MFA and TOTP, OAuth, OIDC, passkeys, sessions |
| 04 | Fundamentals | **Threats & Attacks** | CIA triad, threat actors, kill chain, malware, social engineering, MITM, DDoS, SQL injection, XSS, APTs, insiders |
| 05 | Technical | **Network Security** | TCP/IP and ports, subnetting, firewall types and rules, cloud security groups, VPNs, TLS/HSTS/DNSSEC, Wi-Fi, segmentation, zero trust |
| 06 | Technical | **Malware & Incident Response** | Malware types and behavior, attack chain, detection approaches, NIST SP 800-61, a ransomware case from alert to lessons learned |
| 07 | Management | **Governance & Risk** | Governance roles, risk assessment, SLE/ARO/ALE, risk treatment and appetite, NIST CSF 2.0, ISO/IEC 27001 |
| 08 | Management | **Security Policies** | Policy, standard, procedure, guideline; EISP/ISSP/SysSP; writing effective policy; the lifecycle; a generative-AI use policy |
| 09 | Management | **Access Control & Identity** | Identification to accountability, least privilege, separation of duties, DAC/MAC/RBAC/ABAC, access matrix, joiner–mover–leaver, PAM |
| 10 | Management | **Security Controls** | Control nature and function, defense in depth, design vs operating effectiveness, control selection, NIST SP 800-53, control plans |

---

## How to Use

1. **Read a notes file** in [`01-notes/`](01-notes/README.md): concept, how it works, a real case, then the Quick Reference.
2. **Open the matching exercise set** in [`02-exercises/`](02-exercises/README.md): attempt each question before reading the solution.
3. **Test yourself** in the [Quiz Hub](03-quiz/): a fresh random set each attempt.
4. **Build a project** in [`04-projects/`](04-projects/README.md): each lab has a brief, checkpoints, and a working reference script.

### Run a project

```bash
cd 04-projects/05-totp-authenticator
python totp.py --selftest
```

### Build the site locally

```bash
pip install -r requirements.txt
python tools/finalize.py
python -m mkdocs serve
```

---

## Live Site

This repository is published with **Material for MkDocs** and deployed to GitHub Pages at **[ijk37.com/information-security](https://ijk37.com/information-security/)**. The same Markdown files render both on GitHub and on the site. See [`assets/site_design.md`](assets/site_design.md) for how the dual repo-and-site setup works.

> Built with 🧱🔷: ember red `#A8321C` and steel blue `#3F6C8C`.
