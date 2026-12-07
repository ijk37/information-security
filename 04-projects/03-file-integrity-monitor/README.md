# 🔍 Project 03: File Integrity Monitor

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_03-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 03">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Module:** 02 Hashing, Signatures & PKI · **Difficulty:** ⭐⭐ · **Time:** 2 hours

---

## 🎯 Objective

Build a minimal **file integrity monitor (FIM)**, the same idea behind Tripwire, OSSEC and the integrity checks inside EDR tools. Record a SHA-256 fingerprint of every file in a folder, then detect any file that is **modified, added, or removed**. Finally, protect the baseline itself with an **HMAC** so an attacker who tampers with files *and* rewrites the baseline is still caught.

## 📚 Background

- A cryptographic hash is a fingerprint: any change to the file, even one bit, gives a completely different digest (the **avalanche effect**).
- A plain hash list is not enough: an attacker with write access can recompute it. An **HMAC** needs a secret key, so only the defender can produce a valid tag.
- Integrity detection is a *detective* control (see Module 10); it tells you something changed, not who changed it or why.

Read first: [02-01 Hash Functions](../../01-notes/02-01-hash-functions.md) and [02-02 HMAC & Digital Signatures](../../01-notes/02-02-hmac-and-digital-signatures.md).

## 🧩 Tasks

### Part A: Run the guided demo

```bash
python fim.py demo
```

The demo builds a `watched/` folder, records a baseline, tampers with the folder in three ways, then forges the baseline. Read each section and match it to the theory above.

### Part B: Use it on your own folder

```bash
# PowerShell:  $env:FIM_KEY = "pick-a-long-random-secret"
export FIM_KEY="pick-a-long-random-secret"
python fim.py init  path/to/folder
python fim.py check path/to/folder      # OK, nothing changed
# now edit one file, add one, delete one
python fim.py check path/to/folder      # MODIFIED / ADDED / REMOVED
```

Then open `baseline.json` in an editor, change one character of any stored hash, and run `check` again.

### Part C: Questions

1. Why is MD5 a poor choice for a FIM even though collisions are "only" a theoretical risk for most files?
2. Where should the HMAC key live so that an attacker who owns the monitored server can't use it? (Think: a separate host, a TPM, a SIEM.)
3. A FIM on a busy web server raises hundreds of alerts per day from log files and caches. How do you tune it without blinding it?

## ▶️ Expected output (`python fim.py demo`)

```text
== 1. Build a baseline of a clean folder ==
baseline written: 4 files, HMAC 3d37102d69cc40fd...

== 2. Check right away: nothing changed ==
OK        4 files unchanged

== 3. An attacker tampers with the folder ==
   appended to config/app.conf, dropped shell.php, deleted logo.txt
MODIFIED  config/app.conf
          was e6f3c516538bf3ac...  now 989b4487311e4b33...
ADDED     shell.php
REMOVED   logo.txt
summary: 1 modified, 1 added, 1 removed

== 4. The attacker also rewrites baseline.json to hide the change ==
ALERT  baseline.json has been altered (HMAC mismatch); results can't be trusted

== 5. Single-character change, completely different hash ==
   cf5593444f7ca465b72bebf89bee383a...
   293c2f8c7053d8ee7fa91e035f95151b...
   137 of 256 bits differ (avalanche effect)
```

`baseline.json` and `watched/` are created when you run the demo and are not committed.

## ✅ Checkpoints

- [ ] The demo detects all three changes and the forged baseline
- [ ] Your own folder: `check` reports exactly the changes you made
- [ ] Editing `baseline.json` triggers the HMAC alert
- [ ] You can explain why roughly half the bits flip for a one-character change

## 📦 Deliverables

1. Output of Part B (before and after your changes, and after editing the baseline).
2. Short answers to the three Part C questions.

## 🚀 Extensions

- Add an `--exclude` option (glob patterns) for logs and caches.
- Record file size, permissions and modification time too, and report permission changes separately.
- Run `check` on a schedule (Task Scheduler or cron) and append results to a log your SIEM could ingest.

---

<div align="center" markdown>

[← Previous: 02 · Toy RSA & Signatures](../02-toy-rsa-and-signatures/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 04 · Password Storage Lab →](../04-password-storage-lab/README.md)

</div>
