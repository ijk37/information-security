# ✏️ Exercises

<div align="center" markdown>

![Information Security](../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/02_%C2%B7_Exercises-10_sets_%C2%B7_full_solutions-3F6C8C?style=for-the-badge&labelColor=6B1E10" alt="Exercises">

[Home](../index.md) &nbsp;|&nbsp; [Notes](../01-notes/README.md) &nbsp;|&nbsp; [Quiz Hub](../03-quiz/) &nbsp;|&nbsp; [Projects](../04-projects/README.md) &nbsp;|&nbsp; [Resources](../05-resources/README.md)

</div>

**10 practice sets**, one per module, each with 7–9 questions and a **complete worked solution**. Every set mixes:

- **Computation:** keyspaces, RSA with toy numbers, subnetting, SLE/ALE, cost-benefit; every number checked
- **Classification:** factor types, attack types, policy levels, access models, control nature and function
- **Analysis:** firewall rule sets, access matrices, certificate chains, phishing emails
- **Management writing:** risk statements, policy statements, control registers, executive briefings

> [!TIP]
> **Attempt each question before reading the solution.** The solutions explain *why* as well as *what*, including the common traps, so they're worth reading even after you get the answer right.

---

## Part I · Security Fundamentals

| Set | Focus |
|-----|-------|
| [01 · Cryptography](01-cryptography-exe.md) | Vocabulary, Caesar and Vigenère by hand, XOR and pad reuse, DES vs AES brute force, ECB, RSA with p = 7 and q = 13, hybrid encryption |
| [02 · Hashing, Signatures & PKI](02-hashing-signatures-pki-exe.md) | Hash properties, avalanche, the birthday bound, hash vs HMAC vs signature, length extension, chain validation, DigiNotar and Heartbleed, TLS 1.3 |
| [03 · Authentication](03-authentication-exe.md) | Factor types, what counts as MFA, keyspace and entropy, passphrases, salted slow hashing, naming credential attacks, TOTP, OAuth vs OIDC, cookie flags |
| [04 · Threats & Attacks](04-threats-and-attacks-exe.md) | Threat vs vulnerability vs risk, CIA mapping, threat actors, the kill chain, spotting phishing, SQL injection, XSS, amplification DDoS, insiders |

## Part II · Technical Controls

| Set | Focus |
|-----|-------|
| [05 · Network Security](05-network-security-exe.md) | Ports, subnetting for segmentation, first-match firewall evaluation and shadowed rules, stateful filtering, cloud security groups, VPNs, WPA3 and HSTS, zone design |
| [06 · Malware & Incident Response](06-malware-incident-response-exe.md) | Classifying malware, event vs alert vs incident, detection approaches, IOCs and the Pyramid of Pain, IR ordering, evidence-aware containment, the ransom decision, 3-2-1 backups |

## Part III · Managing Information Security

| Set | Focus |
|-----|-------|
| [07 · Governance & Risk](07-governance-risk-exe.md) | Owners vs custodians, governance vs management, risk statements, qualitative scoring, SLE/ARO/ALE, control cost-benefit and ROSI, treatment options, CSF and ISO 27001 |
| [08 · Security Policies](08-security-policies-exe.md) | Policy vs standard vs procedure vs guideline, EISP/ISSP/SysSP, rewriting weak policies, missing components, exception requests, the lifecycle, an AI-use policy |
| [09 · Access Control & Identity](09-access-control-exe.md) | The four As, principle violations, DAC/MAC/RBAC/ABAC, Bell–LaPadula, access-matrix review, evaluating ABAC rules, joiner–mover–leaver, privileged access |
| [10 · Security Controls](10-security-controls-exe.md) | Nature and function classification, compensating controls, defense in depth, design vs operating effectiveness, control registers, budget prioritization, 800-53 families, the executive briefing |
