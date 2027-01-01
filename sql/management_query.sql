-- No calendar/fiscal or source-year join without documented aligned dates.
SELECT region_id, period_kind, period_label, metric, metric_value, unit, denominator, source_url
FROM management_yearly
ORDER BY region_id, metric, period_label;
