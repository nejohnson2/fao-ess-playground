"""Notebook 07 — Methods, imputation, and quality assurance."""
from _helpers import md, code, write_notebook


def build():
    cells = [
        md(r"""
# 07 · Statistical Methods, Imputation, and Quality Assurance

This notebook shifts from domain-by-domain content to **how ESS actually makes data** — the methodological plumbing that sits across every FAOSTAT domain. For a Deputy Director of the Data Generation stream, this is arguably **the most operationally important notebook** in the set: it defines the common methodological infrastructure the stream maintains.

Topics:

1. The FAO Statistical Quality Assurance Framework (SQAF).
2. Data collection — questionnaires, administrative sources, international organizations.
3. Validation — internal and cross-source.
4. Imputation — the ensemble approach and why it was adopted.
5. Flagging — provenance and transparency.
6. Revision policy and how changes are communicated.
7. The Statistical Working System (SWS) as the operational platform.
"""),

        md(r"""
## 1. The FAO Statistical Quality Assurance Framework (SQAF)

FAO's SQAF, adopted formally around 2014 and revised since, is **the governance document that defines what "good statistics" means at FAO**. It is modeled on the **UN National QAF (UN NQAF) template** and structured around **quality dimensions**:

| Dimension | What it means |
|---|---|
| **Relevance** | Statistics meet the needs of users. |
| **Accuracy and reliability** | Statistics accurately and consistently portray reality. |
| **Timeliness and punctuality** | Statistics are disseminated in a timely and punctual manner. |
| **Accessibility and clarity** | Users can access and understand the data. |
| **Coherence and comparability** | Statistics are consistent over time, internally, and with other statistics. |
| **Methodological soundness** | Sound professional standards and methodology. |
| **Integrity** | Data produced objectively, with professional independence. |
| **Commitment to quality** | Commitment to quality systematized across the Organization. |
| **Sound methodology** | Methodology follows international standards and guidelines. |
| **Cost-effectiveness** | Statistics produced using resources judiciously. |
| **Confidentiality and security** | Respondent data protected. |

The SQAF is operationalised through:

- **Generic statistical processes** (following the **Generic Statistical Business Process Model, GSBPM**, adopted from UNECE).
- **Process-specific quality criteria** — per-domain criteria and checks.
- **Metadata** — every disseminated indicator has standardized methodology notes, including sources, methods, deviations, known limitations.
- **Self-assessment and peer review** — teams periodically self-assess and are externally peer-reviewed.

### GSBPM — the process lens

The Generic Statistical Business Process Model defines **eight phases** for a statistical process:

1. Specify needs
2. Design
3. Build
4. **Collect**
5. **Process**
6. **Analyse**
7. **Disseminate**
8. Evaluate

ESS data generation teams organize their work around these phases. The Deputy Director's strategic dashboard typically tracks delivery milestones per team per GSBPM phase.
"""),

        md(r"""
## 2. Data collection

FAO's statistical collection is heterogeneous:

### Country questionnaires
- **FAO/WB/Eurostat joint agricultural questionnaire** (AGRI-SUMUS-ESTAT harmonization) — annual, for crop and livestock production.
- **FAO food balance sheet questionnaire** — for detailed SUA inputs.
- **FAO food price questionnaire** (monthly and annual).
- **FAO land use questionnaire**.

### Administrative data
- Customs data (for trade; via Comtrade).
- Tax / fertilizer sales / pesticide sales.
- National budgets (for SDG 2.a.1).

### International sources
- UNSD (for population), Comtrade, World Bank ICP, OECD, Eurostat.
- USDA PS&D for commodity stocks.
- IMF for macro-economic indicators.

### Household surveys
- LSMS, RuLIS, 50x2030 AGRIS, national HIES (see NB 08).

### Remote sensing and geospatial
- For land cover, forest area, crop production pilots (see NB 11).

The Data Generation stream is responsible for the collection logistics. A major operational skill for the Deputy is **keeping response rates up** — which requires investment in country relationships, timely feedback to countries after submissions, and clear benefits for them (e.g., country reports, capacity-building links).
"""),

        md(r"""
## 3. Validation

### Internal validation
- **Range checks** — yields below reasonable minima, prices outside plausible bounds.
- **Consistency checks** — does area × yield ≈ production? Do import-export ratios imply stock changes consistent with reported stocks?
- **Year-on-year change checks** — discontinuities flagged for review.
- **Cross-element consistency** — e.g., livestock numbers and carcass weights both reported; does implied production match?

### Cross-source validation
- **Mirror trade** (NB 03) — reconciling exporter vs. importer reports.
- **Production vs. trade** — implied supply must be consistent with known utilization and prices.
- **FAO vs. country publication** — when country data differs from the FAO estimate, both are tracked; the team investigates and documents the choice.

### Validation in SWS
The Statistical Working System implements most of these checks as modular **R scripts or Python modules**. Teams define rules, run them against inbound data, produce validation reports, and escalate exceptions. The modular architecture means a validation rule added by one team can be adopted by others.
"""),

        md(r"""
## 4. Imputation — the ensemble approach

When country data are missing (no questionnaire return, no acceptable alternative source), FAO **imputes** rather than silently leaving gaps. Imputation is flagged `I`, preserving transparency.

### The legacy approach
Prior to ~2012, imputation was largely **linear interpolation** or **last-observation-carried-forward** with manual adjustments. This approach had well-known shortcomings:
- Didn't exploit covariates (neighboring countries, partner trade data, prices).
- Produced implausibly smooth series.
- Hard to evaluate.

### The ensemble approach

FAO adopted an **ensemble imputation method**, documented in:

- Kim, B., Tyner, A., Gennari, P., Dujardin, S., Sukharev, I. (2018). *An ensemble approach to imputation of FAO country-level statistics.* FAO ESS Working Paper.

The method combines predictions from multiple candidate models:

1. **Linear interpolation** between observed points.
2. **Loess smoothing**.
3. **ARIMA** forecasting.
4. **Regression models** exploiting covariates (e.g., neighbors' production, population, GDP, partner trade).
5. **Random forest / tree-ensemble models** in some applications.

Each candidate is weighted based on its out-of-sample performance on available observations. The final imputed value is a weighted combination, with an associated uncertainty estimate.

### Implementation
Implemented in SWS as a modular R package (`faoswsImputation` — open source on the SWS-Methodology GitHub organization). Individual domain teams configure which models to include and how to evaluate them.

### Governance
- Imputed values are **flagged `I`** in FAOSTAT.
- Imputation **never silently overrides country reports** — it only fills gaps.
- When a country later reports, the historical imputed value may be retained or overwritten following documented rules per domain.

### Demonstration — a simple ensemble illustration
"""),

        code(r"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

years = np.arange(2000, 2024)
true = 500 + 7*(years-2000) + 40*np.sin((years-2000)/3) + rng.normal(0, 10, size=len(years))
observed = true.copy()

# Simulate missingness: 2005, 2012, 2017-2018, 2022 are missing
missing_years = {2005, 2012, 2017, 2018, 2022}
for i, y in enumerate(years):
    if y in missing_years:
        observed[i] = np.nan

df = pd.DataFrame({"year": years, "observed": observed, "true": true})

# Candidate 1: linear interpolation
lin = df["observed"].interpolate(method="linear")

# Candidate 2: polynomial trend
from numpy.polynomial import Polynomial
mask = ~df["observed"].isna()
p = Polynomial.fit(df["year"][mask], df["observed"][mask], deg=2)
poly = p(df["year"])

# Candidate 3: rolling mean fill (cheap smoother)
smooth = df["observed"].rolling(window=5, min_periods=1, center=True).mean()
smooth = smooth.where(df["observed"].isna(), df["observed"])

# Weighted ensemble — equal weights for illustration
ensemble = (lin + poly + smooth) / 3

# Compare on missing years
print(pd.DataFrame({
    "year": df["year"][df["observed"].isna()].values,
    "true": df["true"][df["observed"].isna()].values,
    "linear": lin[df["observed"].isna()].round(1).values,
    "poly": np.round(poly[df['observed'].isna()], 1),
    "smooth": smooth[df["observed"].isna()].round(1).values,
    "ensemble": ensemble[df["observed"].isna()].round(1).values,
}).to_string(index=False))
"""),

        md(r"""
The actual FAO implementation is richer (cross-country covariates, model selection via cross-validation, per-domain priors), but the architectural idea is exactly this — **ensemble of simple learners beats any single approach on average, with honest uncertainty**.
"""),

        md(r"""
## 5. The flag system revisited

Cross-domain flag taxonomy (simplified):

| Flag | Meaning | Trust signal |
|---|---|---|
| `A` | Official | High — country reported through questionnaire |
| `Q` | Official data (questionnaire) | High |
| `X` | Figure from international organization | Medium — e.g., Eurostat, OECD, UNSD |
| `E` | Estimated value by FAO | Medium — FAO judgement based on multiple inputs |
| `I` | Imputed | Medium-low — model-based fill for missing |
| `T` | Unofficial | Low — provisional |
| `M` | Missing | N/A |
| `Bk` | Break in series | Watch-out — comparability caveat |
| `R` | Aggregate | Regional/income-group sum over heterogeneous flags |

**Deputy-level operational note**: every published indicator's documentation should state the flag distribution. When a flag distribution shifts (e.g., suddenly 40% of values are imputed where previously 15% were), that's a leading indicator of data-collection deterioration — possibly from a country's statistical system under stress — and deserves Deputy attention.
"""),

        md(r"""
## 6. Revision policy

Every domain has a **revision policy** documenting:
- How often the full series is revised (typically annually).
- Which years are "open" to revision (usually the last 5–10).
- What triggers an extraordinary revision (methodological change, major country submission, source change).
- How revisions are communicated (release notes, errata, notification to countries).

### Why this matters

FAOSTAT users — from researchers to commodity traders to Member State governments — build pipelines on top of FAO data. An unannounced methodological change that moves levels by 5% can break those pipelines. The revision policy is the contract with users.

The Deputy is the final sign-off for methodological changes that affect level comparability. For major revisions (e.g., a new FBS methodology), the path is: team proposal → methodology review → simulation of impact → external peer review → phased release → communication. This can be a multi-year process.
"""),

        md(r"""
## 7. The Statistical Working System (SWS)

SWS is **FAO's open-source R-based platform for statistical data processing**. Key facts:

- Built on R and Shiny, with PostgreSQL backend and RESTful APIs.
- Modular: teams author **modules** implementing specific steps (collection, validation, imputation, aggregation, dissemination).
- Code is open-source on GitHub under the **SWS-Methodology** organization.
- Every FAOSTAT dissemination run is executed through SWS, meaning **every number in FAOSTAT is produced by code that is, in principle, auditable**.

### Why it matters to the Deputy

- SWS is **how methodological governance is operationalised**. A change you approve must be implemented in an SWS module.
- **Technical debt in SWS** (aging modules, brittle dependencies) is a real issue — some modules date to 2015 and need modernization. The Deputy's role is to help prioritize that modernization alongside substantive new work.
- **Cross-team reuse** — imputation, validation libraries are shared across teams. Keeping that shared-infrastructure mindset strong is a managerial responsibility.
"""),

        md(r"""
## 8. FAO country quality reviews

Periodically FAO conducts **country statistical capacity assessments** on behalf of, or jointly with, national statistical systems. These link directly into:

- SDG 17.18 / 17.19 reporting.
- Prioritization of capacity development assistance.
- Identification of countries where FAO should invest in bilateral support.

The Deputy for Data Generation oversees both the review process and the downstream capacity-development response (covered in NB 08 and 09).
"""),

        md(r"""
## 9. Open questions you should have a view on

Methodological debates likely to come up in a hiring panel:

1. **Machine learning for imputation** — should FAO adopt gradient-boosted trees or deep time-series models beyond the current ensemble? Tradeoff: performance vs. interpretability/auditability.
2. **Bayesian methods for small-area estimation** — particularly for SDG 2.3 / 2.4 where microdata are sparse. FAO has experimented here; broader adoption requires methodology and computational investment.
3. **Use of non-traditional data sources** — scanner data, mobile phone CDR for market prices, social media for early-warning. Where is it appropriate? Where does it violate the "official statistics" standard?
4. **Uncertainty quantification** — FAO publishes point estimates with flags but limited published intervals. Users want uncertainty intervals; producing them systematically across ~20,000 indicators is a methodology and engineering project.
5. **Open data / open methods** — SWS is open-source; FAOSTAT is freely downloadable. Pushing further toward fully reproducible runs (code + data + environment) is a live direction.
6. **Data engineering modernization** — the dissemination layer (FENIX) has scaling limits; modernization is overseen by the *other* Deputy but has data-generation implications.
"""),

        md(r"""
---

### What you can now do

- Name the SQAF dimensions and explain how GSBPM structures work.
- Describe the ensemble imputation method and the `I` flag workflow.
- Explain the revision policy and why it is the user contract.
- Reason about SWS's role as the methodological commons.

NB 08 and 09 now cover the other half of the stream's remit: **capacity development**.
"""),
    ]
    return write_notebook("07_methods_imputation_and_qa.ipynb", cells)


if __name__ == "__main__":
    print(build())
