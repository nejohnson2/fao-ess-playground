"""Notebook 10 — AQUASTAT and environmental statistics."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 10 · AQUASTAT, SEEA-Agri, and the Environmental Statistics Portfolio

So far we've stayed inside FAOSTAT. But FAO's statistical work extends well beyond it — and a Deputy Director needs fluency with several **non-FAOSTAT data products** that coexist with FAOSTAT, are methodologically anchored in ESS's QA framework, and feed major SDG indicators.

This notebook covers:

1. **AQUASTAT** — the global water and agricultural-water information system.
2. SDG 6.4.1 and 6.4.2 — the water-use-efficiency and water-stress indicators.
3. **SEEA-Agri** — the System of Environmental-Economic Accounting for agriculture.
4. **Land cover and land use** (FAOSTAT's RL, LC, and GLC-SHARE) and the SEPAL/WaPOR interactions.
5. How ESS coordinates with the **Land and Water Division (NSL)** and the **Office of Climate Change, Biodiversity and Environment (OCB)** on these products.
"""),

        md(r"""
## 1. AQUASTAT

**AQUASTAT** is FAO's global information system on water resources, water use, and agricultural water management. It is maintained by the **Land and Water Division (NSL)** but statistical governance is shared with ESS. AQUASTAT covers:

- **Water resources** — renewable water resources (internal, external), total actual renewable water.
- **Water use** — by sector (agriculture, industry, municipal).
- **Irrigation and drainage** — equipped area for irrigation, area actually irrigated, drainage infrastructure.
- **Agricultural water management** — rainfed vs. irrigated, water-saving technologies.
- **Geography** — at country and sub-basin levels for major river basins.

### Data sources

- **Country questionnaires** — FAO sends a water questionnaire covering the AQUASTAT variables. Response rates vary; supplemented by national reports and published data.
- **Cross-border water data** — shared with partner international organizations (UN-Water, IGRAC, OECD, IWMI).
- **Satellite-derived estimates** — FAO's **WaPOR** (Water Productivity Open-access portal) provides satellite-derived crop water productivity for Africa and Near East; AQUASTAT integrates.

### Access

- AQUASTAT Main Database on the FAO site.
- A REST API exposing the AQUASTAT variables (different endpoint from FAOSTAT).
- Downloadable Excel/CSV bulk files.
"""),

        md(r"""
## 2. SDG 6.4 indicators — ESS custody

FAO is the **custodian** for both SDG 6.4 indicators.

### SDG 6.4.1 — Change in water-use efficiency over time

Defined as value added per volume of water used, aggregated across economic sectors:

$$
\text{WUE} = \frac{\text{agricultural WUE} \times \text{ag share}}{} + \frac{\text{industrial WUE} \times \text{ind share}} + \frac{\text{services WUE} \times \text{srv share}}
$$

Operationally (simplified), for each sector:
$$
\text{Sectoral WUE} = \frac{\text{Sectoral GVA (USD)}}{\text{Sectoral water withdrawal (m}^3)}
$$

The aggregate national WUE is a weighted sum. Its time trend — not its level — is the SDG reporting target.

Agricultural WUE uses **rainfed and irrigated production value** and **agricultural water withdrawal** from AQUASTAT. Ministry of Water / NSO data are collected annually.

### SDG 6.4.2 — Level of water stress

Defined as freshwater withdrawal as a proportion of available freshwater resources, after environmental flow requirements:

$$
\text{Water stress} = \frac{\text{Total freshwater withdrawal}}{\text{Total renewable freshwater resources} - \text{Environmental flow requirements}} \times 100
$$

Uses AQUASTAT water-resource and withdrawal data. Disaggregated by major river basin where possible.

### Tier status and reporting

Both 6.4.1 and 6.4.2 are **Tier I** SDG indicators — methodologically solid, globally regularly produced. FAO publishes them annually and reports to UN-Water's **Integrated Monitoring Initiative (IMI-SDG6)**.
"""),

        md(r"""
## 3. SEEA and SEEA-Agri

The **System of Environmental-Economic Accounting (SEEA)** is the international statistical standard for environmental accounts, adopted by the UN Statistical Commission (Central Framework in 2012; Ecosystem Accounting in 2021). The **SEEA Agriculture, Forestry and Fisheries (SEEA-AFF)** module is FAO's statistical-methodology contribution.

SEEA-AFF provides structured accounts for:

- **Physical supply and use** of crops, livestock, forest products, fish.
- **Land accounts** — stocks and flows of agricultural land, land cover changes.
- **Water accounts** for agriculture (compatible with SEEA-Water and AQUASTAT).
- **Soil nutrient accounts** — nutrient balances.
- **Greenhouse gas accounts** integrating emissions with economic activity.

### Why SEEA matters for ESS

- Provides a **statistical bridge between agricultural statistics and national accounts** — lets treasuries see the economic value of environmental resources.
- Underpins several SDG indicators beyond 6.4 (especially 2.4.1).
- Is a significant capacity-development topic — countries are adopting SEEA accounts unevenly.

### Reference

FAO (2018). *System of Environmental-Economic Accounting for Agriculture, Forestry and Fisheries: SEEA AFF.* UN Statistical Commission white cover publication.
"""),

        md(r"""
## 4. Land cover, land use, and the satellite interface

### FAOSTAT domain RL — Land Use
Country-level areas by land-use category: arable land, permanent crops, permanent meadows/pastures, forest land, other land. Harmonized across countries using FAO definitions.

### FAOSTAT domain LC — Land Cover
Derived from the **ESA CCI Land Cover** satellite product, aggregated to FAO land-cover classes for each country and year from ~1992. Distinguishes the **satellite-observed cover** from the **statistical land use** (RL), which can differ for methodological reasons.

### GLC-SHARE
FAO's harmonized global land cover map product, integrating multiple satellite-derived land cover products into a single best-estimate layer.

### Remote sensing tools — SEPAL and WaPOR

- **SEPAL** (System for Earth Observation Data Access, Processing and Analysis for Land Monitoring) — FAO's open-source cloud platform for Earth observation analysis. Used for forest monitoring, land cover classification, crop productivity assessments.
- **WaPOR** — water productivity portal for Africa and Near East; provides spatial data on biomass production, evapotranspiration, and water productivity.
- **Hand-in-Hand Geospatial Platform** — integrates multiple layers for country-level analysis (see NB 11).

These tools are primarily products of OCB and NSL, but ESS ensures their outputs are statistically sound when they feed official indicators.
"""),

        code(r"""
# Illustrative: compute a simple water stress tier classification
# using hypothetical numbers that match AQUASTAT's conceptual approach.
import pandas as pd

def stress_tier(pct):
    if pct is None or pd.isna(pct):
        return "n/a"
    if pct < 25:  return "Low (<25%)"
    if pct < 50:  return "Moderate (25-50%)"
    if pct < 75:  return "High (50-75%)"
    if pct < 100: return "Very high (75-100%)"
    return "Critical (>100%)"

examples = pd.DataFrame([
    ("Norway",    0.8),
    ("Brazil",    1.4),
    ("Tanzania",  6.5),
    ("United States", 28.1),
    ("India",     66.5),
    ("Egypt",     121.3),
    ("Saudi Arabia", 986.0),
], columns=["country","water_stress_pct"])
examples["tier"] = examples["water_stress_pct"].apply(stress_tier)
print(examples.to_string(index=False))
print("\nNote: Illustrative values inspired by public AQUASTAT outputs; always cite the exact release when quoting.")
"""),

        md(r"""
## 5. Biodiversity and genetic resources

ESS is also part-responsible — alongside the **Commission on Genetic Resources for Food and Agriculture (CGRFA)** — for:

- **SDG 2.5.1a** — Plant genetic resources secured in conservation facilities. Data from genebank holdings (CGIAR, national genebanks, FAO's WIEWS system).
- **SDG 2.5.1b** — Animal genetic resources secured (cryoconservation).
- **SDG 2.5.2** — Local breeds at risk of extinction (from the **Domestic Animal Diversity Information System, DAD-IS**).

These indicators are produced by specialist teams using domain-specific databases, under ESS statistical governance.
"""),

        md(r"""
## 6. Coordination — who does what

| Product / Indicator | Lead division | ESS role |
|---|---|---|
| AQUASTAT | NSL (Land and Water) | Statistical QA; custody of SDG 6.4 |
| SDG 6.4.1 & 6.4.2 | ESS (custody) + NSL (data) | Methodology, reporting to IAEG-SDGs |
| SEEA-AFF methodology | ESS (methodology branch) | Direct lead |
| SEPAL / WaPOR | OCB / NSL | Consume outputs; statistical validation |
| FAOSTAT RL (land use) | ESS | Direct lead |
| FAOSTAT LC (land cover) | ESS with OCB input | Direct lead |
| FRA (Forest Resources Assessment) | NFO (Forestry) | Statistical QA for FRA indicators |
| SDG 15.1.1 / 15.2.1 (forests) | NFO custody, ESS QA | QA, cross-SDG coherence |
| SDG 15.4.2 (Mountain Green Cover) | ESS custody | Direct (uses land cover data) |
| Biodiversity indicators (2.5) | CGRFA secretariat + ESS | Methodology coordination |

A Deputy for Data Generation is the ESS counterpart for each of these cross-divisional workstreams. The coordination is intense; meetings are frequent.
"""),

        md(r"""
## 7. Strategic questions in the environmental portfolio

1. **AQUASTAT modernization** — the platform and data infrastructure need investment; the current approach relies heavily on country questionnaires with uneven response.
2. **Satellite integration** — using Earth observation to validate and supplement country-reported water and land data. Pilot successes; scaling and governance need attention.
3. **SEEA adoption by countries** — more than 90 countries are at some stage of SEEA implementation (per latest UNSC reporting), but uneven. FAO's role in supporting SEEA-AFF adoption has funding and resource implications.
4. **Climate-driven data demand** — as climate adaptation and mitigation become more central, demand for environmental statistics grows (IPCC cycles, NAPs, NDCs). Supply-side constraints in low-income country NSO systems are binding.
5. **Open geospatial** — SEPAL's open-source model is successful; how far to scale it? What is the governance if the platform becomes infrastructure for non-FAO users?
6. **Environmental-economic coherence** — can FAOSTAT's emissions data be reconciled with national accounts'agricultural GVA? SEEA-AFF gives the framework; implementation is patchy.
"""),

        md(r"""
---

### What you can now do

- Describe AQUASTAT's scope and how SDG 6.4 indicators are produced.
- Explain SEEA-AFF and why it's the bridge to national accounts.
- Distinguish land-use (RL) from land-cover (LC) and know the satellite-derived products (SEPAL, WaPOR, GLC-SHARE).
- Map the coordination landscape for environmental statistics.

NB 11 covers the remaining non-FAOSTAT heavyweights — Hand-in-Hand, GIEWS, AMIS.
"""),
    ]
    return write_notebook("10_aquastat_and_environmental_stats.ipynb", cells)


if __name__ == "__main__":
    print(build())
