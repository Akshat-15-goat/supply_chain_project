-- On-time vs late delivery rate by shipping mode
SELECT
    shipping_mode,
    COUNT(*) AS total_orders,
    SUM(late_delivery_risk) AS late_orders,
    ROUND(100.0 * SUM(late_delivery_risk) / COUNT(*), 2) AS late_delivery_pct,
    ROUND(AVG(days_shipping_real), 2) AS avg_days_actual,
    ROUND(AVG(days_shipping_scheduled), 2) AS avg_days_scheduled
FROM orders
GROUP BY shipping_mode
ORDER BY late_delivery_pct DESC;
