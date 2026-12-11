# 🚨 Project 08: Ransomware Tabletop Exercise

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_08-Tabletop_Exercise-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 08">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Facilitated group exercise (no code) · **Module:** 06 Malware & Incident Response · **Difficulty:** ⭐⭐ · **Time:** 90 minutes plus a write-up

---

## 🎯 Objective

Run a **tabletop exercise**: a structured, discussion-based walkthrough of a ransomware incident at a fictional organization. Nobody touches a keyboard. The team talks through decisions as **injects** (new pieces of information) arrive, and then writes an **after-action report**. Tabletops are how real organizations test an incident-response plan before they need it.

## 📚 Background

- The NIST incident-response life cycle: **Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity** (SP 800-61 Rev. 2). Rev. 3 (2025) regroups the same work under the six CSF 2.0 Functions, but these four phases remain the easiest way to run a tabletop.
- Modern ransomware is usually **double extortion**: data is stolen *and* encrypted, so restoring from backup doesn't end the incident.
- Good tabletops test *decisions and communication*, not technical skill: who decides, who is told, what evidence is kept, and what is said publicly.

Read first: [06-03 Incident Response Process](../../01-notes/06-03-incident-response-process.md) and [06-04 Ransomware Case Study](../../01-notes/06-04-ransomware-case-study.md).

---

## 🏥 Scenario: Harborview Family Clinic (fictional)

| Fact | Detail |
|------|--------|
| Size | 3 clinic sites, 140 staff, about 38,000 patient records |
| IT | a 4-person IT team; Windows domain; an electronic health record (EHR) system hosted on-premises; Microsoft 365 email |
| Backups | nightly backups to a NAS on the same network; a weekly copy to cloud storage (last restore test: 14 months ago) |
| Security | antivirus on endpoints; MFA on email only; no 24/7 monitoring; a written IR plan last updated three years ago |
| Obligations | patient-privacy law (for example HIPAA in the US) and a cyber-insurance policy that requires notice within 72 hours |

## 👥 Roles

Assign one per participant (combine roles in small groups):

| Role | Owns |
|------|------|
| **Facilitator** | reads injects, keeps time, asks probing questions; does not solve the problem |
| **Incident Commander** (IT Director) | overall decisions and priorities |
| **IT / Security Lead** | technical analysis, containment, recovery |
| **Clinical Operations** | patient safety and downtime procedures |
| **Legal & Compliance** | breach notification, law enforcement, regulators, insurance |
| **Communications** | staff, patients, media |
| **Executive** (Clinic Director) | business decisions, including whether to engage on ransom |
| **Scribe** | records decisions, owners and open questions with timestamps |

## ⏱️ Inject timeline

The facilitator reveals one inject at a time. Spend about 10 minutes on each before moving on.

| # | Time | Inject | Questions to discuss |
|---|------|--------|----------------------|
| 1 | Mon 07:40 | Front-desk staff at Site 2 can't open the EHR. Several PCs show files renamed with a `.lck` extension and a text file `READ_ME_NOW.txt` on the desktop. | Who is called first? Is this an incident yet? What do you do *right now* with the affected PCs, and what must you **not** do? |
| 2 | Mon 08:15 | The ransom note claims 400 GB of data was stolen and demands payment within 72 hours, or patient records will be published. The EHR server is encrypted. | What is the clinical impact and the downtime procedure? Who must be notified, and by when? Does the 72-hour insurance clock start now? |
| 3 | Mon 09:30 | The nightly NAS backups are **also encrypted**. The weekly cloud copy is from 6 days ago and has never been restored. | What is your recovery plan and timeline? What data will be lost? How do you make sure you're not restoring the attacker's foothold? |
| 4 | Mon 11:00 | Firewall logs show large outbound transfers to an unfamiliar cloud-storage address over the past weekend. A staff member admits to clicking a "shared invoice" link in an email last Thursday. | What does this tell you about the timeline and the root cause? What evidence must be preserved? Is this now a reportable breach? |
| 5 | Mon 14:00 | A local reporter calls asking about "a cyberattack at Harborview". Staff are posting on social media. | Who speaks? What do you say, and what do you avoid saying? What do you tell staff? |
| 6 | Tue 10:00 | The attackers publish a sample of 50 patient records on their leak site and lower the price. The board asks: "Should we just pay?" | Lay out the arguments for and against paying (legal, sanctions, no guarantee of deletion, funding crime, insurance terms). Who decides? |
| 7 | Day 10 | Systems are restored. | What goes in the post-incident review? Which three improvements would have changed this outcome most? |

**Facilitator notes:** probe for things that are commonly missed: **out-of-band communication** (if email is down or compromised, how does the team talk?), **evidence preservation** before wiping machines, **credential resets** (assume the attacker has domain credentials), **checking backups for malware** before restoring, and **notifying law enforcement**.

---

## 📦 Deliverables

1. **Scribe log:** decisions, owners and times for each inject.
2. **After-action report** using [after-action-template.md](after-action-template.md): what went well, gaps, root cause, and a prioritized improvement plan with owners and dates.
3. **Individual reflection** (half a page): the hardest decision your role faced and what information you wished you had.

## 📋 Rubric (100 points)

| Criterion | Points | What earns full marks |
|-----------|-------:|-----------------------|
| Life-cycle coverage | 20 | every phase from detection to lessons learned is addressed, in a sensible order |
| Containment and evidence | 20 | isolation without destroying evidence; credential resets; scope determined before recovery |
| Recovery realism | 15 | recovery point and time are stated honestly; backups are verified clean before restore |
| Legal, regulatory and insurance | 15 | notification triggers, deadlines and the ransom decision are reasoned, not guessed |
| Communication | 15 | out-of-band channel, consistent internal and external messages, a clear single spokesperson |
| Improvement plan | 15 | specific, prioritized, owned and dated; tied to root causes (for example immutable backups, MFA everywhere, EDR, phishing training, plan updates) |

## ✅ Checkpoints

- [ ] Every role spoke during at least two injects
- [ ] The scribe log has an owner for every decision
- [ ] The after-action report names a root cause and at least five dated improvements

## 🚀 Extensions

- Re-run the exercise with one change, for example "backups were immutable and tested monthly", and compare the outcome.
- Map each improvement to a NIST CSF function (Govern, Identify, Protect, Detect, Respond, Recover).
- Write a one-page **downtime procedure** for the clinic front desk.

---

<div align="center" markdown>

[← Previous: 07 · Auth-Log Triage](../07-auth-log-triage/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 09 · Quantitative Risk Register →](../09-quantitative-risk-register/README.md)

</div>
