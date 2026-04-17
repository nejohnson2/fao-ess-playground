"""Notebook 06 — Agrifood systems emissions."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 06 · Agrifood-Systems Emissions — FAOSTAT's Climate Change Domain

FAO publishes the most comprehensive global time series of **agrifood-systems greenhouse gas (GHG) emissions**, covering the entire food system from **pre-production** (fertilizer manufacture, farm energy) through **on-farm** (enteric fermentation, manure management, rice cultivation, synthetic fertilizer application, land-use change, residue burning) to **post-production** (food processing, packaging, retail, consumption, waste disposal).

This domain has grown into one of ESS's most strategic products. For a Deputy Director, it matters because:

1. It is **the global reference dataset** for the Food and Agriculture components of country-level emissions, widely cited by the IPCC, UNFCCC, and climate policy community.
2. It is a **methodology-heavy workstream** with annual refinement, making it a good illustration of how methodology governance works inside ESS.
3. It sits at the intersection of ESS and the **Office of Climate Change, Biodiversity and Environment (OCB)**, so it's coordinated cross-division.
4. It has attracted substantial extra-budgetary funding (climate finance, bilateral donors) — relevant to resource-mobilization responsibilities.

This notebook covers:

1. The agrifood-systems boundary and why FAO pushed it beyond "Agriculture".
2. The IPCC alignment and tier structure.
3. Each emissions sub-domain in FAOSTAT.
4. The activity data pipeline (how QCL flows into emissions).
5. Open methodological topics and the LULUCF issue.
"""),

        md(r"""
## 1. The agrifood-system boundary

**Traditional Agriculture-sector emissions** (as reported by countries to UNFCCC) cover only on-farm sources: enteric fermentation, manure management, rice cultivation, synthetic fertilizer use, residue burning, savanna and grassland fires, and a partial treatment of Land Use (LULUCF).

FAO's agrifood-system framing is broader and more complete for policy purposes:

```
┌──────────── PRE-PRODUCTION ────────────┐
│  Fertilizer manufacture                 │
│  Pesticide manufacture                  │
│  Energy for farm machinery, pumps       │
└────────────────────────────────────────┘
┌──────────── ON-FARM (agriculture + LULUCF) ──────────┐
│  Enteric fermentation (CH4)                          │
│  Manure management (CH4, N2O)                        │
│  Synthetic fertilizer application (N2O direct+indirect) │
│  Rice cultivation (CH4)                              │
│  Crop residues (N2O)                                 │
│  Cultivation of organic soils (histosols) (N2O+CO2)  │
│  Burning - savanna and residues                      │
│  Land-use change (deforestation, net forest conversion) │
│  Net forest sink (CO2 removals)                      │
└──────────────────────────────────────────────────────┘
┌──────────── POST-PRODUCTION ──────────┐
│  Food processing energy use            │
│  Food packaging                        │
│  Food transport                        │
│  Retail refrigeration                  │
│  Consumer household refrigeration/cooking │
│  Food waste disposal (landfill CH4)   │
└────────────────────────────────────────┘
```

### Key analytic takeaway from this framing

Tubiello et al. (2021, 2022) showed that **roughly one-third of global anthropogenic GHG emissions come from agrifood systems once pre- and post-production are included**, and that **the pre-/post-production share is rising** relative to on-farm emissions — driven by growing industrialization of food chains. This pushed FAO to continue publishing the broader system-level view rather than only the narrow IPCC "Agriculture" slice.

### Reference

Tubiello, F.N., Karl, K., Flammini, A., Gütschow, J., et al. (2022). Pre- and post-production processes increasingly dominate greenhouse gas emissions from agri-food systems. *Earth System Science Data*, 14(4), 1795-1809.
"""),

        md(r"""
## 2. IPCC alignment

FAO's emissions estimates follow the **IPCC 2006 Guidelines for National Greenhouse Gas Inventories** (as refined in 2019). The methodology hierarchy:

- **Tier 1** — default IPCC emission factors applied to country-reported activity data. FAO operates primarily at Tier 1 for global coverage.
- **Tier 2** — country-specific emission factors (e.g., specific livestock diet composition).
- **Tier 3** — process-based models.

FAO's FAOSTAT emissions are **Tier 1 by design**, to ensure global comparability and coverage. Countries may publish higher-tier estimates in their National Inventory Reports (NIRs) that diverge from FAOSTAT.

### GWP convention

FAO uses **GWP100 from IPCC Fifth Assessment Report (AR5)** for most current releases:
- CH₄: 28 (34 with climate-carbon feedbacks)
- N₂O: 265

Older FAOSTAT releases used AR2/AR4 values. When comparing across releases or against UNFCCC inventories (which may use different GWPs), check the metadata. This is a common source of apparent "discrepancies".
"""),

        md(r"""
## 3. FAOSTAT Climate Change sub-domains

The Climate Change group in FAOSTAT contains roughly these domains:

| Code | Domain | Contents |
|---|---|---|
| **GCE** | Emissions from Crops | Synthetic fertilizer, manure applied to soils, crop residues, rice cultivation, burning of residues |
| **GLE** | Emissions from Livestock | Enteric fermentation, manure management, manure left on pasture |
| **GL**  | Emissions from Land Use | Net forest conversion, forest land, cropland, grassland, organic soils drained |
| **GF**  | Emissions – Forests (subset) | Detailed forest-related CO₂ fluxes |
| **GD**  | Drainage of organic soils | CO₂ and N₂O from drained peatlands/histosols under crops and grassland |
| **GI**  | Emissions from energy use in agriculture | On-farm fuels, electricity |
| **GB**  | Emissions from biomass burning | Savanna fires, forest fires |
| **GH**  | Household consumption emissions | Post-production: cooking, refrigeration, food waste |
| **GT**  | Emissions totals (Agrifood systems) | Aggregate: on-farm + pre- + post-production |
| **GM**  | Emissions – Manufacturing (pre-production) | Fertilizer/pesticide manufacture, food processing |
| **GR**  | Emissions – Food retail | Retail-stage refrigeration etc. |
| **GT (totals)** | Totals by country and sub-system | Pivoting across the above |

Exact domain codes and labels change as the emissions portfolio is refined; check the current FAOSTAT domain list (NB 02).
"""),

        md(r"""
## 4. Activity data — how QCL flows into emissions

Almost every emission source in FAOSTAT is computed as

$$
\text{Emissions} = \text{Activity Data} \times \text{Emission Factor}
$$

Activity data comes primarily from QCL (Production domain). For example:

- **Enteric fermentation (cattle CH₄)** — # of cattle (from QCL) × IPCC default EF for the region, by dairy/non-dairy and temperate/tropical.
- **Rice CH₄** — area of rice harvested (from QCL) × scaling factors for water regime, organic amendments, cultivar.
- **Synthetic fertilizer N₂O (direct + indirect)** — N applied (from RFN Fertilizers by Nutrient domain) × IPCC default N₂O EF (1% for direct, plus volatilization/leaching).
- **Manure management** — livestock numbers × manure management system shares × EFs by system (anaerobic lagoon, solid storage, deep litter, etc.).

### What this means in practice

A change or revision in **QCL** (e.g., a back-revision of Indian cattle numbers) propagates to **GLE** (enteric + manure emissions). Emissions releases are **downstream of QCL releases** and are timed accordingly.
"""),

        code(r"""
# Example: pull global enteric fermentation CH4 emissions over time
import pandas as pd, requests
BASE = "https://fenixservices.fao.org/faostat/api/v1/en"
def fao_get(endpoint, **params):
    r = requests.get(f"{BASE}{endpoint}", params=params, timeout=60); r.raise_for_status()
    return r.json()

try:
    payload = fao_get("/data/GLE",
                      area="5000",                # World
                      item="961",                 # Cattle, non-dairy (example)
                      element="7225",             # Emissions (CH4) (AR5 GWP)
                      year="2000,2005,2010,2015,2020,2022",
                      show_unit="true")
    df = pd.DataFrame(payload["data"])
    if not df.empty:
        print(df[["Year","Item","Element","Unit","Value"]].to_string(index=False))
    else:
        print("Element/item codes may have shifted. Inspect /definitions/types/element?domain_code=GLE")
except Exception as e:
    print(f"Skipping live query: {e}")
"""),

        md(r"""
## 5. The LULUCF question — why it's contested

Land Use, Land-Use Change and Forestry (LULUCF) is the single largest source of methodological disagreement between FAOSTAT and national UNFCCC submissions for some countries. Reasons:

- **Land-use transitions** — FAOSTAT uses FAO's **Global Forest Resources Assessment (FRA)** land-area data and Hansen-style remote-sensing signals. Country NIRs use national land-use maps, which can define forest differently (canopy cover thresholds, minimum stand area).
- **Managed vs. unmanaged land** — country inventories often only count "managed forest"; FAOSTAT applies a consistent treatment across the global time series.
- **Peatland drainage CO₂** — highly variable across country inventories; FAOSTAT applies IPCC Tier 1 factors systematically.
- **Timing of land-use change** — deforestation detected in satellite data may lag or lead country reporting.

For major forested countries (Brazil, Indonesia, DRC), these differences can be tens of Mt CO₂eq/yr. The methodology note explains choices; the Deputy must be able to defend them and negotiate with countries when inventory authorities raise concerns.
"""),

        md(r"""
## 6. Team and cross-division structure

Inside ESS, the emissions workstream sits in the **Agri-environmental Statistics** team (sometimes called the Climate/Environmental Stats team). Their interfaces:

- **QCL and FBS teams** (for activity data).
- **FRA / Forestry Division (NFO)** — for forest land transitions.
- **OCB — Office of Climate Change, Biodiversity and Environment** — for climate-policy engagement and UNFCCC interface.
- **External**: the IPCC Task Force on National Greenhouse Gas Inventories; UNFCCC Secretariat.

This is a strong example of how **the Deputy Director for Data Generation has to coordinate across FAO's climate architecture**, not just inside ESS.
"""),

        md(r"""
## 7. Strategic opportunities a Deputy would face here

Current and emerging priorities that a Data Generation Deputy would likely help set:

1. **Disaggregated emissions** — sub-national estimates, useful for supply-chain emissions claims by food companies. Methodologically challenging; donor demand is strong.
2. **Food-loss and food-waste emissions** — rapidly evolving and politically visible; coordination with UNEP (owner of Food Waste Index).
3. **Country-specific Tier 2 estimates** — pilot programmes for major livestock emitters to develop country-specific emission factors (e.g., methane yield from specific cattle breeds/diets). This ties into capacity development.
4. **Validation against remote-sensing GHG observations** — satellite-based CH₄ retrievals now plausible; how to position FAOSTAT as complementary rather than contested.
5. **Scope-3 emissions for food companies** — FAO's role in providing authoritative reference data for corporate supply-chain accounting.
6. **Greenhouse Gas Fluxes in Agrifood Systems** — publications and tools around the IPCC 2019 Refinement methodology.
"""),

        md(r"""
## 8. Reference note — the SOFA 2024 example

*The State of Food and Agriculture 2024* focused on the **hidden costs** of agrifood systems (environmental, social, health). The emissions data layer for that flagship came from FAOSTAT's Climate Change domain. This is a good concrete example of how **FAOSTAT Climate Change domain → SOFA → policy narrative** works as a pipeline, and how the Deputy Director ensures upstream data quality is adequate for the flagship's messaging.
"""),

        md(r"""
---

### What you can now do

- Identify every emission source FAO publishes and its activity-data origin.
- Explain Tier 1 vs. Tier 2 and AR4 vs. AR5 GWP, and reconcile FAOSTAT with UNFCCC.
- Locate the LULUCF disagreements and why they arise.
- Articulate where methodology innovation is heading.

NB 07 pivots from domain-specific to cross-cutting: how ESS actually *produces* data — imputation, validation, and the FAO Statistical Quality Assurance Framework.
"""),
    ]
    return write_notebook("06_agrifood_systems_emissions.ipynb", cells)


if __name__ == "__main__":
    print(build())
