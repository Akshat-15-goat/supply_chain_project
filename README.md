# Supply Chain Delivery & Profitability Analysis

SQL + Power BI analysis of 180,519 orders from the DataCo Smart Supply Chain
dataset, focused on where and why deliveries run late, and which product
categories actually drive margin.

## Dataset

[DataCo Smart Supply Chain for Big Data Analysis](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
— Constante, F., Silva, F., & Pereira, A. (2019), Mendeley Data.
180,519 order-item records, Jan 2015 – Jan 2018, across 4 shipping modes and
23 world regions.

The raw file is not committed to this repo (69MB, and PII columns like
customer email/name/address/password need to be stripped first). Download it
yourself and drop it at `data/dataco.csv`, then run:

```bash
pip install pandas
python scripts/01_build_database.py   # cleans PII, builds SQLite DB
python scripts/02_run_queries.py      # runs sql/*.sql, exports results/*.csv
```

## Approach

1. **Clean & model** — dropped PII columns (emails, names, street addresses,
   passwords — the raw dataset ships with real plaintext customer data),
   normalized into `products`, `customers`, and `orders` tables in SQLite.
2. **Query** — four SQL queries covering delivery performance by shipping
   mode, delivery risk by region, profit margin by product category, and the
   worst-performing region × shipping-mode combinations (`sql/`).
3. **Visualize** — query outputs (`results/`) feed a Power BI dashboard with
   KPI cards, a shipping-mode comparison, a regional map, and slicers by
   market/category. *(Build steps in `POWER_BI_GUIDE.md`.)*

## Key findings

- **First Class shipping is the worst performer, not the best.** 95.3% of
  First Class orders arrived late, versus 38.1% for Standard Class — despite
  First Class presumably being the premium/expedited tier. Same Day (45.7%
  late) and Second Class (76.6% late) fall in between.
- **The late-delivery problem is a shipping-mode problem, not a regional
  one.** Late-delivery rate only varies ~53–58% across regions (Central
  Africa highest at 58.0%, Canada lowest at 48.8%) — a narrow band compared
  to the 57-point spread across shipping modes. Fixing First Class fixes the
  problem everywhere at once, rather than needing region-by-region
  intervention.
- **Fishing, Cleats, and Camping & Hiking are the top three categories by
  sales** ($6.9M, $4.4M, $4.1M respectively), with profit margins clustered
  tightly around 10–11% across nearly every category — margin isn't the
  differentiator here, sales volume is.

**Recommendation:** Prioritize a root-cause review of the First Class
shipping process/carrier before any regional logistics investment — it's the
single largest, most consistent lever on delivery performance in this data.

## Repo structure

```
data/            dataco.csv (not committed — see above), supply_chain.db
sql/             the 4 analysis queries
results/         query outputs as CSV (safe to commit, aggregated only)
scripts/         01_build_database.py, 02_run_queries.py
POWER_BI_GUIDE.md
```

## What's left to do

The SQL layer here is complete and reproducible. The Power BI dashboard
itself still needs to be built in Power BI Desktop — see
`POWER_BI_GUIDE.md` for the exact visuals to add and how they map to
`results/`. Build it yourself rather than treating this as done: you should
be able to explain every query and every dashboard choice in an interview.
