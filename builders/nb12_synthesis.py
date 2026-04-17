"""Notebook 12 — Synthesis: SDG map, flagships, donor landscape, strategic priorities."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 12 · Synthesis — SDG Map, Flagships, Donor Landscape, and a Deputy's First 100 Days

The final notebook pulls everything into a synthesis tailored to the role. It walks through:

1. The **complete SDG picture** — all 21 FAO-custodian indicators mapped to production teams and data products.
2. **Flagship publications** — how ESS outputs flow into them and what a Deputy protects.
3. The **donor landscape** — who funds which parts of ESS's extra-budgetary portfolio and the relationship texture.
4. A set of **strategic priorities** a newly-arrived Deputy would realistically work on in their first 100 days and beyond.
5. **Discussion prompts** — the kinds of panel questions this series prepares you for.

This is the notebook to skim the day before an interview.
"""),

        md(r"""
## 1. The complete SDG-to-team map

Below: every FAO-custodian SDG indicator, the ESS (or adjacent) team that leads it, the primary data source, and the flagship publication where it typically surfaces.
"""),

        code(r"""
import pandas as pd
rows = [
    ("2.1.1", "Prevalence of Undernourishment", "ESS Food Security team",
     "FBS (FAOSTAT) + survey CV + MDER model", "SOFI"),
    ("2.1.2", "FIES — moderate or severe food insecurity", "ESS Food Security team",
     "Gallup World Poll FIES module + national surveys", "SOFI"),
    ("2.3.1", "Production per labour unit (small-scale)", "ESS Capacity Dev + methodology",
     "AGRIS microdata", "SDG report"),
    ("2.3.2", "Average income (small-scale)", "ESS Capacity Dev + methodology",
     "AGRIS microdata", "SDG report"),
    ("2.4.1", "Sustainable agriculture", "ESS methodology lead",
     "AGRIS PMEM module microdata", "SOFA, SDG report"),
    ("2.5.1.a","Plant genetic resources", "CGRFA Secretariat with ESS QA",
     "WIEWS, CGIAR genebank data", "State of Biodiversity"),
    ("2.5.1.b","Animal genetic resources", "CGRFA Secretariat with ESS QA",
     "DAD-IS cryoconservation data", "State of Biodiversity"),
    ("2.5.2", "Local breeds at risk", "CGRFA Secretariat with ESS QA",
     "DAD-IS population data", "State of Biodiversity"),
    ("2.a.1", "Agriculture Orientation Index", "ESS (Investment team)",
     "National budgets + FAOSTAT QV", "SDG report, SOFA"),
    ("2.c.1", "Food price anomalies", "ESS Prices + GIEWS",
     "CPI-food series (FAOSTAT CP)", "SOFI, GIEWS FPMA"),
    ("5.a.1", "Women's land ownership", "ESS + Gender unit",
     "Sex-disaggregated farm surveys (AGRIS)", "SDG report"),
    ("5.a.2", "Land rights legal framework", "ESS + Legal Office",
     "Legal review instrument", "SDG report"),
    ("6.4.1", "Water-use efficiency", "ESS custody + NSL data",
     "AQUASTAT + national accounts", "SDG 6 Synthesis"),
    ("6.4.2", "Water stress", "ESS custody + NSL data",
     "AQUASTAT resources + withdrawals", "SDG 6 Synthesis"),
    ("12.3.1a","Food Loss Index", "ESS (FBS team) + methodology",
     "SUA losses + country studies", "SOFA, SDG report"),
    ("14.4.1", "Fish stocks sustainable", "NFI with ESS QA",
     "Stock assessments, FAO Fisheries", "SOFIA"),
    ("14.6.1", "IUU fishing progress", "NFI with ESS QA",
     "Instrument compliance tracking", "SOFIA"),
    ("14.7.1", "Sustainable fisheries % GDP", "NFI with ESS QA",
     "National accounts + fisheries GVA", "SOFIA"),
    ("14.b.1", "Small-scale fisheries frame", "NFI with ESS QA",
     "Policy instrument questionnaire", "SOFIA"),
    ("15.1.1", "Forest area / land area", "NFO (FRA) with ESS QA",
     "FRA + FAOSTAT RL", "SOFO"),
    ("15.2.1", "Sustainable forest management", "NFO with ESS QA",
     "FRA composite indicators", "SOFO"),
    ("15.4.2", "Mountain Green Cover Index", "ESS custody",
     "Land cover (FAOSTAT LC/GLC-SHARE)", "SDG report"),
]
df = pd.DataFrame(rows, columns=["Indicator","Short","Lead team","Primary data","Flagship"])
print(df.to_string(index=False))
"""),

        md(r"""
**Observations a Deputy might carry into a panel:**

- **Ten SDG indicators sit inside FAOSTAT's own portfolio** (2.1, 2.3, 2.4, 2.a, 2.c, 5.a partial, 6.4, 12.3, 15.4.2). These are the indicators the Data Generation Deputy has most direct methodological and delivery responsibility for.
- **Fisheries indicators (14.x)** are technically under NFI but rely on ESS statistical QA — friction points arise around methodology.
- **Forestry indicators (15.1, 15.2)** similarly straddle NFO and ESS.
- **Biodiversity (2.5)** sits with CGRFA secretariat — a small team relative to the indicator importance, and a candidate for XB investment.
"""),

        md(r"""
## 2. The flagship publications — the data-to-narrative pipeline

An incoming Deputy should map each flagship publication to:
- What data backbones it needs from ESS.
- What the release cycle looks like.
- What role the Deputy plays in data sign-off and drafting.

### SOFI — *The State of Food Security and Nutrition in the World*

- **Co-publishers**: FAO, IFAD, UNICEF, WFP, WHO.
- **ESS role**: leads food-security data chapters; custodian of PoU, FIES, CoAHD.
- **Data backbone**: FBS → DES → PoU; Gallup World Poll FIES; ICP + PIP CoAHD; population (UN WPP).
- **Release cycle**: annual, typically July.
- **Deputy's role**: protects methodological integrity, signs off country PoU figures, handles country disputes.

### SOFA — *The State of Food and Agriculture*

- **Publisher**: FAO (lead: ESA — Agrifood Economics).
- **ESS role**: data backbone + QA; thematic content sometimes ESS-authored.
- **Data backbone**: FAOSTAT + AQUASTAT + ClimateChange domain + microdata.
- **Release cycle**: annual, typically autumn.
- **Thematic focus**: rotates annually (2024 focused on hidden costs; previous years: women in agriculture, innovation, water, etc.).

### SOFO — *The State of the World's Forests*

- **Publisher**: FAO (NFO lead).
- **ESS role**: QA on FRA statistics.
- **Release cycle**: biennial.

### SOFIA — *The State of World Fisheries and Aquaculture*

- **Publisher**: FAO (NFI lead).
- **ESS role**: QA on fisheries statistics.
- **Release cycle**: biennial.

### SOCO — *The State of Agricultural Commodity Markets*

- **Publisher**: FAO (EST lead).
- **ESS role**: Production, Trade, Price data.
- **Release cycle**: every 2-3 years.

### SOLAW — *The State of the World's Land and Water Resources for Food and Agriculture*

- **Publisher**: FAO (NSL lead).
- **ESS role**: AQUASTAT + land use QA.
- **Release cycle**: approximately decennial.

### FAO Statistical Yearbook

- **Publisher**: FAO (ESS lead).
- **ESS role**: ESS-authored synthesis of FAO's data portfolio.
- **Release cycle**: annual.

Knowing the cycle and the Deputy's touchpoint for each is a baseline for the role.
"""),

        md(r"""
## 3. The donor landscape

Extra-budgetary resources (XB) fund a large share of ESS's capacity development and methodology work. The Deputy's resource mobilization role requires fluency with the following donor relationships.

### Major current/recent donors to ESS-adjacent programmes

| Donor | Priority interests in agricultural statistics |
|---|---|
| **Bill & Melinda Gates Foundation (BMGF)** | 50x2030 (core donor), FIES, food-security measurement, dietary data |
| **USAID (United States)** | 50x2030, food security, resilience measurement, GIEWS continuation |
| **European Commission / DG INTPA** | Global Strategy → 50x2030, African and LDC statistical systems |
| **BMZ (Germany) / GIZ** | Food security, agricultural market information, SDG monitoring |
| **FCDO (United Kingdom)** | Food security analytics, AGRIS, country-level support |
| **SDC (Switzerland)** | Climate-smart agriculture indicators, country-level engagement |
| **AFD (France)** | Francophone Africa, food security, climate |
| **Italy, Japan** | FAO trust funds, regional programmes |
| **World Bank (as donor-partner)** | 50x2030 Secretariat, LSMS synergy |
| **IFAD** | Rural livelihoods, RuLIS |
| **Green Climate Fund / Adaptation Fund** | Emissions data, climate indicators |
| **Regional development banks (AfDB, AsDB, IDB)** | Regional data and capacity |

### Business Development Office (OCB)

FAO's Business Development Office supports all divisions in resource mobilization. The ESS Deputy works with OCB to:
- Align proposals with donor interest.
- Manage donor communications.
- Report delivery.

### Donor-relationship texture

- **Trust-fund partnerships** are multi-year commitments — the Deputy negotiates renewals ~every 3–5 years.
- **Specific project funding** is shorter cycle but more numerous.
- **Joint proposals** with IFAD and WB are common and complex to coordinate.
- **Regional / bilateral donors** require customized narratives per country portfolio.

### Reporting and accountability

Donors expect clear deliverables, mid-term reviews, evaluation reports. The Deputy ensures team leaders maintain delivery discipline — missed deliverables hurt future funding.
"""),

        md(r"""
## 4. First 100 days — priorities a Deputy would plausibly set

Not all of these are immediate, but a plausible prioritization:

### Days 1–30 — learning and listening

- Meet every team leader (data generation + capacity development) one-on-one.
- Review the current biennial workplan and delivery dashboard.
- Read the most recent FAO-CSCA country assessments for priority countries.
- Meet the other Deputy Director (Data and Statistical Governance) to align the coordination agenda.
- Meet with OCB on current XB pipeline and pending proposals.
- Attend at least one working session of a data-generation team to see SWS workflows in action.
- Read the last 3 SOFI, SOFA, and Statistical Yearbook editions critically.

### Days 31–60 — issue triage

- Identify 3–5 methodology items where the Division has unresolved questions (e.g., emissions methodology debates, ML imputation adoption, sub-national disaggregation).
- Identify 3–5 capacity-development items at risk (e.g., a major 50x2030 country behind schedule; a donor renewal pending; a specific country statistical system in decline).
- Review SDG indicator dashboard — any FAO-custodian indicator where coverage is slipping?
- Review the release calendar — are any upcoming releases at risk?
- Assess the strongest donor-relationship assets and the weakest.

### Days 61–100 — first strategic moves

- Propose (with Director) the top 2–3 methodology priorities for the biennium.
- Establish a quarterly review cadence with team leaders.
- Identify 1–2 XB opportunities to pursue with OCB.
- Represent the Division at one external forum (UN Statistical Commission side event, a regional statistical body) to establish presence.
- Write a first strategic memo to the Director assessing the stream's current state and proposed direction.

### Recurring rhythms

- Weekly with team leaders.
- Weekly with Director + other Deputy.
- Monthly with OCB.
- Quarterly delivery reviews.
- Quarterly to semi-annual donor check-ins.
- Annual biennial-plan refresh.
"""),

        md(r"""
## 5. Discussion prompts — the kinds of panel questions this series prepares you for

If you're preparing for an interview, the following categories of questions are likely. For each, draft a concise answer (1–2 minutes spoken).

### Technical / methodological
- How is PoU computed and what drives its inter-annual variation?
- What's the difference between FBS and SUA, and why does FBS 2014-onwards differ from the historical series?
- How does FAO handle missing country-year observations, and what are the risks of imputation?
- Where do your remote-sensing and satellite-derived inputs enter FAOSTAT methodology?
- How does FAO reconcile its agrifood emissions with country UNFCCC submissions?

### Strategic / managerial
- What would be your top 3 priorities in the first 100 days?
- How do you balance deep support to a few countries with broader support to many?
- How do you manage a team split across data production and technical assistance with different skill profiles?
- How would you handle a high-profile country dispute over a published PoU figure?
- How do you approach resource mobilization in a competitive donor environment?

### Partnership / coordination
- How does the Data Generation Deputy coordinate with the Governance Deputy?
- How does ESS work with the Markets and Trade Division (EST) on GIEWS/AMIS?
- How does FAO's statistical work relate to the UN Statistical Commission and the IAEG-SDGs?
- What's the relationship between FAO and the World Bank LSMS/50x2030?

### Policy / vision
- How do you see the role of official statistics evolving given big data and AI?
- What is FAO's comparative advantage in statistics vs. other international organizations?
- How should FAO position itself on data sovereignty debates with Member States?
- What's the role of flagship reports in the current climate of data abundance?
"""),

        md(r"""
## 6. Parting notes — what to actually read beyond these notebooks

Before an interview, make sure you've read or skimmed:

1. **FAO Strategic Framework 2022–2031** and the current Programme of Work and Budget (PWB).
2. **ESS biennial workplan** — typically posted on the Division's internal and sometimes external pages.
3. **Latest SOFI and SOFA** — cover-to-cover for SOFI, at least the data annex for SOFA.
4. **FAOSTAT Statistical Quality Assurance Framework** (SQAF).
5. **Wanner et al. 2014** on PoU refinement; **Cafiero et al. 2018** on FIES.
6. **Tubiello et al. 2022** on agrifood systems emissions.
7. **50x2030 annual report** (most recent).
8. **WCA 2020 Volume 1** at least the introduction and core items list.
9. **Recent IAEG-SDG reports** on FAO-custodian indicator progress.
10. **Any UNSC session documents** where FAO has presented in the past 2 years.

Talk to people who have worked at ESS or UN statistical offices if possible — operational texture isn't in documents.
"""),

        md(r"""
## 7. Closing thought

The position description emphasizes three things that this series tried to prepare you for:

- **Technical leadership** — you need to be credible on methodology across the portfolio.
- **Managerial strength** — leading a large stream with data production + capacity development teams.
- **External visibility and resource mobilization** — donor relationships and FAO's voice in the international statistical system.

The ESS Director is the **Chief Statistician of FAO**. The Deputy Director (Data Generation and Capacity Development) is the Chief Statistician's operating arm for the production and capacity sides of the work — the person who ensures FAOSTAT is delivered, methodology is sound, and Member countries are supported. The portfolio is **large, technically demanding, politically visible, and strategically consequential**.

Good luck.
"""),
    ]
    return write_notebook("12_sdg_synthesis_and_deputy_perspective.ipynb", cells)


if __name__ == "__main__":
    print(build())
