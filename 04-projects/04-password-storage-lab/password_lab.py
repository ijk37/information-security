#!/usr/bin/env python3
"""
password_lab.py: why passwords must be salted and hashed SLOWLY.

  python password_lab.py demo                 # the whole lab, start to finish
  python password_lab.py speed                # guesses per second for each scheme
  python password_lab.py entropy "Tr0ub4dor&3" "correct horse battery staple"

Everything here is offline and self-contained: the "leaked database" is a
fake one the script builds itself, so nothing real is ever attacked.
"""
import argparse
import base64
import hashlib
import hmac
import math
import os
import secrets
import string
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PBKDF2_ITERS = 600_000                 # OWASP 2023 guidance for PBKDF2-HMAC-SHA256
SCRYPT = dict(n=2 ** 14, r=8, p=1)     # ~16 MiB per hash; lab-sized (OWASP's production minimum is N=2**17, ~128 MiB)

# A fake user table. Some passwords are weak on purpose.
USERS = {
    "alice": "sunshine",
    "bob": "Football2024",
    "carol": "dragon!",
    "dave": "sunshine",            # same as alice: watch what an unsalted DB reveals
    "erin": "Purple77",
    "frank": "xK#9vQ!m2$Lp",
    "grace": "correct-horse-battery-staple",
}


# ── Storage schemes ─────────────────────────────────────────────────────────
def store_plain_sha256(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


def store_salted_sha256(pw: str, salt: bytes = None) -> str:
    salt = salt or secrets.token_bytes(16)
    return f"sha256${salt.hex()}${hashlib.sha256(salt + pw.encode()).hexdigest()}"


def store_pbkdf2(pw: str, salt: bytes = None, iters: int = PBKDF2_ITERS) -> str:
    salt = salt or secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, iters)
    return f"pbkdf2_sha256${iters}${salt.hex()}${dk.hex()}"


def store_scrypt(pw: str, salt: bytes = None) -> str:
    salt = salt or secrets.token_bytes(16)
    dk = hashlib.scrypt(pw.encode(), salt=salt, dklen=32, **SCRYPT)
    return f"scrypt${SCRYPT['n']}${salt.hex()}${dk.hex()}"


def verify_pbkdf2(pw: str, stored: str) -> bool:
    _, iters, salt_hex, dk_hex = stored.split("$")
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt_hex), int(iters))
    return hmac.compare_digest(dk.hex(), dk_hex)   # constant-time comparison


# ── Attack side ─────────────────────────────────────────────────────────────
def load_wordlist():
    with open(os.path.join(HERE, "wordlist.txt"), encoding="utf-8") as fh:
        return [w.strip() for w in fh if w.strip() and not w.startswith("#")]


def mangle(word: str):
    """Common human patterns: Capitalize, add digits, years, and '!'."""
    forms = {word, word.capitalize(), word.upper()}
    out = set(forms)
    for f in forms:
        out.add(f + "!")
        for n in range(100):
            out.add(f"{f}{n}")
        for y in range(1990, 2031):
            out.add(f"{f}{y}")
            out.add(f"{f}{y}!")
    return out


def candidates():
    for w in load_wordlist():
        yield from mangle(w)


def dictionary_attack_unsalted(table: dict):
    """Hash each guess ONCE and look it up against every user at the same time."""
    reverse = {}
    for user, h in table.items():
        reverse.setdefault(h, []).append(user)
    cracked, tried = {}, 0
    t0 = time.perf_counter()
    for guess in candidates():
        tried += 1
        h = hashlib.sha256(guess.encode()).hexdigest()
        if h in reverse:
            for user in reverse[h]:
                cracked[user] = guess
    return cracked, tried, time.perf_counter() - t0


def rate(fn, seconds: float = 1.0) -> float:
    n, t0 = 0, time.perf_counter()
    while time.perf_counter() - t0 < seconds:
        fn()
        n += 1
    return n / (time.perf_counter() - t0)


def entropy_bits(pw: str) -> float:
    pools = [
        (string.ascii_lowercase, 26), (string.ascii_uppercase, 26),
        (string.digits, 10), (string.punctuation + " ", 33),
    ]
    size = sum(n for chars, n in pools if any(c in chars for c in pw))
    return len(pw) * math.log2(size) if size else 0.0


