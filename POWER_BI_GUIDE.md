# Building the Power BI Dashboard

This part isn't automated on purpose — building it yourself is what lets you
speak to it confidently in an interview. Should take under an hour with the
data already prepped.

## 1. Get the data in
Open Power BI Desktop → **Get Data → Text/CSV** → import each file from
`results/`. If you'd rather connect live, Power BI can also query
`data/supply_chain.db` directly via an ODBC SQLite driver, but importing the
four result CSVs is simpler and enough for this project.

## 2. Build these visuals

**KPI cards (top row):**
- Overall late-delivery % — from `01_delivery_performance.csv`, weighted average
- Avg actual delivery days — same file
- Total sales, total profit — from `03_profit_by_category.csv`, summed

**Bar chart — Delivery performance by shipping mode**
- `01_delivery_performance.csv` → X-axis: `shipping_mode`, Y-axis:
  `late_delivery_pct`. This is your headline visual — First Class should
  visibly stand out as the worst.

**Map visual — Late delivery by region**
- `02_delivery_by_region.csv` → Location: `order_region`, Size/Color:
  `late_delivery_pct`

**Bar chart — Sales & margin by category**
- `03_profit_by_category.csv` → X-axis: `category_name`, Y-axis: `total_sales`
  (bars) with `profit_margin_pct` as a line overlay if you want a combo chart

**Table or heatmap — worst region × shipping mode combos**
- `04_worst_region_shipmode_combo.csv` as a simple table, sorted by
  `late_delivery_pct` descending

## 3. Add slicers
- `market`, `shipping_mode`, `category_name` (join category name in from
  `products` if not already present) as slicer panels on the left or top

## 4. Before you publish
Talk through it out loud once: why First Class underperforms, why region
turned out not to matter as much as expected, what you'd recommend the
business do next. If you can't explain a query or a number without
looking it up, revisit that part before it goes on your resume.
