# 🏛️ Project 12: Capstone, Build a Security Program

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_12-Capstone-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 12">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Team or individual capstone (analysis and writing; optional scripts) · **Modules:** all, especially 07–10 · **Difficulty:** ⭐⭐⭐⭐ · **Time:** 3–4 weeks

---

## 🎯 Objective

Act as the first security lead hired by a small organization with no formal security program. Assess where it stands, decide what matters most, and deliver a **12-month security program**: a risk register, a control plan mapped to recognized frameworks, a core policy set, an incident-response plan, and a 10-minute **executive briefing** that asks for a budget.

This is the course in one project: cryptography and authentication become *controls*, threats become *risks*, and governance turns both into a plan someone will fund.

## 🏔️ Organization: Pinecrest Outfitters (fictional)

The same company as [Project 11](../11-security-policy-suite/README.md), now with more detail:

| Area | Current state |
|------|---------------|
| Business | outdoor-gear retailer; 2 stores, an online shop (40% of revenue), a warehouse; annual revenue about $14M |
| People | 85 staff (a third seasonal); a 3-person IT team with no dedicated security role |
| Identity | Microsoft 365; MFA for IT staff only; shared logins on store PCs; leavers' accounts removed "when someone remembers" |
| Endpoints | 60 Windows laptops and PCs with built-in antivirus; no disk encryption on laptops; patching is manual |
| Network | one flat network per store; guest Wi-Fi shares the store network; card terminals on the same network |
| Applications | hosted e-commerce platform; an on-premises inventory server (Windows Server 2016, whose extended support ends in January 2027) reachable over RDP from the internet "for the vendor" |
| Data | about 120,000 customer records; card payments in stores and online (**PCI DSS** applies) |
| Backups | nightly to a USB drive in the server room; never restore-tested |
| Incidents last year | two phishing-led mailbox takeovers; a lost unencrypted laptop; a week-long outage of the inventory server |
| Budget | leadership will consider up to **$120,000 in year one** if the case is convincing |

You may use a real organization you know instead, **anonymized**. (If you're doing this for a class, check with your instructor first.)

## 🧩 Milestones

| Week | Milestone | Deliverable |
|-----:|-----------|-------------|
| 1 | **Assessment** | asset inventory (top 15 assets), data-flow sketch, current-state profile against the six NIST CSF 2.0 functions (Govern, Identify, Protect, Detect, Respond, Recover) with a maturity score of 0–4 for each |
| 2 | **Risk register** | 10–12 risks with qualitative scores *and* SLE/ALE for the top five; treatment decision for each (mitigate, transfer, accept, avoid). [Project 09's script](../09-quantitative-risk-register/README.md) can do the arithmetic |
| 3 | **Control plan and policies** | 12–20 controls, each mapped to a risk, a CSF subcategory and a NIST SP 800-53 family; classified by type (administrative, technical, physical) and function (preventive, detective, corrective); costed and scheduled in quarters. Plus an EISP and two ISSPs (reuse and improve Project 11) |
| 4 | **IR plan and briefing** | a 3–5 page incident-response plan with a ransomware playbook (use [Project 08](../08-ransomware-tabletop/README.md)); a 10-minute executive briefing with at most 8 slides; a one-page executive summary |

Use [capstone-template.md](capstone-template.md) for the written report.

## 💡 Hints

- **Quick wins first:** MFA for everyone, removing internet-exposed RDP, separate networks for card terminals and guest Wi-Fi, laptop encryption, tested offline backups. Several cost little and remove a lot of risk.
- **Don't buy a tool for every problem.** Process controls (offboarding checklist, change approval, access reviews) are cheap and auditable.
- **Speak the executive's language:** money, downtime, customers, legal exposure. Translate "EDR" into "we find an attacker in hours instead of weeks."
- **Show residual risk.** After your plan, what risk remains and who accepts it?

## 📋 Rubric (100 points)

| Criterion | Points | What earns full marks |
|-----------|-------:|-----------------------|
| Assessment | 10 | evidence-based current-state profile; assets and data flows identified |
| Risk register | 20 | realistic risks tied to the organization; justified estimates; correct SLE/ALE; clear treatment decisions |
| Control plan | 25 | every control traces to a risk and a framework reference; good defense-in-depth mix; costed and phased; fits the budget |
| Policies | 15 | correct document types; enforceable statements; fit to the organization |
| Incident-response plan | 15 | roles, escalation, communication, evidence handling, recovery; a usable ransomware playbook |
| Executive briefing | 15 | clear ask, business language, risk reduction shown in money, residual risk stated, answers questions confidently |

## ✅ Checkpoints

- [ ] Every control in the plan traces to at least one risk in the register
- [ ] The year-one plan costs no more than $120,000, or you justify asking for more
- [ ] Card data is addressed specifically (segmentation, PCI DSS scope reduction)
- [ ] The briefing ends with a decision you want from leadership

## 📦 Deliverables

1. The written report (following the template), 15–25 pages including appendices.
2. The risk register as a spreadsheet or CSV.
3. The briefing slides and a one-page executive summary.
4. *(Optional)* any scripts you wrote, for example a Monte Carlo loss model or a control-coverage checker.

---

<div align="center" markdown>

[← Previous: 11 · Security Policy Suite](../11-security-policy-suite/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Resources →](../../05-resources/README.md)

</div>