def human(seconds: float) -> str:
    if seconds >= 31_557_600 * 1e6:
        return f"{seconds / 31_557_600:.1e} years"
    for unit, s in (("years", 31_557_600), ("days", 86_400), ("hours", 3600), ("min", 60)):
        if seconds >= s:
            return f"{seconds / s:,.1f} {unit}"
    return f"{seconds:,.2f} s"


# ── Commands ────────────────────────────────────────────────────────────────
def cmd_speed(_args=None):
    salt = secrets.token_bytes(16)
    schemes = [
        ("SHA-256 (fast, unsalted)", lambda: hashlib.sha256(b"guess123").digest(), 1.0),
        (f"PBKDF2-SHA256 ({PBKDF2_ITERS:,} iters)", lambda: hashlib.pbkdf2_hmac("sha256", b"guess123", salt, PBKDF2_ITERS), 3.0),
        ("scrypt (N=16384, r=8)", lambda: hashlib.scrypt(b"guess123", salt=salt, dklen=32, **SCRYPT), 3.0),
    ]
    results = []
    print(f"{'scheme':38} {'guesses/s (1 CPU core)':>24}")
    for name, fn, secs in schemes:
        r = rate(fn, secs)
        results.append((name, r))
        print(f"{name:38} {r:>24,.1f}")
    return results


def cmd_demo(_args):
    print("== 1. The same users stored four ways ==")
    plain = {u: store_plain_sha256(p) for u, p in USERS.items()}
    print(f"unsalted SHA-256   alice: {plain['alice'][:24]}...")
    print(f"                   dave:  {plain['dave'][:24]}...   <- identical: same password!")
    s1, s2 = store_salted_sha256("sunshine"), store_salted_sha256("sunshine")
    print(f"salted SHA-256     alice: ...{s1.split('$')[2][:24]}...")
    print(f"                   dave:  ...{s2.split('$')[2][:24]}...   <- different salts hide the match")
    pb = store_pbkdf2("sunshine")
    print(f"PBKDF2 record:     {pb[:60]}...")
    print(f"verify 'sunshine': {verify_pbkdf2('sunshine', pb)}   verify 'Sunshine': {verify_pbkdf2('Sunshine', pb)}")

    print("\n== 2. Dictionary attack on the leaked UNSALTED table ==")
    words = load_wordlist()
    total = sum(len(mangle(w)) for w in words)
    print(f"{len(words)} base words x mangling rules = {total:,} guesses")
    cracked, tried, dt = dictionary_attack_unsalted(plain)
    for user in USERS:
        print(f"  {user:6} {'CRACKED -> ' + cracked[user] if user in cracked else 'not found'}")
    print(f"cracked {len(cracked)}/{len(USERS)} accounts in {dt:.2f} s ({tried / dt:,.0f} guesses/s, one CPU core)")

    print("\n== 3. The same guess list against slow, salted hashes ==")
    speeds = cmd_speed()
    for name, r in speeds[1:]:
        per_user = total / r
        print(f"  {name:38} {human(per_user)} per user, x {len(USERS)} users (no sharing: each salt is unique)")

    print("\n== 4. Strength of the passwords that survived ==")
    for user in USERS:
        if user not in cracked:
            pw = USERS[user]
            print(f"  {user:6} {len(pw):2d} chars  ~{entropy_bits(pw):5.1f} bits (character-pool estimate)")
    print("  note: the pool estimate overrates human choices; a random 4-word passphrase is ~51.7 bits")


def cmd_entropy(args):
    for pw in args.passwords:
        bits = entropy_bits(pw)
        print(f"{pw!r:34} {len(pw):2d} chars  ~{bits:5.1f} bits  "
              f"(~{human(2 ** bits / 1e10)} at 10^10 guesses/s)")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Password storage lab")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo")
    sub.add_parser("speed")
    e = sub.add_parser("entropy")
    e.add_argument("passwords", nargs="+")
    args = ap.parse_args()
    {"demo": cmd_demo, "speed": cmd_speed, "entropy": cmd_entropy}[args.cmd](args)


if __name__ == "__main__":
    main()
