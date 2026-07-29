# Telco Customer Churn Analysis
### Identifying high-risk customer segments to reduce $139K/month in lost revenue

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-336791?style=flat&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat&logo=powerbi&logoColor=black)
![Status](https://img.shields.io/badge/Status-Complete-1D9E75?style=flat)

---

## The Business Problem

A telecom company is losing **26.58% of its customers annually** — nearly 1 in 4.  
At an average of $74/month per churned customer, that is **$139,130 in monthly recurring revenue walking out the door**.

This project answers three questions:
- **Who** is most likely to churn?
- **Why** are they churning?
- **What** should the business do about it?

---

## Dashboard Preview

**Page 1 — Customer Churn Analysis**
![Page 1 — Customer Churn Analysis](dashboard/screenshots/page1_overview.png)

**Page 2 — Customer Churn Risk Analysis**
![Page 2 — Customer Churn Risk Analysis](dashboard/screenshots/page2_risk.png)

**Page 3 — Customer Churn Services**
![Page 3 — Customer Churn Services](dashboard/screenshots/page3_services.png)

> Open `dashboard/Churn_Analysis_PBI_Report.pbix` in Power BI Desktop to explore interactively.

---

## Summary of Findings

| # | Finding | Churn Rate |
|---|---------|------------|
| 1 | Month-to-month contract customers | **42.7%** |
| 2 | Customers in their first 12 months | **47.4%** |
| 3 | Fiber optic + no online security | **49.4%** |
| 4 | Electronic check payment users | **45.0%** |
| 5 | Senior citizens | **41.7%** |

> Month-to-month customers churn at **15× the rate** of two-year customers.  
> Confirmed statistically significant: T-stat = 37.09, p ≈ 0.000000.

---

## Recommendations

**1 — Convert month-to-month customers to annual plans in months 1–6**  
The 0–12 month cohort churns at 47.4% — the highest of any group. Offering a 10–15% discount on an annual contract within 90 days of signup targets the window where churn risk is highest. A 10% conversion on this cohort retains ~165 customers/month, recovering ~$12,000 in monthly revenue.

**2 — Bundle online security into fiber optic base plans**  
Fiber optic customers without online security churn at 49.4%. With security, that drops to 21.8% — a 27-point reduction. Bundling security into the base plan for fiber optic customers addresses the single highest-risk segment in the dataset at minimal incremental cost.

**3 — Incentivise a switch to automatic payments**  
Electronic check customers churn at 45% versus 15–17% for automatic payment customers. A one-time bill credit or loyalty reward for switching to autopay converts a high-churn behavioural signal into a retained customer — at very low acquisition cost.

---

## Key Findings in Detail

### 1. Contract type is the strongest predictor of churn

| Contract | Customers | Churned | Churn Rate |
|----------|-----------|---------|------------|
| Month-to-month | 3,875 | 1,655 | **42.7%** |
| One year | 1,473 | 166 | 11.3% |
| Two year | 1,695 | 48 | 2.8% |

An independent samples t-test confirms the difference is not due to chance:  
**T-statistic = 37.09 · p-value ≈ 0.000000 · Reject H₀**

---

### 2. Churn drops sharply after 24 months

| Tenure Cohort | Customers | Churn Rate |
|---------------|-----------|------------|
| 0–12 months | 2,186 | **47.4%** |
| 13–24 months | 1,024 | 28.7% |
| 25–48 months | 1,594 | 20.4% |
| 49+ months | 2,239 | 9.5% |

Surviving past 24 months reduces churn risk by ~60%. The first year is the critical retention window.

---

### 3. Fiber optic × online security — risk heatmap

| Internet Service | No Security | With Security |
|-----------------|-------------|---------------|
| DSL | 27.98% | 9.52% |
| Fiber optic | **49.36%** | 21.81% |

Adding online security to fiber optic plans cuts churn by more than half within that segment.

---

### 4. Payment method signals churn risk

| Payment Method | Churn Rate |
|----------------|------------|
| Electronic check | **45%** |
| Mailed check | 19% |
| Bank transfer (automatic) | 17% |
| Credit card (automatic) | 15% |

Electronic check is a 3× risk multiplier versus automatic payment methods.

---

### 5. Senior citizens and lifetime value

- Senior citizens make up 16.24% of customers but churn at **41.7%** vs 23.7% for others.
- Two-year customers generate **2.6× more lifetime revenue** ($3,700 avg) than month-to-month customers ($1,400 avg) — despite paying slightly less per month ($60.9 vs $66.4).

---

### 6. Services analysis

- **Streaming TV** shows little difference in churn — not a meaningful retention lever.
- **Device protection** correlates with lower churn — customers with it are more retained (545 churned) vs those without (1,211 churned).
- **Phone service** is near-universal (6,352 out of 7,032) — not a differentiating factor.
- **Fiber optic** is the most common internet service (3,096 customers) and the highest-risk segment.

---

### 7. Monthly revenue at risk by contract type

| Contract | Churned Customers | Avg Monthly Charge | Monthly Revenue Lost |
|----------|-------------------|--------------------|----------------------|
| Month-to-month | 1,655 | $73.02 | **$120,847** |
| One year | 166 | $85.05 | $14,118 |
| Two year | 48 | $86.78 | $4,165 |
| **Total** | **1,869** | | **$139,130** |

---

## Statistical Validation

| Parameter | Value |
|-----------|-------|
| Test | Independent samples t-test |
| Library | `scipy.stats.ttest_ind` |
| Group A | Month-to-month customers (n=3,875) |
| Group B | Long-term contract customers (n=3,157) |
| T-statistic | 37.09 |
| P-value | ~0.000000 |
| Conclusion | Reject H₀ — difference is statistically significant at p < 0.05 |

---

## Tools & Stack

| Layer | Tool | Usage |
|-------|------|-------|
| Database | PostgreSQL 18 + pgAdmin | Schema design, 4 analytical SQL queries |
| Analysis | Python 3.11 — Pandas, Seaborn, Scipy | EDA, visualisation, hypothesis testing |
| Visualisation | Power BI Desktop | 3-page interactive dashboard, 12+ visuals |
| Version control | Git + GitHub | Daily commits throughout the project |
| IDE | PyCharm + virtualenv | Development environment |

---

## Dataset

- **Source:** IBM Telco Customer Churn — [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Size:** 7,032 customers × 21 features (after removing 11 blank `TotalCharges` rows)
- **Target variable:** `Churn` (Yes / No) — 26.58% positive class

---

## How to Run

**1. Clone the repo**
```bash
git clone https://github.com/SAFARKHAN-S/telco-churn-analysis.git
cd telco-churn-analysis
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn scipy psycopg2-binary sqlalchemy
```

**3. Set up PostgreSQL**
- Download the dataset from [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- Create a database called `churn_project` in pgAdmin
- Run the schema and load queries from `sql/queries.sql`

**4. Create `db_config.py`** (not committed — keep credentials local)
```python
DB_CONFIG = {
    "host":     "localhost",
    "database": "churn_project",
    "user":     "postgres",
    "password": "your_password",
    "port":     "5433"
}
```

**5. Run the analysis**
```bash
python notebooks/eda.py
# Charts saved to outputs/
```

**6. Open the dashboard**  
Open `dashboard/Churn_Analysis_PBI_Report.pbix` in Power BI Desktop.

---

## Project Structure

```
telco-churn-analysis/
├── notebooks/
│   └── eda.py                          # Full EDA + A/B test
├── sql/
│   └── queries.sql                     # 4 SQL analyses
├── outputs/
│   ├── 01_churn_overview.png
│   ├── 02_contract_charges.png
│   ├── 03_heatmap.png
│   └── 04_ab_test.png
├── dashboard/
│   ├── Churn_Analysis_PBI_Report.pbix
│   └── screenshots/
│       ├── page1_overview.png
│       ├── page2_risk.png
│       └── page3_services.png
├── db_config.py                        # Not committed — local credentials
└── README.md
```

---

*An independent, end-to-end project applying SQL, Python, and Power BI to solve a real business retention problem — from raw data to statistically validated recommendations.*
