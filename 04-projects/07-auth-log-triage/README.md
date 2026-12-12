# 🕵️ Project 07: Auth-Log Triage

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_07-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 07">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Modules:** 03 Authentication, 04 Threats & Attacks, 06 Malware & Incident Response · **Difficulty:** ⭐⭐⭐ · **Time:** 3 hours

---

## 🎯 Objective

Work as a SOC analyst. A day of sign-in events has four credential attacks hidden among normal activity: **brute force, password spraying, credential stuffing,** and an **impossible-travel** sign-in. Write and tune detections that find all four, decide which accounts are compromised, and recommend a response. You will see the core trade-off of detection engineering: thresholds that are too loose bury you in false positives; too tight, and attacks slip through.

## 📚 Background

| Attack | Shape in the log |
|--------|------------------|
| Brute force | one account, one source, many failures in minutes |
| Password spraying | one source, **many real accounts**, one or two tries each (stays under lockout) |
| Credential stuffing | many sources, many usernames from a breach, **most of them not your users** |
| Impossible travel | two successful sign-ins too far apart to travel between in the time available |

Read first: [04-03 Network & Credential Attacks](../../01-notes/04-03-network-and-credential-attacks.md) and [06-03 Incident Response Process](../../01-notes/06-03-incident-response-process.md).

## 📁 Files

| File | Purpose |
|------|---------|
| `generate_logs.py` | builds `auth_log.csv` and `users.txt` (seed 2026; try `--seed 7` for a different day) |
| `auth_log.csv` | 354 events: `timestamp,user,src_ip,country,result` |
| `users.txt` | the 40 accounts in the directory |
| `triage.py` | the five detections; thresholds are constants at the top |

All IP addresses are from the RFC 5737 documentation ranges and all usernames are invented.

## 🧩 Tasks

1. **Hunt by hand first.** Open `auth_log.csv` in a spreadsheet. Sort and filter by `result`, `src_ip` and `user`. Can you spot the four attacks without code? Write down times and sources.
2. **Run the detections:** `python triage.py`. Compare with your manual findings.
3. **Tune and break.** Change one threshold at a time and record what happens, for example:
    - `BRUTE_FAILS = 50`: is the brute force still caught? (Look at [4]: another detection partly covers the gap. That is defense in depth for detections.)
    - `SPRAY_VALID = 0.0`: what new false positive appears, and why does the "real accounts" condition fix it?
    - `MAX_KMH = 30000`: what slips through?
4. **New day:** `python generate_logs.py --seed 7`, then `python triage.py`. Do your thresholds still hold?
5. **Respond.** Write a short incident ticket: timeline, affected accounts, evidence, containment taken, and follow-up controls.

## ▶️ Expected output (`python triage.py`, seed 2026)

```text
Loaded 354 events (176 success, 178 failure), 40 accounts in the directory

[1] BRUTE FORCE (>= 10 failures for one user from one IP within 5 min)
    02:10  jlee <- 203.0.113.50 (RU): 45 failures

[2] PASSWORD SPRAY (one IP, >= 10 real users, <= 2 tries each, within 15 min)
    03:00  203.0.113.77 (BR) tried 34 different accounts

[3] CREDENTIAL STUFFING (>= 20 users, >= 5 IPs, >= 50% unknown usernames, 30-min window)
    04:00-04:12  78 failures, 40 usernames, 12 IPs, 97% not in our directory

[4] IMPOSSIBLE TRAVEL (successive sign-ins faster than 900 km/h)
    lnguyen: US 09:05 -> SG 09:45 (14,903 km in 40 min = 22,355 km/h) from 192.0.2.200

[5] LIKELY COMPROMISED ACCOUNTS (success from a hostile IP, or impossible travel)
    jlee       signed in from attacking IP 203.0.113.50 at 02:12
    kpatel     signed in from attacking IP 203.0.113.100 at 04:06
    lnguyen    impossible travel to SG at 09:45
    mgarcia    signed in from attacking IP 203.0.113.77 at 03:08
    ssmith     signed in from attacking IP 203.0.113.100 at 04:06

Recommended response:
    - disable or force-reset the accounts above; revoke their sessions and tokens
    - block the 14 attacking IPs at the edge (and report them)
    - enforce MFA (phishing-resistant for admins) and breached-password screening
    - add rate limiting / smart lockout; alert on these patterns in the SIEM
```

## ✅ Checkpoints

- [ ] Your manual hunt found at least three of the four attacks
- [ ] All four detections fire, and all five compromised accounts are listed
- [ ] You have a table of at least three threshold changes and their effect
- [ ] You can explain why kpatel and ssmith fell to stuffing (password reuse from another breach)

## 📦 Deliverables

1. Your manual-hunt notes and the tuning table.
2. The incident ticket from Task 5 (one to two pages).

## 🚀 Extensions

- Add a **new-device / new-country** detection for first-time sign-in locations per user.
- Export detections as JSON lines that a SIEM could ingest, with a severity per finding.
- Write one detection as a SIEM query (Splunk SPL, KQL or Sigma) and explain how it maps to your Python logic.

---

<div align="center" markdown>

[← Previous: 06 · Firewall Rule Analyzer](../06-firewall-rule-analyzer/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 08 · Ransomware Tabletop →](../08-ransomware-tabletop/README.md)

</div>
