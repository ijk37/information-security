#!/usr/bin/env python3
"""
triage.py: find credential attacks in an authentication log.

  python triage.py                       # analyze auth_log.csv with users.txt
  python triage.py --log other.csv --users dir.txt

Detections (thresholds are constants below; tune them and watch the trade-off
between missed attacks and false positives):

  BRUTE FORCE      one user + one IP, many failures in a short window
  PASSWORD SPRAY   one IP, failures against many different users, few each
  CRED STUFFING    many IPs + many usernames, mostly ones that don't exist here
  IMPOSSIBLE TRAVEL two successes for one user, too far apart to travel
                    (ignoring IPs already caught by the rules above)
  COMPROMISE       any success from an IP involved in an attack above
"""
import argparse
import csv
import math
import os
import sys
from collections import defaultdict
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))

BRUTE_FAILS, BRUTE_WINDOW = 10, timedelta(minutes=5)
SPRAY_USERS, SPRAY_WINDOW, SPRAY_MAX_PER_USER, SPRAY_VALID = 10, timedelta(minutes=15), 2, 0.8
STUFF_WINDOW, STUFF_USERS, STUFF_IPS, STUFF_INVALID = timedelta(minutes=30), 20, 5, 0.5
MAX_KMH = 900   # faster than a commercial jet = impossible

# Approximate country centroids (lat, lon), good enough for travel speed.
GEO = {"US": (39.8, -98.6), "RU": (55.8, 37.6), "BR": (-15.8, -47.9),
       "SG": (1.35, 103.8), "DE": (52.5, 13.4), "NL": (52.4, 4.9),
       "VN": (21.0, 105.8), "IN": (28.6, 77.2), "NG": (9.1, 7.4), "GB": (51.5, -0.1)}


def km(a, b):
    (la1, lo1), (la2, lo2) = GEO[a], GEO[b]
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))


