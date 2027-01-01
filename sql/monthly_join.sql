-- Aggregate detections first to one region-month; never repeat monthly hectares on each day.
-- DATE_FORMAT is MySQL syntax. COUNT(primary_detections) excludes NULLs.
WITH monthly_hotspots AS (
    SELECT region_id,
           DATE_FORMAT(day_utc, '%Y-%m-01') AS month_start,
           SUM(primary_detections) AS detections,
           COUNT(*) AS expected_days,
           COUNT(primary_detections) AS known_days,
           COUNT(*) - COUNT(primary_detections) AS uncertain_days
    FROM hotspot_daily
    GROUP BY region_id, DATE_FORMAT(day_utc, '%Y-%m-01')
)
SELECT r.region_id, r.region_name AS region, r.country_iso3,
       b.month_start AS date, m.detections, m.expected_days, m.known_days,
       m.uncertain_days, b.burned_area_ha
FROM burned_monthly AS b
JOIN regions AS r ON r.region_id = b.region_id
JOIN monthly_hotspots AS m ON m.region_id = b.region_id
                          AND m.month_start = b.month_start
ORDER BY r.region_id, b.month_start;
