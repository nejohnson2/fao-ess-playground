"""Notebook 08 — Microdata, 50x2030, AGRIS, RuLIS."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 08 · Microdata, Household Surveys, and the 50x2030 Initiative

FAOSTAT's country-level aggregates are one side of ESS's portfolio. The **other side** — central to the Data Generation and Capacity Development stream — is the **microdata architecture**: household and farm surveys in Member countries that provide the underpinning for many SDG indicators and for evidence-based rural policy.

This notebook covers:

1. Why microdata matter and what they enable that aggregates cannot.
2. The **50x2030 Initiative** — goals, partners, funding, status.
3. The **AGRISurvey programme** and the AGRIS methodology.
4. **RuLIS** — the Rural Livelihoods Information System.
5. How microdata feed SDG 2.3 (productivity and income of small-scale producers) and SDG 2.4 (sustainable agriculture).
6. The broader **Global Strategy to Improve Agricultural and Rural Statistics (GSARS)**.
7. Strategic implications for a Deputy Director.
"""),

        md(r"""
## 1. Why microdata

Country-level aggregates (FAOSTAT) can tell you **average yields**, **total imports**, **aggregate emissions**. They cannot tell you:

- How productivity varies **across farm sizes** — are small farms closing the yield gap with large farms?
- How **women farmers' incomes** compare to men's on the same land.
- What share of farmers **use sustainable practices** (no-till, cover crops, IPM, efficient irrigation)?
- How **climate shocks** differentially affect households with different asset bases.
- Who **benefits from input subsidies** and who is excluded.

These are the questions that drive modern agricultural and rural policy. Aggregate statistics don't answer them; **integrated household and farm surveys** do.

Several SDG 2 sub-indicators are intrinsically microdata-based:

- **SDG 2.3.1** — Volume of production per labour unit among small-scale food producers.
- **SDG 2.3.2** — Average income of small-scale food producers.
- **SDG 2.4.1** — Proportion of agricultural area under productive and sustainable agriculture.
- **SDG 5.a.1** — Women's ownership/rights over agricultural land (sex-disaggregated).

Without routine, comparable surveys in member countries, these indicators cannot be produced.
"""),

        md(r"""
## 2. The 50x2030 Initiative

**50x2030 is FAO's flagship capacity-development programme on agricultural and rural statistics**, launched in 2019. It is run in partnership with the **World Bank** and **IFAD**, funded by a donor coalition. Its target is explicit: **close the agricultural data gap in 50 low- and lower-middle-income countries by 2030**.

### Structure

The initiative has three technical components:

1. **Survey Programme**
   - Support to countries in designing and implementing integrated agricultural and rural surveys.
   - Core instrument: **AGRIS** (below).
   - Country cycles: every 2–3 years per country, with modules on rotation.

2. **Data Use**
   - Training and support for analysis of survey outputs.
   - Integration of microdata into national planning and monitoring.
   - Deposition of anonymized microdata in national and international catalogues (e.g., World Bank Microdata Library, FAO FAM-LIB).

3. **Methodology Programme**
   - Research and innovation on survey methods, adaptations, integration with administrative and remote-sensing data.
   - Coordinated with the World Bank LSMS programme.

### Donors

The initiative's donor coalition has historically included:

- **Bill & Melinda Gates Foundation** (major funder)
- **USAID**
- **European Commission**
- **BMZ** (Germany's development ministry)
- **IFAD** (implementing partner + donor)
- **FCDO** (UK Foreign, Commonwealth & Development Office)
- Individual country contributions

For a Deputy Director this matters because **50x2030 is one of the largest extra-budgetary programmes in ESS's portfolio**. Managing donor relationships, reporting on delivery, and negotiating renewals are core duties.

### Country coverage

Phased rollout: initial countries in 2020–2021 included Ethiopia, Nigeria, Tanzania, Cambodia, Malawi, Armenia, Georgia, and others. Target is 50 countries by 2030.

### Governance
- **Consortium Secretariat** hosted by the World Bank.
- **FAO lead** on the Survey Programme and core methodology work (AGRIS).
- **IFAD focus** on data-use component and rural-specific analytics.
- Oversight Committee includes donors and implementing partners.
"""),

        md(r"""
## 3. AGRIS — the Agricultural Integrated Survey

**AGRIS** is FAO's internationally recommended methodology for integrated farm-level surveys. Developed under the Global Strategy to Improve Agricultural and Rural Statistics (GSARS) and operationalized in 50x2030 implementations.

### Modular architecture

AGRIS consists of a **Core module** plus **rotating thematic modules**:

| Module | Content | Periodicity |
|---|---|---|
| **Core Agricultural Module** | Holder demographics, parcels, crops, livestock numbers, basic labour | Every cycle (annual) |
| **Economic Module** | Revenues, expenses, credit, subsidies, product destination | Rotating (every 2–3 yr) |
| **Labour Module** | Hired vs. family labour, time use, working conditions | Rotating |
| **Machinery, Equipment & Assets Module** | Capital stock, mechanization | Rotating |
| **Production Methods & Environment Module** | Fertilizer, irrigation, sustainable practices, climate adaptation | Rotating |

The Core module is run every cycle; the thematic modules rotate. Over a three-year cycle all modules are executed at least once.

### Implementation

- **CAPI** (Computer-Assisted Personal Interview) using CSPro or SurveySolutions.
- **Sampling** based on agricultural census sampling frames (hence the complementarity with the **World Census of Agriculture**, NB 09).
- **Holder-level unit** — the agricultural holder (individual, household, or enterprise) is the statistical unit.
- **Multi-visit design** — some modules require seasonal re-visits (e.g., to measure actual crop harvests rather than farmer recall).

### Why AGRIS over prior survey standards

Earlier international standards (e.g., the World Programme for the Census of Agriculture + ad hoc surveys) didn't provide a consistent **annual** farm-level data stream. Household surveys (LSMS) cover households, not farms. AGRIS was designed to produce comparable, annual-to-triennial, farm-level data that specifically serves SDG 2.3 and 2.4 reporting.
"""),

        md(r"""
## 4. RuLIS — the Rural Livelihoods Information System

**RuLIS** is a parallel initiative — run jointly by FAO and the World Bank — that **harmonizes existing nationally representative household surveys** to produce comparable rural-livelihoods indicators.

Key differences from AGRIS:

| Feature | AGRIS | RuLIS |
|---|---|---|
| Unit | Agricultural holder | Household |
| Frame | Agricultural census frame | General household frame (LSMS, HIES) |
| Data source | New primary data collection | Reharmonization of existing surveys |
| Output | Farm-level indicators | Rural household indicators |
| Policy focus | Productivity, sustainability | Livelihoods, poverty, diversification |

RuLIS produces indicators on:
- Rural income sources (farm, off-farm, remittances)
- Rural poverty rates
- Food security
- Labour allocation
- Access to markets

RuLIS indicators feed SOFA, SOFI, and country-level poverty/vulnerability analyses. RuLIS is operationally lighter than AGRIS (no primary data collection) but depends on the existence and quality of source household surveys.

### Access

RuLIS microdata harmonization products are published through FAO's **microdata library**, with metadata following the **DDI (Data Documentation Initiative)** standard.
"""),

        md(r"""
## 5. How microdata feed SDG 2.3 and 2.4

### SDG 2.3.1 — Production per labour unit

Definition: volume of production per labour day worked by small-scale food producers.

Inputs required:
- Farm-level **production volume** (crop + livestock), at farm-gate prices converted to constant international dollars.
- Farm-level **labour input** in labour days.
- Identification of "small-scale food producers" per an FAO threshold (combining holding size and revenue).

Only a properly instrumented farm-level survey yields this — AGRIS is the primary data source.

### SDG 2.3.2 — Average income of small-scale producers

Agricultural income = gross value of production − costs of inputs + subsidies. Requires the AGRIS Economic Module.

### SDG 2.4.1 — Sustainable agriculture

Defined as the proportion of agricultural area under farms that meet thresholds on:
- Productivity
- Economic viability
- Air / soil / water / biodiversity health
- Decent work
- Food security
- Land tenure security

The indicator is survey-based, constructed from an AGRIS Production Methods & Environment module combined with Economic and Core modules. **This is one of the most methodologically elaborate SDG indicators FAO custodians**, and one of the most capacity-heavy to produce.

### What this implies for the Deputy

Delivering SDG 2.3 and 2.4 globally requires **both** (i) continued investment in 50x2030 country coverage and (ii) methodological support for countries to actually produce these composite indicators from their microdata. The stream's capacity development teams live at this intersection.
"""),

        md(r"""
## 6. GSARS — the Global Strategy

The **Global Strategy to Improve Agricultural and Rural Statistics (GSARS)** was endorsed by the UN Statistical Commission in 2010. It set the framework for modernization of agricultural statistics globally, and spawned:

- **AGRIS methodology**
- **Rural Households methodology** (feeding RuLIS)
- **Master Sampling Frames** guidelines
- **Cost-of-Production** methodology
- **Crop-cutting and production estimation** methodology
- **Integration with Remote Sensing and Geospatial Information** methodology

GSARS as a funded programme tapered in the late 2010s, with its technical outputs institutionalized into the 50x2030 structure. Many of the GSARS technical handbooks remain current references — a Deputy should know the portfolio.

### Reference

GSARS handbooks are available on the FAO ESS site under "Methodological documents and publications."
"""),

        md(r"""
## 7. The microdata lifecycle from a Deputy's point of view

A typical microdata engagement sequence — repeated across dozens of countries — looks like:

1. **Country request** (or FAO prioritization) for support.
2. **Scoping mission** — team from ESS Capacity Development plus domain expertise.
3. **Survey design** — master sampling frame, questionnaire adaptation, CAPI development.
4. **Fieldwork support** — training, piloting, supervisory structure.
5. **Data processing** — quality checks, weighting, imputation of item non-response.
6. **Indicator computation** — SDG 2.3 / 2.4 estimates, country-specific indicators.
7. **Dissemination** — national report, microdata deposition, public-use files.
8. **Capacity reinforcement** — knowledge transfer so the country can run the next cycle with less FAO support.

Typical per-country cost: **USD 1–3 million** over the survey cycle, depending on country size and existing capacity. Most funded via extra-budgetary resources through 50x2030 or bilateral donor agreements.
"""),

        code(r"""
# Illustrative: show what an AGRIS-derived indicator looks like conceptually.
# (We're not pulling real microdata — it's held in country microdata libraries,
# not in FAOSTAT aggregates.)
import pandas as pd

illustrative = pd.DataFrame({
    "farm_size_quintile": ["Q1 (smallest)", "Q2", "Q3", "Q4", "Q5 (largest)"],
    "avg_production_kg_per_ha": [1350, 1820, 2410, 3150, 3980],
    "avg_labour_days_per_ha":   [105,  92,   81,   72,   63],
    "implied_productivity_kg_per_labour_day": [13, 20, 30, 44, 63],
})
print("Illustrative farm-size productivity profile (synthetic):")
print(illustrative.to_string(index=False))
print("\n'Small-scale producer' threshold would be defined by FAO methodology"
      "\n(combination of holding size and revenue percentile).")
"""),

        md(r"""
## 8. Strategic implications — what the Deputy actually thinks about

From a Deputy's perspective, the microdata portfolio presents several concrete tensions:

- **Depth vs. breadth** — few countries with excellent data, or many countries with minimum viable data? 50x2030's 50-country target leans breadth; donors often want deeper country-specific impact stories (depth).
- **FAO direct implementation vs. partner-led** — FAO's comparative advantage in some countries is survey methodology; in others it's more efficient to rely on the World Bank (LSMS) or regional bodies.
- **Open microdata vs. national sovereignty** — microdata deposition policies vary. Some countries won't release public-use files. FAO has to negotiate per-country.
- **Integration with administrative data** — modern ambition is to reduce survey burden by linking to administrative records. This is methodology-intensive and data-policy-intensive (privacy, consent).
- **Sustainability** — can a country run AGRIS independently after FAO support ends? Usually requires a decade of sustained engagement.

A Deputy who can articulate positions on each of these is well-prepared for a hiring panel.
"""),

        md(r"""
---

### What you can now do

- Describe 50x2030's structure, donors, and scale.
- Articulate AGRIS's modular architecture and its relationship to SDG 2.3/2.4.
- Distinguish AGRIS from RuLIS from general LSMS.
- Reason about microdata-programme tradeoffs as a manager.

NB 09 completes the capacity-development picture: the World Census of Agriculture 2020 round and country statistical capacity overall.
"""),
    ]
    return write_notebook("08_microdata_50x2030_and_agris.ipynb", cells)


if __name__ == "__main__":
    print(build())
