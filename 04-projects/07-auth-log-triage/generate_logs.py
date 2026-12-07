#!/usr/bin/env python3
"""
generate_logs.py: build a synthetic authentication log with planted attacks.

  python generate_logs.py            # writes auth_log.csv and users.txt (seed 2026)
  python generate_logs.py --seed 7   # a different but reproducible day

All IP addresses come from the documentation ranges reserved by RFC 5737
(192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24), so nothing here points at
a real host. Usernames are invented.
"""
import argparse
import csv
import os
import random
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
DAY = datetime(2026, 3, 2)

STAFF = ["amartin", "bchen", "cdiaz", "dokafor", "eevans", "fgarcia", "gharris",
         "hito", "ijohnson", "jlee", "kpatel", "lnguyen", "mgarcia", "nwilson",
         "oadams", "pbrown", "qkhan", "rlopez", "ssmith", "tclark", "umurphy",
         "vreyes", "wwright", "xzhang", "yali", "zcooper", "abaker", "bkim",
         "cmoore", "dhall", "eyoung", "fking", "gscott", "hgreen", "iturner",
         "jcampbell", "kparker", "lcollins", "mstewart", "nmorris"]

# Names an attacker might pull from a breached list; most aren't our users.
BREACHED = ["admin", "test", "info", "sales", "support", "jsmith", "mjones",
            "dwilliams", "kbrown", "rtaylor", "lmiller", "sdavis", "tmoore",
            "janderson", "cthomas", "pjackson", "bwhite", "gmartin", "hlee",
            "ewalker", "ahall", "nallen", "oking", "pwright", "qlopez", "rhill",
            "sgreen", "tadams", "ubaker", "vnelson", "wcarter", "xmitchell",
            "yperez", "zroberts", "aturner", "bphillips", "ccampbell", "devans",
            "kpatel", "ssmith"]   # two real users who reused a breached password


def ts(t):
    return t.strftime("%Y-%m-%dT%H:%M:%S")


def generate(seed: int):
    rng = random.Random(seed)
    rows = []
    home = {u: f"198.51.100.{i + 10}" for i, u in enumerate(STAFF)}

    # Normal business-day activity: 2-6 sign-ins per person, occasional typo.
    for u in STAFF:
        for _ in range(rng.randint(2, 6)):
            t = DAY + timedelta(hours=rng.uniform(7.5, 18), seconds=rng.randint(0, 59))
            if rng.random() < 0.15:
                rows.append((t, u, home[u], "US", "failure"))
                t += timedelta(seconds=rng.randint(5, 40))
            rows.append((t, u, home[u], "US", "success"))

    # Attack 1 - brute force: one account, one IP, rapid guesses, then success.
    t = DAY + timedelta(hours=2, minutes=10)
    for _ in range(45):
        rows.append((t, "jlee", "203.0.113.50", "RU", "failure"))
        t += timedelta(seconds=rng.randint(2, 5))
    rows.append((t, "jlee", "203.0.113.50", "RU", "success"))

    # Attack 2 - password spraying: one IP, one try per account, slow and wide.
    t = DAY + timedelta(hours=3)
    for u in rng.sample(STAFF, 35):
        result = "success" if u == "mgarcia" else "failure"
        rows.append((t, u, "203.0.113.77", "BR", result))
        t += timedelta(seconds=rng.randint(10, 20))
    if not any(r[1] == "mgarcia" and r[2] == "203.0.113.77" for r in rows):
        rows.append((t, "mgarcia", "203.0.113.77", "BR", "success"))

    # Attack 3 - credential stuffing: many IPs, many (mostly invalid) usernames.
    t = DAY + timedelta(hours=4)
    countries = ["DE", "NL", "VN", "IN", "NG", "SG"]
    for name in BREACHED * 2:
        ip_last = rng.randint(100, 111)
        country = countries[ip_last % len(countries)]
        reused = name in ("kpatel", "ssmith") and not any(
            r[1] == name and r[4] == "success" and r[2].startswith("203.0.113.1") for r in rows)
        rows.append((t, name, f"203.0.113.{ip_last}", country, "success" if reused else "failure"))
        t += timedelta(seconds=rng.randint(3, 15))

    # Attack 4 - impossible travel: a real sign-in at home, then Singapore 40 min later.
    t = DAY + timedelta(hours=9, minutes=5)
    rows.append((t, "lnguyen", home["lnguyen"], "US", "success"))
    rows.append((t + timedelta(minutes=40), "lnguyen", "192.0.2.200", "SG", "success"))

    rows.sort(key=lambda r: r[0])
    return rows


def main():
    ap = argparse.ArgumentParser(description="Generate a synthetic auth log")
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args()
    rows = generate(args.seed)
    with open(os.path.join(HERE, "auth_log.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["timestamp", "user", "src_ip", "country", "result"])
        for t, u, ip, c, res in rows:
            w.writerow([ts(t), u, ip, c, res])
    with open(os.path.join(HERE, "users.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(STAFF) + "\n")
    print(f"wrote auth_log.csv ({len(rows)} events) and users.txt ({len(STAFF)} accounts)")


if __name__ == "__main__":
    main()
