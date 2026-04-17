"""Notebook 03 — Production and Trade."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 03 · Production and Trade — The Core of FAOSTAT

The Production (QCL) and Trade (TCL, TM) domains are the **oldest, largest, and most-downloaded** parts of FAOSTAT. Together they answer:

- How much of each agricultural commodity does each country produce each year?
- How much does each country import, export, and trade with each partner?
- What is the price, the value added, the yield?

A Deputy Director in the Data Generation stream will have a **production-and-trade team** (or teams) as one of the largest reporting units. This notebook covers:

1. What the Production domain contains and how it's built.
2. Classification — FCL, CPC, and the "primary vs. derived" distinction.
3. The Trade domain and the trade *matrix* (bilateral flows).
4. Mirror reconciliation — why exports from A to B rarely equal imports into B from A, and how FAO resolves it.
5. The value-of-production concept and price linkages.
6. Where this data feeds downstream (FBS, Emissions, SDG indicators).
"""),

        md(r"""
## 1. The Production domain (QCL)

**QCL — Crops and livestock products**: production statistics for ~170 primary crops and ~40 primary livestock products across ~200 reporting areas, annual, 1961–present.

### Elements in QCL

- **Area harvested** — hectares (crops)
- **Yield** — hg/ha (hectograms per hectare, which is 10,000× kg/ha in FAOSTAT convention — check unit field!)
- **Production** — tonnes
- **Producing animals / slaughtered** — heads (livestock)
- **Yield per animal / carcass weight** — hg/An
- **Stocks** — heads or tonnes depending on species
- **Laying hens**, **milk-producing animals**, etc. for livestock subsets

### How QCL data flows in

FAO collects primary data through the **FAO/WB/Eurostat joint questionnaire** on crop and livestock production, sent annually to national statistical offices and ministries of agriculture. Beyond the questionnaire:

- **Country publications** — National Statistical Offices, Ministries of Agriculture.
- **International sources** — USDA PS&D, Eurostat, OECD.
- **Regional sources** — SADC, CILSS/AGRHYMET, AFRISTAT, CARICOM for Africa/Americas.
- **FAO's own imputation** when country data are missing (see NB 07).

### Primary vs. derived products

A critical distinction that confuses newcomers:

- **Primary products** are harvested or raised directly: *wheat, maize, cattle (live), raw milk, eggs in shell*.
- **Derived products** are produced from primary via processing: *wheat flour, wheat bran, beef and veal (carcass), cheese, butter*.

Historically, FAOSTAT's QCL domain holds primary product production directly reported by countries. Derived production is either:
1. Separately reported by countries (e.g., flour milling statistics),
2. Computed by FAO via **technical conversion factors** (extraction rates), or
3. Derived in the Supply-Utilization Account (SUA) chain (see NB 04).

This matters for SDG reporting, emissions inventories, and trade reconciliation.
"""),

        md(r"""
## 2. Classification — FCL, CPC, and HS

### FCL (FAOSTAT Commodity List)
FAO's native commodity vocabulary. Numeric codes. Example: `15` = Wheat, `27` = Rice, paddy, `56` = Maize, `866` = Cattle, `867` = Buffaloes, `982` = Meat, cattle.

### CPC (Central Product Classification, v2.1)
UN Statistical Commission's standard. Hierarchical. Wheat maps to CPC code `0111` (Wheat). FAO now provides a **CPC mapping for every FCL item** in its metadata files. For cross-agency work (WB, IMF, UNSD) always convert to CPC.

### HS (Harmonized System)
Used for trade. 6-digit codes at international level; countries extend to 8/10. For most trade analysis you'll see FCL in FAOSTAT but can cross-walk to HS via FAO's mapping tables (published as supplementary datasets).

### A practical code lookup
"""),

        code(r"""
import pandas as pd, requests

BASE = "https://fenixservices.fao.org/faostat/api/v1/en"

def fao_get(endpoint, **params):
    r = requests.get(f"{BASE}{endpoint}", params=params, timeout=60)
    r.raise_for_status()
    return r.json()

try:
    items = pd.DataFrame(fao_get("/definitions/types/item", domain_code="QCL")["data"])
    # Show a few rows; column names vary across domains but typically include CPC
    print("Columns available in items metadata:")
    print(items.columns.tolist())
    print("\nA few example rows (wheat, maize, cattle):")
    print(items[items["Item"].isin(["Wheat", "Maize (corn)", "Maize", "Cattle"])]
                .head(10).to_string(index=False))
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        md(r"""
## 3. The Trade domain

FAOSTAT's trade family has three main domains:

### TCL — Trade: Crops and livestock products (aggregated)
Each country's total imports/exports by commodity and year. Elements:
- **Import Quantity** (tonnes)
- **Import Value** (1000 USD)
- **Export Quantity** (tonnes)
- **Export Value** (1000 USD)

### TM — Detailed trade matrix (bilateral)
Each country's imports and exports by **partner country, commodity, year**. This is the bilateral matrix. Much larger than TCL (every pair × every commodity × every year).

### TI — Trade Indices
Value and volume indices (base year 2014–16), useful for time-series decomposition of price vs. quantity changes.

### Sources

Trade data at FAO flow primarily from:
- **UN Comtrade** — the UN Statistical Division's trade database (HS-based), which FAO re-maps to FCL.
- **Country questionnaires** for agricultural-specific coverage where Comtrade is thin.
- **Eurostat** for EU Member States.
"""),

        md(r"""
## 4. Mirror reconciliation — a core methodological challenge

**The mirror problem**: Country A's recorded exports to Country B rarely equal Country B's recorded imports from Country A. Reasons:

- Timing (an export in December arrives the next January).
- Valuation basis — exports usually valued **FOB** (Free On Board); imports valued **CIF** (Cost, Insurance, Freight). So the import figure is typically 5–15% higher than the mirror export for the same flow.
- Coverage differences — transhipment, re-exports, customs territory differences (e.g., how Hong Kong SAR trade flows are treated).
- Quality of statistical reporting — many developing-country import records are more complete than export records (because customs revenue depends on imports).
- Unit conversions — a country may report by volume only; FAO needs both.

**FAO's approach** (simplified): trust the more complete source per flow, with a preference for import data in most cases (because it's better incentivized). Detailed methodology is in the *Trade domain methodology note* on the FAOSTAT site.

