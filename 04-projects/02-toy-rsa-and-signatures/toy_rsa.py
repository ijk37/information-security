#!/usr/bin/env python3
"""
toy_rsa.py: RSA from scratch, for learning only.

  python toy_rsa.py classroom          # the p=7, q=13 worked example
  python toy_rsa.py keygen --bits 64   # generate a toy key pair (seeded)
  python toy_rsa.py demo               # encrypt, sign, verify, attack

Never use this for real security: there is no padding (OAEP/PSS), the
primes are tiny, and the random generator is seeded for reproducibility.
"""
import argparse
import hashlib
import math
import random
import sys
import time

# Deterministic Miller–Rabin witnesses: correct for every n < 3.3 × 10^24.
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits: int, rng: random.Random) -> int:
    while True:
        candidate = rng.getrandbits(bits) | (1 << (bits - 1)) | 1   # top bit + odd
        if is_probable_prime(candidate):
            return candidate


def keygen(bits: int = 64, e: int = 65537, seed: int = 2026):
    """Return (n, e, d, p, q) with p, q each `bits` long."""
    rng = random.Random(seed)
    while True:
        p, q = random_prime(bits, rng), random_prime(bits, rng)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) == 1:
            d = pow(e, -1, phi)
            return p * q, e, d, p, q


def encrypt(m: int, e: int, n: int) -> int:
    if not 0 <= m < n:
        raise ValueError("message must be smaller than n")
    return pow(m, e, n)


def decrypt(c: int, d: int, n: int) -> int:
    return pow(c, d, n)


def text_to_int(s: str) -> int:
    return int.from_bytes(s.encode("utf-8"), "big")


def int_to_text(m: int) -> str:
    return m.to_bytes((m.bit_length() + 7) // 8, "big").decode("utf-8")


def digest_mod_n(message: bytes, n: int) -> int:
    """SHA-256 of the message, reduced mod n (toy-sized n can't hold 256 bits)."""
    return int.from_bytes(hashlib.sha256(message).digest(), "big") % n


def sign(message: bytes, d: int, n: int) -> int:
    return pow(digest_mod_n(message, n), d, n)


def verify(message: bytes, signature: int, e: int, n: int) -> bool:
    return pow(signature, e, n) == digest_mod_n(message, n)


def trial_factor(n: int):
    f = 3
    while f * f <= n:
        if n % f == 0:
            return f, n // f
        f += 2
    return None


# ── Commands ────────────────────────────────────────────────────────────────
def cmd_classroom(_args):
    p, q, e = 7, 13, 5
    n, phi = p * q, (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    print(f"p = {p}, q = {q}")
    print(f"N = p*q = {n}")
    print(f"phi(N) = (p-1)(q-1) = {phi}")
    print(f"e = {e}  (gcd(e, phi) = {math.gcd(e, phi)})")
    print(f"d = e^-1 mod phi = {d}   check: e*d mod phi = {e * d % phi}")
    m = 10
    c = encrypt(m, e, n)
    print(f"encrypt m = {m}:  c = {m}^{e} mod {n} = {c}")
    print(f"decrypt c = {c}:  m = {c}^{d} mod {n} = {decrypt(c, d, n)}")
    s = pow(9, d, n)
    print(f"sign m = 9:      s = 9^{d} mod {n} = {s}")
    print(f"verify:          s^{e} mod {n} = {pow(s, e, n)}  (matches 9)")


def cmd_keygen(args):
    n, e, d, p, q = keygen(args.bits, seed=args.seed)
    print(f"p ({p.bit_length()} bits) = {p}")
    print(f"q ({q.bit_length()} bits) = {q}")
    print(f"n ({n.bit_length()} bits) = {n}")
    print(f"e = {e}")
    print(f"d = {d}")


def cmd_demo(args):
    n, e, d, p, q = keygen(64, seed=args.seed)
    print(f"== Key pair (two 64-bit primes, seed {args.seed}) ==")
    print(f"n = {n}  ({n.bit_length()} bits)")
    print(f"e = {e}")

    print("\n== Encrypt / decrypt ==")
    msg = "MEET AT 9"
    m = text_to_int(msg)
    c = encrypt(m, e, n)
    print(f"message '{msg}' as integer m = {m}")
    print(f"ciphertext c = {c}")
    print(f"decrypted: '{int_to_text(decrypt(c, d, n))}'")

    print("\n== Textbook RSA is deterministic ==")
    print(f"encrypting the same message again gives the same c: {encrypt(m, e, n) == c}")
    print("-> an eavesdropper can confirm guesses; real RSA adds random OAEP padding")

    print("\n== Textbook RSA is malleable ==")
    c2 = (c * pow(2, e, n)) % n
    m2 = decrypt(c2, d, n)
    print(f"attacker multiplies c by 2^e mod n without knowing d")
    print(f"victim decrypts to {m2} = 2 x m: {m2 == 2 * m}")

    print("\n== Hash-then-sign ==")
    doc = b"Pay vendor 4417 the sum of $1,200"
    sig = sign(doc, d, n)
    print(f"signature = {sig}")
    print(f"verify original document: {verify(doc, sig, e, n)}")
    forged = b"Pay vendor 4417 the sum of $9,200"
    print(f"verify altered document:  {verify(forged, sig, e, n)}")

    print("\n== Why key size matters: factoring a small modulus ==")
    for bits in (16, 20, 24):
        sn, se, sd, sp, sq = keygen(bits, seed=7)
        t0 = time.perf_counter()
        fp, fq = trial_factor(sn)
        dt = time.perf_counter() - t0
        rec_d = pow(se, -1, (fp - 1) * (fq - 1))
        print(f"{2 * bits:3d}-bit n = {sn}: factored in {dt:.3f} s -> recovered d correct: {rec_d == sd}")
    print("each extra 8 bits of n multiplies trial-division work by ~16;")
    print("real keys use n of 2048+ bits, far beyond any known classical method")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Toy RSA for learning")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("classroom", help="the p=7, q=13 worked example")
    k = sub.add_parser("keygen", help="generate a toy key pair")
    k.add_argument("--bits", type=int, default=64, help="bits per prime")
    k.add_argument("--seed", type=int, default=2026)
    dm = sub.add_parser("demo", help="encrypt, sign, verify, and attack")
    dm.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args()
    {"classroom": cmd_classroom, "keygen": cmd_keygen, "demo": cmd_demo}[args.cmd](args)


if __name__ == "__main__":
    main()
