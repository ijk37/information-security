#!/usr/bin/env python3
"""
totp.py: HOTP (RFC 4226) and TOTP (RFC 6238) from scratch.

  python totp.py --selftest                 # check against the RFC test vectors
  python totp.py new --account alice@example.com   # make a secret + otpauth:// URI
  python totp.py code --secret JBSWY3DPEHPK3PXP    # current 6-digit code
  python totp.py verify --secret JBSWY3DPEHPK3PXP --code 123456

Works with any standard authenticator app (scan the otpauth:// URI as a QR
code with any QR generator).
"""
import argparse
import base64
import hashlib
import hmac
import secrets
import struct
import sys
import time
from urllib.parse import quote

ALGOS = {"SHA1": hashlib.sha1, "SHA256": hashlib.sha256, "SHA512": hashlib.sha512}


def hotp(key: bytes, counter: int, digits: int = 6, algo: str = "SHA1") -> str:
    """RFC 4226: HMAC the 8-byte counter, then dynamically truncate."""
    mac = hmac.new(key, struct.pack(">Q", counter), ALGOS[algo]).digest()
    offset = mac[-1] & 0x0F                       # low 4 bits of the last byte
    code = struct.unpack(">I", mac[offset:offset + 4])[0] & 0x7FFFFFFF
    return str(code % 10 ** digits).zfill(digits)


def totp(key: bytes, t: float = None, step: int = 30, digits: int = 6,
         algo: str = "SHA1", t0: int = 0) -> str:
    """RFC 6238: HOTP where the counter is the number of `step`-second intervals."""
    t = time.time() if t is None else t
    return hotp(key, int((t - t0) // step), digits, algo)


def verify(key: bytes, code: str, t: float = None, window: int = 1, step: int = 30) -> int:
    """Accept codes from `window` steps either side (clock drift). Return offset or None."""
    t = time.time() if t is None else t
    for offset in range(-window, window + 1):
        candidate = totp(key, t + offset * step, step)
        if hmac.compare_digest(candidate, code):
            return offset
    return None


def b32_secret(nbytes: int = 20) -> str:
    return base64.b32encode(secrets.token_bytes(nbytes)).decode().rstrip("=")


def b32_decode(secret: str) -> bytes:
    s = secret.replace(" ", "").upper()
    return base64.b32decode(s + "=" * (-len(s) % 8))


def selftest() -> bool:
    ok = True
    # RFC 4226 Appendix D: HOTP, secret "12345678901234567890"
    key = b"12345678901234567890"
    expected = ["755224", "287082", "359152", "969429", "338314",
                "254676", "287922", "162583", "399871", "520489"]
    print("RFC 4226 HOTP vectors")
    for i, exp in enumerate(expected):
        got = hotp(key, i)
        ok &= got == exp
        print(f"  counter {i}: {got}  {'ok' if got == exp else 'FAIL (expected ' + exp + ')'}")

    # RFC 6238 Appendix B: TOTP, 8 digits, 30 s step
    keys = {"SHA1": b"12345678901234567890",
            "SHA256": b"12345678901234567890123456789012",
            "SHA512": b"1234567890123456789012345678901234567890123456789012345678901234"}
    vectors = [
        (59,          {"SHA1": "94287082", "SHA256": "46119246", "SHA512": "90693936"}),
        (1111111109,  {"SHA1": "07081804", "SHA256": "68084774", "SHA512": "25091201"}),
        (1111111111,  {"SHA1": "14050471", "SHA256": "67062674", "SHA512": "99943326"}),
        (1234567890,  {"SHA1": "89005924", "SHA256": "91819424", "SHA512": "93441116"}),
        (2000000000,  {"SHA1": "69279037", "SHA256": "90698825", "SHA512": "38618901"}),
        (20000000000, {"SHA1": "65353130", "SHA256": "77737706", "SHA512": "47863826"}),
    ]
    print("RFC 6238 TOTP vectors (8 digits)")
    for t, exp in vectors:
        row = []
        for algo in ("SHA1", "SHA256", "SHA512"):
            got = totp(keys[algo], t, digits=8, algo=algo)
            ok &= got == exp[algo]
            row.append(f"{algo} {got}{'' if got == exp[algo] else ' FAIL'}")
        print(f"  T={t:<11} counter={t // 30:<10} " + "  ".join(row))
    print("ALL VECTORS PASS" if ok else "SOME VECTORS FAILED")
    return ok


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="HOTP/TOTP authenticator")
    ap.add_argument("--selftest", action="store_true", help="run RFC test vectors")
    sub = ap.add_subparsers(dest="cmd")
    n = sub.add_parser("new", help="generate a secret and otpauth:// URI")
    n.add_argument("--account", default="student@example.com")
    n.add_argument("--issuer", default="InfoSec Lab")
    c = sub.add_parser("code", help="print the current code")
    c.add_argument("--secret", required=True)
    c.add_argument("--time", type=float, help="Unix time (default: now)")
    v = sub.add_parser("verify", help="check a code (±1 step)")
    v.add_argument("--secret", required=True)
    v.add_argument("--code", required=True)
    args = ap.parse_args()

    if args.selftest:
        sys.exit(0 if selftest() else 1)
    if args.cmd == "new":
        secret = b32_secret()
        uri = (f"otpauth://totp/{quote(args.issuer)}:{quote(args.account)}"
               f"?secret={secret}&issuer={quote(args.issuer)}&algorithm=SHA1&digits=6&period=30")
        print(f"secret (base32): {secret}")
        print(f"otpauth URI:     {uri}")
        print("keep the secret private: anyone who has it can generate your codes")
    elif args.cmd == "code":
        t = args.time if args.time is not None else time.time()
        print(f"{totp(b32_decode(args.secret), t)}  (valid for {30 - int(t) % 30} more s)")
    elif args.cmd == "verify":
        off = verify(b32_decode(args.secret), args.code)
        print("REJECTED" if off is None else f"ACCEPTED (time-step offset {off:+d})")
        sys.exit(0 if off is not None else 1)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
