#!/usr/bin/env python3
"""Post-construction cleaning bid estimator for commercial projects.

Estimates a planning range for rough, final and touch-up cleaning based on
square footage and facility type. Python standard library only.

Web version: https://subpermits.com/tools/post-construction-cleaning-calculator/

Examples:
    python tools/cleaning_bid_estimator.py --sqft 12000 --facility restaurant
    python tools/cleaning_bid_estimator.py --sqft 40000 --facility medical --phase rough final touchup --json
"""
import argparse
import json
import sys

# key: (label, low $/sqft, high $/sqft, sq ft cleaned per worker day)
PHASES = {
    "rough": ("Rough clean", 0.10, 0.20, 4000),
    "final": ("Final clean", 0.20, 0.40, 2500),
    "touchup": ("Touch-up clean", 0.05, 0.12, 6000),
}
PHASE_NOTES = {
    "rough": "Debris, dust and packaging removal after drywall and rough trades, before flooring and finishes.",
    "final": "Detailed clean of every surface, fixture, window, floor and vent before inspection and handover.",
    "touchup": "A short pass right before move-in or the owner walkthrough, after punch list work.",
}
# key: (label, complexity multiplier)
FACILITIES = {
    "office": ("Office build-out", 1.0),
    "retail": ("Retail store", 1.0),
    "restaurant": ("Restaurant or cafe", 1.25),
    "medical": ("Medical or dental clinic", 1.35),
    "school": ("School or daycare", 1.1),
    "multifamily": ("Multifamily common areas", 1.15),
    "warehouse": ("Warehouse or industrial", 0.6),
}
MIN_PER_PHASE = 350
MIN_SQFT, MAX_SQFT = 500, 2_000_000


def estimate(sqft, facility="office", phases=("rough", "final")):
    """Return a dict with per phase lines and totals. Raises ValueError on bad input."""
    if facility not in FACILITIES:
        raise ValueError(f"unknown facility '{facility}', use one of: {', '.join(FACILITIES)}")
    bad = [p for p in phases if p not in PHASES]
    if bad or not phases:
        raise ValueError(f"phases must be chosen from: {', '.join(PHASES)}")
    if not MIN_SQFT <= sqft <= MAX_SQFT:
        raise ValueError(f"sqft must be between {MIN_SQFT:,} and {MAX_SQFT:,}")
    mult = FACILITIES[facility][1]
    lines, lo_total, hi_total, days_total = [], 0, 0, 0.0
    for key in dict.fromkeys(phases):
        label, lo, hi, per_day = PHASES[key]
        lo_v = max(round(sqft * lo * mult), MIN_PER_PHASE)
        hi_v = max(round(sqft * hi * mult), MIN_PER_PHASE + 150)
        days = sqft * mult / per_day
        lines.append({"phase": key, "label": label, "low_usd": lo_v, "high_usd": hi_v,
                      "worker_days": max(round(days, 1), 0.5)})
        lo_total += lo_v
        hi_total += hi_v
        days_total += days
    return {
        "facility": facility,
        "facility_label": FACILITIES[facility][0],
        "sqft": sqft,
        "lines": lines,
        "low_usd": lo_total,
        "high_usd": hi_total,
        "cents_per_sqft": [round(100 * lo_total / sqft), round(100 * hi_total / sqft)],
        "worker_days": max(round(days_total, 1), 0.5),
    }


def render(result):
    out = [f"Post-construction cleaning estimate: {result['facility_label']}, {result['sqft']:,} sq ft", ""]
    for ln in result["lines"]:
        out.append(f"  {ln['label']:<16} ${ln['low_usd']:>9,} to ${ln['high_usd']:>9,}   ~{ln['worker_days']} worker days")
    out.append("")
    out.append(f"  Total            ${result['low_usd']:>9,} to ${result['high_usd']:>9,}")
    lo_c, hi_c = result["cents_per_sqft"]
    out.append(f"  Rate             {lo_c} to {hi_c} cents per sq ft, ~{result['worker_days']} worker days")
    out.append("")
    out.append("Planning range based on typical 2026 US commercial rates. Adjust for local labor costs.")
    out.append("Find projects that need this work: https://subpermits.com/industries/#post-construction-cleaning-leads")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Estimate a post-construction cleaning bid for a commercial project.")
    p.add_argument("--sqft", type=int, required=True, help="Project floor area in square feet")
    p.add_argument("--facility", default="office", choices=FACILITIES, help="Facility type (default: office)")
    p.add_argument("--phase", nargs="+", default=["rough", "final"], choices=PHASES,
                   help="One or more cleaning phases (default: rough final)")
    p.add_argument("--json", action="store_true", help="Print JSON instead of a text table")
    args = p.parse_args(argv)
    try:
        result = estimate(args.sqft, args.facility, args.phase)
    except ValueError as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
