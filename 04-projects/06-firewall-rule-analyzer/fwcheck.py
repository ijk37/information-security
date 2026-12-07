#!/usr/bin/env python3
"""
fwcheck.py: audit a first-match firewall rule set.

  python fwcheck.py audit    rules.csv               # shadowed, redundant, risky rules
  python fwcheck.py simulate rules.csv packets.csv   # which rule decides each packet
  python fwcheck.py plan 10.0.0.0/23 --count 8       # split a block into equal subnets
  python fwcheck.py demo                             # all of the above on the samples

Rule file columns: id,action,proto,src,dst,dport,comment
  action  allow | deny
  proto   tcp | udp | icmp | any
  src/dst an IP, a CIDR block, or 'any'
  dport   a port, a range like 1024-65535, or 'any'
"""
import argparse
import csv
import ipaddress
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ANY_NET = ipaddress.ip_network("0.0.0.0/0")
SENSITIVE_PORTS = {22: "SSH", 23: "Telnet", 445: "SMB", 1433: "MSSQL",
                   3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL"}


class Rule:
    def __init__(self, row):
        self.id = int(row["id"])
        self.action = row["action"].strip().lower()
        self.proto = row["proto"].strip().lower()
        self.src = self._net(row["src"])
        self.dst = self._net(row["dst"])
        self.ports = self._ports(row["dport"])
        self.comment = row.get("comment", "").strip()
        self.raw = row

    @staticmethod
    def _net(text):
        text = text.strip().lower()
        return ANY_NET if text == "any" else ipaddress.ip_network(text, strict=False)

    @staticmethod
    def _ports(text):
        text = text.strip().lower()
        if text == "any":
            return (0, 65535)
        if "-" in text:
            lo, hi = text.split("-")
            return (int(lo), int(hi))
        return (int(text), int(text))

    def matches(self, proto, src, dst, port):
        return ((self.proto == "any" or self.proto == proto)
                and ipaddress.ip_address(src) in self.src
                and ipaddress.ip_address(dst) in self.dst
                and self.ports[0] <= port <= self.ports[1])

    def covers(self, other):
        """True if every packet `other` could match is also matched by self."""
        return ((self.proto == "any" or self.proto == other.proto)
                and other.src.subnet_of(self.src)
                and other.dst.subnet_of(self.dst)
                and self.ports[0] <= other.ports[0] and other.ports[1] <= self.ports[1])

    def text(self):
        r = self.raw
        return f"#{self.id:<2} {self.action:5} {self.proto:4} {r['src']:>12} -> {r['dst']:<12} port {r['dport']}"


def load_rules(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return [Rule(row) for row in csv.DictReader(fh)]


def audit(rules):
    findings = []
    for j, later in enumerate(rules):
        for earlier in rules[:j]:
            if earlier.covers(later):
                kind = "REDUNDANT" if earlier.action == later.action else "SHADOWED"
                why = ("same action, so it never changes the outcome" if kind == "REDUNDANT"
                       else f"rule #{earlier.id} {'allows' if earlier.action == 'allow' else 'denies'} all of its traffic first")
                findings.append((later.id, kind, f"covered by rule #{earlier.id}: {why}"))
                break
    for r in rules:
        if r.action != "allow":
            continue
        any_src = r.src == ANY_NET
        if any_src and r.dst == ANY_NET and r.ports == (0, 65535):
            findings.append((r.id, "RISKY", "allow ANY -> ANY on ANY port: the firewall is effectively off"))
            continue
        if any_src:
            exposed = [f"{p}/{name}" for p, name in SENSITIVE_PORTS.items()
                       if r.ports[0] <= p <= r.ports[1]]
            if exposed:
                findings.append((r.id, "RISKY", "admin/data service open to any source: " + ", ".join(exposed)))
        if "temp" in r.comment.lower():
            findings.append((r.id, "REVIEW", f"marked temporary: '{r.comment}'"))
    last = rules[-1] if rules else None
    if not (last and last.action == "deny" and last.covers(Rule(
            {"id": "0", "action": "deny", "proto": "any", "src": "any", "dst": "any", "dport": "any"}))):
        findings.append((0, "MISSING", "no explicit default-deny rule at the end"))
    return sorted(findings, key=lambda f: (f[0], f[1]))


def simulate(rules, packets_path):
    with open(packets_path, newline="", encoding="utf-8") as fh:
        packets = list(csv.DictReader(fh))
    results = []
    for p in packets:
        port = int(p["dport"])
        hit = next((r for r in rules if r.matches(p["proto"], p["src"], p["dst"], port)), None)
        decision = hit.action.upper() if hit else "DENY"
        by = f"rule #{hit.id}" if hit else "implicit deny"
        results.append((p, decision, by))
    return results


def plan(block, count):
    net = ipaddress.ip_network(block, strict=False)
    extra = (count - 1).bit_length()
    new_prefix = net.prefixlen + extra
    subnets = list(net.subnets(new_prefix=new_prefix))
    return new_prefix, subnets


def print_audit(rules):
    print("Rule set:")
    for r in rules:
        print("  " + r.text() + f"   ({r.comment})")
    print("\nFindings:")
    for rid, kind, msg in audit(rules):
        label = f"rule #{rid}" if rid else "rule set"
        print(f"  {kind:9} {label:9} {msg}")


def print_simulation(rules, packets_path):
    print(f"{'decision':8} {'by':14} packet")
    for p, decision, by in simulate(rules, packets_path):
        print(f"{decision:8} {by:14} {p['proto']} {p['src']} -> {p['dst']}:{p['dport']}  ({p['note']})")


def print_plan(block, count):
    prefix, subnets = plan(block, count)
    print(f"{block} into {count} subnets -> /{prefix} "
          f"({subnets[0].num_addresses} addresses, {subnets[0].num_addresses - 2} usable hosts each)")
    for s in subnets[:count]:
        hosts = list(s.hosts())
        print(f"  {str(s):18} hosts {hosts[0]} - {hosts[-1]}   broadcast {s.broadcast_address}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="First-match firewall rule auditor")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("audit")
    a.add_argument("rules")
    s = sub.add_parser("simulate")
    s.add_argument("rules")
    s.add_argument("packets")
    pl = sub.add_parser("plan")
    pl.add_argument("block")
    pl.add_argument("--count", type=int, required=True)
    sub.add_parser("demo")
    args = ap.parse_args()

    if args.cmd == "audit":
        print_audit(load_rules(args.rules))
    elif args.cmd == "simulate":
        print_simulation(load_rules(args.rules), args.packets)
    elif args.cmd == "plan":
        print_plan(args.block, args.count)
    else:
        rules = load_rules(os.path.join(HERE, "rules.csv"))
        print("== Audit ==")
        print_audit(rules)
        print("\n== Simulation (top-down, first match wins) ==")
        print_simulation(rules, os.path.join(HERE, "packets.csv"))
        print("\n== Subnet planning ==")
        print_plan("192.168.10.0/24", 4)
        print()
        print_plan("10.0.0.0/23", 8)


if __name__ == "__main__":
    main()
