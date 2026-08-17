-- Late delivery risk by region
SELECT
    order_region,
    COUNT(*) AS total_orders,
    ROUND(100.0 * SUM(late_delivery_risk) / COUNT(*), 2) AS late_delivery_pct,
    ROUND(AVG(days_shipping_real - days_shipping_scheduled), 2) AS avg_lead_time_gap
FROM orders
GROUP BY order_region
ORDER BY late_delivery_pct DESC;
