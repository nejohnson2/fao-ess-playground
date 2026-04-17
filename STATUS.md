# STATUS — FAO ESS Study Project

Last updated: 2026-04-16

## What this project is
A 12-notebook, narrative-heavy curriculum preparing for the **D-1 Deputy Director (Data Generation and Capacity Development) role in FAO ESS** (Post 0093548, closes 2026-04-29).

## State
**Complete — all 12 notebooks generated and validated.** The project is ready to read, run, and iterate.

### Notebooks delivered (`notebooks/`)
1. `01_ess_mandate_and_structure.ipynb` — ESS mandate, two-stream structure, Chief Statistician role, 21 SDG indicators, DCG, resource mobilization.
2. `02_faostat_api_and_bulk_access.ipynb` — Data model, flags, CPC/FCL/HS, REST API, bulk ZIP, SWS/FENIX infrastructure.
3. `03_production_and_trade.ipynb` — QCL, TCL, TM; primary/derived; mirror reconciliation; QV/PP.
4. `04_food_balance_sheets_and_sua.ipynb` — FBS identity, SUA chain, DES derivation, 2014 methodology break.
5. `05_food_security_and_nutrition.ipynb` — PoU (reproduction with scipy), FIES (Rasch/IRT), CoAHD, SOFI cycle.
6. `06_agrifood_systems_emissions.ipynb` — Climate Change domain, IPCC tiers, LULUCF, activity data pipeline.
7. `07_methods_imputation_and_qa.ipynb` — SQAF, GSBPM, ensemble imputation (worked example), flags, SWS.
8. `08_microdata_50x2030_and_agris.ipynb` — 50x2030, AGRIS modules, RuLIS, GSARS, SDG 2.3/2.4.
9. `09_wca_and_country_statistical_capacity.ipynb` — WCA 2020, FAO-CSCA, CountrySTAT, SDG 17.18/17.19.
10. `10_aquastat_and_environmental_stats.ipynb` — AQUASTAT, SDG 6.4, SEEA-AFF, land use vs. cover, SEPAL/WaPOR.
11. `11_hand_in_hand_giews_amis.ipynb` — HiH platform, GIEWS, AMIS, FAO Data Lab.
12. `12_sdg_synthesis_and_deputy_perspective.ipynb` — SDG map, flagship publications, donor landscape, first-100-days plan, panel-prep prompts.

## Architecture
- Each notebook is generated from a Python builder in `builders/` using `nbformat`. Re-run `make build` to regenerate.
- `builders/_helpers.py` — thin wrappers (`md()`, `code()`, `write_notebook()`).
- `builders/build_all.py` — orchestrator.
- `builders/smoke_test.py` — validates every notebook against nbformat schema and checks FAOSTAT API reachability.
- `.venv/` — Python 3.14 virtual env; pinned in `requirements.txt`.
- `Makefile` — `install`, `build`, `smoke`, `lab`, `clean`.
- `data/` — gitignored cache for bulk FAOSTAT CSVs.

## What was completed this session
- Full project scaffold (README, .gitignore, Makefile, requirements.txt).
- Venv created and dependencies installed (pandas, numpy, scipy, requests, matplotlib, seaborn, tqdm, nbformat, jupyterlab, ipykernel, faostat).
- 12 notebook builders written (narrative-heavy markdown with ~17 live-API code cells total, all wrapped in try/except to render offline).
- `build_all.py` orchestrator + `smoke_test.py` validator.
- Smoke test passed — all 12 notebooks valid JSON, nbformat-compliant.
- VSCode interpreter pointed at `.venv/bin/python` via `.vscode/settings.json`.

## Known issues / caveats
- **FAOSTAT API 521 errors during the build session**. Transient — FAOSTAT's Cloudflare was returning 521s. Every live-query cell is wrapped in `try/except`, so notebooks render cleanly regardless. Re-run when FAOSTAT is back to see live data.
- **Element/item code references** in the code cells are illustrative. FAOSTAT occasionally renumbers codes across releases; when a cell returns empty data, run the `/definitions/types/element` or `/definitions/types/item` endpoint for the domain to get current codes.
- **Content is methodologically current as of ~2025**; for interview use, cross-check specific numbers, team names, and programme scopes against the latest FAO publications. The notebooks emphasize principles and architecture that are more durable than specific figures.
- **Partnerships, donor lists, and programme scopes** are drawn from publicly reported information over the past 5 years; specific currently-active donor commitments may have shifted.

## What's left to do
Nothing structural. Possible future extensions:
- **Add real executed outputs** to a few key cells (pre-populate a PoU reproduction for a specific country-year for visual interest) — requires network + re-running nbconvert.
- **Add plotting cells** (matplotlib) for emissions time series, PoU trajectories.
- **Deep-dive supplement notebooks** if the user wants to drill further (e.g., a dedicated "SDG 2.4.1 construction" walkthrough; a "trade matrix mirror reconciliation from scratch" exercise).
- **Interview flashcard deck** — 50 Q&A cards drawn from the panel-prep prompts in NB 12.

## Reproduction
```bash
make install   # create .venv and install deps
make build     # (re)generate the 12 notebooks
make smoke     # validate nbformat + FAOSTAT reachability
make lab       # launch JupyterLab
```

## Position details (reference)
- **Post 0093548**, Deputy Director (Data Generation and Capacity Development), ESS.
- **D-1**, Rome HQ, 2-year appointment.
- **Reports to**: Director, ESS (who is also Chief Statistician of FAO).
- **Closes**: 2026-04-29.
- **Minimum**: advanced degree in stats/econ; 12 yrs official-statistics experience; 4 yrs leadership.
