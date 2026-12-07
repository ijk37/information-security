# 🧱 Project 06: Firewall Rule Analyzer

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_06-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 06">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Module:** 05 Network Security · **Difficulty:** ⭐⭐⭐ · **Time:** 3 hours

---

## 🎯 Objective

Audit a **first-match** firewall rule set the way a security reviewer would. Your tool finds rules that can never fire (**shadowed**), rules that never change the outcome (**redundant**), and rules that are simply **risky** (any-to-any, admin ports open to the internet, "temporary" exceptions that became permanent). It then simulates real packets to show which rule actually decides each one, and plans subnets for segmentation.

## 📚 Background

- Most firewalls evaluate rules **top-down and stop at the first match**. Order is part of the policy.
- Rule *B* is **shadowed** by an earlier rule *A* when *A* matches everything *B* matches and has the opposite action: *B* is dead code that someone *thinks* is working.
- A set should end with an explicit **default deny**, and every allow should follow least privilege: specific source, destination, protocol and port.
- Rule-base reviews are an expected control (PCI DSS requires them every six months).

Read first: [05-02 Firewalls](../../01-notes/05-02-firewalls.md) and [05-05 Segmentation & Monitoring](../../01-notes/05-05-segmentation-and-monitoring.md).

## 📁 Files

| File | Purpose |
|------|---------|
| `fwcheck.py` | `audit`, `simulate`, `plan` and `demo` subcommands |
| `rules.csv` | a 10-rule set for a small DMZ with planted problems |
| `packets.csv` | seven test packets, each with a note on what it represents |

Rule columns: `id,action,proto,src,dst,dport,comment`, where `src`/`dst` are an IP, a CIDR block or `any`, and `dport` is a port, a range like `1024-65535`, or `any`.

## 🧩 Tasks

1. **Predict first.** Before running anything, read `rules.csv` and mark which rules you think are shadowed, redundant or risky. Then decide each packet in `packets.csv` by hand.
2. **Audit:** `python fwcheck.py audit rules.csv`. Compare with your predictions.
3. **Simulate:** `python fwcheck.py simulate rules.csv packets.csv`. Which packets surprised you? Why is the jump host's database SSH denied, and why is internet SMB to the file server *allowed*?
4. **Fix the rule set.** Copy `rules.csv` to `rules_fixed.csv` and repair it: reorder, remove the any-any rule, scope or remove the RDP rule, and keep the default deny. Re-run `audit` and `simulate` until the audit is clean and every packet gets the decision it *should* get.
5. **Plan subnets:** `python fwcheck.py plan 192.168.10.0/24 --count 4`. Design a segmentation plan (users, servers, management, guest Wi-Fi) and write the inter-zone rules for it.

## ▶️ Expected output (`python fwcheck.py demo`, audit and simulation)

```text
Findings:
  SHADOWED  rule #4   covered by rule #3: rule #3 denies all of its traffic first
  REVIEW    rule #5   marked temporary: 'Temporary vendor RDP access'
  RISKY     rule #5   admin/data service open to any source: 3389/RDP
  REDUNDANT rule #7   covered by rule #6: same action, so it never changes the outcome
  RISKY     rule #8   allow ANY -> ANY on ANY port: the firewall is effectively off
  SHADOWED  rule #9   covered by rule #8: rule #8 allows all of its traffic first
  SHADOWED  rule #10  covered by rule #8: rule #8 allows all of its traffic first

== Simulation (top-down, first match wins) ==
decision by             packet
ALLOW    rule #1        tcp 203.0.113.5 -> 10.0.1.10:443  (Customer browsing the website)
ALLOW    rule #2        tcp 10.0.2.40 -> 10.0.1.20:22  (Admin SSH to the app server)
DENY     rule #3        tcp 198.51.100.7 -> 10.0.1.20:22  (Internet host trying SSH)
DENY     rule #3        tcp 10.0.2.15 -> 10.0.1.30:22  (Jump host SSH to the database)
ALLOW    rule #5        tcp 198.51.100.66 -> 10.0.3.25:3389  (Internet host trying RDP to a staff PC)
ALLOW    rule #6        udp 10.0.4.9 -> 10.0.1.53:53  (Staff PC DNS lookup)
ALLOW    rule #8        tcp 198.51.100.80 -> 10.0.1.40:445  (Internet host trying SMB to the file server)

== Subnet planning ==
192.168.10.0/24 into 4 subnets -> /26 (64 addresses, 62 usable hosts each)
10.0.0.0/23 into 8 subnets -> /26 (64 addresses, 62 usable hosts each)
```

All addresses come from private ranges or the RFC 5737 documentation ranges.

## ✅ Checkpoints

- [ ] Your hand predictions are written down before you run the tool
- [ ] You can explain each of the seven findings
- [ ] `rules_fixed.csv` audits clean (no SHADOWED, REDUNDANT or RISKY findings)
- [ ] In your fixed set the jump host reaches the database, and internet RDP and SMB are denied
- [ ] Your segmentation plan has a rule table for every zone pair

## 📦 Deliverables

1. `rules_fixed.csv` with a short change log (what you changed and why).
2. Audit and simulation output for the fixed set.
3. Your subnet plan and inter-zone rule table.

## 🚀 Extensions

- Detect **correlated** rules (partial overlap with opposite actions), which are order-dependent but not fully shadowed.
- Accept an `iptables-save` or cloud security-group export as input.
- Add a "hit count" column from a firewall log and flag allow rules with zero hits in 90 days.

---

<div align="center" markdown>

[← Previous: 05 · TOTP Authenticator](../05-totp-authenticator/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 07 · Auth-Log Triage →](../07-auth-log-triage/README.md)

</div>
