"""Notebook 04 — Food Balance Sheets and Supply-Utilization Accounts."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 04 · Food Balance Sheets and Supply-Utilization Accounts

This is, arguably, **FAO's single most consequential data product**. A Food Balance Sheet (FBS) summarises, for a country and year, the pattern of a country's food supply: what it produces, imports, exports, stocks, and how that supply is allocated — to food, feed, seed, processing, losses, or other uses. From this, the **Dietary Energy Supply (DES)** in kcal per capita per day can be computed, and from DES (with other inputs) follows the **Prevalence of Undernourishment (SDG 2.1.1)**.

This notebook will:

1. Define the FBS accounting identity and the SUA precursor.
2. Walk through each row of a real FBS line (conceptually).
3. Reproduce the calculation of Dietary Energy Supply.
4. Explain the **"New FBS"** methodology adopted in 2014.
5. Discuss the open tensions — residuals, data quality, methodological choices.
"""),

        md(r"""
## 1. The FBS identity

For every country, year, and commodity group, the FBS balances:

$$
\underbrace{\text{Production} + \text{Imports} - \text{Exports} + \text{Stock Variation}}_{\text{Domestic Supply}} = \underbrace{\text{Food} + \text{Feed} + \text{Seed} + \text{Losses} + \text{Processing} + \text{Other uses} + \text{Tourist food} + \text{Residual}}_{\text{Domestic Utilization}}
$$

All expressed in **physical quantity** (thousand tonnes) of the commodity, and — once per-capita populations and calorie/protein/fat content factors are applied — in **kcal/capita/day, g protein/capita/day, g fat/capita/day**.

Every component has a precise statistical definition:

| Component | Definition |
|---|---|
| Production | Harvested output (or slaughtered animal product) within the country. |
| Imports | Commodity brought in, valued at customs entry. |
| Exports | Commodity sent out. |
| Stock variation | Opening − closing stocks (positive = stocks drawn down → adds to supply). |
| Food | Quantity allocated to human consumption. |
| Feed | Quantity allocated to livestock feeding. |
| Seed | Quantity used for planting. |
| Losses | Post-harvest, pre-retail losses (spoilage, transport, storage). |
| Processing | Quantity used as input to manufacture another commodity in the chain (e.g., wheat → flour). |
| Other uses | Industrial / non-food uses (biofuels, starches for industrial use). |
| Tourist food | Net food consumption by non-residents (small, often zero for most countries). |
| Residual | Balancing item; should be small. |

### SUA vs. FBS

- **SUA (Supply-Utilization Accounts)** is the **commodity-detailed precursor**, at the level of individual items like "Wheat", "Wheat flour", "Wheat bran". It traces processing chains: how much wheat goes into flour milling, how much bran is a by-product, etc.
- **FBS** aggregates SUA into **broader commodity groups**: "Cereals - Excluding Beer", "Vegetables", "Meat", etc. — the level at which dietary energy / protein / fat aggregation makes sense.

The computational flow is:
```
Production + Trade + Stocks → SUA (commodity-level balances) → FBS (group-level balances) → Dietary Energy/Protein/Fat Supply → PoU
```
"""),

        md(r"""
## 2. Walking through a real FBS row

FAOSTAT exposes FBS at `/data/FBS`. Let's pull one country × one commodity group × one year and read each element.
"""),

        code(r"""
import pandas as pd, requests

BASE = "https://fenixservices.fao.org/faostat/api/v1/en"

def fao_get(endpoint, **params):
    r = requests.get(f"{BASE}{endpoint}", params=params, timeout=60)
    r.raise_for_status()
    return r.json()

# Area 4 = Algeria (example)
# Item 2805 in FBS = 'Cereals - Excluding Beer' (aggregate) — commodity group
# Pull all elements for one country-year to see the full FBS row
try:
    payload = fao_get("/data/FBS",
                      area="4",
                      item="2511",     # Wheat and products (FBS item)
                      year="2021",
                      show_codes="true", show_unit="true", show_flags="true")
    df = pd.DataFrame(payload["data"])
    print("Available elements on a wheat FBS row for Algeria 2021:")
    cols = ["Element Code","Element","Unit","Value","Flag"]
    present = [c for c in cols if c in df.columns]
    print(df[present].to_string(index=False))
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        md(r"""
### Element reading

On an FBS row, the key elements typically are:

| Element Code | Label | Unit |
|---|---|---|
| 5511 | Production | 1000 t |
| 5611 | Import Quantity | 1000 t |
| 5911 | Export Quantity | 1000 t |
| 5071 | Stock Variation | 1000 t |
| 5301 | Domestic supply quantity | 1000 t |
| 5521 | Feed | 1000 t |
| 5525 | Seed | 1000 t |
| 5123 | Losses | 1000 t |
| 5131 | Processing | 1000 t |
| 5154 | Other uses (non-food) | 1000 t |
| 5170 | Residuals | 1000 t |
| 5141 | Food | 1000 t |
| 5142 | Food supply quantity | kg/cap/yr |
| 5145 | Food supply (kcal/capita/day) | kcal/cap/d |
| 5166 | Protein supply quantity | g/cap/d |
| 5174 | Fat supply quantity | g/cap/d |

(Exact codes change across domain revisions; always confirm with the elements endpoint.)
"""),

        md(r"""
## 3. Reproducing Dietary Energy Supply

The headline macro-level number is the **Dietary Energy Supply (DES)** — total kcal/cap/day summed across all commodity groups. This is the input that drives **SDG 2.1.1 Prevalence of Undernourishment**.

The computation is conceptually:

$$
\text{DES}_\text{country, year} = \sum_{c \in \text{food commodities}} \frac{\text{Food}_{c}[\text{tonnes}] \times \text{kcal\_per\_tonne}_{c}}{\text{Population} \times 365}
$$

FAOSTAT pre-computes this; you can verify the aggregate by summing the per-commodity `Food supply (kcal/capita/day)` elements.
"""),

        code(r"""
import pandas as pd, requests

BASE = "https://fenixservices.fao.org/faostat/api/v1/en"
def fao_get(endpoint, **params):
    r = requests.get(f"{BASE}{endpoint}", params=params, timeout=60); r.raise_for_status()
    return r.json()

# Pull all commodity-group kcal/cap/day (element 664 = Food supply (kcal/capita/day) in some releases;
# check current element code in practice with /definitions/types/element for FBS)
try:
    payload = fao_get("/data/FBS",
                      area="4",                # Algeria
                      element="664",           # Food supply (kcal/capita/day)
                      year="2021",
                      item="2901")              # 'Grand Total' item code varies by release
    df = pd.DataFrame(payload["data"])
    if not df.empty:
        print(df[["Area","Item","Element","Year","Unit","Value","Flag"]].to_string(index=False))
    else:
        print("Element/item code pair did not match current release — run /definitions/types/element "
              "for domain FBS to get current codes.")
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        md(r"""
## 4. The "New FBS" methodology (2014-onwards)

In 2014 FAO adopted a **revised FBS methodology**, released around 2017 in FAOSTAT. Key changes vs. the legacy FBS (1961–2013, still published as FBSH):

1. **Commodity-tree expansion** — SUA was restructured to explicitly track derived-product chains (e.g., maize → maize meal → maize bran → starch) with standardized conversion factors. Previously the chain was partly implicit.
2. **Loss estimation** — losses are now commodity-specific and country-specific rather than drawn from simple regional defaults. Data from country studies and targeted FAO work feed this.
3. **Balancing algorithm** — the balancing of supply and utilization is done via an optimization-based reconciliation (constrained minimization of divergence from input priors), rather than iterative manual balancing.
4. **Stock data sources** — broader use of USDA PS&D, IGC, and national sources for stock estimates.
5. **Trade reconciliation** — explicit use of mirror reconciliation (NB 03) at the input stage.
6. **Population** — UN WPP latest revision used consistently, retroactively revised across the series.
7. **Caloric content factors** — refreshed, aligned with the USDA National Nutrient Database and INFOODS-FAO food composition tables.

### The 2010 break

New FBS starts in **2010**. Analysts should be careful joining legacy FBSH (up to 2013) with new FBS (2010–). There is overlap (2010–2013) where both exist. **Never concatenate blindly**; the level shifts can be material for low-income countries where loss and processing estimates changed most.
"""),

        md(r"""
## 5. Open tensions and methodological choices

The Deputy should know where FBS methodology is contested:

1. **Residual interpretation.** The residual absorbs imbalances between supply and utilization. Large residuals signal data quality problems, but the *sign* and *size* of residuals are themselves informative. The Division publishes residuals transparently — which is unusual among national-accounts-style products.
2. **Food loss vs. waste.** FBS losses are **pre-retail** only (farm to retailer). Consumer/retail waste is captured separately in the SDG 12.3 Food Waste Index (UNEP-led). The *Food Loss Index (SDG 12.3.1.a)* is a new FAO product derived from this methodology, with a complex "value-weighted" construction.
3. **Feed vs. food allocation.** For commodities with dual use (maize, cassava), the split between feed and food is estimated, not directly observed. Poor allocation biases calorie supply.
4. **Processing chains in LMICs.** In many low-income countries, informal processing (household-level milling, brewing) is inadequately captured in official statistics, biasing SUA.
5. **Tourist food.** Large for destinations like Mauritius, Seychelles, Maldives; ignored elsewhere. The methodology uses UN WTO tourism data.
6. **Stock variation.** Where official stock data are absent, estimates are derived residually or from trade partners. Stock variation is the FBS component with highest uncertainty.

### Political sensitivity

FBS results flow into national food-security narratives and can be politically consequential. Revisions to DES can move PoU by several percentage points for a country, which matters for donor conversations and for SOFI messaging. The **release discipline** — documentation, notification of countries before publication, and clear communication of methodological changes — is a core governance responsibility of the Data Generation Deputy.
"""),

        md(r"""
## 6. A worked example — wheat in Algeria

Conceptually, here is how a wheat FBS row for Algeria would be built (illustrative, not a live query):

```
Starting data:
  Production:         ~4,000 thousand tonnes     (from QCL)
  Imports:            ~8,500 thousand tonnes     (from TCL)
  Exports:            negligible
  Stock variation:    +300 thousand tonnes       (draw-down from strategic reserves)

Domestic supply ~= 4,000 + 8,500 + 300 = 12,800 thousand tonnes

Utilization:
  Feed:               ~1,200 thousand tonnes     (feeding ratio applied)
  Seed:               ~400   thousand tonnes     (seed rate × area)
  Losses:             ~700   thousand tonnes     (loss factor)
  Processing:         ~9,800 thousand tonnes     (to flour mills)
  Other uses:         ~200
  Residual:           ~500
  Food (direct):       (small)

The 9,800 going to Processing becomes a flow into the SUA entry for 'Wheat flour', which
has its own balance:
  Production (flour):  ~9,800 * 0.75 extraction rate = ~7,350
  ... with its own trade, loss, and food allocation.
  Most of it ends up in Food -> kcal/cap/day contribution.
```

You see how **the commodity tree propagates**. A methodological change to the wheat-to-flour extraction rate changes food supply for every country dependent on wheat, hence DES, hence PoU.
"""),

        md(r"""
## 7. Team ownership inside ESS

The FBS / SUA production is managed by one of the Data Generation teams (the "Food Balance Sheet and Supply Utilization Accounts" workstream). This team works closely with:

- The **Production and Trade** team (input data).
- The **Food Security** team (downstream use in PoU).
- The **Climate Change / Agri-environmental** team (downstream use in emissions; activity data for crop residues).
- The **Methodology** branch (SWS implementation of balancing algorithms).

Release cadence: roughly annual, with the reference year typically **t-2** (i.e., the 2024 release publishes FBS for 2022). Some countries have longer delays driven by upstream QCL/TCL availability.
"""),

        md(r"""
## 8. Two data products adjacent to FBS worth knowing

### Food Supply (Food Groups)
A simpler disaggregation of food supply by major food groups — useful for nutrition-style analysis without diving into SUA complexity.

### Food Balance Sheets for Fish and Fishery Products
Produced by the Fisheries Division (NFI), not ESS — but follows a parallel methodology. Worth knowing for cross-domain fluency.
"""),

        md(r"""
---

### What you can now do

- Explain the FBS accounting identity cleanly.
- Traverse SUA → FBS → DES → PoU.
- Identify where data quality concerns enter the FBS.
- Distinguish New FBS (2010-) from FBSH (-2013) and know the 2010 methodological break.

NB 05 picks up directly from DES to compute Prevalence of Undernourishment — the statistic that leads SOFI.
"""),
    ]
    return write_notebook("04_food_balance_sheets_and_sua.ipynb", cells)


if __name__ == "__main__":
    print(build())
