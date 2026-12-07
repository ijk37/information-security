# 07-02: Risk Concepts & Qualitative Assessment

Risk management answers three questions: **what can go wrong, how serious is it, and what should we do about it?** This lesson covers the vocabulary, how to write a proper risk statement, the assessment process, and the qualitative method most organizations use to prioritize.

---

## Core Risk Concepts

| Concept | Definition | Examples |
|---------|------------|----------|
| **Asset** | Something of value to the organization | Data, systems, people, facilities, reputation, intellectual property, business processes |
| **Threat** | A potential **cause** of harm | Ransomware, fire, insider misuse, human error, theft, power outage, supplier failure |
| **Vulnerability** | A **weakness** that can be exploited or that increases likelihood or impact | Missing patches, weak passwords, poor training, single points of failure |
| **Impact** | The **consequence** if an adverse event occurs | Financial loss, downtime, legal liability, safety consequences, reputational damage |
| **Risk** | The potential for loss or harm when a threat exploits a vulnerability and affects an asset or objective | — |

> **Threat vs. vulnerability:** a **threat** is something that **can cause harm**; a **vulnerability** is a **weakness** that makes harm easier or more damaging. A hurricane is a threat; a data center with no backup power is a vulnerability.

### A conceptual risk model

```text
RISK ≈ THREAT × VULNERABILITY × IMPACT
```

This is **not** a universal accounting formula. It's a way to remember that risk rises when the threat is more likely or capable, the organization has serious weaknesses, or the consequence would be severe. If any one component is very low, overall risk may be low too. Formal frameworks usually express risk as **likelihood × impact**.

---

## Writing a Good Risk Statement

**Scenario:**

| Element | Detail |
|---------|--------|
| Asset | Employee payroll database |
| Threat | An attacker steals an HR employee's credentials through phishing |
| Vulnerability | No MFA; limited phishing training |
| Impact | Salary and Social Security data exposed; payroll operations disrupted |

**Risk statement:**

> "There is a risk that **stolen HR credentials** could allow **unauthorized access to payroll data**, causing **privacy, financial, and operational harm**."

A good risk statement connects **cause → event → asset → consequence**. "We don't have MFA" is **not** a risk; it's a vulnerability or control gap. Statements written as missing controls jump straight to a solution and hide the business consequence that management needs to weigh.

A useful template:

```text
"Because of <vulnerability>, <threat> could <event>, resulting in <business impact>."
```

---

## The Risk Assessment Process

```text
1. Identify important assets and business processes
2. Identify relevant threats and vulnerabilities
3. Estimate LIKELIHOOD     ── how likely is the scenario?
4. Estimate IMPACT         ── how serious if it happens?
5. Determine risk level and PRIORITIZE
6. Select a TREATMENT option and controls
7. Evaluate RESIDUAL risk after controls
8. MONITOR and REASSESS ──────────────────────────► back to 1
```

Risk management is a **cycle**. New systems, vendors, regulations, and threats change risk, so a **risk register** must never be created once and forgotten.

### The risk register

| ID | Risk statement | Asset | L | I | Score | Owner | Treatment | Residual | Review date |
|----|----------------|-------|---|---|-------|-------|-----------|----------|-------------|
| R-01 | Stolen HR credentials expose payroll data | Payroll DB | 4 | 5 | 20 | HR Director | Mitigate: MFA + training | 8 | 2027-03-01 |

---

## Qualitative Risk Assessment

Uses **descriptive categories** rather than precise dollar values.

| | |
|---|---|
| **Likelihood** | Low / Medium / High, or a 1–5 scale |
| **Impact** | Low / Medium / High, or a 1–5 scale |
| **Risk matrix** | Combines the two into a **relative priority** |
| **Advantages** | Fast; easy to communicate; works when reliable financial data is unavailable; good for **screening many risks** |
| **Limitations** | Subjective; "High" may mean different things to different people or departments |

Qualitative doesn't mean careless. A strong process **defines the scales clearly**: for example, "High impact = more than $1 million loss, major legal exposure, or more than 24 hours of critical downtime."

### A 5 × 5 risk matrix

**Likelihood:** 1 = Rare · 2 = Unlikely · 3 = Possible · 4 = Likely · 5 = Almost certain
**Impact:** 1 = Insignificant · 2 = Minor · 3 = Moderate · 4 = Major · 5 = Severe

```text
Risk score = Likelihood × Impact            e.g.  L = 4, I = 5  →  20
```

| L ↓ / I → | 1 | 2 | 3 | 4 | 5 |
|-----------|---|---|---|---|---|
| **5** | 5 | 10 | 15 | 20 | 25 |
| **4** | 4 | 8 | 12 | 16 | 20 |
| **3** | 3 | 6 | 9 | 12 | 15 |
| **2** | 2 | 4 | 6 | 8 | 10 |
| **1** | 1 | 2 | 3 | 4 | 5 |

Example thresholds an organization might set: **1–4 Low · 5–9 Moderate · 10–16 High · 17–25 Critical.**

> [!IMPORTANT]
> These numbers are **ordinal management aids**, not probabilities or dollar losses. A score of 20 isn't "twice as risky" as 10 in any measurable sense. What matters is **consistency and clear criteria** across the organization.

---

## Mini Case: Prioritize the Risk

A regional healthcare company has 350 employees using Microsoft 365, cloud storage, laptops, and a web-based patient-scheduling system. It has had several phishing incidents, **MFA is not consistently enabled**, and backups exist but **restoration hasn't been tested in a year**.

| Asset | Threat | Vulnerability | L | I | Score |
|-------|--------|---------------|---|---|-------|
| Email/M365 accounts | Phishing → account takeover | Inconsistent MFA | 5 | 4 | **20 Critical** |
| Scheduling system + patient data | Ransomware | Untested restores | 3 | 5 | **15 High** |
| Laptops | Theft/loss | Unknown encryption status | 3 | 3 | **9 Moderate** |

Push further: Which treatment fits each? Which NIST CSF functions apply (see [07-05](07-05-nist-csf-and-iso-27001.md))? Who **owns** each risk, and who **implements** the controls?

---

## Quick Reference

| Term | Short definition |
|------|------------------|
| Threat | Potential cause of harm |
| Vulnerability | Weakness that makes harm easier/worse |
| Impact | Consequence |
| Risk statement | Cause → event → asset → consequence |
| Qualitative | Categories / ordinal scales; fast, subjective |
| 5×5 matrix | Score = L × I, from 1 to 25 |
| Risk register | Living list of risks, owners, treatments, reviews |

## Common Mistakes

- Writing "no MFA" as the risk instead of the vulnerability.
- Treating matrix scores as precise probabilities.
- Leaving scale definitions vague, so departments rate inconsistently.
- Building the register once and never reviewing it.

---

> **Exercises:** [07 · Governance & Risk exercises](../02-exercises/07-governance-risk-exe.md) · **Project:** [09 · Quantitative Risk Register](../04-projects/09-quantitative-risk-register/README.md)

---

⬅️ Previous: [07-01: Security Governance & Roles](07-01-security-governance.md)
➡️ Next: [07-03: Quantitative Risk: SLE, ARO & ALE](07-03-quantitative-risk.md)