### Quick demonstration
"""),

        code(r"""
# Pull a small example: Brazilian soybean exports to China (TM) vs Chinese soybean imports from Brazil
# Item 236 = Soybeans; element 5910 = Export Quantity; 5610 = Import Quantity
import pandas as pd, requests

BASE = "https://fenixservices.fao.org/faostat/api/v1/en"

def fao_get(endpoint, **params):
    r = requests.get(f"{BASE}{endpoint}", params=params, timeout=60)
    r.raise_for_status()
    return r.json()

try:
    p1 = fao_get("/data/TM",
                 reporter_countries="21",    # Brazil
                 partner_countries="351",    # China, mainland
                 item="236",                 # Soybeans
                 element="5910",             # Export Quantity
                 year="2020,2021,2022")
    p2 = fao_get("/data/TM",
                 reporter_countries="351",   # China, mainland
                 partner_countries="21",     # Brazil
                 item="236",                 # Soybeans
                 element="5610",             # Import Quantity
                 year="2020,2021,2022")
    br_exports = pd.DataFrame(p1["data"])[["Year","Value","Flag"]].rename(columns={"Value":"BR→CN_exports"})
    cn_imports = pd.DataFrame(p2["data"])[["Year","Value","Flag"]].rename(columns={"Value":"CN←BR_imports"})
    merged = br_exports.merge(cn_imports, on="Year", how="outer")
    merged["gap_pct"] = (
        (merged["CN←BR_imports"].astype(float) - merged["BR→CN_exports"].astype(float))
        / merged["BR→CN_exports"].astype(float) * 100
    ).round(1)
    print(merged.to_string(index=False))
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        md(r"""
The gap is usually positive (imports > exports in mirror) driven by CIF vs. FOB plus timing. A persistent *large* gap in a specific commodity flow is one of the signals FAO's trade team looks for when reviewing country data.
"""),

        md(r"""
## 5. Value of Agricultural Production (QV)

QV translates physical production into economic value:
- **Gross Production Value** — quantity × producer price.
- **Net Production Value** — GPV minus value of feed and seed.
- Published in:
  - Current US dollars
  - Constant 2014–16 USD
  - International dollars (PPP-adjusted, for cross-country comparisons of "agricultural output")

For macroeconomic aggregation and SDG 2.a.1 (Agriculture Orientation Index), constant international dollars are the dimension of analysis.
"""),

        md(r"""
## 6. Producer and Consumer Prices

### Producer Prices (PP, monthly PM)
Prices received by farmers at the farm gate. Annual and monthly. Crucial input for:
- QV (Value of Production)
- Food Balance Sheets valuation
- Food price monitoring (SDG 2.c.1 — Indicator of Food Price Anomalies)
- Agricultural terms of trade

### Consumer Price Index, food component (CP)
CPI for food and non-alcoholic beverages, monthly, for most countries. Used to monitor food inflation.

### Food Price Anomalies (SDG 2.c.1)
Methodology: the **Indicator of Food Price Anomalies (IFPA)** uses the Compound Growth Rate of CPI-food to identify anomalously high prices over rolling windows. FAO publishes this at country level.
"""),

        md(r"""
## 7. Downstream: where Production and Trade feed

Production and Trade are the **most upstream data** in the FAOSTAT ecosystem. Almost every downstream product depends on them:

- **Food Balance Sheets (NB 04)**: supply = production + imports − exports + stock change.
- **Agrifood emissions (NB 06)**: activity data for crop and livestock emissions come directly from QCL (area harvested, animals, synthetic fertilizer).
- **Food Security indicators (NB 05)**: the Dietary Energy Supply that underlies PoU is computed from FBS, which is computed from QCL+TCL.
- **Trade indices, price indices, terms of trade**: derived from QCL+TCL+PP.
- **SDG 2.3.1/2.3.2** (productivity and income of small-scale producers) — survey-based, but benchmarked against QCL.
- **SDG 2.c.1** (food price anomalies) — derived from PP/CP.

Methodological or data-quality issues in QCL/TCL propagate everywhere. This is why the Production and Trade team is treated as the Division's backbone and why methodological conservatism is traditionally strong there.
"""),

        md(r"""
## 8. Open methodological debates you should be aware of

A Deputy should know which debates are currently live in the Division and the wider community:

1. **Imputation of missing country-years** for crop and livestock production — how much should FAO estimate vs. mark as missing? (See NB 07.)
2. **Use of satellite-derived area harvested** to validate (or replace) reported crop area. Pilots have been run for maize, wheat, rice in several regions.
3. **Use of administrative data** (fertilizer sales, tax records, customs) to cross-check production and trade.
4. **Small-scale vs. commercial producer disaggregation** — a live topic for SDG 2.3. Aggregate production data don't distinguish; microdata do (NB 08).
5. **Reconciliation with national accounts** — there are sometimes meaningful differences between FAOSTAT production values and national accounts' agriculture GVA.
"""),

        md(r"""
---

### What you can now do

- Pull any country's production or trade figure, with correct provenance and flags.
- Distinguish primary from derived and FCL from CPC from HS.
- Understand why mirror trade differs and how to interpret the gap.
- Link Production and Trade to downstream products — the next notebook is where that chain is made explicit.
"""),
    ]
    return write_notebook("03_production_and_trade.ipynb", cells)


if __name__ == "__main__":
    print(build())
