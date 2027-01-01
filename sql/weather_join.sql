-- One regional weather observation per daily satellite key; NULL detections remain unknown.
SELECT h.region_id, h.day_utc, h.primary_detections, h.coverage_uncertain,
       w.temp_mean_6h_c, w.temp_max_6h_c, w.rh_mean_6h_pct,
       w.wind_mean_6h_m_s, w.precip_24h_mm
FROM hotspot_daily AS h
LEFT JOIN weather_daily AS w
    ON h.region_id=w.region_id AND h.day_utc=w.day_utc
ORDER BY h.region_id, h.day_utc;
