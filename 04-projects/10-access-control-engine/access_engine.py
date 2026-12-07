#!/usr/bin/env python3
"""
access_engine.py: a small RBAC + ABAC policy decision point.

  python access_engine.py test                       # run the test requests in policy.json
  python access_engine.py ask lee edit grade:CS101-0042 term_open=true device_managed=true
  python access_engine.py sod                        # separation-of-duties conflicts
  python access_engine.py review                     # leavers, dormant and risky accounts
  python access_engine.py demo                       # all of the above

How a request is decided (the order matters):
  1. RBAC   some role of the user must grant  action:resource_type
  2. DENY   any matching deny rule wins, whatever else is true
  3. ALLOW  some allow rule for this action/resource must have ALL conditions true
  4. otherwise DENY (default deny; a missing attribute never counts as true)

Condition format: [left, operator, right]. A string that starts with
"user.", "resource." or "context." is looked up; anything else is a literal.
Operators: == != < <= > >= in not_in contains
"""
import argparse
import json
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
MISSING = object()
OPS = {
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
    "in": lambda a, b: a in b,
    "not_in": lambda a, b: a not in b,
    "contains": lambda a, b: b in a,
}


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def permissions(policy, user):
    perms = set()
    for role in user.get("roles", []):
        perms.update(policy["roles"].get(role, []))
    return perms


def resolve(term, env):
    if isinstance(term, str) and term.split(".")[0] in env and "." in term:
        scope, key = term.split(".", 1)
        return env[scope].get(key, MISSING)
    return term


def holds(cond, env):
    left, op, right = cond
    a, b = resolve(left, env), resolve(right, env)
    if a is MISSING or b is MISSING:
        return False                       # fail closed on missing attributes
    try:
        return bool(OPS[op](a, b))
    except TypeError:
        return False


def show(cond, env):
    left, op, right = cond
    a = resolve(left, env)
    a = "<missing>" if a is MISSING else json.dumps(a)
    return f"{left} {op} {json.dumps(right) if not isinstance(right, str) else right}  (got {a})"


def decide(policy, username, action, resource_id, context):
    """Return (decision, list of reasons)."""
    user = policy["users"].get(username)
    resource = policy["resources"].get(resource_id)
    if user is None or resource is None:
        return "DENY", [f"unknown {'user' if user is None else 'resource'}"]
    perm = f"{action}:{resource['type']}"
    if perm not in permissions(policy, user):
        return "DENY", [f"RBAC: no role of {username} {user['roles']} grants {perm}"]
    env = {"user": {**user, "name": username}, "resource": resource, "context": context}
    rules = [r for r in policy["rules"] if r["action"] == action and r["resource"] == resource["type"]]
    for r in rules:
        if r["effect"] == "deny" and all(holds(c, env) for c in r["when"]):
            return "DENY", [f"deny rule '{r['id']}' matched: {r.get('why', '')}".rstrip(": ")]
    failures = []
    for r in rules:
        if r["effect"] != "allow":
            continue
        failed = [c for c in r["when"] if not holds(c, env)]
        if not failed:
            return "ALLOW", [f"RBAC grants {perm}; rule '{r['id']}' satisfied"]
        failures.append(f"rule '{r['id']}' fails on {show(failed[0], env)}")
    return "DENY", failures or [f"no allow rule covers {perm} (default deny)"]


def parse_context(pairs):
    ctx = {}
    for p in pairs:
        k, _, v = p.partition("=")
        ctx[k] = json.loads(v) if v in ("true", "false", "null") or v.lstrip("-").isdigit() else v
    return ctx


# ── Commands ────────────────────────────────────────────────────────────────
def cmd_test(policy):
    print(f"{'result':6} {'decision':8} request")
    passed = 0
    for t in policy["tests"]:
        decision, reasons = decide(policy, t["user"], t["action"], t["resource"], t["context"])
        ok = decision == t["expect"]
        passed += ok
        print(f"{'PASS' if ok else 'FAIL':6} {decision:8} {t['user']} {t['action']} {t['resource']}  ({t['note']})")
        print(f"{'':15}-> {reasons[0]}")
    print(f"\n{passed}/{len(policy['tests'])} test requests decided as expected")
    return passed == len(policy["tests"])


def cmd_sod(policy):
    print("Separation-of-duties review (static: from role assignments)")
    found = 0
    for name, user in policy["users"].items():
        perms = permissions(policy, user)
        for a, b, why in policy["sod_conflicts"]:
            if a in perms and b in perms:
                found += 1
                print(f"  CONFLICT  {name:6} {user['roles']}: {a} + {b} -> {why}")
    print(f"  {found} conflict(s). Dynamic SoD (the 'entered_by != user.name' condition)"
          " still blocks self-approval at request time.")


def cmd_review(policy):
    today = date.fromisoformat(policy["review_date"])
    limit = policy["dormant_days"]
    privileged = set(policy["privileged_roles"])
    print(f"Access review as of {today} (dormant = no sign-in for {limit}+ days)")
    for name, user in policy["users"].items():
        issues = []
        if user["status"] == "terminated" and user["roles"]:
            issues.append(f"LEAVER     terminated but still holds {user['roles']}: remove all access now")
        if user["status"] == "inactive" and user["roles"]:
            issues.append("INACTIVE   on leave: confirm access is suspended, not just unused")
        idle = (today - date.fromisoformat(user["last_login"])).days
        if idle >= limit and user["status"] == "active":
            issues.append(f"DORMANT    active account unused for {idle} days: disable or justify")
        if privileged & set(user["roles"]) and not user.get("mfa"):
            issues.append("NO-MFA     privileged account without MFA")
        for issue in issues:
            print(f"  {name:6} {issue}")
    print("  (every finding needs an owner, a decision and a date; that record is the audit evidence)")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="RBAC + ABAC policy engine")
    ap.add_argument("--policy", default=os.path.join(HERE, "policy.json"))
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test")
    a = sub.add_parser("ask")
    a.add_argument("user")
    a.add_argument("action")
    a.add_argument("resource")
    a.add_argument("context", nargs="*", help="key=value pairs, e.g. term_open=true")
    sub.add_parser("sod")
    sub.add_parser("review")
    sub.add_parser("demo")
    args = ap.parse_args()
    policy = load(args.policy)

    if args.cmd == "test":
        sys.exit(0 if cmd_test(policy) else 1)
    elif args.cmd == "ask":
        decision, reasons = decide(policy, args.user, args.action, args.resource,
                                   parse_context(args.context))
        print(decision)
        for r in reasons:
            print("  " + r)
    elif args.cmd == "sod":
        cmd_sod(policy)
    elif args.cmd == "review":
        cmd_review(policy)
    else:
        print("== Test requests ==")
        cmd_test(policy)
        print("\n== SoD ==")
        cmd_sod(policy)
        print("\n== Review ==")
        cmd_review(policy)


if __name__ == "__main__":
    main()
