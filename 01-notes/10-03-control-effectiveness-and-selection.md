# 10-03: Control Effectiveness, Ownership & Selection

Buying or writing a control is easy. Proving that it **works**, keeping it working, and choosing the **right** controls on a limited budget is where security management actually happens.

---

## How Controls Fail

| On paper | In reality |
|----------|-----------|
| A policy exists | Employees have never read or practiced it |
| MFA is required | Important **legacy accounts are excluded** |
| A monitoring tool was purchased | **Nobody owns its alerts** |
| Backups run daily | **Restoration has never been tested** |

> **A control that exists on paper may not be operating effectively.**

---

## Design vs. Operating Effectiveness

| | Design effectiveness | Operating effectiveness |
|---|---|---|
| Question | **Could** this control address the intended risk, if done as designed? | **Is** it actually followed and functioning, consistently, over time? |
| Example failure | Quarterly access review that covers only the HR system when payroll is the real risk | Well-designed quarterly review that hasn't been completed in nine months |
| How tested | Walkthrough, design review against the risk | Sampling records over a period; re-performing the control |

**Evidence** managers should demand instead of assuming:

- configuration exports (MFA policy, firewall rules);
- signed **access-review** records;
- training **results** (phishing-simulation click rates, not only completion);
- **alert tickets** showing investigation and closure;
- **restore-test reports** with timings.

Auditors (SOC 2 Type II, ISO 27001 surveillance audits) test exactly this distinction: Type I checks design at a point in time; Type II checks operation over a period.

---

## Control Ownership and Responsibilities

| Role | Responsibility |
|------|----------------|
| **Executive sponsor** | Supports funding and acceptable-risk decisions |
| **Risk / data owner** | Explains business impact; approves requirements |
| **Control owner** | **Accountable** for designing and maintaining the safeguard |
| **Control operator** | Performs recurring activities (patching, log review, access certification) |
| **Independent reviewer / auditor** | Evaluates whether evidence supports effectiveness |

A control without a named owner slowly decays. The alert queue that "the security team" owns is the alert queue nobody reads.

---

## Selecting Controls Using Risk

1. Start with the **highest-priority threats** to the **most important assets** ([07-02](07-02-risk-assessment.md)).
2. Trace the **attack path** and ask which controls would **interrupt** it.
3. Weigh **cost, staff capacity, usability, and operational disruption**.
4. Prefer controls that **reduce several important risks at once**. MFA, for example, cuts phishing, credential stuffing, and password-spraying risk together.
5. **Document residual risk** rather than claiming one control eliminates a threat.

### Prioritization example

| Risk | Likelihood / impact | Candidate controls |
|------|---------------------|--------------------|
| **A:** stolen passwords expose **customer data** | Likely / **High** | MFA, account reviews, central monitoring |
| **B:** low-sensitivity meeting-room PCs temporarily unavailable | Possible / Low | New conference-room locks |

Fund **Risk A** controls first: they address a **high-consequence** risk and a major gap. Buying the most expensive tool isn't necessarily best; management must **explain the trade-offs**.

---

## Costs, Benefits, and Residual Risk

**Cost** isn't only the license. It includes:

- software and hardware;
- integration and configuration;
- training;
- **staff time to operate** it;
- ongoing maintenance.

**Benefit** includes:

- avoided loss (the ALE reduction from [07-03](07-03-quantitative-risk.md));
- improved detection;
- operational continuity;
- compliance support.

Recall the cost-benefit test:

```text
Value of control = ALE(before) − ALE(after) − annual cost of control
```

Estimates are **uncertain**, so present them as ranges and state your assumptions.

**Residual risk** is what remains **after** controls are implemented. Managers decide whether it's **acceptable** (within risk appetite, formally accepted) or needs **further treatment** ([07-04](07-04-risk-treatment.md)).

---

## Quick Reference

| Concept | Key point |
|---------|-----------|
| Design effectiveness | Could it work? |
| Operating effectiveness | Does it work, consistently? |
| Evidence | Exports, signed reviews, tickets, restore reports |
| Control owner | Accountable for the safeguard |
| Control operator | Does the recurring work |
| Selection | Highest risk first; multi-risk controls; document residual risk |

## Common Mistakes

- Accepting "we have a policy/tool" as proof of protection.
- Measuring training by completion rates alone.
- Leaving alerts without an owner.
- Ignoring operating cost when comparing controls.
- Claiming a control "eliminates" a risk.

---

> **Exercises:** [10 · Security Controls exercises](../02-exercises/10-security-controls-exe.md) · **Project:** [09 · Quantitative Risk Register](../04-projects/09-quantitative-risk-register/README.md)

---

⬅️ Previous: [10-02: Defense in Depth: Six Layers](10-02-defense-in-depth-layers.md)
➡️ Next: [10-04: Control Frameworks & the Control Plan](10-04-control-frameworks-and-planning.md)
