#!/usr/bin/env python3
"""
ciphers.py: Caesar and Vigenère ciphers, and how to break them.

Standard library only. Subcommands:

  python ciphers.py caesar  --shift 3 "ATTACK AT DAWN"
  python ciphers.py caesar  --shift 3 --decrypt "DWWDFN DW GDZQ"
  python ciphers.py crack-caesar "YMJ VZNHP GWTBS KTC"
  python ciphers.py vigenere --key KEY "HELLO"
  python ciphers.py vigenere --key KEY --decrypt "RIJVS"
  python ciphers.py kasiski  --file sample_vigenere.txt
  python ciphers.py crack-vigenere --file sample_vigenere.txt
  python ciphers.py demo
"""
import argparse
import math
import sys
from collections import Counter

# Relative letter frequencies of English text, in percent.
ENGLISH_FREQ = {
    "A": 8.167, "B": 1.492, "C": 2.782, "D": 4.253, "E": 12.702, "F": 2.228,
    "G": 2.015, "H": 6.094, "I": 6.966, "J": 0.153, "K": 0.772, "L": 4.025,
    "M": 2.406, "N": 6.749, "O": 7.507, "P": 1.929, "Q": 0.095, "R": 5.987,
    "S": 6.327, "T": 9.056, "U": 2.758, "V": 0.978, "W": 2.360, "X": 0.150,
    "Y": 1.974, "Z": 0.074,
}
ENGLISH_IOC = 0.0667   # index of coincidence of English
RANDOM_IOC = 1 / 26    # ~0.0385 for uniformly random letters


def letters_only(text: str) -> str:
    return "".join(c for c in text.upper() if "A" <= c <= "Z")


# ── Caesar ──────────────────────────────────────────────────────────────────
def shift_char(c: str, k: int) -> str:
    if "A" <= c <= "Z":
        return chr((ord(c) - 65 + k) % 26 + 65)
    if "a" <= c <= "z":
        return chr((ord(c) - 97 + k) % 26 + 97)
    return c


def caesar(text: str, shift: int) -> str:
    return "".join(shift_char(c, shift) for c in text)


def chi_squared(text: str) -> float:
    """How far the letter counts are from English (lower = more English-like)."""
    s = letters_only(text)
    n = len(s)
    if n == 0:
        return float("inf")
    counts = Counter(s)
    total = 0.0
    for letter, pct in ENGLISH_FREQ.items():
        expected = n * pct / 100
        total += (counts.get(letter, 0) - expected) ** 2 / expected
    return total


def english_score(text: str) -> float:
    """Negative log-likelihood of the letters under English frequencies.

    Lower = more English-like. Unlike chi-squared, this works well even on
    short messages, because every letter contributes its own probability.
    """
    s = letters_only(text)
    if not s:
        return float("inf")
    return -sum(math.log(ENGLISH_FREQ[c] / 100) for c in s) / len(s)


def crack_caesar(ciphertext: str):
    """Try all 26 shifts; rank candidates by how English they look."""
    results = []
    for k in range(26):
        candidate = caesar(ciphertext, -k)
        results.append((english_score(candidate), k, candidate))
    return sorted(results)


# ── Vigenère ────────────────────────────────────────────────────────────────
def vigenere(text: str, key: str, decrypt: bool = False) -> str:
    key = letters_only(key)
    if not key:
        raise ValueError("key must contain letters")
    out, i = [], 0
    for c in text:
        if c.isalpha() and c.isascii():
            k = ord(key[i % len(key)]) - 65
            out.append(shift_char(c, -k if decrypt else k))
            i += 1
        else:
            out.append(c)
    return "".join(out)


def index_of_coincidence(s: str) -> float:
    n = len(s)
    if n < 2:
        return 0.0
    counts = Counter(s)
    return sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))


def kasiski(ciphertext: str, seq_len: int = 3, max_factor: int = 16):
    """Distances between repeated sequences, and how often each factor divides them."""
    s = letters_only(ciphertext)
    positions = {}
    for i in range(len(s) - seq_len + 1):
        positions.setdefault(s[i:i + seq_len], []).append(i)
    distances = []
    for seq, pos in positions.items():
        if len(pos) > 1:
            distances += [b - a for a, b in zip(pos, pos[1:])]
    factor_counts = Counter()
    for d in distances:
        for f in range(2, max_factor + 1):
            if d % f == 0:
                factor_counts[f] += 1
    return distances, factor_counts


def column_iocs(ciphertext: str, max_len: int = 16):
    """Average index of coincidence of the columns for each candidate key length."""
    s = letters_only(ciphertext)
    table = []
    for L in range(1, max_len + 1):
        cols = [s[i::L] for i in range(L)]
        table.append((L, sum(index_of_coincidence(c) for c in cols) / L))
    return table


def guess_key_length(ciphertext: str, max_len: int = 16) -> int:
    """Smallest key length whose columns look like English (IoC near 0.067).

    Picking the SMALLEST qualifying length avoids choosing a multiple of the
    true length (a key of length 6 also makes lengths 12 and 18 look English).
    """
    table = column_iocs(ciphertext, max_len)
    threshold = (ENGLISH_IOC + RANDOM_IOC) / 2 + 0.008   # ~0.061
    for L, ioc in table:
        if ioc >= threshold:
            return L
    return max(table, key=lambda t: t[1])[0]


