"""Notebook 09 — World Census of Agriculture and country statistical capacity."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 09 · World Census of Agriculture and Country Statistical Capacity

The **World Programme for the Census of Agriculture (WCA)** is FAO's oldest continuous capacity-development product: since 1930, FAO (and its predecessor IIA) has published decennial methodological guidelines for countries conducting their agricultural censuses. We are currently in the **WCA 2020 round**, covering censuses held between **2016 and 2025**.

This notebook covers:

1. Why agricultural censuses matter and how they relate to everything else ESS does.
2. WCA 2020 — scope, concepts, definitions, core items.
3. How a census interacts with surveys (sampling frames).
4. Country statistical capacity — the SDG 17.18 and 17.19 framework.
5. CountrySTAT — how country-level disseminated data integrate back into FAO systems.
6. The Deputy's role in capacity development strategy.
"""),

        md(r"""
## 1. Why the agricultural census matters

An **agricultural census** is a complete enumeration (or large-scale census-quality exercise) of all agricultural holdings in a country. Distinguishing features:

- **Comprehensive coverage** — intended to cover every agricultural holder, not just a sample.
- **Structural variables** — holding size, land tenure, parcel structure, holder demographics, crop and livestock inventory snapshots.
- **Decennial** (or thereabouts) — resource-intensive; countries run censuses every 10 years typically.
- **Master frame source** — the census provides the **sampling frame** for the next decade of inter-censal household/farm surveys. Without a good census frame, household and farm surveys lose precision.

### Why this is a capacity-development problem

Agricultural censuses are **expensive** (USD 5–50M+ per country depending on size), **logistically complex** (enumerator training, geographic coverage), and **politically sensitive** (land tenure, holder identification). Many low-income countries can't run a census without donor and FAO support.

FAO's role:
- Provide the **methodology** (WCA 2020 Volumes 1, 2).
- **Technical assistance** during planning and execution.
- **Tabulation support** and standardized definitions.
- **Integration** into FAO's frames for subsequent AGRIS surveys (NB 08).
"""),

        md(r"""
## 2. WCA 2020 — scope and architecture

### Principal documents

- **WCA 2020 Volume 1** — *Programme, concepts and definitions* (2015).
- **WCA 2020 Volume 2** — *Operational guidelines* (2016).
- **WCA 2020 Volume 3** — *Conducting agricultural censuses in the context of a modernized statistical system* — published progressively.

### Core and supplementary items

WCA 2020 defines a minimum set of **"core" items** that participating countries are encouraged to include:

| # | Core item |
|---|---|
| 1 | Identification of holding |
| 2 | Legal status of holder |
| 3 | Sex of holder |
| 4 | Area of holding by land use |
| 5 | Land tenure |
| 6 | Main crops — area and production |
| 7 | Livestock numbers |
| 8 | Parcels of the holding |
| 9 | Machinery and equipment |
| 10 | Labour engaged on the holding |
| 11 | Presence of aquaculture |

Plus **supplementary items** countries can include by priority: irrigation, post-harvest losses, environment/sustainability practices, agroforestry, non-farm rural activities, etc.

### Census vs. sample approach

WCA 2020 recognizes that many countries use a **sample census** (a large probability sample producing census-like outputs) rather than complete enumeration. The methodology accommodates both. Sample censuses reduce cost at the expense of precision for small sub-populations.

### Integration with population and housing censuses

WCA 2020 emphasises **integration** — using population census operations to identify agricultural holdings, sharing enumerator infrastructure, and aligning geographic frames. A Deputy's strategic conversation with countries increasingly involves linking agricultural and population census systems.
"""),

        md(r"""
## 3. From census to survey — the sampling frame pipeline

```
  [Agricultural Census, every ~10 years]
            │
            ▼
  [Master Sampling Frame — list of holdings with geographic, size strata]
            │
            ▼
  [AGRIS / national farm surveys — every 1–3 years, probability samples]
            │
            ▼
  [Annual indicators: SDG 2.3, 2.4, 2.a; production validation]
```

Without the census → frame → survey pipeline, the downstream indicators lose their statistical foundation. **The first thing a Deputy looks at when reviewing a country's statistical system is: when was the last agricultural census, and is the frame still usable?**
"""),

        md(r"""
## 4. Country statistical capacity — SDG 17.18 and 17.19

Two SDG indicators directly target the capacity of national statistical systems:

- **SDG 17.18** — "By 2020, enhance capacity-building support... to increase significantly the availability of high-quality, timely and reliable data disaggregated by income, gender, age, race, ethnicity, migratory status, disability, geographic location and other characteristics relevant in national contexts."
- **SDG 17.19** — "By 2030, build on existing initiatives to develop measurements of progress on sustainable development that complement gross domestic product, and support statistical capacity-building in developing countries."

Corresponding indicators:

- **17.18.2** — Number of countries with national statistical legislation consistent with the Fundamental Principles of Official Statistics.
- **17.18.3** — Number of countries with a national statistical plan fully funded and under implementation.
- **17.19.2** — Countries that have conducted at least one population and housing census in the last 10 years; countries with 100% birth/death registration.

FAO **does not directly custody** 17.18/17.19, but through its capacity-development work it contributes to these indicators' progress in member countries (especially on agricultural-statistics-specific dimensions).
"""),

        md(r"""
## 5. FAO's **Country Statistical Capacity Assessment (FAO-CSCA)**

FAO has developed an assessment tool that scores countries on dimensions of agricultural statistical capacity:

- **Statistical Legislation and Policy** — legal frame, independence.
- **Institutional Setup** — coordination between NSO and MoA.
- **Data Sources** — census, surveys, administrative data.
- **Methodology** — alignment with international standards.
- **Human and Financial Resources** — staff, IT, budget.
- **Dissemination** — open data, documentation.

Assessments feed:
- Prioritization of FAO technical assistance.
- Donor conversations about where investments have highest return.
- Country dialogue on specific weaknesses (e.g., "your frame is out of date; consider a sample census").
"""),

        md(r"""
## 6. CountrySTAT

**CountrySTAT** is FAO's platform for helping countries **disseminate their own agricultural statistics** using FAO-aligned standards. A CountrySTAT country installation:

- Hosts the country's own statistics.
- Aligns concepts, classifications (CPC), country codes with FAO standards.
- Provides automated loading into FAOSTAT after validation.
- Offers a portal for domestic users.

Active CountrySTAT countries (the list fluctuates) include several in sub-Saharan Africa, South Asia, and Southeast Asia.

### Why it matters

CountrySTAT closes the loop between country statistical systems and FAOSTAT. When a country's MoA publishes an indicator via CountrySTAT following FAO conventions, it can flow into FAOSTAT with provenance intact, reducing duplication of questionnaires.

### Challenges

- CountrySTAT installations require maintenance — the platform is aging.
- Countries prefer their own dissemination tools increasingly; FAO's modernization strategy (led by the other Deputy's stream) is re-thinking the relationship.
- Interoperability — moving toward **SDMX (Statistical Data and Metadata eXchange)** and open APIs rather than platform-specific installations.
"""),

        md(r"""
## 7. Training and knowledge products

A Data Generation Deputy's capacity-development portfolio includes:

- **Methodology handbooks** — the GSARS series, FAO technical papers, WCA 2020 volumes.
- **E-learning courses** — delivered through FAO's **E-Learning Academy** (elearning.fao.org). Courses on food security measurement, FIES, SDG indicators, survey methodology, CAPI platforms, data analysis.
- **Regional training workshops** — typically partnering with regional commissions (UNECA, ESCAP, ECLAC) or regional development banks.
- **Short-term missions** — direct country technical assistance.
- **Long-term embedded advisors** — for major country engagements, FAO may second a statistician for 1–3 years.

### Who delivers

The Capacity Development teams within ESS include specialists in survey methodology, data processing, food security analysis, statistical QA. They are often complemented by short-term consultants with regional expertise.
"""),

        md(r"""
## 8. Partnerships on capacity development

FAO doesn't do capacity development alone. Key institutional partners:

- **World Bank** — LSMS-ISA in Africa; co-leads 50x2030.
- **IFAD** — rural poverty analytics, value chain work; co-lead 50x2030.
- **PARIS21** — the Partnership in Statistics for Development in the 21st Century; broad statistical-systems support.
- **AFRISTAT, CARICOM Stats, ASEAN Stats, etc.** — regional statistical bodies.
- **UN Regional Economic Commissions** — ECA, ESCAP, ECLAC, ECE, ESCWA — as channels for regional dialogue.
- **Academic partners** — FAO partners with universities for methodology research (ISS, Oxford, Cornell, etc., on different topics).
- **Bilateral development agencies** — as donors and implementers (USAID, GIZ, FCDO, Italian Cooperation).

A Deputy's partnership management is a non-trivial portion of the job. Relationships, MOUs, joint workplans, coordination meetings — the work compounds.
"""),

        md(r"""
## 9. Strategic questions a Deputy faces

1. **Prioritization** — with limited budget, which countries receive deep support? 50x2030's 50 countries are one answer; bilateral needs beyond that list push for more.
2. **Modernization** — how fast to phase out legacy CountrySTAT in favor of SDMX-native interoperability?
3. **Balance between census and surveys** — some countries would benefit from a census first; others from survey infrastructure first.
4. **Integration of remote-sensing and administrative data into capacity curricula** — FAO's comparative advantage depends on staying current.
5. **Retention of country statisticians** — FAO-supported training is most valuable when country staff stay in post; donor-funded projects often pull trained staff into donor-project positions.
6. **South-South cooperation** — using experienced countries (Brazil, Mexico, Indonesia, India, Turkey) to support less experienced ones. FAO coordinates several such arrangements.

These are the conversations you'd have with the Director, with donors, and with country counterparts on a regular basis.
"""),

        code(r"""
# Quick exercise: inventory the FAO-custodian SDG indicators that require microdata
# to produce at a high quality, vs. those producible from administrative/aggregate data.
import pandas as pd
inventory = pd.DataFrame([
    ("2.1.1", "PoU",                        "aggregate (FBS + survey CV)"),
    ("2.1.2", "FIES",                       "microdata (survey required)"),
    ("2.3.1", "Production per labour unit", "microdata (AGRIS)"),
    ("2.3.2", "Small-scale producer income","microdata (AGRIS Economic)"),
    ("2.4.1", "Sustainable agriculture",    "microdata (AGRIS PMEM)"),
    ("2.5.1", "Genetic resources",          "administrative"),
    ("2.5.2", "Local breeds at risk",       "administrative"),
    ("2.a.1", "Agriculture orientation",    "aggregate (national accounts + budget)"),
    ("2.c.1", "Food price anomalies",       "aggregate (CPI)"),
    ("5.a.1", "Women's land ownership",     "microdata (sex-disaggregated survey)"),
    ("5.a.2", "Land rights legal frame",    "administrative/legal review"),
    ("6.4.1", "Water-use efficiency",       "aggregate (AQUASTAT)"),
    ("6.4.2", "Water stress",               "aggregate (AQUASTAT)"),
    ("12.3.1a","Food Loss Index",           "mixed (loss studies + FBS)"),
    ("15.1.1","Forest area",                "aggregate (FRA)"),
    ("15.2.1","Sustainable forest mgt",     "aggregate (FRA)"),
    ("15.4.2","Mountain Green Cover",       "remote sensing"),
], columns=["indicator","short","primary_data_type"])
print(inventory.to_string(index=False))
"""),

        md(r"""
**Takeaway**: A meaningful share of FAO-custodian SDG indicators depend on microdata capacity in member countries. That's why the capacity development stream is not separable from the methodology/data-generation stream — they are *the same work* at different altitudes.
"""),

        md(r"""
---

### What you can now do

- Describe WCA 2020's scope and the census → frame → survey pipeline.
- Articulate SDG 17.18/17.19 and where FAO fits.
- Explain the partnership architecture for capacity development.
- Reason about capacity prioritization tradeoffs.

NB 10 turns to environmental statistics — AQUASTAT, SEEA-Agri, and the SDG 6.4 water indicators.
"""),
    ]
    return write_notebook("09_wca_and_country_statistical_capacity.ipynb", cells)


if __name__ == "__main__":
    print(build())
