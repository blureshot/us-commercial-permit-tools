#!/usr/bin/env python3
"""Rule based scope tagger for commercial building permit descriptions.

Reads a CSV file with a free text description column and adds the service
trades a project is likely to need: cleaning, signage, low-voltage, roofing,
fire protection, dumpsters, flooring, HVAC and more. Python standard library only.

Examples:
    python tools/permit_scope_tagger.py samples/us_commercial_permits_sample.csv --column clean_summary
    python tools/permit_scope_tagger.py permits.csv -c description -o tagged.csv --min-score 2
    echo "Tenant improvement for a new restaurant with hood and signage" | python tools/permit_scope_tagger.py --text -
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter

# Each trade has weighted keyword patterns. A project gets the tag when the
# summed weight reaches the minimum score (default 2).
TRADES = {
    "cleaning": {
        "label": "Post-construction cleaning",
        "patterns": {r"NEW_BUILD": 2, r"tenant improvement|build[- ]?out|finish[- ]?out": 2,
                     r"interior (alteration|renovation|remodel)s?": 2, r"renovat|remodel|rehab": 1, r"interior (completion|finish)|upfit": 2, r"change of (use|occupancy)": 1,
                     r"certificate of occupancy": 2, r"cleaning": 2},
    },
    "signage": {
        "label": "Commercial signage",
        "patterns": {r"\bsigns?\b|signage": 3, r"channel letters?|monument|pylon|awning": 3, r"storefront": 1,
                     r"restaurant|retail|cafe|salon|store\b|shop\b|bank|clinic|gym|fitness": 1,
                     r"new (business|tenant)|change of (use|occupancy)": 1},
    },
    "low_voltage": {
        "label": "Security and low-voltage",
        "patterns": {r"low[- ]voltage|data|cabling|wiring for (data|voice)|structured cabling": 3,
                     r"access control|cctv|camera|security system|intrusion|intercom": 3, r"\bav\b|audio[- ]?visual": 2,
                     r"office|tenant improvement": 1},
    },
    "dumpster": {
        "label": "Dumpster and debris removal",
        "patterns": {r"demoli|demo\b|gut (renovation|rehab)|tear[- ]?off": 3, r"debris|dumpster|roll[- ]?off": 3,
                     r"NEW_BUILD": 1, r"remove (existing)?": 1, r"asbestos|abatement": 2},
    },
    "flooring_painting": {
        "label": "Flooring and painting",
        "patterns": {r"floor(ing)?\b(?! area)|carpet|tile|\bvct\b|epoxy|terrazzo": 2, r"paint|drywall|sheetrock|finishes": 2,
                     r"interior (alteration|renovation|remodel)|tenant improvement|finish[- ]?out|build[- ]?out": 1},
    },
    "hvac": {
        "label": "HVAC and mechanical",
        "patterns": {r"hvac|mechanical|air handl|rtu|rooftop unit|ductwork|chiller|boiler|heat pump|condens": 3,
                     r"ventilation|exhaust|kitchen hood|\bhood\b|mep\b": 2, r"NEW_BUILD": 1},
    },
    "roofing": {
        "label": "Roofing",
        "patterns": {r"\broof(ing)?\b|re-?roof|reroof|shingle|membrane|\btpo\b|epdm|built[- ]up": 3,
                     r"NEW_BUILD": 1},
    },
    "fire_protection": {
        "label": "Fire protection",
        "patterns": {r"sprinkler|fire (alarm|protection|suppression)|standpipe|fire pump": 3, r"ansul|hood suppression": 3,
                     r"NEW_BUILD": 1, r"change of (use|occupancy)": 1, r"high[- ]pile": 2},
    },
    "glass": {
        "label": "Glass and storefronts",
        "patterns": {r"storefront|curtain ?wall|glazing|\bglass\b|windows?\b": 3, r"facade|façade": 2,
                     r"NEW_BUILD": 1},
    },
    "electrical": {
        "label": "Electrical and lighting",
        "patterns": {r"electric(al)?|lighting|light fixtures?|panel|switchgear|transformer|service upgrade": 3,
                     r"\bev charg|solar|photovoltaic|generator": 3, r"NEW_BUILD": 1, r"tenant improvement": 1},
    },
    "paving": {
        "label": "Paving and site work",
        "patterns": {r"parking (lot|garage)|paving|asphalt|concrete (slab|flatwork)|sidewalk|curb|driveway": 3,
                     r"site work|sitework|grading|landscap|retaining wall|utilities": 3, r"NEW_BUILD": 1},
    },
    "it_office": {
        "label": "IT and office setup",
        "patterns": {r"office|coworking|headquarters|corporate": 2, r"data|server|network|wifi": 2,
                     r"tenant improvement|build[- ]?out|finish[- ]?out": 1, r"furniture|workstations?|cubicles?": 2},
    },
}
NEW_BUILD = r"new (construction|building)|freestanding|ground[- ]up|\bconstruct(ed|ion)? (of )?(a )?new|\bnew\b[\w\s-]{0,40}?\b(store|building|facility|hotel|school|center)|\baddition\b"
_COMPILED = {k: [(re.compile(NEW_BUILD if p == "NEW_BUILD" else p, re.I), w) for p, w in v["patterns"].items()] for k, v in TRADES.items()}
DESCRIPTION_COLUMNS = ("clean_summary", "description", "work_description", "permit_description", "scope", "summary")


def score(text):
    """Return {trade_key: score} for every trade with a non zero score."""
    text = text or ""
    out = {}
    for key, rules in _COMPILED.items():
        s = sum(w for rx, w in rules if rx.search(text))
        if s:
            out[key] = s
    return out


def tag(text, min_score=2):
    """Return trade keys sorted by score (highest first) that reach min_score."""
    scores = score(text)
    return [k for k, s in sorted(scores.items(), key=lambda kv: (-kv[1], kv[0])) if s >= min_score]


def labels(keys):
    return [TRADES[k]["label"] for k in keys]


def detect_column(fieldnames):
    lower = {f.lower().strip(): f for f in fieldnames or []}
    for name in DESCRIPTION_COLUMNS:
        if name in lower:
            return lower[name]
    return None


def tag_csv(reader, writer_fh, column=None, min_score=2):
    """Tag every row of a csv.DictReader and write it to writer_fh. Returns a Counter of trades."""
    column = column or detect_column(reader.fieldnames)
    if not column or column not in (reader.fieldnames or []):
        raise ValueError(f"description column not found, pass --column (columns: {', '.join(reader.fieldnames or [])})")
    fields = list(reader.fieldnames) + ["likely_trades", "trade_count"]
    writer = csv.DictWriter(writer_fh, fieldnames=fields)
    writer.writeheader()
    counts = Counter()
    for row in reader:
        keys = tag(row.get(column, ""), min_score)
        counts.update(keys)
        row["likely_trades"] = "; ".join(labels(keys))
        row["trade_count"] = len(keys)
        writer.writerow(row)
    return counts


def main(argv=None):
    p = argparse.ArgumentParser(description="Tag commercial permit descriptions with likely service trades.")
    p.add_argument("input", nargs="?", help="CSV file to read, or '-' for stdin")
    p.add_argument("-c", "--column", help="Description column name (auto detected when omitted)")
    p.add_argument("-o", "--output", help="Write the tagged CSV here (default: stdout)")
    p.add_argument("--min-score", type=int, default=2, help="Minimum rule score for a tag (default: 2)")
    p.add_argument("--text", metavar="TEXT", help="Tag a single description instead of a CSV ('-' reads stdin)")
    p.add_argument("--summary", action="store_true", help="Print a trade count summary to stderr")
    args = p.parse_args(argv)

    if args.text is not None:
        text = sys.stdin.read() if args.text == "-" else args.text
        keys = tag(text, args.min_score)
        print(json.dumps({"trades": keys, "labels": labels(keys), "scores": score(text)}, indent=2))
        return 0
    if not args.input:
        p.error("pass a CSV file or --text")

    src = sys.stdin if args.input == "-" else open(args.input, newline="", encoding="utf-8-sig")
    dst = open(args.output, "w", newline="", encoding="utf-8") if args.output else sys.stdout
    try:
        counts = tag_csv(csv.DictReader(src), dst, args.column, args.min_score)
    except ValueError as exc:
        p.error(str(exc))
    finally:
        if src is not sys.stdin:
            src.close()
        if dst is not sys.stdout:
            dst.close()
    if args.summary or args.output:
        for key, n in counts.most_common():
            print(f"{TRADES[key]['label']:<30} {n}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