def crack_vigenere(ciphertext: str, key_len: int = None):
    s = letters_only(ciphertext)
    L = key_len or guess_key_length(ciphertext)
    key = ""
    for i in range(L):
        column = s[i::L]
        _, shift, _ = crack_caesar(column)[0]
        key += chr(65 + shift)
    return key, vigenere(ciphertext, key, decrypt=True)


# ── CLI ─────────────────────────────────────────────────────────────────────
def read_text(args) -> str:
    if getattr(args, "file", None):
        with open(args.file, encoding="utf-8") as fh:
            return fh.read()
    if args.text:
        return " ".join(args.text)
    sys.exit("provide text or --file")


def cmd_demo(_args):
    print("== Caesar ==")
    print("encrypt 'ATTACK AT DAWN' shift 3 ->", caesar("ATTACK AT DAWN", 3))
    secret = caesar("Meet me near the old station after the meeting ends", 7)
    print(f"ciphertext with unknown shift: {secret}")
    for score, k, cand in crack_caesar(secret)[:3]:
        print(f"   shift {k:2d}  score {score:5.2f}  {cand}")
    print("limitation: a pangram-like phrase full of rare letters fools frequency scoring:")
    fox = "YMJ VZNHP GWTBS KTC"
    ranked = crack_caesar(fox)
    rank5 = [k for _, k, _ in ranked].index(5) + 1
    print(f"   '{fox}' -> best guess '{ranked[0][2]}'; the true shift 5 ranks #{rank5}")

    print("\n== Vigenère ==")
    print("encrypt 'HELLO' key KEY  ->", vigenere("HELLO", "KEY"))
    print("decrypt 'RIJVS' key KEY  ->", vigenere("RIJVS", "KEY", decrypt=True))

    print("\n== Breaking the sample ciphertext (sample_vigenere.txt) ==")
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_vigenere.txt")
    with open(path, encoding="utf-8") as fh:
        ct = fh.read()
    print(f"ciphertext letters: {len(letters_only(ct))}")
    print(f"IoC of whole ciphertext: {index_of_coincidence(letters_only(ct)):.4f} "
          f"(English ~{ENGLISH_IOC}, random ~{RANDOM_IOC:.4f})")
    _, factors = kasiski(ct)
    print("Kasiski top factors:", ", ".join(f"{f}({n})" for f, n in factors.most_common(5)))
    print("avg column IoC by key length:")
    for L, ioc in column_iocs(ct, 12):
        bar = "#" * int(ioc * 400)
        print(f"   L={L:2d}  {ioc:.4f}  {bar}")
    key, plain = crack_vigenere(ct)
    print(f"guessed key length: {len(key)}   recovered key: {key}")
    print("plaintext (first 120 chars):")
    print("  ", plain.strip()[:120], "...")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Classical cipher toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("caesar", help="Caesar encrypt/decrypt")
    c.add_argument("--shift", type=int, required=True)
    c.add_argument("--decrypt", action="store_true")
    c.add_argument("text", nargs="*")
    c.add_argument("--file")

    cc = sub.add_parser("crack-caesar", help="brute-force a Caesar ciphertext")
    cc.add_argument("text", nargs="*")
    cc.add_argument("--file")
    cc.add_argument("--top", type=int, default=5)

    v = sub.add_parser("vigenere", help="Vigenère encrypt/decrypt")
    v.add_argument("--key", required=True)
    v.add_argument("--decrypt", action="store_true")
    v.add_argument("text", nargs="*")
    v.add_argument("--file")

    k = sub.add_parser("kasiski", help="Kasiski examination + IoC table")
    k.add_argument("text", nargs="*")
    k.add_argument("--file")

    cv = sub.add_parser("crack-vigenere", help="recover key and plaintext")
    cv.add_argument("text", nargs="*")
    cv.add_argument("--file")
    cv.add_argument("--key-len", type=int)

    sub.add_parser("demo", help="run every technique on built-in examples")

    args = p.parse_args()
    if args.cmd == "caesar":
        print(caesar(read_text(args), -args.shift if args.decrypt else args.shift))
    elif args.cmd == "crack-caesar":
        for score, shift, cand in crack_caesar(read_text(args))[: args.top]:
            print(f"shift {shift:2d}  score {score:5.2f}  {cand.strip()[:70]}")
    elif args.cmd == "vigenere":
        print(vigenere(read_text(args), args.key, decrypt=args.decrypt))
    elif args.cmd == "kasiski":
        ct = read_text(args)
        dists, factors = kasiski(ct)
        print(f"repeated trigram distances (first 15): {dists[:15]}")
        print("factor counts:", ", ".join(f"{f}:{n}" for f, n in factors.most_common(8)))
        for L, ioc in column_iocs(ct, 12):
            print(f"L={L:2d}  avg column IoC {ioc:.4f}")
    elif args.cmd == "crack-vigenere":
        key, plain = crack_vigenere(read_text(args), args.key_len)
        print(f"key: {key}\n")
        print(plain)
    elif args.cmd == "demo":
        cmd_demo(args)


if __name__ == "__main__":
    main()
