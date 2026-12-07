# 🛠️ Projects

<div align="center" markdown>

![Information Security](../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/04_%C2%B7_Projects-12_hands--on_labs-3F6C8C?style=for-the-badge&labelColor=6B1E10" alt="Projects">

[Home](../index.md) &nbsp;|&nbsp; [Notes](../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../03-quiz/) &nbsp;|&nbsp; [Resources](../05-resources/README.md)

</div>

**12 projects** that turn the notes into working tools and real documents. Nine of them are programming or analysis labs; three are management deliverables (a tabletop exercise, a policy set, and the capstone).

- **Standard-library Python only.** Every script runs with a plain Python 3.10+ install: no `pip install`, no internet, no VMs.
- **Safe by design.** Every "attack" runs against data the project generates itself: a fake user table, a synthetic log with documentation-range IPs, your own toy keys.
- **Checked output.** Each README shows the real output of the script, so you know when your run is correct.

> [!TIP]
> Read the matching notes first, then **predict before you run**: write down what you expect the tool to find, and compare. The surprises are where the learning is.

---

## Project index

| # | Project | Modules | Type | What you build or produce |
|--:|---------|:-------:|------|---------------------------|
| 01 | [Classical Cipher Cracker](01-classical-cipher-cracker/README.md) | 01 | Python | Caesar brute force with frequency scoring; Vigenère broken with Kasiski and the index of coincidence |
| 02 | [Toy RSA & Signatures](02-toy-rsa-and-signatures/README.md) | 01–02 | Python | RSA key generation, encryption and hash-then-sign; determinism, malleability and factoring attacks |
| 03 | [File Integrity Monitor](03-file-integrity-monitor/README.md) | 02 | Python | SHA-256 baselines that detect modified, added and removed files, with an HMAC-protected manifest |
| 04 | [Password Storage Lab](04-password-storage-lab/README.md) | 03 | Python | crack an unsalted table, then measure PBKDF2 and scrypt slowing the same attack to hours |
| 05 | [TOTP Authenticator](05-totp-authenticator/README.md) | 03 | Python | HOTP/TOTP from the RFCs, verified against the official test vectors and a real phone app |
| 06 | [Firewall Rule Analyzer](06-firewall-rule-analyzer/README.md) | 05 | Python | find shadowed, redundant and risky rules; simulate packets; plan subnets |
| 07 | [Auth-Log Triage](07-auth-log-triage/README.md) | 03–06 | Python | detect brute force, spraying, stuffing and impossible travel; name the compromised accounts |
| 08 | [Ransomware Tabletop](08-ransomware-tabletop/README.md) | 06 | Group exercise | a facilitated incident with seven injects, and an after-action report |
| 09 | [Quantitative Risk Register](09-quantitative-risk-register/README.md) | 07 | Python + memo | SLE/ALE, control cost-benefit and ROSI, and a funding plan within a budget |
| 10 | [Access-Control Engine](10-access-control-engine/README.md) | 09 | Python | RBAC + ABAC decisions with explanations, SoD conflicts, and an access review |
| 11 | [Security Policy Suite](11-security-policy-suite/README.md) | 08 | Writing | an EISP, two ISSPs, a standard and a procedure for a fictional retailer |
| 12 | [Capstone: Security Program](12-capstone-security-program/README.md) | all | Capstone | risk register, framework-mapped control plan, policies, IR plan and an executive briefing |

## Recommended order

| When | Projects | Why |
|------|----------|-----|
| Alongside Modules 01–03 | 01 → 02 → 03 → 04 → 05 | cryptography first, then the hashing and authentication built on it |
| Alongside Modules 04–06 | 06 → 07 → 08 | network defense, then detection, then response |
| Alongside Modules 07–10 | 09 → 10 → 11 | risk, then access control, then policy |
| After Module 10 | 12 | brings everything together; you can start the assessment once you reach Module 07 |

## Running a project

```bash
cd 04-projects/05-totp-authenticator
python totp.py --selftest
```

On Windows, use `python` or `py` in PowerShell; every script sets UTF-8 output, so special characters print correctly in the console. Files a script writes (for example `output/` folders, `baseline.json`) are ignored by Git and are recreated on the next run.

---

<div align="center" markdown>

[← Quiz Hub](../03-quiz/) &nbsp;|&nbsp; [Home](../index.md) &nbsp;|&nbsp; [Resources →](../05-resources/README.md)

</div>
