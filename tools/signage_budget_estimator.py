#!/usr/bin/env python3
"""Commercial signage budget estimator.

Estimates an installed budget for a storefront or building sign by sign type,
facade type and business type, including permit and engineering allowances.
Python standard library only.

Web version: https://subpermits.com/tools/commercial-signage-budget-estimator/

Examples:
    python tools/signage_budget_estimator.py --sign channel_lit --width 24 --facade strip --business restaurant
    python tools/signage_budget_estimator.py --sign monument --facade standalone --no-addons --json
"""
import argparse
import json
import sys

# key: (label, pricing kind, low, high, letter or face height in ft)
# kind "area" is priced per sq ft of sign face, kind "fixed" is priced per sign.
SIGN_TYPES = {
    "channel_lit": ("Illuminated channel letters", "area", 90, 160, 2.5),
    "channel_flat": ("Non-illuminated dimensional letters", "area", 40, 80, 2.0),
    "cabinet_lit": ("Illuminated cabinet (box) sign", "area", 55, 100, 3.0),
    "blade": ("Projecting blade sign", "fixed", 1800, 5500, 0),
    "monument": ("Monument sign", "fixed", 8000, 30000, 0),
    "pylon": ("Pylon sign", "fixed", 25000, 100000, 0),
    "window": ("Window graphics and vinyl", "area", 10, 18, 1.2),
}
# key: (label, installation multiplier)
FACADES = {
    "strip": ("Storefront in a strip center", 1.0),
    "standalone": ("Standalone pad building", 1.1),
    "office": ("Multi-story office building", 1.3),
    "mall": ("Indoor mall or lobby storefront", 0.9),
}
# key: (label, typical add-on, low, high)
BUSINESSES = {
    "retail": ("Retail store", "Window graphics and door vinyl", 600, 1800),
    "restaurant": ("Restaurant or cafe", "Blade sign and menu board allowance", 2200, 6000),
    "medical": ("Medical or professional office", "Suite, door and directory signage", 400, 1200),
    "auto": ("Auto service", "Pylon tenant panel and directional signs", 1200, 3500),
    "fitness": ("Fitness studio or gym", "Window graphics and interior wall graphics", 800, 2500),
    "bank": ("Bank or credit union", "ADA, door and directional signage", 1000, 3000),
}
MIN_WIDTH, MAX_WIDTH = 4, 80


def estimate(sign="channel_lit", width=20, facade="strip", business="retail", addons=True):
    """Return a dict with budget lines and totals. Raises ValueError on bad input."""
    for value, table, name in ((sign, SIGN_TYPES, "sign"), (facade, FACADES, "facade"), (business, BUSINESSES, "business")):
        if value not in table:
            raise ValueError(f"unknown {name} '{value}', use one of: {', '.join(table)}")
    if not MIN_WIDTH <= width <= MAX_WIDTH:
        raise ValueError(f"width must be between {MIN_WIDTH} and {MAX_WIDTH} ft")
    label, kind, lo, hi, height = SIGN_TYPES[sign]
    mult = FACADES[facade][1]
    if kind == "area":
        area = round(width * height, 1)
        main_lo, main_hi = area * lo * mult, area * hi * mult
        basis = f"{area:g} sq ft of sign face ({width} ft wide), ${lo} to ${hi} per sq ft installed"
    else:
        main_lo, main_hi = lo * mult, hi * mult
        basis = f"one {label.lower()}, fabricated and installed"
    permit_lo, permit_hi = (1500, 5000) if sign in ("monument", "pylon") else (400, 1500)
    lines = [
        {"label": label, "low_usd": int(round(main_lo, -1)), "high_usd": int(round(main_hi, -1))},
        {"label": "Sign permit, engineering and landlord review", "low_usd": permit_lo, "high_usd": permit_hi},
    ]
    if addons:
        _, a_label, a_lo, a_hi = BUSINESSES[business]
        lines.append({"label": a_label, "low_usd": a_lo, "high_usd": a_hi})
    return {
        "sign": sign, "sign_label": label,
        "facade": facade, "facade_label": FACADES[facade][0],
        "business": business, "business_label": BUSINESSES[business][0],
        "width_ft": width, "basis": basis, "lines": lines,
        "low_usd": sum(ln["low_usd"] for ln in lines),
        "high_usd": sum(ln["high_usd"] for ln in lines),
    }


def render(result):
    out = [f"Signage budget: {result['sign_label']}",
           f"{result['facade_label']}, {result['business_label'].lower()}",
           f"Basis: {result['basis']}", ""]
    for ln in result["lines"]:
        out.append(f"  {ln['label']:<46} ${ln['low_usd']:>8,} to ${ln['high_usd']:>8,}")
    out.append("")
    out.append(f"  {'Total':<46} ${result['low_usd']:>8,} to ${result['high_usd']:>8,}")
    out.append("")
    out.append("Planning range based on typical 2026 US installed prices. Local sign codes can change the scope.")
    out.append("Find projects that need this work: https://subpermits.com/industries/#commercial-signage-leads")
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description="Estimate an installed budget for commercial signage.")
    p.add_argument("--sign", default="channel_lit", choices=SIGN_TYPES, help="Sign type (default: channel_lit)")
    p.add_argument("--width", type=int, default=20, help="Sign width in ft for area priced signs (default: 20)")
    p.add_argument("--facade", default="strip", choices=FACADES, help="Facade type (default: strip)")
    p.add_argument("--business", default="retail", choices=BUSINESSES, help="Business type (default: retail)")
    p.add_argument("--no-addons", action="store_true", help="Leave out the typical add-on signage for the business")
    p.add_argument("--json", action="store_true", help="Print JSON instead of a text table")
    args = p.parse_args(argv)
    try:
        result = estimate(args.sign, args.width, args.facade, args.business, addons=not args.no_addons)
    except ValueError as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
