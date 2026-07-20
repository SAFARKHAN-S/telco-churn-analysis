-- Query 1: Churn rate by contract type
SELECT
  contract,
  COUNT(*) AS total_customers,
  SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
  ROUND(
    SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END)::NUMERIC
    / COUNT(*) * 100, 2
  ) AS churn_rate_pct
FROM telecom_churn
GROUP BY contract
ORDER BY churn_rate_pct DESC;


-- Query 2: Churn rate by tenure cohort
SELECT
  CASE
    WHEN tenure <= 12 THEN '0-12 months'
    WHEN tenure <= 24 THEN '13-24 months'
    WHEN tenure <= 48 THEN '25-48 months'
    ELSE '49+ months'
  END AS tenure_cohort,
  COUNT(*) AS customers,
  ROUND(
    AVG(CASE WHEN churn='Yes' THEN 1.0 ELSE 0 END)*100, 2
  ) AS churn_rate_pct
FROM telecom_churn
GROUP BY 1
ORDER BY MIN(tenure);


-- Query 3: Top churn drivers ranked
SELECT factor, churn_rate_pct FROM (
  SELECT 'No online security' AS factor,
    ROUND(AVG(CASE WHEN churn='Yes' THEN 1.0 ELSE 0 END)*100,2)
    AS churn_rate_pct
  FROM telecom_churn WHERE onlinesecurity = 'No'
  UNION ALL
  SELECT 'No tech support',
    ROUND(AVG(CASE WHEN churn='Yes' THEN 1.0 ELSE 0 END)*100,2)
  FROM telecom_churn WHERE techsupport = 'No'
  UNION ALL
  SELECT 'Fiber optic internet',
    ROUND(AVG(CASE WHEN churn='Yes' THEN 1.0 ELSE 0 END)*100,2)
  FROM telecom_churn WHERE internetservice = 'Fiber optic'
  UNION ALL
  SELECT 'Month-to-month contract',
    ROUND(AVG(CASE WHEN churn='Yes' THEN 1.0 ELSE 0 END)*100,2)
  FROM telecom_churn WHERE contract = 'Month-to-month'
  UNION ALL
  SELECT 'Senior citizen',
    ROUND(AVG(CASE WHEN churn='Yes' THEN 1.0 ELSE 0 END)*100,2)
  FROM telecom_churn WHERE seniorcitizen = 1
) t
ORDER BY churn_rate_pct DESC;


-- Query 4: Revenue at risk from churned customers
SELECT
  contract,
  SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END) AS churned_customers,
  ROUND(AVG(CASE WHEN churn='Yes'
    THEN monthlycharges ELSE NULL END), 2) AS avg_monthly_charge,
  ROUND(SUM(CASE WHEN churn='Yes'
    THEN monthlycharges ELSE 0 END), 2) AS monthly_revenue_lost
FROM telecom_churn
GROUP BY contract
ORDER BY monthly_revenue_lost DESC;