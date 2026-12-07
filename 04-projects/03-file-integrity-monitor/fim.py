#!/usr/bin/env python3
"""
fim.py: a minimal file integrity monitor.

  python fim.py init  <folder>     # record a SHA-256 baseline of every file
  python fim.py check <folder>     # compare the folder against the baseline
  python fim.py demo               # build a sample folder, tamper with it, detect it

The baseline (baseline.json) is protected with an HMAC-SHA256 tag so an
attacker who edits files AND rewrites the baseline is still caught, as long
as they don't know the key. The key comes from the FIM_KEY environment
variable (a demo key is used if it isn't set; never do that in production).
"""
import argparse
import hashlib
import hmac
import json
import os
import shutil
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
BASELINE = os.path.join(HERE, "baseline.json")
DEMO_KEY = "demo-key-change-me"


def get_key() -> bytes:
    return os.environ.get("FIM_KEY", DEMO_KEY).encode()


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def scan(folder: str) -> dict:
    files = {}
    for root, _dirs, names in os.walk(folder):
        for name in sorted(names):
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder).replace("\\", "/")
            files[rel] = sha256_file(full)
    return dict(sorted(files.items()))


def tag(files: dict) -> str:
    canonical = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
    return hmac.new(get_key(), canonical, hashlib.sha256).hexdigest()


def cmd_init(folder: str, quiet: bool = False):
    files = scan(folder)
    record = {
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "folder": os.path.abspath(folder),
        "files": files,
        "hmac": tag(files),
    }
    with open(BASELINE, "w", encoding="utf-8") as fh:
        json.dump(record, fh, indent=2)
    if not quiet:
        print(f"baseline written: {len(files)} files, HMAC {record['hmac'][:16]}...")


def cmd_check(folder: str) -> int:
    if not os.path.exists(BASELINE):
        sys.exit("no baseline.json; run 'init' first")
    with open(BASELINE, encoding="utf-8") as fh:
        record = json.load(fh)
    old = record["files"]

    if not hmac.compare_digest(record["hmac"], tag(old)):
        print("ALERT  baseline.json has been altered (HMAC mismatch); results can't be trusted")
        return 2

    new = scan(folder)
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    modified = sorted(f for f in set(old) & set(new) if old[f] != new[f])

    for f in modified:
        print(f"MODIFIED  {f}\n          was {old[f][:16]}...  now {new[f][:16]}...")
    for f in added:
        print(f"ADDED     {f}")
    for f in removed:
        print(f"REMOVED   {f}")
    if not (added or removed or modified):
        print(f"OK        {len(new)} files unchanged")
        return 0
    print(f"summary: {len(modified)} modified, {len(added)} added, {len(removed)} removed")
    return 1


def cmd_demo():
    watched = os.path.join(HERE, "watched")
    if os.path.exists(watched):
        shutil.rmtree(watched)
    os.makedirs(os.path.join(watched, "config"))
    samples = {
        "index.html": "<h1>Welcome to the clinic portal</h1>\n",
        "config/app.conf": "debug = false\nadmin_ip = 10.0.5.10\n",
        "config/users.txt": "alice\nbob\n",
        "logo.txt": "[ clinic logo ]\n",
    }
    for rel, text in samples.items():
        with open(os.path.join(watched, rel), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)

    print("== 1. Build a baseline of a clean folder ==")
    cmd_init(watched)
    print("\n== 2. Check right away: nothing changed ==")
    cmd_check(watched)

    print("\n== 3. An attacker tampers with the folder ==")
    with open(os.path.join(watched, "config/app.conf"), "a", encoding="utf-8", newline="\n") as fh:
        fh.write("debug = true\n")
    with open(os.path.join(watched, "shell.php"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("<?php /* web shell placeholder */ ?>\n")
    os.remove(os.path.join(watched, "logo.txt"))
    print("   appended to config/app.conf, dropped shell.php, deleted logo.txt")
    cmd_check(watched)

    print("\n== 4. The attacker also rewrites baseline.json to hide the change ==")
    with open(BASELINE, encoding="utf-8") as fh:
        record = json.load(fh)
    record["files"] = scan(watched)            # forged file list, old HMAC kept
    with open(BASELINE, "w", encoding="utf-8") as fh:
        json.dump(record, fh, indent=2)
    cmd_check(watched)

    print("\n== 5. Single-character change, completely different hash ==")
    a = hashlib.sha256(b"debug = false").hexdigest()
    b = hashlib.sha256(b"debug = falsE").hexdigest()
    diff = sum(bin(int(x, 16) ^ int(y, 16)).count("1") for x, y in zip(a, b))
    print(f"   {a[:32]}...\n   {b[:32]}...\n   {diff} of 256 bits differ (avalanche effect)")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Minimal file integrity monitor")
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init")
    i.add_argument("folder")
    c = sub.add_parser("check")
    c.add_argument("folder")
    sub.add_parser("demo")
    args = ap.parse_args()
    if args.cmd == "init":
        cmd_init(args.folder)
    elif args.cmd == "check":
        sys.exit(cmd_check(args.folder))
    else:
        cmd_demo()


if __name__ == "__main__":
    main()
