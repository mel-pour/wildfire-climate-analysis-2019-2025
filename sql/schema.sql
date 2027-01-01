-- MySQL 8+, dedicated course project database (no destructive DROP).
CREATE DATABASE IF NOT EXISTS wildfire_course_2019_2025 CHARACTER SET utf8mb4;
USE wildfire_course_2019_2025;

CREATE TABLE IF NOT EXISTS regions (
    region_id VARCHAR(10) PRIMARY KEY,
    region_name VARCHAR(80) NOT NULL,
    country_iso3 CHAR(3) NOT NULL
);
CREATE TABLE IF NOT EXISTS hotspot_daily (
    region_id VARCHAR(10) NOT NULL,
    day_utc DATE NOT NULL,
    all_detections INT UNSIGNED NULL,
    primary_detections INT UNSIGNED NULL,
    coverage_uncertain BOOLEAN NOT NULL,
    record_status VARCHAR(50) NOT NULL,
    PRIMARY KEY (region_id, day_utc),
    FOREIGN KEY (region_id) REFERENCES regions(region_id),
    CHECK ((coverage_uncertain = 1 AND primary_detections IS NULL AND all_detections IS NULL)
        OR (coverage_uncertain = 0 AND primary_detections IS NOT NULL AND all_detections IS NOT NULL)),
    CHECK (primary_detections <= all_detections)
);
CREATE TABLE IF NOT EXISTS burned_monthly (
    region_id VARCHAR(10) NOT NULL,
    month_start DATE NOT NULL,
    burned_area_ha DECIMAL(15,3) NOT NULL,
    PRIMARY KEY (region_id, month_start),
    FOREIGN KEY (region_id) REFERENCES regions(region_id),
    CHECK (burned_area_ha >= 0)
);
CREATE TABLE IF NOT EXISTS weather_daily (
    region_id VARCHAR(10) NOT NULL,
    day_utc DATE NOT NULL,
    temp_mean_6h_c DOUBLE,
    temp_max_6h_c DOUBLE,
    rh_mean_6h_pct DOUBLE,
    wind_mean_6h_m_s DOUBLE,
    precip_24h_mm DOUBLE,
    PRIMARY KEY (region_id, day_utc),
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);

-- Management measures retain their original reporting period and unit.
CREATE TABLE IF NOT EXISTS management_yearly (
    region_id VARCHAR(10) NOT NULL,
    period_kind VARCHAR(30) NOT NULL,
    period_label VARCHAR(12) NOT NULL,
    period_start DATE NULL,
    period_end DATE NULL,
    metric VARCHAR(80) NOT NULL,
    metric_value DECIMAL(20,6) NOT NULL,
    unit VARCHAR(20) NOT NULL,
    denominator INT UNSIGNED NULL,
    source_url TEXT NOT NULL,
    PRIMARY KEY (region_id, period_kind, period_label, metric),
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);