def load(log_path, users_path):
    with open(users_path, encoding="utf-8") as fh:
        directory = {line.strip() for line in fh if line.strip()}
    events = []
    with open(log_path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            r["t"] = datetime.fromisoformat(r["timestamp"])
            events.append(r)
    events.sort(key=lambda e: e["t"])
    return events, directory


def windowed(items, width):
    """Yield (start_item, items_within_width) for each start position."""
    j = 0
    for i, first in enumerate(items):
        while j < len(items) and items[j]["t"] - first["t"] <= width:
            j += 1
        yield first, items[i:j]


def detect_brute(events):
    found = {}
    by_pair = defaultdict(list)
    for e in events:
        if e["result"] == "failure":
            by_pair[(e["user"], e["src_ip"])].append(e)
    for (user, ip), fails in by_pair.items():
        for first, win in windowed(fails, BRUTE_WINDOW):
            if len(win) >= BRUTE_FAILS:
                total = len(fails)
                found[(user, ip)] = (first["t"], total, fails[0]["country"])
                break
    return found


def detect_spray(events, directory):
    found = {}
    by_ip = defaultdict(list)
    for e in events:
        if e["result"] == "failure":
            by_ip[e["src_ip"]].append(e)
    for ip, fails in by_ip.items():
        for first, win in windowed(fails, SPRAY_WINDOW):
            per_user = defaultdict(int)
            for e in win:
                per_user[e["user"]] += 1
            valid = sum(1 for u in per_user if u in directory) / len(per_user)
            # Sprayers target REAL accounts (from the directory or a staff list);
            # a burst of mostly unknown usernames is stuffing, not spraying.
            if (len(per_user) >= SPRAY_USERS and max(per_user.values()) <= SPRAY_MAX_PER_USER
                    and valid >= SPRAY_VALID):
                found[ip] = (first["t"], len(per_user), fails[0]["country"])
                break
    return found


def detect_stuffing(events, directory):
    fails = [e for e in events if e["result"] == "failure"]
    for first, win in windowed(fails, STUFF_WINDOW):
        users = {e["user"] for e in win}
        ips = {e["src_ip"] for e in win}
        invalid = sum(1 for e in win if e["user"] not in directory) / len(win)
        if len(users) >= STUFF_USERS and len(ips) >= STUFF_IPS and invalid >= STUFF_INVALID:
            end = win[-1]["t"]
            all_ips = {e["src_ip"] for e in events if first["t"] <= e["t"] <= end + timedelta(minutes=5)
                       and e["src_ip"] in ips}
            return {"start": first["t"], "end": end, "attempts": len(win), "users": len(users),
                    "ips": sorted(all_ips), "invalid_rate": invalid}
    return None


def detect_travel(events, hostile_ips):
    """Successive successes too far apart to travel. Events from IPs already
    flagged as attackers are skipped (those accounts are reported anyway), and
    each user is reported once."""
    found, reported = [], set()
    last = {}
    for e in events:
        if (e["result"] != "success" or e["country"] not in GEO
                or e["src_ip"] in hostile_ips):
            continue
        prev = last.get(e["user"])
        if prev and prev["country"] != e["country"]:
            hours = max((e["t"] - prev["t"]).total_seconds() / 3600, 1 / 60)
            dist = km(prev["country"], e["country"])
            if dist / hours > MAX_KMH and e["user"] not in reported:
                found.append((e["user"], prev, e, dist, dist / hours))
                reported.add(e["user"])
        last[e["user"]] = e
    return found


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Credential-attack triage")
    ap.add_argument("--log", default=os.path.join(HERE, "auth_log.csv"))
    ap.add_argument("--users", default=os.path.join(HERE, "users.txt"))
    args = ap.parse_args()
    events, directory = load(args.log, args.users)
    succ = sum(e["result"] == "success" for e in events)
    print(f"Loaded {len(events)} events ({succ} success, {len(events) - succ} failure), "
          f"{len(directory)} accounts in the directory\n")

    hostile_ips = set()

    print("[1] BRUTE FORCE (>= %d failures for one user from one IP within %d min)"
          % (BRUTE_FAILS, BRUTE_WINDOW.seconds // 60))
    brute = detect_brute(events)
    for (user, ip), (t, n, cc) in brute.items():
        print(f"    {t:%H:%M}  {user} <- {ip} ({cc}): {n} failures")
        hostile_ips.add(ip)
    print("    none\n" if not brute else "")

    print("[2] PASSWORD SPRAY (one IP, >= %d real users, <= %d tries each, within %d min)"
          % (SPRAY_USERS, SPRAY_MAX_PER_USER, SPRAY_WINDOW.seconds // 60))
    spray = detect_spray(events, directory)
    for ip, (t, n, cc) in spray.items():
        print(f"    {t:%H:%M}  {ip} ({cc}) tried {n} different accounts")
        hostile_ips.add(ip)
    print("    none\n" if not spray else "")

    print("[3] CREDENTIAL STUFFING (>= %d users, >= %d IPs, >= %d%% unknown usernames, %d-min window)"
          % (STUFF_USERS, STUFF_IPS, STUFF_INVALID * 100, STUFF_WINDOW.seconds // 60))
    stuff = detect_stuffing(events, directory)
    if stuff:
        print(f"    {stuff['start']:%H:%M}-{stuff['end']:%H:%M}  {stuff['attempts']} failures, "
              f"{stuff['users']} usernames, {len(stuff['ips'])} IPs, "
              f"{stuff['invalid_rate']:.0%} not in our directory")
        hostile_ips.update(stuff["ips"])
    print("    none\n" if not stuff else "")

    print("[4] IMPOSSIBLE TRAVEL (successive sign-ins faster than %d km/h)" % MAX_KMH)
    travel = detect_travel(events, hostile_ips)
    for user, a, b, dist, speed in travel:
        mins = (b["t"] - a["t"]).total_seconds() / 60
        print(f"    {user}: {a['country']} {a['t']:%H:%M} -> {b['country']} {b['t']:%H:%M} "
              f"({dist:,.0f} km in {mins:.0f} min = {speed:,.0f} km/h) from {b['src_ip']}")
    print("    none\n" if not travel else "")

    print("[5] LIKELY COMPROMISED ACCOUNTS (success from a hostile IP, or impossible travel)")
    compromised = {}
    for e in events:
        if e["result"] == "success" and e["src_ip"] in hostile_ips:
            compromised.setdefault(e["user"], f"signed in from attacking IP {e['src_ip']} at {e['t']:%H:%M}")
    for user, a, b, *_ in travel:
        compromised.setdefault(user, f"impossible travel to {b['country']} at {b['t']:%H:%M}")
    for user, why in sorted(compromised.items()):
        print(f"    {user:10} {why}")

    print("\nRecommended response:")
    print("    - disable or force-reset the accounts above; revoke their sessions and tokens")
    print(f"    - block the {len(hostile_ips)} attacking IPs at the edge (and report them)")
    print("    - enforce MFA (phishing-resistant for admins) and breached-password screening")
    print("    - add rate limiting / smart lockout; alert on these patterns in the SIEM")


if __name__ == "__main__":
    main()
