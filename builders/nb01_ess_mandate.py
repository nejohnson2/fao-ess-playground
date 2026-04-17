"""Notebook 01 — ESS mandate, structure, and the Deputy Director role."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 01 · The FAO Statistics Division (ESS) — Mandate, Structure, and the Deputy Director Role

This notebook is the map for everything that follows. Before we touch a dataset, we need to know:

1. **Where ESS sits inside FAO** and why its work matters institutionally.
2. **What ESS is organizationally responsible for** — data production, methodology, capacity development, coordination, dissemination.
3. **Who the Director and the two Deputy Directors report to and coordinate with**, and where the Data Generation and Capacity Development Deputy fits.
4. **FAO's role in the international statistical system** — SDG custodianship, flagship publications, and the UN statistical community.
5. **The levers available to the Deputy Director** — regular-programme budget, extra-budgetary resources, partnerships, the biennial workplan.

Every later notebook will reference this structure. When we discuss the methodology behind SDG 2.1.1 (Prevalence of Undernourishment), the team inside ESS that owns it, and the flagship (*The State of Food Security and Nutrition in the World*) where it's published are all attributes defined here.
"""),

        md(r"""
## 1. FAO's strategic framework

FAO operates under a ten-year **Strategic Framework (2022–2031)** that organizes all Organizational activity around the **"Four Betters"**:

- **Better Production** — more efficient, inclusive, resilient, sustainable agrifood systems
- **Better Nutrition** — ending hunger, food insecurity, and all forms of malnutrition
- **Better Environment** — protecting, restoring, and sustainably using natural resources
- **Better Life** — inclusive economic growth, reduced inequalities, leaving no one behind

The Strategic Framework is operationalized through **20 Programme Priority Areas (PPAs)**. Each PPA has indicators that the Organization tracks. **A large share of those indicators are produced, methodologically owned, or quality-assured by ESS.** The Statistics Division is therefore both (i) a line producer of corporate data products (FAOSTAT etc.) and (ii) the internal authority on how FAO measures its own results.

Two consequences flow from this, both relevant to the Deputy Director role:

1. **Data generation is not a back-office function** — it feeds the Director-General's annual reporting to Member States, flagship reports, and the Organization's case for replenishment/funding.
2. **Methodological authority travels upward** — when a PPA indicator is contested by a Member State, the Chief Statistician (who is the ESS Director) is the final internal arbiter.
"""),

        md(r"""
## 2. ESS inside FAO

FAO's headquarters technical work is organized into **streams** under Deputy Directors-General. ESS sits in the **Economic and Social Development stream**, alongside other technical divisions focused on economics, markets, food systems, and nutrition. The Division is led by a **Director (D-2)** who holds the concurrent title of **Chief Statistician of FAO**.

That dual title is consequential. As Chief Statistician, the ESS Director owns:

- Corporate data quality — across *all* FAO data, not just data produced inside ESS.
- The **FAO Statistical Quality Assurance Framework (SQAF)**, based on the UN National QAF template.
- Representation of FAO in the UN statistical community — the **UN Statistical Commission**, the **Committee on the Coordination of Statistical Activities (CCSA)**, the **Inter-Agency and Expert Group on SDG Indicators (IAEG-SDGs)**, and others.
- Chairmanship of FAO's internal **Data Coordination Group** — the body that coordinates data production and standards across the many FAO divisions that hold data (Land & Water, Forestry, Fisheries, Plant Production and Protection, Markets and Trade, and so on).
"""),

        md(r"""
## 3. The two streams of work inside ESS

Per the Division's current structure, ESS is organized into two streams, each led by a Deputy Director (D-1):

### Stream A — Data Generation and Capacity Development (this is the role you are preparing for)

Responsible for:
- **Production of statistics** — FAOSTAT domains (Production, Trade, Food Balance Sheets, Food Security, Prices, Inputs, Emissions, Forestry, Population, Employment, Investment, Macroeconomic, Land Use, etc.), plus related platforms.
- **Methodological development** — improving how indicators are produced, introducing innovative methods and data sources (geospatial, remote sensing, administrative data, survey integration).
- **Statistical capacity development in Member countries** — funded through FAO's regular programme and extra-budgetary resources, often delivered through partnerships like the **50x2030 Initiative** or the **Global Strategy to Improve Agricultural and Rural Statistics (GSARS)**.

### Stream B — Data and Statistical Governance

Responsible for:
- Coordination of FAO's data and statistical system (across divisions).
- Quality assurance of all FAO-produced data.
- Modernization/innovation of corporate data and statistical processes (dissemination platforms, data engineering).
- Corporate dissemination.
- Interface with the broader international statistical community on governance matters.

### Why the split matters

The two streams are **complementary but distinct**. Stream A is the "production factory" and the "technical-assistance arm." Stream B is the "architect and quality auditor." Many issues require both — e.g., a new imputation method for crop production (Stream A methodology) also affects dissemination metadata and QA (Stream B). The two Deputies must coordinate daily and cover for each other in the Director's absence (the JD explicitly notes this).
"""),

        md(r"""
## 4. The Deputy Director (Data Generation and Capacity Development): day-to-day functions

From the vacancy announcement (Post 0093548), the role centers on:

| Function | What it looks like in practice |
|---|---|
| **Day-to-day management of the stream** | Line management of team leaders, biennial workplan execution, budget oversight. |
| **Strategic/technical guidance to data generation teams** | Reviewing FAOSTAT domain releases, arbitrating methodological choices, signing off on dissemination. |
| **Methodology and innovation** | Championing new methods/data sources — machine learning, satellite data, survey-to-census integration, administrative data use. |
| **Capacity development strategy** | Regular + extra-budgetary-funded work, country prioritization, partnership coordination (World Bank, IFAD, BMGF, EU). |
| **Deputy to the Director** | Handling the Division in the Director's absence, in coordination with the other Deputy. |
| **Data Coordination Group (technical level)** | Representing the Division internally; consolidating data-generation-team inputs. |
| **Flagship publications** | Contributing to SOFI, SOFA, and technical notes; ensuring ESS inputs are timely and methodologically defensible. |
| **People management** | Recruitment, mentoring, performance management, inclusive team-building. |
| **External visibility** | Representing ESS at international fora; developing partnerships. |
| **Resource mobilization** | Negotiating with donors for extra-budgetary funding in priority areas. |

The role is simultaneously **managerial, technical, and diplomatic**. The technical share is non-trivial: the incumbent is expected to guide methodological debates across the Division's portfolio, which this notebook series is designed to equip you for.
"""),

        md(r"""
## 5. FAO's SDG custodianship (21 indicators)

FAO is the **UN custodian agency** for 21 SDG indicators across six goals. "Custodian" means FAO is responsible for the methodology, the global compilation, the reporting to the UN Statistical Division, and the technical assistance to countries for that indicator.

Here is the authoritative list as currently maintained by ESS:
"""),

        code(r"""
import pandas as pd

fao_sdg_indicators = [
    ("2.1.1", "Prevalence of Undernourishment (PoU)"),
    ("2.1.2", "Prevalence of moderate or severe food insecurity (FIES)"),
    ("2.3.1", "Volume of production per labour unit (small-scale food producers)"),
    ("2.3.2", "Average income of small-scale food producers"),
    ("2.4.1", "Proportion of agricultural area under productive and sustainable agriculture"),
    ("2.5.1.a", "Plant genetic resources for food and agriculture secured in conservation facilities"),
    ("2.5.1.b", "Animal genetic resources for food and agriculture secured in conservation facilities"),
    ("2.5.2",   "Proportion of local breeds classified as being at risk of extinction"),
    ("2.a.1",   "Agriculture orientation index for government expenditures"),
    ("2.c.1",   "Indicator of food price anomalies"),
    ("5.a.1",   "Proportion of people with ownership or rights over agricultural land (by sex)"),
    ("5.a.2",   "Countries where legal framework guarantees women's equal rights to land ownership/control"),
    ("6.4.1",   "Change in water-use efficiency over time"),
    ("6.4.2",   "Level of water stress"),
    ("12.3.1.a","Food Loss Index (shared with UNEP for 12.3.1.b Food Waste Index)"),
    ("14.4.1",  "Proportion of fish stocks within biologically sustainable levels"),
    ("14.6.1",  "Progress against illegal, unreported and unregulated fishing (IUU)"),
    ("14.7.1",  "Sustainable fisheries as % of GDP in SIDS, LDCs and all countries"),
    ("14.b.1",  "Progress in applying an access framework for small-scale fisheries"),
    ("15.1.1",  "Forest area as a proportion of total land area"),
    ("15.2.1",  "Progress towards sustainable forest management"),
    ("15.4.2",  "Mountain Green Cover Index"),
]

df_sdg = pd.DataFrame(fao_sdg_indicators, columns=["indicator", "short_name"])
print(f"Total FAO-custodian SDG indicators: {len(df_sdg)}")
df_sdg
"""),

        md(r"""
**Observations relevant to the Deputy Director:**

- **Fifteen of these 21 indicators are produced or co-produced by teams inside the Data Generation stream** (Food Security, Production, Emissions and Environment, Agri-Environmental, Food Prices). The exceptions (fisheries, forests) are led by the Fisheries Division (NFI) and the Forestry Division (NFO) respectively, but ESS provides methodological QA and serves as the statistical voice to IAEG-SDGs.
- **SDG 2.1.1 and 2.1.2** are the most politically visible — they drive the headline numbers in SOFI ("X million people were undernourished in year Y").
- **SDG 2.4.1** ("sustainable agriculture") was methodologically reworked by ESS and involves microdata collection in-country; it is a capacity-development-heavy indicator.
- **SDG 6.4.1 and 6.4.2** rely on **AQUASTAT** data (covered in NB 10), which is produced outside ESS (in the Land and Water Division, NSL) but under ESS statistical QA.
"""),

        md(r"""
## 6. Flagship publications and where ESS fits

FAO's flagship reports are its most visible public statistical products. Each one has a lead division but all of them require ESS inputs for the data backbone.

| Flagship | Full title | Lead | ESS role |
|---|---|---|---|
| **SOFI** | *The State of Food Security and Nutrition in the World* | ESN (Nutrition) + ESS, co-published with IFAD, UNICEF, WFP, WHO | **ESS owns PoU and FIES; ESS Food Security team is central author** |
| **SOFA** | *The State of Food and Agriculture* | ESA (Agrifood Economics) | ESS provides data backbone (FAOSTAT) and statistical QA |
| **SOFO** | *The State of the World's Forests* | NFO (Forestry) | ESS QA on forestry statistics |
| **SOFIA** | *The State of World Fisheries and Aquaculture* | NFI (Fisheries) | ESS QA on fisheries statistics |
| **SOCO** | *The State of Agricultural Commodity Markets* | EST (Markets and Trade) | ESS provides trade and price data |
| **SOLAW** | *The State of the World's Land and Water Resources* | NSL (Land and Water) | ESS QA on AQUASTAT |

For the incoming Deputy, **SOFI is the publication you will spend the most time on**. Its data annex is compiled from ESS Food Security team outputs, and annual revisions to PoU or FIES are politically consequential.
"""),

        md(r"""
## 7. FAO in the international statistical system

The Chief Statistician (ESS Director) — and by extension the Deputies — participate in several standing bodies. You should know these by name:

- **UN Statistical Commission (UNSC)** — the apex body of the global statistical system, meets annually in March at UN HQ New York. FAO reports on SDG indicators and methodological items under its custodianship.
- **Committee on the Coordination of Statistical Activities (CCSA)** — forum of UN agency chief statisticians. Sets common statistical standards across the UN system.
- **Inter-Agency and Expert Group on SDG Indicators (IAEG-SDGs)** — coordinates the global SDG indicator framework; tier classification, data flows, country reporting.
- **UN Committee of Experts on Big Data and Data Science for Official Statistics (UN-CEBD)** — where methods innovation (remote sensing, scanner data, mobile data) gets debated.
- **Committee on World Food Security (CFS)** — the foremost inclusive international/intergovernmental platform for food security. ESS is the secretariat's statistical interlocutor.
- **Conference of European Statisticians (CES) — Steering Group on Agricultural Statistics** — UN Economic Commission for Europe's forum; FAO is a standing member.
- **Wye City Group on Statistics on Rural Development and Agriculture Household Income** — a UNSC-mandated city group; FAO is active.

The Deputy Director (Data Generation) does not lead FAO delegations to most of these, but prepares the technical inputs, briefs, and position papers that the Director or the Chief Statistician will use.
"""),

        md(r"""
## 8. The Data Coordination Group (DCG) — internal coordination

FAO produces data in many divisions beyond ESS. The **Data Coordination Group**, chaired by the Chief Statistician, is the mechanism that keeps the corporate data system coherent. The Deputy Director (Data Generation) represents ESS at the **technical level** of the DCG per the JD.

Divisions/offices that sit on the DCG include (non-exhaustive):

- ESS — Statistics
- ESA — Agrifood Economics
- ESN — Food and Nutrition
- NFI — Fisheries and Aquaculture
- NFO — Forestry
- NSL — Land and Water
- NSP — Plant Production and Protection
- NSA — Animal Production and Health
- EST — Markets and Trade (GIEWS, AMIS)
- OCS — Climate Change, Biodiversity and Environment
- OCB — Business Development
- CIO — Digitalization and Informatics

Data quality, coherence, and dissemination standards are negotiated through this group. One of the Deputy's operating skills is **consolidating technical inputs from ESS teams and translating them into DCG-level decisions and workflow changes**.
"""),

        md(r"""
## 9. Resource mobilization — the Deputy's external financing role

FAO's **regular programme** (assessed contributions from Member States) funds the baseline ESS work. But statistical capacity development, survey programmes, and methodological innovation depend heavily on **extra-budgetary resources (XB)** — voluntary contributions from donors, usually project-tied.

Major current/recent donor partnerships for ESS-adjacent programmes:

| Programme / workstream | Principal donors |
|---|---|
| **50x2030 Initiative** (agricultural surveys in 50 countries) | Bill & Melinda Gates Foundation (BMGF), USAID, EU, BMZ (Germany), IFAD, FCDO (UK) |
| **AGRISurvey / AGRIS methodology** | BMGF, EU, FCDO, Italy |
| **Food Price monitoring and anomalies (2.c.1)** | EU, Gates, individual country donors |
| **Hand-in-Hand Initiative (cross-divisional, with ESS data inputs)** | Various bilateral and multilateral partners |
| **Global Strategy to Improve Agricultural and Rural Statistics** | World Bank Trust Fund, EU |
| **Agrifood Systems Emissions (methodology + country support)** | Green Climate Fund, bilateral climate finance |
| **SDG indicator capacity building** | EU, Norway, regional development banks |

The JD lists resource mobilization as an explicit responsibility. The Deputy is expected to (i) identify priority areas for XB funding, (ii) develop project proposals jointly with FAO's Business Development Office (OCB), (iii) negotiate with donors, and (iv) steward the relationship through delivery. This is a substantial share of the job, particularly for capacity development.
"""),

        md(r"""
## 10. The biennial workplan and performance monitoring

FAO's Programme of Work and Budget (PWB) is biennial — 2026–27 is the current cycle. Each division has a **biennial workplan** that ladders up to the PWB, and each workplan has tracked outputs (products delivered, events held, country missions completed, publications produced).

The Deputy Director is accountable for:

- **Setting stream-level objectives** aligned with the PWB.
- **Monitoring delivery** against the workplan — typically via quarterly reviews with team leaders.
- **Reallocating resources** within the stream when priorities shift (e.g., a country crisis triggers a GIEWS surge; a new donor commitment expands 50x2030 country coverage).
- **Reporting up** to the Director, and through the Director to the DDG and Director-General's office.

Concretely, the incumbent should expect to manage a stream with **roughly 80–120 staff across data generation and capacity development teams**, including P-level professionals, G-level general service, and significant consultant throughput tied to XB-funded projects. (The exact number fluctuates with project portfolio.)
"""),

        md(r"""
## 11. What the rest of this series covers

Now that we have the organizational map, the next 11 notebooks drill into the substance:

- **NB 02** — How you actually access FAOSTAT programmatically. Before diving into specific indicators, everyone should understand the API/bulk-download schema.
- **NB 03–06** — The four heaviest FAOSTAT domain families: Production & Trade, Food Balance Sheets, Food Security & Nutrition, Agrifood Systems Emissions. These are where a Deputy would most often be asked technical questions.
- **NB 07** — Cross-cutting methodology: imputation, QA, flags. This is the methodological core of the Division.
- **NB 08–09** — Capacity development: 50x2030, AGRIS, the World Census of Agriculture 2020 round. This is where a large share of the stream's staff and budget sits.
- **NB 10** — Environmental statistics and AQUASTAT (the SDG 6.4 indicators).
- **NB 11** — Geospatial, early warning, and market intelligence: Hand-in-Hand, GIEWS, AMIS.
- **NB 12** — SDG synthesis and a "first 100 days" strategic perspective — what a Deputy might realistically prioritize on arrival.

By NB 12 you should be able to hold a fluent technical conversation on any domain in the ESS portfolio and have a point of view on where methodology and capacity development should go next.
"""),

        md(r"""
---

### Notes for the reader

- Everything in this notebook is organizational context, not data. The next notebook gets to the data.
- If you're preparing for an interview, **read the ESS biennial workplan and the latest FAO PWB alongside this notebook** — the specific deliverables change cycle-to-cycle and your value-add in an interview is to be current.
- FAO publishes an annual *Statistical Yearbook* summarizing its cross-divisional data. Skim the latest edition; it is a good inventory of ESS's public outputs.
"""),
    ]

    return write_notebook("01_ess_mandate_and_structure.ipynb", cells)


if __name__ == "__main__":
    print(build())
