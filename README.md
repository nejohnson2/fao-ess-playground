# FAO ESS Study — Interview Preparation Curriculum

A 12-notebook walkthrough of the data products, methodologies, and statistical programs of the **FAO Statistics Division (ESS)**, targeted at the **D-1 Deputy Director (Data Generation and Capacity Development)** role (Post 0093548, closing 29 Apr 2026).

## Why this project exists

The ESS Deputy Director for Data Generation and Capacity Development oversees:

1. The production and maintenance of all data domains under ESS (FAOSTAT and related platforms);
2. Methodology and innovation for those data processes;
3. Statistical capacity development in FAO Member countries;
4. Contribution to FAO flagship publications (SOFI, SOFA);
5. Resource mobilization and donor partnerships.

This project assembles, in one place, the technical and programmatic context an incoming Deputy Director would be expected to command on day one. It is narrative-heavy (for reading/reference) but every claim is backed by a runnable query against real FAOSTAT data wherever possible.

## Curriculum

### Part I — Foundations
1. `01_ess_mandate_and_structure.ipynb` — ESS mandate, two-stream structure, Chief Statistician role, flagship publications, 21 SDG indicators under FAO custodianship.
2. `02_faostat_api_and_bulk_access.ipynb` — FAOSTAT domain/element/item/flag schema, REST API, bulk ZIP downloads, Python access patterns.

### Part II — Core FAOSTAT domains
3. `03_production_and_trade.ipynb` — Production (QCL), Trade matrix, CPC, primary/derived commodities, mirror reconciliation.
4. `04_food_balance_sheets_and_sua.ipynb` — Supply-Utilization Accounts → Food Balance Sheets; reproduce dietary energy supply; new FBS methodology (2014→).
5. `05_food_security_and_nutrition.ipynb` — SDG 2.1.1 (PoU), 2.1.2 (FIES), Cost & Affordability of a Healthy Diet; SOFI methodology.
6. `06_agrifood_systems_emissions.ipynb` — FAOSTAT Climate Change domain, IPCC alignment, LULUCF, enteric fermentation, pre-/post-production.

### Part III — Methodology & Capacity Development
7. `07_methods_imputation_and_qa.ipynb` — Ensemble imputation, outlier detection, flag system, FAO Statistical QA Framework, country-vs-FAO estimates.
8. `08_microdata_50x2030_and_agris.ipynb` — 50x2030 Initiative, AGRIS, RuLIS, Global Strategy, donor landscape.
9. `09_wca_and_country_statistical_capacity.ipynb` — World Programme for Census of Agriculture 2020, CountrySTAT, SDG 17.18/17.19.

### Part IV — Non-FAOSTAT & Cross-cutting
10. `10_aquastat_and_environmental_stats.ipynb` — AQUASTAT, SEEA-Agri, SDG 6.4 water indicators, land cover/use.
11. `11_hand_in_hand_giews_amis.ipynb` — Hand-in-Hand Geospatial Platform, FAO Data Lab, GIEWS, AMIS, remote sensing.
12. `12_sdg_synthesis_and_deputy_perspective.ipynb` — 21 SDG indicator synthesis, flagship publications, donor landscape, strategic priorities facing the incumbent.

## Setup

```bash
make install   # create .venv and install dependencies
make build     # (re)generate the 12 notebooks from builders/
make lab       # launch JupyterLab
```

Or manually:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python builders/build_all.py
jupyter lab
```

## Environment

- Python 3.11+ (tested on 3.14)
- Local dev only — no cluster component
- No API keys required; FAOSTAT is fully open

## Data

The `data/` directory is git-ignored. Notebooks that download bulk FAOSTAT CSVs cache them there (up to ~2–3 GB cumulatively for all domains; most notebooks only pull the 5–50 MB subsets they need).

## Notes on authoritativeness

Where methodology is summarized, I've tried to cite the primary FAO technical document. Before quoting numbers in an interview, run the notebook cell — FAOSTAT is refreshed frequently (Production annually, Food Security more often, Emissions roughly annually).

## References

Key FAO documents to read alongside these notebooks:
- FAO (2023). *FAOSTAT Statistical Quality Assurance Framework.*
- Cafiero, C., Viviani, S., & Nord, M. (2018). Food security measurement in a global context: The Food Insecurity Experience Scale. *Measurement*, 116.
- Wanner, N., Cafiero, C., Troubat, N., & Conforti, P. (2014). *Refinements to the FAO methodology for estimating the Prevalence of Undernourishment.* FAO ESS Working Paper 14-05.
- Tubiello, F. et al. (2022). Pre- and post-production processes increasingly dominate greenhouse gas emissions from agri-food systems. *Earth System Science Data.*
- FAO, IFAD, UNICEF, WFP, WHO. *The State of Food Security and Nutrition in the World (SOFI)* — latest edition.
- FAO (2015). *World Programme for the Census of Agriculture 2020 — Volume 1: Programme, concepts and definitions.*
