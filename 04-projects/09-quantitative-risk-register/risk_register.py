#!/usr/bin/env python3
"""
risk_register.py: a quantitative risk register with control cost-benefit.

  python risk_register.py                     # analyze risks.csv, budget $60,000
  python risk_register.py --budget 100000
  python risk_register.py --csv my_risks.csv

For every risk it computes:
  SLE = AV x EF          ALE = SLE x ARO          qualitative score = L x I
  ALE after the proposed control, the control's annual net value
  (ALE before - ALE after - cost), and ROSI = net value / cost.
Then it picks controls to fund within the budget (best ROSI first) and
writes output/risk_register_report.csv.
"""
import argparse
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def money(x: float) -> str:
    return f"-${-x:,.0f}" if x < 0 else f"${x:,.0f}"


def level(score: int) -> str:
    return "High" if score >= 15 else "Medium" if score >= 8 else "Low"


def num(text: str) -> float:
    """Accept 0.25, 25%, or a fraction such as 1/3 (handy for 'once every 3 years')."""
    text = text.strip()
    if text.endswith("%"):
        return float(text[:-1]) / 100
    if "/" in text:
        a, b = text.split("/")
        return float(a) / float(b)
    return float(text)


def analyze(rows):
    out = []
    for r in rows:
        av, ef, aro = num(r["av"]), num(r["ef"]), num(r["aro"])
        cost = num(r["control_cost"])
        ef2, aro2 = num(r["ef_after"]), num(r["aro_after"])
        sle = av * ef
        ale = sle * aro
        ale_after = av * ef2 * aro2
        reduction = ale - ale_after
        net = reduction - cost
        score = int(r["likelihood"]) * int(r["impact"])
        out.append({**r, "sle": sle, "ale": ale, "ale_after": ale_after,
                    "reduction": reduction, "cost": cost, "net": net,
                    "rosi": net / cost if cost else 0.0, "score": score,
                    "level": level(score)})
    return out


def choose(risks, budget):
    funded, spent = [], 0.0
    for r in sorted(risks, key=lambda r: r["rosi"], reverse=True):
        if r["net"] <= 0:
            continue
        if spent + r["cost"] <= budget:
            funded.append(r)
            spent += r["cost"]
    return funded, spent


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Quantitative risk register")
    ap.add_argument("--csv", default=os.path.join(HERE, "risks.csv"))
    ap.add_argument("--budget", type=float, default=60000)
    args = ap.parse_args()

    with open(args.csv, newline="", encoding="utf-8") as fh:
        risks = analyze(list(csv.DictReader(fh)))

    print("== Risk register (sorted by ALE) ==")
    print(f"{'id':3} {'asset':18} {'SLE':>11} {'ARO':>6} {'ALE':>10}  {'LxI':>4} level")
    for r in sorted(risks, key=lambda r: r["ale"], reverse=True):
        print(f"{r['id']:3} {r['asset']:18} {money(r['sle']):>11} {num(r['aro']):>6.3g} "
              f"{money(r['ale']):>10}  {r['score']:>4} {r['level']}")
    total = sum(r["ale"] for r in risks)
    print(f"{'':3} {'TOTAL':18} {'':>11} {'':>6} {money(total):>10}")

    print("\n== Proposed controls: cost-benefit ==")
    print(f"{'id':3} {'control':44} {'cost':>8} {'ALE after':>10} {'net value':>11} {'ROSI':>7}")
    for r in sorted(risks, key=lambda r: r["net"], reverse=True):
        print(f"{r['id']:3} {r['control'][:44]:44} {money(r['cost']):>8} {money(r['ale_after']):>10} "
              f"{money(r['net']):>11} {r['rosi']:>7.0%}")

    funded, spent = choose(risks, args.budget)
    print(f"\n== Funding plan: budget {money(args.budget)} (best ROSI first, positive net value only) ==")
    for r in funded:
        print(f"  FUND    {r['id']}  {r['control']}  ({money(r['cost'])})")
    for r in risks:
        if r in funded:
            continue
        if r["net"] <= 0:
            why = f"net value {money(r['net'])}: costs at least as much as it saves"
        else:
            why = "positive value but doesn't fit the remaining budget"
        print(f"  DEFER   {r['id']}  {r['control']}  ({why})")
    residual = sum(r["ale_after"] if r in funded else r["ale"] for r in risks)
    print(f"spent {money(spent)} of {money(args.budget)}; "
          f"total ALE falls from {money(total)} to {money(residual)}")

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    out_path = os.path.join(HERE, "output", "risk_register_report.csv")
    cols = ["id", "asset", "threat", "owner", "sle", "ale", "score", "level", "control",
            "cost", "ale_after", "net", "rosi"]
    with open(out_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols + ["funded"])
        for r in risks:
            w.writerow([round(r[c], 4) if isinstance(r[c], float) else r[c] for c in cols]
                       + ["yes" if r in funded else "no"])
    print(f"\nreport written to output/risk_register_report.csv")


if __name__ == "__main__":
    main()
