# 07-04: Risk Treatment, Residual Risk & Appetite

Once risks are identified and prioritized, management must decide **what to do about each one**. There are four basic options, and choosing among them is a **management decision**, documented with who approved it and why.

---

## The Four Risk Treatment Options

| Option | What it means | Example |
|--------|---------------|---------|
| **Avoid** | **Stop the activity** that creates the risk | Don't collect Social Security numbers you don't need; discontinue a high-risk service |
| **Transfer** (share) | **Shift some financial consequences** to another party | Cyber insurance; contractual allocation of responsibility to a vendor |
| **Mitigate** (reduce) | **Implement controls** to reduce likelihood and/or impact | MFA, backups, segmentation, training, monitoring, redundancy |
| **Accept** (retain) | **Consciously retain** the risk because it's within tolerance or further treatment isn't cost-effective | A low-value internal system with small residual risk, accepted with documented approval |

```text
                   ┌──────── Is the activity worth the risk at all? ── No ──► AVOID
Identified risk ───┤
                   └── Yes ─► Can controls reduce it cost-effectively? ── Yes ──► MITIGATE
                                     │
                                     └── Partly ─► Is the remaining financial loss insurable? ── Yes ──► TRANSFER (part)
                                                         │
                                                         └── Within appetite? ── Yes ──► ACCEPT (documented)
                                                                             └── No  ──► escalate / revisit
```

### Classify these

| Situation | Treatment |
|-----------|-----------|
| A company stores Social Security numbers it no longer needs, so it deletes them and stops collecting | **Avoid** |
| A company buys cyber insurance to reduce financial exposure from a breach | **Transfer** (part of the risk) |
| A company deploys MFA and phishing-resistant authentication | **Mitigate** (likelihood of account takeover) |
| A low-value system's remaining risk is small and extra controls would cost more than the benefit | **Accept**, with documented approval |

In practice, organizations **combine** treatments: mitigate with MFA, transfer the remainder with insurance, and accept what's left.

> [!WARNING]
> **Transfer doesn't make the risk disappear.** Insurance may cover some financial losses, but it can't transfer reputational damage, lost customer trust, operational disruption, or **regulatory responsibility**. You remain accountable for your customers' data even when a vendor processes it.

> [!IMPORTANT]
> **"Ignore" is not "accept."** Acceptance must be **informed, explicit, documented, and approved** by the appropriate risk owner. Unknown or unexamined risk is simply unmanaged.

---

## Inherent Risk, Controls, and Residual Risk

```text
INHERENT RISK  ──►  [ CONTROLS ]  ──►  RESIDUAL RISK  ──► compare with risk appetite
(before controls)   reduce L and/or I   (what remains)       acceptable? → accept
                                                              too high?   → add controls,
                                                                            transfer, avoid,
                                                                            or escalate
```

| Term | Definition |
|------|------------|
| **Inherent risk** | The level of risk **before** considering existing controls |
| **Controls** | Safeguards or countermeasures that reduce likelihood and/or impact |
| **Residual risk** | The risk **remaining after** controls are applied |

**Example (5×5 scale):** phishing-driven account takeover has inherent risk L = 5 × I = 4 = **20**. After MFA, likelihood drops to 2: residual **2 × 4 = 8**, now *Moderate*. If the organization's threshold for acceptance is "below 10," the CISO can recommend that the risk owner accept the residual.

Residual risk can **rarely be reduced to zero**. Controls reduce risk; they don't magically erase it. Risk acceptance is normally about **residual** risk after reasonable controls have been considered.

---

## Risk Appetite and Risk Tolerance

| | Risk appetite | Risk tolerance |
|---|---|---|
| Scope | **Broad and strategic** | **Specific and operational** |
| Definition | The amount and type of risk an organization is willing to pursue or retain to achieve its objectives | Acceptable variation or limits around specific objectives or risk categories |
| Example | "We accept moderate technology risk to innovate quickly, but have **very low appetite** for risks to patient safety or regulatory compliance." | "Critical systems may be down no more than 4 hours per incident; no more than 1% of customer records may be exposed to any single vendor." |

An innovative tech startup may accept more experimentation risk than a hospital or a nuclear plant, but almost every organization has **very low appetite** for risks involving **human safety, legal violations, or catastrophic data loss**.

Security teams need clear appetite guidance so they can **prioritize** recommendations and avoid treating every risk as equally urgent. Without it, every finding becomes a "critical" argument.

---

## Who Decides?

| Decision | Appropriate owner |
|----------|-------------------|
| Accepting a **high** residual risk | An accountable **executive or business risk owner** |
| Accepting a **low** residual risk | The system's business owner, per policy thresholds |
| Recommending treatment | CISO / security team |
| Implementing controls | IT / control owners |
| Overseeing the overall risk posture | Board / risk committee |

Every treatment decision should be **recorded in the risk register**: the decision, the rationale, the approver, the date, and when it will be reviewed.

---

## Quick Reference

| Term | Definition |
|------|------------|
| Avoid | Stop the risky activity |
| Transfer | Shift financial consequences (insurance, contracts) |
| Mitigate | Add controls to cut likelihood/impact |
| Accept | Retain knowingly, documented and approved |
| Inherent / residual | Before / after controls |
| Appetite | Broad willingness to take risk |
| Tolerance | Specific acceptable limits |

## Common Mistakes

- Believing insurance "removes" the risk.
- Equating "we did nothing" with "we accepted the risk."
- Claiming a control reduces residual risk to zero.
- Letting someone without authority accept a significant risk.
- Confusing appetite (strategic) with tolerance (specific limits).

---

> **Exercises:** [07 · Governance & Risk exercises](../02-exercises/07-governance-risk-exe.md) · **Project:** [09 · Quantitative Risk Register](../04-projects/09-quantitative-risk-register/README.md)

---

⬅️ Previous: [07-03: Quantitative Risk: SLE, ARO & ALE](07-03-quantitative-risk.md)
➡️ Next: [07-05: NIST CSF 2.0 & ISO/IEC 27001](07-05-nist-csf-and-iso-27001.md)
