# 📜 Project 11: Security Policy Suite

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_11-Writing_Project-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 11">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Writing project (no code) · **Module:** 08 Security Policies · **Difficulty:** ⭐⭐ · **Time:** 4–6 hours

---

## 🎯 Objective

Write a small but complete **policy set** for a fictional company: one **Enterprise Information Security Policy (EISP)**, two **Issue-Specific Security Policies (ISSPs)**, one **standard**, and one **procedure**. The aim is to practice the policy hierarchy: *why* (policy) → *what exactly* (standard) → *how, step by step* (procedure), and to write statements that are clear, enforceable and auditable.

## 📚 Background

| Document | Answers | Example statement |
|----------|---------|-------------------|
| **EISP** | why security matters here, who is responsible, and the authority behind it | "Every employee is responsible for protecting company and customer information." |
| **ISSP** | the rules for one topic or technology | "Company data may only be entered into AI tools approved by IT." |
| **Standard** | measurable, mandatory specifics | "Passwords are at least 14 characters; MFA is required for all remote access." |
| **Procedure** | step-by-step instructions | "1. Open the identity portal. 2. Select *Reset MFA*. 3. ..." |
| Guideline | recommended (not mandatory) practice | "Consider using a password manager." |

Good policy statements use **"must / must not"** for requirements, name an **owner**, can be **checked** by an auditor, and say what happens on **non-compliance** and how **exceptions** are approved.

Read first: [08-02 Policy Types](../../01-notes/08-02-policy-types.md), [08-03 Writing Effective Policies](../../01-notes/08-03-writing-effective-policies.md) and [08-04 Policy Lifecycle & AI Policy](../../01-notes/08-04-policy-lifecycle-and-ai-policy.md).

---

## 🏔️ Organization: Pinecrest Outfitters (fictional)

| Fact | Detail |
|------|--------|
| Business | outdoor-gear retailer: 2 stores, an online shop, and a small warehouse |
| People | 85 employees, about a third seasonal or part-time; a 3-person IT team |
| Technology | Microsoft 365, a hosted e-commerce platform, card terminals in stores, handheld scanners in the warehouse, staff phones used for email |
| Data | customer names, addresses and order history; card payments (so **PCI DSS** applies); employee HR and payroll records |
| Current state | no written security policies; shared logins on store PCs; staff have started pasting customer emails into public AI chatbots to draft replies |

You may instead use an organization you know well, **anonymized**. (If you're doing this for a class, check with your instructor first.)

## 🧩 Tasks

Write each document with [policy-template.md](policy-template.md) (adapt the sections for the standard and procedure).

| # | Document | Length | Must cover |
|--:|----------|--------|------------|
| 1 | **EISP** | 1–2 pages | purpose, scope, security roles (owner, IT, managers, all staff), authority and sponsor, compliance, review cycle |
| 2 | **ISSP: Acceptable Use** | 1–2 pages | company devices and accounts, personal use, shared logins, BYOD phones, monitoring notice, prohibited activities |
| 3 | **ISSP: Generative AI Use** | 1–2 pages | approved tools, data that must never be entered, human review of output, disclosure, accountability. See the worked example: [example-ai-use-policy.md](example-ai-use-policy.md) |
| 4 | **Standard: Password & MFA** | 1 page | measurable requirements aligned with NIST SP 800-63B (length, screening against breached passwords, no forced periodic changes without cause, MFA scope, lockout) |
| 5 | **Procedure: Onboarding & Offboarding Access** | 1 page | numbered steps for granting access on day one and removing it on the last day (same day for terminations), with who does each step and how it is recorded |

Then write a one-page **policy map**: a table showing how each document links to the others and to at least three risks from the organization description.

## 📋 Rubric (100 points)

| Criterion | Points | What earns full marks |
|-----------|-------:|-----------------------|
| Correct document types | 15 | each document does its own job: no step-by-step detail in the EISP, no vague goals in the standard |
| Clear, enforceable statements | 25 | "must / must not", specific, testable; no "should try to" for requirements |
| Fit to the organization | 15 | addresses Pinecrest's real issues (shared logins, seasonal staff, card data, AI use) |
| Roles, compliance and exceptions | 15 | every document names an owner, consequences, and an exception process |
| Standard and procedure quality | 15 | the standard is measurable; the procedure could be followed by a new IT hire |
| Lifecycle and the policy map | 15 | version, approval, review date; the map links documents to risks |

## ✅ Checkpoints

- [ ] Every requirement uses "must" or "must not" and could be checked by an auditor
- [ ] Each document has an owner, an effective date and a review date
- [ ] The AI policy says exactly which data may never be entered into AI tools
- [ ] The offboarding procedure removes access on the last day and records who did it

## 📦 Deliverables

Five documents plus the policy map, as Markdown or PDF.

## 🚀 Extensions

- Write a 10-question **acknowledgment quiz** that staff take after reading the Acceptable Use ISSP.
- Map each policy statement to a NIST SP 800-53 control family or an ISO/IEC 27001 Annex A control.
- Write a short **exception request form** and one filled-in example.

---

<div align="center" markdown>

[← Previous: 10 · Access-Control Engine](../10-access-control-engine/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 12 · Capstone: Security Program →](../12-capstone-security-program/README.md)

</div>
