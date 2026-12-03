# US Commercial Permit Tools

Free command line tools and an open data sample for contractors and service companies that sell into US commercial construction. Built and maintained by [SubPermits.com](https://subpermits.com), which tracks new commercial building permits in 10 US metros and matches each project to the subcontractor trades it is likely to need.

Everything here runs on Python 3.8 or newer with the standard library only. No installs, no accounts, no network calls.

| Tool | What it does | Web version |
|---|---|---|
| [`tools/cleaning_bid_estimator.py`](tools/cleaning_bid_estimator.py) | Post-construction cleaning bid range for rough, final and touch-up phases by square footage and facility type | [Post-construction cleaning calculator](https://subpermits.com/tools/post-construction-cleaning-calculator/) |
| [`tools/signage_budget_estimator.py`](tools/signage_budget_estimator.py) | Installed budget for storefront and building signs by sign type, facade and business type | [Commercial signage budget estimator](https://subpermits.com/tools/commercial-signage-budget-estimator/) |
| [`tools/permit_scope_tagger.py`](tools/permit_scope_tagger.py) | Tags permit descriptions in any CSV with the service trades a project will likely need | [Commercial permit market calculator](https://subpermits.com/tools/commercial-permit-market-calculator/) |
| [`samples/`](samples/) | 50 recent commercial projects across 10 US metros in CSV and JSON | [Live data at subpermits.com](https://subpermits.com) |

All free tools: [subpermits.com/tools/](https://subpermits.com/tools/)

## 30 day commercial permit snapshot: 10 US metros

Commercial building permits issued in the 30 days before 2026-12-01. A project is counted when it is commercial, has a declared construction value and matches at least one service trade. Residential single family work is excluded.

| City | Commercial projects | Declared construction value | City page |
|---|---:|---:|---|
| New York, NY | 1,267 | $1.80B | [subpermits.com/nyc/](https://subpermits.com/nyc/) |
| Boston, MA | 240 | $1.47B | [subpermits.com/boston/](https://subpermits.com/boston/) |
| Chicago, IL | 220 | $574.6M | [subpermits.com/chicago/](https://subpermits.com/chicago/) |
| San Francisco, CA | 107 | $189.8M | [subpermits.com/san-francisco/](https://subpermits.com/san-francisco/) |
| Seattle, WA | 50 | $134.7M | [subpermits.com/seattle/](https://subpermits.com/seattle/) |
| San Jose, CA | 46 | $58.0M | [subpermits.com/san-jose/](https://subpermits.com/san-jose/) |
| Raleigh, NC | 31 | $48.9M | [subpermits.com/raleigh/](https://subpermits.com/raleigh/) |
| New Orleans, LA | 28 | $26.6M | [subpermits.com/new-orleans/](https://subpermits.com/new-orleans/) |
| Austin, TX | 26 | $120.5M | [subpermits.com/austin/](https://subpermits.com/austin/) |
| San Antonio, TX | 15 | $152.8M | [subpermits.com/san-antonio/](https://subpermits.com/san-antonio/) |
| **All 10 metros** | **2,030** | **$4.57B** | [subpermits.com/cities/](https://subpermits.com/cities/) |

New York leads on project count and value. Boston follows on value because of several large new buildings. The current numbers for each metro are on its city page and are refreshed every morning.

## Commercial permit alerts and construction bid platforms

| Service | When to use it | What to check first |
|---|---|---|
| [SubPermits](https://subpermits.com/) | Find municipal commercial building permits over $150,000 by city and service trade. | See the ten cities above. Check whether your trade is listed and whether the GC still needs bids. |
| [Dodge Construction Network](https://www.construction.com/) | Research construction projects across multiple markets and stages. | Ask which regions and project stages the quote covers. |
| [ConstructConnect Project Intelligence](https://www.constructconnect.com/products/project-intelligence) | Find projects for formal bids and review available plans and specifications. | Confirm document access, bid dates and territory. |
| [PlanHub](https://planhub.com/) | Find bid opportunities, invitations and project documents shared by GCs. | Check local GC activity and the features included in your plan. |

A city permit can help a specialty subcontractor decide whom to call about work already authorized. For a formal bid, ask the GC for the current drawings, specifications, addenda and due date.

Use the [free estimating tools](https://subpermits.com/tools/) for a budget range, or read the [construction lead platform comparison](https://subpermits.com/alternatives/) to compare sources for your trade.

## 30 day snapshot: 12 service trades

The same 2,030 projects, matched to the trades they are likely to hire. One project usually needs several trades, so the counts overlap. The contract value column is the sum of our low and high trade estimates per project, not the total construction value.

| Service trade | Projects with a likely scope | Estimated trade contract value | Trade page |
|---|---:|---:|---|
| Cleaning | 1,436 | $14.3M to $27.9M | [post-construction-cleaning-leads](https://subpermits.com/industries/#post-construction-cleaning-leads) |
| HVAC & Mechanical | 1,275 | $218.2M to $436.6M | [commercial-hvac-mep-leads](https://subpermits.com/industries/#commercial-hvac-mep-leads) |
| Security & Low-Voltage | 1,142 | $51.9M to $121.2M | [commercial-security-low-voltage-leads](https://subpermits.com/industries/#commercial-security-low-voltage-leads) |
| Flooring & Painting | 1,140 | $67.5M to $136.7M | [commercial-flooring-painting-leads](https://subpermits.com/industries/#commercial-flooring-painting-leads) |
| Electrical & Lighting | 1,137 | $293.9M to $550.8M | [commercial-electrical-lighting-leads](https://subpermits.com/industries/#commercial-electrical-lighting-leads) |
| Dumpster & Debris | 1,135 | $4.6M to $11.0M | [commercial-dumpster-demolition-leads](https://subpermits.com/industries/#commercial-dumpster-demolition-leads) |
| Fire Protection | 916 | $44.4M to $109.5M | [commercial-fire-protection-leads](https://subpermits.com/industries/#commercial-fire-protection-leads) |
| Signage | 729 | $5.3M to $13.3M | [commercial-signage-leads](https://subpermits.com/industries/#commercial-signage-leads) |
| IT & Office Setup | 711 | $43.2M to $115.5M | [commercial-it-office-setup-leads](https://subpermits.com/industries/#commercial-it-office-setup-leads) |
| Glass & Storefronts | 607 | $14.7M to $44.6M | [commercial-glass-storefronts-leads](https://subpermits.com/industries/#commercial-glass-storefronts-leads) |
| Roofing | 417 | $36.4M to $110.2M | [commercial-roofing-leads](https://subpermits.com/industries/#commercial-roofing-leads) |
| Paving & Site Work | 263 | $13.1M to $48.1M | [commercial-paving-landscaping-leads](https://subpermits.com/industries/#commercial-paving-landscaping-leads) |

How projects are matched and how trade estimates are calculated: [subpermits.com/methodology/](https://subpermits.com/methodology/)

## Quick start

```bash
git clone https://github.com/blureshot/us-commercial-permit-tools.git
cd us-commercial-permit-tools
python3 tools/cleaning_bid_estimator.py --sqft 12000 --facility restaurant
```

Each tool has `--help` and a `--json` mode (the tagger writes CSV or JSON), so the output can feed a spreadsheet, a CRM import or another script.

## Post-construction cleaning bid estimator

Gives a planning range for a commercial cleaning bid. Rates are per square foot for each phase and are adjusted for the type of facility (a medical clinic takes longer per square foot than a warehouse). Each phase has a minimum charge.

```bash
python3 tools/cleaning_bid_estimator.py --sqft 12000 --facility restaurant
```

```
Post-construction cleaning estimate: Restaurant or cafe, 12,000 sq ft

  Rough clean      $    1,500 to $    3,000   ~3.8 worker days
  Final clean      $    3,000 to $    6,000   ~6.0 worker days

  Total            $    4,500 to $    9,000
  Rate             38 to 75 cents per sq ft, ~9.8 worker days
```

Options:

| Option | Values | Default |
|---|---|---|
| `--sqft` | 500 to 2,000,000 | required |
| `--facility` | `office`, `retail`, `restaurant`, `medical`, `school`, `multifamily`, `warehouse` | `office` |
| `--phase` | one or more of `rough`, `final`, `touchup` | `rough final` |
| `--json` | print JSON | off |

| Phase | Rate per sq ft | Sq ft per worker day |
|---|---|---|
| Rough clean | $0.10 to $0.20 | 4,000 |
| Final clean | $0.20 to $0.40 | 2,500 |
| Touch-up clean | $0.05 to $0.12 | 6,000 |

Facility multipliers: office 1.0, retail 1.0, restaurant 1.25, medical 1.35, school 1.1, multifamily common areas 1.15, warehouse 0.6.

## Commercial signage budget estimator

Estimates an installed budget for one sign plus the permit, engineering and landlord review allowance. Channel letters, cabinet signs and window graphics are priced per square foot of sign face. Blade, monument and pylon signs are priced per sign. An optional add-on covers the extra signage a given type of business usually orders.

```bash
python3 tools/signage_budget_estimator.py --sign channel_lit --width 24 --business restaurant
```

```
Signage budget: Illuminated channel letters
Storefront in a strip center, restaurant or cafe
Basis: 60 sq ft of sign face (24 ft wide), $90 to $160 per sq ft installed

  Illuminated channel letters                    $   5,400 to $   9,600
  Sign permit, engineering and landlord review   $     400 to $   1,500
  Blade sign and menu board allowance            $   2,200 to $   6,000

  Total                                          $   8,000 to $  17,100
```

| Option | Values | Default |
|---|---|---|
| `--sign` | `channel_lit`, `channel_flat`, `cabinet_lit`, `blade`, `monument`, `pylon`, `window` | `channel_lit` |
| `--width` | sign width in feet, 4 to 80 (area priced signs) | `20` |
| `--facade` | `strip`, `standalone`, `office`, `mall` | `strip` |
| `--business` | `retail`, `restaurant`, `medical`, `auto`, `fitness`, `bank` | `retail` |
| `--no-addons` | leave out the business add-on | off |
| `--json` | print JSON | off |

## Permit scope tagger

Reads any CSV with a permit description column and adds two columns: `likely_trades` and `trade_count`. It uses weighted keyword rules for 12 trades, so it is fast, transparent and easy to tune. Edit the `TRADES` table at the top of the file to add your own terms.

```bash
# Tag the included sample (the description column is detected automatically)
python3 tools/permit_scope_tagger.py samples/us_commercial_permits_sample.csv -o tagged.csv

# Your own export with a different column name and a stricter threshold
python3 tools/permit_scope_tagger.py my_permits.csv --column work_description --min-score 3 -o tagged.csv

# One description
python3 tools/permit_scope_tagger.py --text "Tenant improvement for a new restaurant with kitchen hood, sprinkler and channel letter signage"
```

```json
{
  "trades": ["signage", "fire_protection", "cleaning", "hvac"],
  "labels": ["Commercial signage", "Fire protection", "Post-construction cleaning", "HVAC and mechanical"],
  ...
}
```

Trades: post-construction cleaning, commercial signage, security and low-voltage, dumpster and debris removal, flooring and painting, HVAC and mechanical, roofing, fire protection, glass and storefronts, electrical and lighting, paving and site work, IT and office setup.

Column names detected automatically: `clean_summary`, `description`, `work_description`, `permit_description`, `scope`, `summary`.

The rules are a starting point. The matches on SubPermits.com come from a separate classifier that also reads permit type, valuation and floor area, so results can differ from this tagger.

## Data sample

[`samples/us_commercial_permits_sample.csv`](samples/us_commercial_permits_sample.csv) and [`samples/us_commercial_permits_sample.json`](samples/us_commercial_permits_sample.json) hold 50 commercial projects issued in the 30 days before 2026-12-01: 5 per metro for Austin, Boston, Chicago, New Orleans, New York, Raleigh, San Antonio, San Francisco, San Jose and Seattle.

The sample holds only public, project level fields. It has no street addresses, permit numbers, contractor or owner names, emails, phone numbers or profile links.

| Field | Type | Description |
|---|---|---|
| `city` | string | Metro and state, for example `Chicago, IL` |
| `issue_date` | date | Date the city issued the permit (YYYY-MM-DD) |
| `zip_code` | string | 5 digit ZIP code of the project |
| `project_category` | string | Project type, for example `Office Buildout`, `Restaurant`, `Medical Clinic` |
| `valuation_usd` | integer | Declared construction value in US dollars |
| `sqft` | integer or empty | Floor area in square feet when the city reports it |
| `clean_summary` | string | One or two sentence plain English summary of the work |
| `matched_trades` | list | Service trades the project is likely to need (`; ` separated in CSV) |
| `est_contract_range` | string | Sum of low and high trade contract estimates across matched trades |

The JSON file adds `trade_estimates`, a per trade breakdown with `trade`, `low_usd` and `high_usd`.

```python
import json
with open("samples/us_commercial_permits_sample.json") as fh:
    data = json.load(fh)
big = [r for r in data["records"] if r["valuation_usd"] >= 1_000_000]
print(len(big), "projects at $1M or more")
```

The sample is a static snapshot. Live and updated data:

* [subpermits.com](https://subpermits.com): daily commercial permit leads by city and trade, with contractor contacts for subscribers
* [subpermits.com/cities/](https://subpermits.com/cities/) and [subpermits.com/industries/](https://subpermits.com/industries/): current counts by metro and trade
* [subpermits.com/alternatives/](https://subpermits.com/alternatives/): how permit based leads compare with Dodge, ConstructConnect, PermitStack and other sources
* [subpermits.com/llms-full.txt](https://subpermits.com/llms-full.txt): a plain text summary of the current data, coverage and pricing

## Run the tests

```bash
python3 -m unittest discover -s tests -v
```

The tests cover every tool, the CLI entry points and a check that the sample files hold no contact fields, emails or phone numbers.

## How the estimates are built

The cleaning and signage rates are typical 2026 US ranges collected for planning and bid review. They are not quotes. Labor rates in New York or San Francisco can run above the high end, and smaller markets can come in below the low end. Use the numbers to sanity check a bid or size a market, then adjust to your own costs.

## License

Code: [MIT](LICENSE). Data sample: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), please credit SubPermits.com and link to https://subpermits.com when you reuse it.

## About

SubPermits.com is run by BuildTM LLC. Questions or a city you want covered: [subpermits.com/contact/](https://subpermits.com/contact/).
