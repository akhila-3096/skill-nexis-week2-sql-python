# Skill Nexis Data Analyst Internship — Week 2

**Student:** Akhila Suda
**Dataset:** Global Superstore (same data as Week 1) — 51,290 order lines,
25,728 orders, 17,415 customers, 2012–2015.
Total revenue **$12,642,501.91**, total profit **$1,467,457.29**,
total quantity **178,312** (matches the Week 1 dashboard).

Week 2 covers two parts, and both are completed here:

1. **SQL for Data Analysis** (portal topic) — SELECT, WHERE, GROUP BY,
   ORDER BY, SUM / AVG / COUNT, JOINs, subqueries and CASE, including the
   assignment questions: top customers and average order values.
2. **Python for Data Analysis** (practice set) — 5 Pandas questions:
   load CSV + basic info, missing values & duplicates, group by category
   revenue, sort by multiple columns, correlation matrix.

## Project structure

```
project/
├── README.md
├── data/
│   ├── global_superstore_orders.csv   (Orders sheet from Week 1 dashboard)
│   ├── returns.csv                    (Returns sheet)
│   └── people.csv                     (People sheet - regional managers)
├── sql/
│   ├── week2_sql_queries.sql          (20 commented queries)
│   ├── run_sql.py                     (builds SQLite DB, runs all queries)
│   └── sql_results.txt                (output of every query)
├── python/
│   └── week2_python_practice.py       (answers all 5 practice questions)
└── outputs/
    ├── category_revenue.csv
    ├── cleaned_data_summary.csv
    ├── correlation_matrix.csv
    ├── correlation_heatmap.png
    ├── sorted_orders_top100.csv
    └── top10_customers.csv
```

## How to run

```bash
pip install pandas matplotlib
python sql/run_sql.py                  # builds outputs/global_superstore.db
                                       # and writes sql/sql_results.txt
python python/week2_python_practice.py # prints answers, saves outputs/*
```

## Part 1 — SQL: key results

- **Average order value (overall): $491.39**
  (total revenue ÷ 25,728 distinct orders; average order-line value $246.49)
- **Top customer:** Sean Miller (Home Office) — **$23,669.20** revenue from
  2 orders. Next: Tamara Chand ($18,437.14), Raymond Buch ($14,345.28).
- **Revenue by category:** Technology $4,744,557.50 · Furniture $4,110,451.90 ·
  Office Supplies $3,787,492.51
- **AOV by segment:** Corporate $495.17 · Home Office $490.10 · Consumer $489.65
- **AOV by market:** Asia Pacific $571.00 (highest) · Europe $546.70 ·
  USCA $454.38 · LATAM $420.80 · Africa $342.56
- **JOIN with returns:** 1,079 orders were returned, worth $525,932.23 revenue.
- **JOIN with people:** revenue grouped by regional manager (Region).
- CASE query splits order lines into High / Medium / Low / Very Low value
  bands; subquery finds customers spending above the average customer.

All 20 queries and their full outputs are in `sql/week2_sql_queries.sql`
and `sql/sql_results.txt`.

## Part 2 — Python (Pandas): key results

- **Q1 Load & info:** 51,290 rows × 25 columns; revenue $12,642,501.91,
  profit $1,467,457.29, dates 2012–2015.
- **Q2 Missing & duplicates:** no missing cells and no duplicate rows in the
  cleaned Week 1 data; "Not Available" postal codes (non-US orders) were
  filled with "Unknown". Summary in `outputs/cleaned_data_summary.csv`.
- **Q3 Category revenue:** Technology $4,744,557.50 (37.53%) ·
  Furniture $4,110,451.90 (32.51%) · Office Supplies $3,787,492.51 (29.96%).
  Full table in `outputs/category_revenue.csv`.
- **Q4 Multi-column sort:** orders sorted by Category ↑, Sales ↓, Profit ↓;
  top-10 customers sorted by revenue ↓ then profit ↓
  (`outputs/top10_customers.csv`, `outputs/sorted_orders_top100.csv`).
- **Q5 Correlation matrix** (`outputs/correlation_matrix.csv` + heatmap PNG):
  Sales–Shipping Cost **0.768** (strong), Sales–Profit **0.485**,
  Discount–Profit **−0.316** (more discount → less profit),
  Quantity–Sales 0.314.
