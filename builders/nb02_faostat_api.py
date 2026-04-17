"""Notebook 02 — FAOSTAT API & bulk downloads."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 02 · The FAOSTAT Data System — API, Bulk Downloads, and Data Model

Before we can meaningfully discuss any FAO statistical indicator, we need fluency with **how FAOSTAT is actually structured and accessed**. FAOSTAT is the Division's flagship dissemination platform — it publishes roughly **20,000 indicators** across dozens of domains, covering nearly every country and going back in most cases to 1961.

This notebook covers:

1. The FAOSTAT **data model** — domains, items, elements, flags, units.
2. Classification systems — **CPC**, **HS**, **M49**, FAO country codes.
3. Access paths — **REST API** (FENIX services) and **bulk ZIPs**.
4. Practical Python patterns — `requests`, the `faostat` Python wrapper, caching.
5. Metadata and reproducibility — how to pin a FAOSTAT query to a specific release.
6. Data-production infrastructure behind FAOSTAT (FENIX, SWS — the Statistical Working System).

Everything from NB 03 onwards will assume this plumbing.
"""),

        md(r"""
## 1. The FAOSTAT data model

A single record in FAOSTAT has the following shape:

```
(domain, area, item, element, year) → value, unit, flag, note
```

Each dimension:

- **Domain** — a thematic data grouping (e.g., *Crops and livestock products (QCL)*, *Trade: Crops and livestock products (TCL)*, *Food Balance Sheets (FBS)*). Every domain has a **short code** (2–4 letters) and a long title.
- **Area** — almost always a country or territory, but also regional aggregates (e.g., "Africa", "Least Developed Countries", "Small Island Developing States"). Uses FAO's internal area codes which map to ISO/UN M49.
- **Item** — *what* is being measured in concrete terms: a commodity (Wheat, Maize), a product (Beef and Buffalo Meat), an input (Ammonium nitrate), a species, a fuel. Each domain has its own item vocabulary, frequently crosswalked to **CPC** (Central Product Classification) at the commodity level.
- **Element** — *how* it is measured: Production (tonnes), Area harvested (ha), Yield (hg/ha), Import Quantity, Export Value, Producer Price, Emissions (CO₂eq), Dietary Energy Supply (kcal/capita/day). Same item can have many elements.
- **Year** — in most domains annual. Some (Prices, Food Security) publish at finer granularity (monthly, sub-annual moving averages).
- **Value** — the numeric observation.
- **Unit** — usually attached to the element, not item.
- **Flag** — provenance/quality indicator (see below).
- **Note** — free-text caveat, sparse.

### The flag system — the most important quality metadata

Every FAOSTAT value carries a **flag**. Flags are the Division's transparent signal about provenance. A representative set (the exact vocabulary varies slightly by domain):

| Flag | Meaning |
|---|---|
| `A` | Official figure (reported by country through FAO questionnaires or official publications) |
| `E` | Estimated value |
| `I` | Imputed value (produced by FAO's imputation methods) |
| `M` | Missing value / data not available |
| `T` | Unofficial / provisional |
| `X` | Figure from international organization |
| `R` | Aggregate, may include official/semi-official/estimated/calculated data |
| `Q` | Official data from questionnaires |
| `Bk` | Break in series |

**Operational implication for a Deputy Director**: when a country disputes a FAO number, the first question is *what was the flag?* An `I` (imputed) figure is the Division's estimate and is defensible via the imputation methodology (see NB 07). An `A` figure came from the country itself; a dispute there is usually a data-entry or translation issue.
"""),

        md(r"""
## 2. Classification systems FAO uses

**Geographies**
- **FAOSTAT area codes** — FAO's internal numeric codes, close to but not identical to UN M49.
- **M49** — UN Statistics Division numeric country/area codes.
- **ISO 3166-1 alpha-3** — provided in parallel for interoperability.

**Products**
- **FCL** — FAOSTAT Commodity List (legacy FAO commodity vocabulary).
- **CPC v2.1** — UN Statistical Commission's Central Product Classification. FAOSTAT now provides CPC codes alongside FCL for most production/trade items.
- **HS** (Harmonized System) — used for trade statistics; FAOSTAT's trade domain publishes both FCL and an HS mapping.

**Currencies**
- Trade values: **USD current**; FAO also publishes **constant 2014–16 USD** for some price series.

**Nutrient/energy**
- Dietary Energy Supply: **kcal/capita/day**.
- Protein/fat: **g/capita/day**.
- Emissions: **gigagrams CO₂ equivalent (Gg CO₂eq)** using GWP100 per the IPCC AR5 report.
"""),

        md(r"""
## 3. Access paths

FAOSTAT exposes **three complementary access paths**. Each has different tradeoffs:

### (a) Bulk ZIP downloads — `https://bulks-faostat.fao.org/production/`

- One ZIP per domain; contains the full historical time series in CSV form.
- **Best for**: reproducibility, offline analysis, training ML models, large cross-country joins.
- **File naming**: `Domain_E_All_Data_(Normalized).zip` (recommended "normalized" long format), plus variants with/without flags and wide/long layouts.
- Updated roughly in sync with dissemination releases for that domain.
- **Metadata companion**: each domain also has a `Domain_E_Definitions_and_Standards.csv` in the ZIP.

### (b) REST API — `https://fenixservices.fao.org/faostat/api/v1/en/`

- Endpoints for dimensions (`/dimensions`, `/areas/{domain}`, `/items/{domain}`, `/elements/{domain}`) and data (`/data/{domain}`).
- JSON responses, pagination via `limit` and `offset`.
- **Best for**: small targeted pulls, dashboards, exploratory work.
- **Trade-off**: rate-limited; not ideal for pulling a whole domain.

### (c) `faostat` Python package — a thin wrapper around the REST API

- Convenience functions: `faostat.get_data_df()`, `faostat.list_pars('QCL')`, etc.
- Hides a bit of the URL construction at the cost of less control.

We will use **(a) for domain-scale analysis** and **(b) or (c) for targeted pulls**.
"""),

        md(r"""
## 4. Let's actually query something

First, let's list the domains that currently exist in FAOSTAT. The API exposes this at `/api/v1/en/groupsanddomains`.
"""),

        code(r"""
import requests, pandas as pd
from pathlib import Path

BASE = "https://fenixservices.fao.org/faostat/api/v1/en"
DATA_DIR = Path("../data")
DATA_DIR.mkdir(exist_ok=True)

def fao_get(endpoint, **params):
    r = requests.get(f"{BASE}{endpoint}", params=params, timeout=60)
    r.raise_for_status()
    return r.json()

try:
    payload = fao_get("/groupsanddomains")
    domains = pd.DataFrame(payload["data"])
    print(f"FAOSTAT exposes {len(domains)} domain entries across groups.")
    domains.head(10)
except Exception as e:
    print(f"Network unavailable or FAOSTAT endpoint unreachable: {e}")
    print("Skipping live query; subsequent cells will still render as a reference.")
"""),

        md(r"""
### Domain taxonomy

FAOSTAT organizes domains into **groups**. The main groups — with a few representative domains — are:

| Group | Example domains (codes) |
|---|---|
| **Production** | Crops and livestock products (QCL), Value of Agricultural Production (QV), Livestock Manure (GLE inputs) |
| **Trade** | Crops and livestock products (TCL), Detailed trade matrix (TM), Trade Indices (TI) |
| **Food Balances** | New FBS (FBS), Historic FBS (FBSH), Supply Utilization Accounts (SUA), Food Supply (CL) |
| **Food Security & Nutrition** | Suite of Food Security Indicators (FS), Minimum Dietary Energy Requirement (FSI) |
| **Prices** | Producer Prices (PP), Consumer Price Indices (CP), Monthly Producer Prices (PM) |
| **Inputs** | Fertilizers by nutrient (RFN), Pesticides Use (RP), Land Use (RL), Land Cover (LC), Employment (OE) |
| **Population and employment** | Annual Population (OA), Employment Indicators – Agriculture (OEA) |
| **Investment** | Credit to Agriculture (IC), Government Expenditure (IG), Foreign Direct Investment (FDI), Development Flows (DF) |
| **Macro-Economic Indicators** | Macro Indicators (MK) |
| **Climate Change** | Emissions from crops (GCE), Livestock (GLE), Land Use (GL), Energy Use (GN), Agrifood systems total (GT), Drainage of organic soils (GD) |
| **Forestry** | Forestry Production and Trade (FO) |
| **ASTI / R&D** | Agricultural Research and Development (ASTI) |
| **SDG Indicators** | FAO-custodian SDG indicators (SDGB) |

**Note**: domain codes evolve. `FBS` replaced the old `FBSH` going forward from 2010. The legacy `CL` (Food Supply in the old methodology) is still published as `CLOLD`. When citing a number, always check which domain it came from.
"""),

        md(r"""
### A concrete query: global wheat production, last 10 years

Let's pull one slice to see the shape of a typical response.
"""),

        code(r"""
# Items and elements for QCL (Production: Crops and livestock)
try:
    items_qcl = pd.DataFrame(fao_get("/definitions/types/item", domain_code="QCL")["data"])
    elements_qcl = pd.DataFrame(fao_get("/definitions/types/element", domain_code="QCL")["data"])
    print(f"QCL items: {len(items_qcl)}, elements: {len(elements_qcl)}")
    wheat_rows = items_qcl[items_qcl["Item"].str.contains("Wheat", case=False, na=False)]
    print("\nCandidate wheat items:")
    print(wheat_rows[["Item Code", "Item"]].head())
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        code(r"""
# Query the actual data. "Production" element, "Wheat" item, all reporting areas, recent years.
try:
    params = {
        "area":    "5000",    # 5000 = World in FAOSTAT area codes
        "element": "5510",    # Production (tonnes)
        "item":    "15",      # Wheat (FCL item code)
        "year":    "2014,2015,2016,2017,2018,2019,2020,2021,2022,2023",
        "show_flags": "true",
        "show_codes": "true",
        "show_unit": "true",
    }
    payload = fao_get("/data/QCL", **params)
    wheat_world = pd.DataFrame(payload["data"])
    print(wheat_world[["Year", "Item", "Element", "Unit", "Value", "Flag"]].to_string(index=False))
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        md(r"""
What we see here:

- The **item code `15`** corresponds to "Wheat" in the FCL vocabulary.
- The **element code `5510`** corresponds to "Production" measured in **tonnes**.
- Each row carries a **flag**. The "World" row is typically flagged `A` (aggregate of official submissions) or `E` (aggregate that includes estimated national figures).
- The response is a flat table; we are responsible for joining dimensions (area/item/element) if we want readable labels in downstream analysis.
"""),

        md(r"""
## 5. Bulk download pattern

For domain-scale work (e.g., loading every country's production for every crop across 60+ years), the API is impractical. Use the bulk ZIPs.

The URL template is:

```
https://bulks-faostat.fao.org/production/{DOMAIN}_E_All_Data_(Normalized).zip
```

Here's a reusable download-and-cache helper. **It respects CLAUDE.md's data-handling rules — downloads go into `data/` which is gitignored.**
"""),

        code(r"""
import io, zipfile, urllib.request
from pathlib import Path

DATA_DIR = Path("../data")
DATA_DIR.mkdir(exist_ok=True)

def fao_bulk(domain: str, kind: str = "All_Data_(Normalized)") -> Path:
    '''Download (or cache) a FAOSTAT bulk ZIP and return the extracted CSV path.'''
    zip_name = f"{domain}_E_{kind}.zip"
    zip_path = DATA_DIR / zip_name
    if not zip_path.exists():
        url = f"https://bulks-faostat.fao.org/production/{zip_name}"
        print(f"Downloading {url} ...")
        urllib.request.urlretrieve(url, zip_path)
    with zipfile.ZipFile(zip_path) as z:
        csv_members = [n for n in z.namelist() if n.endswith('.csv') and 'Normalized' in n]
        if not csv_members:
            csv_members = [n for n in z.namelist() if n.endswith('.csv')]
        target = DATA_DIR / csv_members[0]
        if not target.exists():
            z.extract(csv_members[0], DATA_DIR)
    return target

# Example: pull Food Balance Sheets (new methodology, 2010-onwards)
# Commented out by default so the notebook renders without network.
# path = fao_bulk("FBS")
# fbs = pd.read_csv(path, encoding='latin-1', low_memory=False)
# print(fbs.shape, fbs.columns.tolist()[:8])
print("Bulk download helper ready. Uncomment the example to pull FBS (~100 MB).")
"""),

        md(r"""
## 6. The `faostat` Python wrapper

For targeted pulls the `faostat` package is convenient:

```python
import faostat
pars = faostat.list_pars_df('QCL')     # show all dimensions
data = faostat.get_data_df('QCL', pars={'area': 'World', 'element': 'Production', 'item': 'Wheat'})
```

For our purposes we'll use it sparingly — direct `requests` to the REST API and bulk ZIPs give full control and full transparency about what's being queried.
"""),

        md(r"""
## 7. Reproducibility — pinning a FAOSTAT query

FAOSTAT is continuously revised. A Prevalence of Undernourishment figure published in SOFI 2024 for year 2022 may not be identical to the figure for the same country-year when SOFI 2025 is released; the FBS is routinely back-revised as new country submissions arrive.

**For research reproducibility, always capture:**

- The **domain code** and **release date** (exposed via `/documents/releasecalendar`).
- The **exact query parameters** (area/element/item/year).
- A hash of the returned data.

A minimal reproducibility wrapper:
"""),

        code(r"""
import hashlib, json
from datetime import datetime

def capture_query(domain, params, payload):
    '''Write a reproducibility record alongside any FAOSTAT pull.'''
    record = {
        "queried_at_utc": datetime.utcnow().isoformat(timespec='seconds') + 'Z',
        "domain": domain,
        "params": params,
        "n_rows": len(payload.get("data", [])),
        "payload_sha256": hashlib.sha256(
            json.dumps(payload.get("data", []), sort_keys=True).encode()
        ).hexdigest(),
    }
    return record

# Usage example (not executed here): record = capture_query("QCL", params, payload)
"""),

        md(r"""
## 8. Data-production infrastructure — what's *behind* FAOSTAT

FAOSTAT is the dissemination layer. Behind it sits FAO's **Statistical Working System (SWS)** and the **FENIX** platform:

- **FENIX** — FAO's enterprise data platform (has been FAOSTAT's backend for over a decade). Exposes the REST API you just called.
- **SWS (Statistical Working System)** — FAO's internal R-based platform for statistical data processing. Team members build and run **modules** in SWS that implement imputation, validation, aggregation, and publication workflows. SWS is open-source; the GitHub organization is `SWS-Methodology`.
- **Internal validation tools** — quality checks at multiple stages (country submission validation, cross-source reconciliation, aggregate consistency).
- **Publication gates** — before a release, domain teams sign off on methodology notes, data previews, and disseminated flags. The Deputy Director's role is the final technical sign-off for major releases.

For a Deputy, understanding that SWS is where methodological *changes* actually get implemented is important — a decision to revise imputation for Production-Crops translates into an SWS module update, a test run, a comparison report, and a release note.
"""),

        md(r"""
## 9. Practical checklist before running any FAOSTAT analysis

1. **Pick the domain**. Check the domain's methodology note (FAOSTAT → Statistics → "Methods and standards" per domain).
2. **Identify the release date** of the slice you're pulling. Cite it.
3. **Use normalized long-format CSVs** from bulk downloads when doing anything country × item × element × year.
4. **Preserve flags** in any downstream analysis — aggregating imputed data silently into headline numbers is a methodology smell.
5. **Check the CPC/FCL mapping** if you're joining to an external classification.
6. **Be aware of breaks in series** (flag `Bk`). Back-revisions can change cross-country comparability.
7. **Read the definitions file** shipped in each bulk ZIP before claiming any indicator means what its label suggests (FAOSTAT element names often have caveats).
"""),

        md(r"""
---

### What this notebook set us up for

We can now:
- Pull any FAOSTAT indicator programmatically.
- Read and reason about the flag system.
- Respect the data model — no silent aggregation across official and imputed values.

From NB 03 onward we use this plumbing to walk through each major data product, starting with the foundations of FAOSTAT: Production and Trade.
"""),
    ]

    return write_notebook("02_faostat_api_and_bulk_access.ipynb", cells)


if __name__ == "__main__":
    print(build())
