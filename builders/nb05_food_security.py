"""Notebook 05 — Food Security and Nutrition indicators."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 05 · Food Security and Nutrition — PoU, FIES, and the Cost of a Healthy Diet

Three of FAO's most publicly visible and politically consequential indicators live here:

- **SDG 2.1.1 — Prevalence of Undernourishment (PoU)** — the headline "hunger" statistic, published annually in SOFI.
- **SDG 2.1.2 — Prevalence of moderate or severe food insecurity (FIES)** — the experience-based indicator.
- **Cost and Affordability of a Healthy Diet (CoAHD)** — a newer indicator in SOFI.

This notebook covers how each is produced, the methodology's tradeoffs, the data sources, and the interpretation.
"""),

        md(r"""
## 1. SDG 2.1.1 — Prevalence of Undernourishment

### Concept

**PoU is the probability that a randomly selected person in a country has an habitual dietary energy consumption below what is required for an active and healthy life.** It is a model-based estimate at the national level — not directly observed from a survey.

### Formalism

PoU is computed as the probability that a random variable representing daily per-capita energy consumption ($X$) is less than a minimum energy requirement threshold ($\text{MDER}$):

$$
\text{PoU} = P(X < \text{MDER}) = \int_0^{\text{MDER}} f(x)\, dx
$$

FAO assumes $X$ is **log-normally distributed**:

$$
\ln X \sim \mathcal{N}(\mu, \sigma^2)
$$

The three parameters needed are:

| Parameter | What it is | Where it comes from |
|---|---|---|
| $\bar{X}$ (mean) | Mean dietary energy consumption per capita | **Dietary Energy Supply (DES) from the FBS**, adjusted for non-food uses not captured there, then divided by population. |
| $CV$ (coefficient of variation of consumption) | Inequality in consumption | Household survey data (HIES/LSMS/national food-consumption surveys) when available; otherwise estimated by a model using income inequality and nutritional surveys. |
| $\text{MDER}$ | Minimum dietary energy requirement | Anthropometric + activity-level model: based on country-specific population structure and height, using FAO/WHO/UNU 2001 energy requirements. |

The log-normal $\sigma$ is derived from $\bar{X}$ and $CV$: $\sigma = \sqrt{\ln(1 + CV^2)}$, and $\mu = \ln(\bar{X}) - \sigma^2/2$.

### Key methodological references

- Cafiero, C. (2014). *Advances in hunger measurement: Traditional FAO methods and recent innovations.* FAO ESS Working Paper 14-04.
- Wanner, N., Cafiero, C., Troubat, N., & Conforti, P. (2014). *Refinements to the FAO methodology for estimating the Prevalence of Undernourishment.* FAO ESS Working Paper 14-05.
- Cafiero, C., Viviani, S., Nord, M. (2018). Food security measurement in a global context: The Food Insecurity Experience Scale. *Measurement* 116.

### A reproduction
"""),

        code(r"""
import numpy as np
from scipy.stats import lognorm

def pou(mean_kcal_per_day: float, cv: float, mder: float) -> float:
    '''FAO parametric PoU: probability kcal consumption < MDER under lognormal assumption.'''
    sigma = np.sqrt(np.log(1 + cv**2))
    mu = np.log(mean_kcal_per_day) - sigma**2 / 2
    # lognorm.cdf with shape=sigma, scale=exp(mu) -> P(X <= mder)
    return float(lognorm.cdf(mder, s=sigma, scale=np.exp(mu)))

# Illustrative (not actual country figures — illustrative to show the mechanic):
examples = [
    ("High DES, low inequality",  mean := 3200, cv := 0.22, mder := 1850),
    ("High DES, higher inequality", 3200, 0.32, 1850),
    ("Modest DES, low inequality", 2500, 0.22, 1850),
    ("Modest DES, high inequality", 2500, 0.32, 1850),
    ("Low DES, high inequality",   2100, 0.32, 1850),
]

for label, mean, cv, mder in examples:
    print(f"{label:<35} mean={mean} CV={cv:.2f} MDER={mder} -> PoU = {pou(mean, cv, mder)*100:5.1f}%")
"""),

        md(r"""
Two observations that generalize:

1. **A country with higher mean DES is not automatically low-hunger** — inequality (CV) matters heavily. Two countries with DES=2500 but different CV can differ by 10+ pp in PoU.
2. **Small revisions in DES (e.g., from FBS back-revisions) translate directly into PoU revisions.** This is why FBS data-quality issues (NB 04) are food-security data-quality issues.

### Three-year averages

FAO publishes PoU as **three-year averages** (e.g., 2020–2022) rather than single-year figures. This reduces year-to-year noise from the log-normal estimation and aligns with the typical granularity of household consumption surveys. When citing, always state the three-year window.

### Country vs. global aggregates

FAO produces PoU for ~160 countries. For countries with very thin data (some SIDS, some conflict-affected), PoU is either not published or published with a wide confidence interval. Regional and global aggregates are weighted sums over reporting countries.
"""),

        md(r"""
## 2. SDG 2.1.2 — Food Insecurity Experience Scale (FIES)

### Concept

FIES measures **lived experience of food insecurity** through an 8-item survey module asked directly of individuals:

> During the last 12 months, was there a time when, because of lack of money or other resources:
> 1. You were worried you would not have enough food to eat?
> 2. You were unable to eat healthy and nutritious food?
> 3. You ate only a few kinds of foods?
> 4. You had to skip a meal?
> 5. You ate less than you thought you should?
> 6. Your household ran out of food?
> 7. You were hungry but did not eat?
> 8. You went without eating for a whole day?

Responses are binary (yes/no). The scale produces two thresholds:
- **Moderate food insecurity** — compromised in quality/quantity but not severe.
- **Severe food insecurity** — hunger-level deprivation.

### Statistical model — Rasch / Item Response Theory

FIES uses a **one-parameter Rasch IRT model**. Each respondent $r$ has a latent severity $\theta_r$; each item $i$ has a severity parameter $b_i$. The probability of affirming item $i$ is:

$$
P(\text{yes}_{ri}) = \frac{\exp(\theta_r - b_i)}{1 + \exp(\theta_r - b_i)}
$$

**Equating across countries**: the raw item severities differ by country (item $b_i$ in India's FIES scale is not directly comparable to India's item $b_i$). FAO uses a **reference scale** — the "global FIES reference scale" — derived from Gallup World Poll data, to which each country's scale is equated via the items that behave consistently across settings. This equating is the critical methodological step that makes FIES a globally comparable indicator.

### Data sources

- **Gallup World Poll** — since 2014, includes the FIES module. Provides annual comparable data for ~150 countries. This is the **primary source for SDG 2.1.2** in most cases.
- **National surveys** — some countries implement FIES in their official household surveys (Mexico, Brazil, US via USDA, others). When available and methodologically sound, the national figure replaces the Gallup-based figure.

### Why two indicators for SDG 2.1?

PoU and FIES measure *different things*:
- **PoU** is a statistical/nutritional measure (calories vs. requirement).
- **FIES** is an experiential/behavioral measure.

They **correlate strongly but not perfectly**, and capture different aspects of food insecurity. SOFI uses both. A Deputy should be comfortable explaining why both exist and why neither alone is sufficient.

### Standard FIES Python reference

FAO publishes the **`RM.weights`** R package for Rasch model fitting plus tools for FIES analysis; a Python port has been developed and distributed through the VoH (Voices of the Hungry) project team.
"""),

        md(r"""
## 3. Cost and Affordability of a Healthy Diet (CoAHD)

### Concept

The **Cost of a Healthy Diet (CoHD)** is the cost of the least-expensive locally available foods sufficient to meet a country's food-based dietary guidelines. It's expressed in:

- **Cost** (international USD/person/day)
- **Affordability** — share of a country's population that cannot afford CoHD

### Methodology

1. **Healthy diet basket** — defined per FAO/WHO guidelines: includes **6 food groups** (starchy staples, vegetables, fruits, animal-source foods, legumes/nuts/seeds, oils/fats) in recommended quantities.
2. **Food prices** — **World Bank's International Comparison Program (ICP)** detailed food prices. The cost of the cheapest item within each food group, in each country, is selected.
3. **Cost summing** — the least-expensive combo across groups meeting energy requirements becomes CoHD.
4. **Affordability** — compared to household food expenditure distributions derived from World Bank's PIP (Poverty and Inequality Platform).

Published jointly by **FAO, IFPRI, World Bank** under the **Food Prices for Nutrition** project.

### Time-series caveat

CoHD and affordability estimates depend on ICP price rounds (2017, 2021 rounds are the current reference). Interim years use CPI-food inflation to project prices; major revisions occur when a new ICP round releases.

### Why this matters to ESS
CoAHD is **the newest major food-security indicator** in SOFI. Its ownership and methodology are co-developed with World Bank and IFPRI, making it a partnership-heavy workstream — and therefore relevant to the Deputy Director's resource-mobilization responsibilities.
"""),

        md(r"""
## 4. The Food Security Indicators suite (FS / FSI)

Beyond the headline SDG 2.1 indicators, FAOSTAT's **FS** and **FSI** domains publish a wider suite of food-security-related indicators organized around the **four dimensions** of food security:

| Dimension | Example indicators |
|---|---|
| **Availability** | Average dietary energy supply adequacy; share of DES from staple cereals, roots, tubers |
| **Access** | Prevalence of undernourishment; prevalence of food insecurity (FIES); cost and affordability of a healthy diet |
| **Utilization** | Access to improved water and sanitation (from WHO/UNICEF JMP); dietary energy supply (protein share) |
| **Stability** | Per capita food production variability; per capita food supply variability; political stability index |

These are published on the FAOSTAT SDG dashboard and underpin SOFI's cross-dimension narrative.
"""),

        md(r"""
## 5. The SOFI production cycle

*The State of Food Security and Nutrition in the World* (SOFI) is co-produced by **FAO, IFAD, UNICEF, WFP, and WHO**, with the ESS Food Security team in the lead on the food-security chapters.

A typical annual cycle:

1. **Q4 previous year** — data cut-off for FBS, Gallup FIES, CoHD inputs.
2. **Q1 current year** — PoU/FIES/CoHD estimation complete; draft country- and region-level figures.
3. **Q2** — SOFI thematic chapter drafting; inter-agency review.
4. **July launch** — SOFI released (timing varies year to year).
5. **Post-launch** — country consultations on disputed figures; errata for any data revisions.

The Deputy Director is not the SOFI author but signs off on data quality and methodological issues in the data annex. Disputes from Member States are handled through the Director's office with methodological support from the Food Security team.
"""),

        md(r"""
## 6. Common misreadings

A Deputy should be ready to correct these common confusions in external communication:

- **"Hunger is rising"** — must always specify PoU or FIES, a three-year window, and compare to the same indicator historically.
- **"X million people go hungry every day"** — PoU × population gives the "number of undernourished", but this is an estimated count with substantial uncertainty, not a headcount of individuals.
- **PoU changes overnight** — changes are driven by FBS revisions, population revisions, or MDER updates; abrupt country changes almost always trace to back-revisions in upstream data.
- **FIES and PoU should agree** — they measure different things; their correlation is ~0.7, not 1.0.
"""),

        md(r"""
---

### What you can now do

- Reproduce PoU from DES, CV, and MDER.
- Explain the Rasch foundation of FIES and why equating matters.
- Describe CoAHD's data pipeline (ICP prices, Food Prices for Nutrition partnership).
- Handle the common misreadings.

NB 06 moves to another headline ESS product — agrifood-systems greenhouse gas emissions.
"""),
    ]
    return write_notebook("05_food_security_and_nutrition.ipynb", cells)


if __name__ == "__main__":
    print(build())
