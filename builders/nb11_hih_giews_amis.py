"""Notebook 11 — Hand-in-Hand, GIEWS, AMIS."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 11 · Hand-in-Hand, GIEWS, AMIS — Geospatial, Early Warning, and Market Intelligence

This notebook covers three flagship FAO data products that sit **adjacent to FAOSTAT** and are visible to policy audiences:

1. **Hand-in-Hand (HiH)** — FAO's geospatial matchmaking initiative connecting poverty and investment data.
2. **GIEWS** — the Global Information and Early Warning System on Food and Agriculture.
3. **AMIS** — the G20-launched Agricultural Market Information System.

None is owned by ESS, but all three:
- Depend critically on ESS data inputs (FAOSTAT production, trade, food security, AQUASTAT);
- Interface with ESS on methodology and QA;
- Come up routinely in policy audiences a Deputy would engage.

Also covered: **FAO Data Lab** — FAO's innovation unit on alternative data sources.
"""),

        md(r"""
## 1. Hand-in-Hand (HiH) Initiative

**Hand-in-Hand** is FAO's flagship country-driven, evidence-based initiative to accelerate agricultural transformation in the poorest and most food-insecure countries. Launched 2020. The initiative is primarily a **matchmaking platform**: it connects countries with investment needs to potential financing partners (development banks, private sector, bilateral donors), using geospatial and statistical data to target interventions precisely.

### Geospatial Platform

The **Hand-in-Hand Geospatial Platform** (hih-geospatial.org) is an open WebGIS providing layers on:

- Agricultural productivity (yield gaps, areas with high potential)
- Climate and water stress
- Soil quality
- Poverty and food insecurity
- Market access and infrastructure
- Land use, land cover
- Demographics

It is used by country teams and donors to identify **"territorial intelligence"** — sub-national areas where targeted agricultural investment could have disproportionate impact.

### ESS's role

- FAOSTAT country-level indicators are HiH's backbone of statistical data.
- Food Security Indicators (PoU, FIES) feed the platform.
- AQUASTAT water stress layers are integrated.
- Land-use/land-cover from FAOSTAT LC and remote sensing feed spatial analytics.
- Hand-in-Hand publishes country-specific investment pitches, with statistical annexes vetted by ESS QA processes.

### Strategic value to ESS

- **Visibility** — HiH is a Director-General priority; FAO's public-facing statistics are showcased through it.
- **Resource mobilization** — HiH attracts donor attention that can translate into capacity-development funding.
- **Pressure for sub-national statistics** — countries demanding sub-national data support ESS's case for stronger microdata and geospatial capacity.
"""),

        md(r"""
## 2. GIEWS — Global Information and Early Warning System on Food and Agriculture

Established **1975**, GIEWS is FAO's oldest early-warning product. It monitors food security conditions globally and issues alerts on pending or developing food crises.

### Products

| Product | Content | Frequency |
|---|---|---|
| **Country Briefs** | Per-country food security, production, prices, policy, risks | Quarterly (or as conditions require) |
| **Crop Prospects and Food Situation** | Global cereal supply/demand, at-risk countries | Quarterly |
| **Food Price Monitoring and Analysis (FPMA)** | Retail/wholesale food prices, price anomaly analysis | Monthly |
| **Earth Observation** | Satellite-derived vegetation indices, rainfall, crop conditions | Near-real-time |
| **Special Alerts and Special Reports** | On specific crisis situations | As needed |

### Integration with IPC

GIEWS provides evidence to the **Integrated Food Security Phase Classification (IPC)** process, which is the multi-agency tool for classifying acute food insecurity severity. IPC is the workflow through which declarations of **famine** (Phase 5) are made. FAO co-owns IPC.

### Host

GIEWS is hosted in the **Markets and Trade Division (EST)**, not ESS. But GIEWS relies on:
- FAOSTAT production and trade data.
- Food security indicators from ESS.
- Price data from FAOSTAT PP, PM, CP.
- Remote-sensing inputs via OCB/NSL.

For the Deputy Director, GIEWS matters because **it is the most public-facing use of FAO statistics in crisis contexts**. If GIEWS publishes an early warning based on FAOSTAT data, the data quality becomes consequential in real time.
"""),

        md(r"""
## 3. AMIS — Agricultural Market Information System

**AMIS** was launched in **2011** following a G20 request (Cannes summit), in response to the 2007–08 and 2010–11 food-price crises. Its goal: improve transparency of agricultural markets for the four globally strategic commodities:

- **Wheat**
- **Maize**
- **Rice**
- **Soybeans**

### Products

- **AMIS Market Monitor** — monthly publication with supply/demand balances, price analysis, policy developments for the four commodities.
- **Policy database** — tracking ag-trade, stocks, biofuel policies affecting the four commodities.
- **Rapid Response Forum** — the G20+guest countries' policy response mechanism if markets destabilize.

### Secretariat

AMIS Secretariat is hosted at FAO, in the Markets and Trade Division (EST), with contributions from 10+ international organizations (IFPRI, IGC, OECD, UNCTAD, World Bank, WFP, WTO, UN HLTF, IEA). Again not ESS-led, but FAOSTAT is core input.

### Strategic note for ESS

AMIS's quality depends on **country submission discipline** — AMIS-participating countries (G20 + key producing/consuming countries) are supposed to submit production, consumption, trade, and stock data promptly. FAO's ability to maintain that discipline draws on FAOSTAT's data-collection relationships.
"""),

        md(r"""
## 4. FAO Data Lab

The **FAO Data Lab** is FAO's innovation unit working on **alternative data sources** for food and agricultural statistics:

- **Web scraping** — food prices from e-commerce and retailer websites.
- **Social media** — early warning signals on food insecurity from Twitter/X, Facebook.
- **Mobile data** — Call Detail Records for displacement and market access.
- **Satellite products** — validation, downscaling, novel derivations.
- **Machine learning** — models for anomaly detection, imputation, forecasting.

### Tension with official statistics

The Data Lab's work sits at a productive tension with the statistical rigor of official statistics (SQAF, official-data discipline). Key questions:

- When is a Data Lab signal good enough to **supplement** (not replace) official statistics?
- How should Data Lab outputs be **badged** to distinguish them from SDG-reporting-grade statistics?
- What governance enables innovation without compromising FAOSTAT's reputation?

These are conversations the Deputy has regularly with the Data Lab leadership.
"""),

        md(r"""
## 5. The bigger picture — FAO's statistical footprint

Drawing together NB 10 and NB 11, here's a compressed mental map of FAO's data products and their locations:

```
  ┌────────────── FAOSTAT (ESS) ──────────────┐
  │  Production, Trade, Food Balances,         │
  │  Food Security, Prices, Inputs,            │
  │  Emissions, Land Use, Forestry,            │
  │  Population, Investment, SDG, ASTI         │
  └────────────────────────────────────────────┘

  AQUASTAT (NSL, ESS QA)
    └── SDG 6.4.1, 6.4.2
  FRA — Forest Resources Assessment (NFO, ESS QA)
    └── SDG 15.1.1, 15.2.1
  FIRMS, FishStat (NFI, ESS QA)
    └── SDG 14.4.1, 14.7.1
  DAD-IS — Domestic Animal Diversity (CGRFA, ESS QA)
    └── SDG 2.5.2
  WIEWS — Plant genetic resources (CGRFA, ESS QA)
    └── SDG 2.5.1

  GIEWS (EST, with FAOSTAT inputs)
  AMIS (EST, with FAOSTAT inputs)
  Hand-in-Hand platform (cross-divisional)
  Data Lab (cross-divisional, innovation)
  SEPAL (OCB, used across)
  WaPOR (NSL, used across)

  Microdata programs
    └── 50x2030 (ESS + partners)
    └── RuLIS (ESS + WB)
    └── AGRIS (ESS)
```

A Deputy Director for Data Generation is **the ESS interface for every item on this map**. You don't own all of them, but you must be able to speak to all of them, coordinate on all of them, and represent ESS's data-quality standards across all of them.
"""),

        code(r"""
# Quick exercise: list FAO data products with a cross-reference to their flagship publication
import pandas as pd
products = pd.DataFrame([
    ("FAOSTAT Production and Trade",  "SOFA, SOCO",          "ESS"),
    ("FAOSTAT Food Balance Sheets",   "SOFI",                "ESS"),
    ("FAOSTAT Food Security & FIES",  "SOFI",                "ESS"),
    ("FAOSTAT Emissions",             "SOFA 2024",           "ESS + OCB"),
    ("AQUASTAT",                      "SOLAW",               "NSL + ESS"),
    ("FRA (Forest Resources)",        "SOFO",                "NFO + ESS"),
    ("FishStat / FIRMS",              "SOFIA",               "NFI + ESS"),
    ("DAD-IS / WIEWS",                "State of Biodiversity","CGRFA + ESS"),
    ("GIEWS",                         "Crop Prospects",      "EST"),
    ("AMIS",                          "AMIS Market Monitor", "EST-hosted"),
    ("Hand-in-Hand",                  "HiH platform",        "Cross-div"),
], columns=["Product","Flagship / Public Face","Ownership"])
print(products.to_string(index=False))
"""),

        md(r"""
## 6. Strategic implications for a Deputy Director

Things to think about from this cross-cutting view:

1. **Brand coherence** — when policymakers cite "FAO data," they don't distinguish between FAOSTAT, AQUASTAT, FishStat, GIEWS. Inconsistent quality across these erodes the brand. ESS's SQAF leadership is a corporate asset.
2. **Pipeline dependencies** — GIEWS, AMIS, HiH are downstream of FAOSTAT. Stopping FAOSTAT releases (say, during COVID-style disruptions) has cascading impact. Continuity planning is partly ESS's responsibility.
3. **Innovation governance** — FAO Data Lab, SEPAL, HiH geospatial generate new kinds of outputs at a faster pace than FAOSTAT's release cycle allows. Badging, versioning, and QA for these needs new conventions.
4. **Donor framing** — donors fund HiH, 50x2030, emissions work, food-security work as distinct portfolios. Coordinating across them so donors see a coherent FAO statistical offer is a Deputy skill.
5. **Cross-UN coordination** — GIEWS coordinates with WFP, OCHA, FEWS NET. AMIS coordinates with G20. Hand-in-Hand involves IFAD, WB. All of these need ESS technical representation.
"""),

        md(r"""
---

### What you can now do

- Explain Hand-in-Hand, GIEWS, and AMIS — what they are, who runs them, where FAOSTAT fits.
- Name the FAO Data Lab and articulate the official-statistics-vs-innovation tension.
- Hold a coherent map of FAO's full statistical portfolio.

NB 12 synthesizes everything: SDGs end to end, flagship publications, donor landscape, and a set of strategic priorities a new Deputy would plausibly own.
"""),
    ]
    return write_notebook("11_hand_in_hand_giews_amis.ipynb", cells)


if __name__ == "__main__":
    print(build())
