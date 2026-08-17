-- Profit ratio by product category
SELECT
    p.category_name,
    COUNT(*) AS total_orders,
    ROUND(SUM(o.sales), 2) AS total_sales,
    ROUND(SUM(o.order_profit), 2) AS total_profit,
    ROUND(100.0 * SUM(o.order_profit) / SUM(o.sales), 2) AS profit_margin_pct
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category_name
ORDER BY total_sales DESC
LIMIT 15;
