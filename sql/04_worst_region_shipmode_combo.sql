-- Which region + shipping mode combination drives the most late deliveries
SELECT
    order_region,
    shipping_mode,
    COUNT(*) AS total_orders,
    ROUND(100.0 * SUM(late_delivery_risk) / COUNT(*), 2) AS late_delivery_pct
FROM orders
GROUP BY order_region, shipping_mode
HAVING total_orders > 500
ORDER BY late_delivery_pct DESC
LIMIT 10;
