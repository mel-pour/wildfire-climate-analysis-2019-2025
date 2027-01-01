# Wildfire final project — data sources and provenance

**Study period:** January 1, 2019 to December 31, 2025 (UTC for satellite and weather data; official civil reporting periods for management statistics).
**Study regions:** California, Oregon and Washington (United States); British Columbia, Alberta and Northwest Territories (Canada); New South Wales, Victoria and Western Australia (Australia).

This register identifies original sources, intermediate files, filtering decisions, units and limitations. The underlying observations and source records are not interchangeable: satellite detections are observations of active fire/thermal anomalies, mapped burned area measures hectares, reanalysis represents estimated weather and agency reports describe their own prevention/response programs.

## Source overview

| Dataset | Original provider and product | Analysis coverage | Packaged source or derived data |
|---|---|---|---|
| Active fire detections | [NASA FIRMS archive](https://firms.modaps.eosdis.nasa.gov/download/), NOAA-20/JPSS-1 VIIRS Collection 2, 375 m standard science-quality product (VJ114IMG TML) | 2019–2025; 16,156,039 original observations; 5,993,100 eligible vegetation-fire detections in nine regions | `data/archive_inventory.json`, `data/selected_regions_hotspot_daily_observed.csv`, `prepared_hotspot_region_daily.csv` |
| Mapped burned area | [European Commission Joint Research Centre, GWIS Country Profile](https://gwis.jrc.ec.europa.eu/apps/country.profile/downloads), monthly hectares by land-cover class, derived from MODIS MCD64A1 | 84 months × 9 regions = 756 observations | `data/monthly_burned_area_2019_2025.csv` |
| Weather | [ECMWF/Copernicus ERA5 hourly single-level reanalysis](https://doi.org/10.24381/cds.adbb2d47), via [Earthmover Icechunk historical archive](https://registry.opendata.aws/earthmover-era5/) | 23,013 region-days; 14,575 assigned 0.25° grid centers | `data/weather/weather_daily_2019_2025.csv`, `source_metadata.json` and extraction/validation code |
| Regional boundaries | [geoBoundaries ADM1](https://www.geoboundaries.org/) for USA, Canada, Australia; simplified study-region geometries | Nine selected regions | Original GeoJSON and raw filtering evidence saved separately in project workspace; derived grid mask included; original authority credits in [reuse notices](PUBLIC_RELEASE_NOTICES.md) |
| Prevention and response | [CAL FIRE](https://www.fire.ca.gov/our-impact/statistics), [BC Wildfire Service](https://open.canada.ca/data/en/dataset/e2dadc60-292f-4d98-b42b-56ca9e4fe694), [Forest Fire Management Victoria/DEECA](https://www.ffm.vic.gov.au/) | 35 documented management metrics with region-specific reporting periods | `data/management/` and `management_metrics.csv` |

## 1. NASA FIRMS acquisition and audit

Retrieved December 27, 2026 as CSV country archives for 2019-01-01 through 2025-12-31. The original ZIPs are preserved separately. Request numbers are included for exact identification; obtain new downloads from the official archive if required.

| Area | Request ID | Original ZIP | Raw observations | Selected-region observations | Primary vegetation-fire detections |
|---|---:|---|---:|---:|---:|
| USA | 868683 | `DL_FIRE_J1V-C2_868683.zip` | 3,745,267 | 1,008,713 | 910,540 |
| CAN | 868684 | `DL_FIRE_J1V-C2_868684.zip` | 4,298,028 | 2,572,749 | 2,407,399 |
| AUS | 868685 | `DL_FIRE_J1V-C2_868685.zip` | 8,112,744 | 3,019,512 | 2,675,161 |

Original selection: region assignment through the study GeoJSON; primary = presumed vegetation fire (Type 0), nominal or high confidence. These are satellite detection records, not separate fire incidents. Records without defensible country-day coverage are retained as unknown rather than zero (78 region-day values). Confirmed observation counts and archive SHA-256 checksums are in `data/archive_inventory.json`.
- [FIRMS VIIRS field definitions](https://firms.modaps.eosdis.nasa.gov/content/descriptions/FIRMS_VIIRS_Firehotspots.html)
- [NASA FIRMS data citation, acknowledgment and disclaimer](https://firms.modaps.eosdis.nasa.gov/download/Readme.pdf), [NASA Earthdata FIRMS](https://www.earthdata.nasa.gov/data/tools/firms). The repository-level [reuse notices](PUBLIC_RELEASE_NOTICES.md) include acknowledgment and disclaimer link.

## 2. Mapped burned area

Use the monthly GWIS download, not active fire counts. The source provides MCD64A1-derived statistics at GADM administrative levels 0 and 1. Keep the supplied CSV and source region identifiers. Total mapped hectares can include vegetation and agricultural/prescribed burns; a difference from the VIIRS count is expected. GWIS uses its own GADM boundaries, which may not exactly match the simplified geoBoundaries masks; this is a comparability limitation.

- [GWIS downloadable tabular data](https://gwis.jrc.ec.europa.eu/apps/country.profile/downloads)
- [GWIS burned-area methodology](https://gwis.jrc.ec.europa.eu/about-gwis/technical-background/burnt-areas)
- [GWIS analysis statistics methodology](https://gwis.jrc.ec.europa.eu/about-gwis/technical-background/statistics)
- [GWIS data and services terms](https://gwis.jrc.ec.europa.eu/applications/data-and-services). Attribute European Commission JRC under the GWIS CC BY 4.0 policy for EU-owned material. On January 1, 2027 the exact MODIS CSV archive was inspected and all 756 keys and five land-cover hectares values were verified against the packaged subset. The archive contains no separate licence notice; see [reuse notices](PUBLIC_RELEASE_NOTICES.md) for direct archive, SHA-256 and transformation details. Original exact acquisition date is not recorded.

## 3. Weather and management detailed provenance

The following detailed records are consolidated from the existing package. They retain the extraction dates, source dataset DOI, pinned weather snapshot, agency sources, calculation conventions and limitations.

### Seven-year ERA5 weather acquisition and validation

- Source: [Icechunk ERA5 / AWS Registry of Open Data](https://registry.opendata.aws/earthmover-era5/), accessed December 28, 2026. Snapshot `VKGPX45BPEQJMVZZXZEG`, anonymous read-only `s3://earthmover-icechunk-era5/icechunkV2`, group `single/temporal`. Metadata records coverage from 1940-01-01 to 2026-06-30 23:00 UTC, last modified 2026-10-12. This is the free quarterly historical archive, not the daily near-real-time product. It is assembled from Copernicus CDS and NCAR with lossless compression. Archive license CC BY 4.0.
- Original source citation: Copernicus Climate Change Service, Climate Data Store (2023): ERA5 hourly data on single levels from 1940 to present. DOI [10.24381/cds.adbb2d47](https://doi.org/10.24381/cds.adbb2d47). Contains modified Copernicus Climate Change Service information 2026. Historical backfill: ECMWF ERA5 Reanalysis (0.25 Degree Latitude-Longitude Grid), NSF NCAR [DOI 10.5065/BH6N-5N20](https://doi.org/10.5065/BH6N-5N20).
- Original July 2022 pilot: saved regional weather/detection CSV, included for an independent reproduction check. Original grid assignment: nine region boundaries, same 14,575 unique 0.25-degree grid centers and latitude-area weights.

## Technical definition and provenance
- `t2m`, `d2m` are Kelvin; subtract 273.15 to obtain Celsius. At 00:00, 06:00, 12:00 and 18:00 UTC use the Magnus over-water approximation for relative humidity, restricted to 0–100%; compute wind magnitude from `u10`, `v10` at the same four samples. The average of the four sampled point temperatures is a sampled daily mean; the average of each grid point's sampled maximum is **not the daily maximum across all hours or the region**. Wind is the average speed, not the magnitude of the average vector.
- `tp` is metres accumulated over one hour ending at valid time, as explicitly recorded in variable metadata. Sum increments ending 01:00 UTC through 00:00 UTC next day, convert to millimetres. Boundary 2026-01-01 00:00 UTC is included for the last day only. See [ECMWF ERA5 data documentation](https://confluence.ecmwf.int/display/CKB/ERA5%3A+data+documentation#heading-Meanratesfluxesandaccumulations).
- All metrics are calculated as grid-point daily values before cosine-latitude weighted averaging to region-day. No spatial interpolation or imputation; no substitution of missing records with zero. Longitude wraps into the source's 0–360 degree convention. Each time key and grid coordinate are asserted against the expected values. Archive reads are checked for finite data. Regional means do not represent individual incident weather.
- `source_metadata.json` records actual dataset/variable metadata, grid counts, hourly rainfall negatives and total checked rows. `pilot_difference.csv` records the independent one-day check; `pilot_all_279_difference.csv` compares the entire July pilot, which was rounded to 3 decimals. The source data is the immutable pinned public snapshot rather than a duplicated multi-gigabyte raw archive.

## Reproduce the extraction (optional, substantial download)
`weather_daily_2019_2025.csv` is the supplied ready-to-use dataset; you **do not need to download the weather again**. If reproducing from the independent source, install `icechunk>=2,<3`, `xarray`, `zarr`, `numcodecs[pcodec]>=0.18`, `pandas`, and `numpy`, then run `python extract_weather.py --workers 2` in this folder. This fetches data in 12×12-cell tiles; only summaries are stored and existing tile summaries resume safely after interruption. The downloaded volume is estimated at approximately 16 GB from a representative tile chunk (actual transfer may differ). Do not run arbitrarily high concurrency. `--region US-CA` limits assessment to California and verifies the July 1 sample. The grid mask and prior pilot required by the script are included. Full extraction creates `region_weather_completed.csv`; the packaged result is named `weather_daily_2019_2025.csv`.


### Management data and provenance (accessed December 28, 2026)

## California
CAL FIRE [statistics and annual Redbooks](https://www.fire.ca.gov/our-impact/statistics). Read Table 10 final total for each year, cross-check Table 11/12 size classes where available. CAL FIRE incidents in State Responsibility Area (SRA) reported by CAL FIRE, not all California wildfires; contractual county and federal jurisdiction tables are separate. The original source reports counts >=10 acres. We calculate the proportion with recorded final reported size <10 acres (about 4.047 ha), not the official time-specific initial attack metric. The [CAL FIRE 95% goal](https://www.fire.ca.gov/our-impact) is a target, not a measured result. Prescribed fire acreage transcribed from the official [FY 2016–26 chart](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656), dated July 15, 2026, using six full July–June years within the study window. CAL FIRE and grantees, not all ownerships. Direct and grantee acres sum to published total. Convert acres to hectares using 0.40468564224. This is reported treatment area, not necessarily unique geographic footprint. Do not mix with Interagency Dashboard footprint acres.

## British Columbia
[BC Wildfire Fire Incident Locations – Historical](https://open.canada.ca/data/en/dataset/e2dadc60-292f-4d98-b42b-56ca9e4fe694), Open Government Licence – British Columbia. Official OpenMaps WFS layer: https://openmaps.gov.bc.ca/geo/pub/WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_INCIDENTS_SP/ows . Query FIRE_YEAR BETWEEN 2019 AND 2025, sorted by OBJECTID with three pages (10,000 + 10,000 + 116). Source hit count 20,116; all unique object IDs. An older ArcGIS snapshot returned only 2019–2023 and was discarded for analysis. Requested administrative attributes only, no geometry or specific locations. FIRE_YEAR is the source fire-season year (194 actual-fire records with valid in-window ignition dates had a different ignition calendar year); never assume it exactly matches a calendar year. CURRENT_SIZE is treated as recorded area in hectares (corroborated by 2024 sum 1,081,159 and 2025 sum 886,411 against provincial [2024 year summary](https://archive.news.gov.bc.ca/releases/news_releases_2024-2028/2024FOR0049-001687.htm) of about 1.08 million ha and [2025 year summary](https://news.gov.bc.ca/releases/2025FOR0058-001289) of about 886,360 ha; individual sizes and counts may be revised). The catalogue field description was not accessible from the CKAN API. The outcome denominator includes FIRE_TYPE=Fire, RESPONSE_TYPE_DESC=Full, positive CURRENT_SIZE, known ignition and out dates in chronological order, both within the explicit 2018-01-01 through 2026-12-31 validity window (allows plausible boundary-year carryover). Of 10,337 actual fire records, 8,878 are full response, 8,777 meet the eligibility criteria and 101 are excluded. The annual denominators and percentages match the committed management_metrics.csv; no regeneration is necessary. Does not mean controlled within a particular time. Excludes nuisance/smoke/duplicates, prescribed fire, other activities, partial/monitor responses, zero/missing/nonpositive sizes and invalid/missing dates. Use only reported small-size share <4 ha, not the discontinued earlier initial attack KPI. Cultural/prescribed projects counts from annual reports 2023–2025; projects not hectares, scope differs from complete fuel treatment. All objectives included, not all wildfire risk reduction. In 2025 32/76 had wildfire risk reduction as primary objective; 2024 48 projects burned 3,412.8 ha. No imputed 2019–2022 project counts.

## Victoria
FFMVic/DEECA reported planned-burning area and proportion of attended bushfires contained around the 5-ha threshold (annual performance reports generally say <5 ha; snapshot 2024–25 says within 5 ha). Different scope from California and BC. Fiscal reporting July–June, six full fiscal seasons in study range. 2022–23 planned burning uses revised 75,500 ha stated in the 2023–24 report's previous-year table, not 75,868 in the earlier report. Earlier 2019–20 response value rounded to whole percent; 2021–22 response 92.7 was revised; 2023–24 precise 92.4 from annual report; 2024–25 92% as reported. No interpretation of the differences as a competition. Planned burn areas can include ecological objectives, traditional burns and cross-tenure as defined in agency reports, not simply prevention hectares. The [2024–25 FFMVic mitigation update](https://www.ffm.vic.gov.au/monitoring-evaluation-and-reporting/ffmvic-bushfire-risk-mitigation-update-2024-25) reports 92,473 ha planned burning plus 17,465 ha non-burn treatments = 109,938 ha. The same report models remaining fuel-driven risk of 66% versus a counterfactual 69% without fuel management; this is a model, not an observed causal comparison.

## Weather context and interpretation
BC official [2021–22 annual service plan](https://www.bcbudget.gov.bc.ca/Annual_Reports/2021_2022/pdf/ministry/for.pdf#page=7) describes extreme heat/drought and lightning. Victoria [2019–20 fuel report](https://www.ffm.vic.gov.au/fuel-management-report-2019-20/statewide-achievements/fuel-management-activities) cites hot dry spring and wet autumn limiting burn delivery; 2022–23 annual report describes wet conditions lifting containment performance but constraining planned burning. CAL FIRE [2023 season report](https://www.fire.ca.gov/incidents/2023) notes favorable weather alongside management. These are agency accounts, not the ERA5 regression/correlation. Do not interpret calendar/fire-season/fiscal periods as equal or compare response percentages as country rankings; weather, vegetation, fire response selection and reporting differ. No causal inference or climate-change attribution.


### Exact management report references by year

**california_redbook.csv**

- 2019: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/2019-wildfire-activity-stats.pdf)
- 2020: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/2020-wildfire-activity-stats.pdf)
- 2021: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/2021-wildfire-activity-stats.pdf)
- 2022: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/misc-doc/2022-redbook---wildfire-activity-statistics.pdf)
- 2023: [source url](https://www.fire.ca.gov/-/media/calfire-website/our-impact/fire-statistics/2023_redbook_final.pdf)
- 2024: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/2024_redbook_final.pdf)
- 2025: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/2025_redbook_final.pdf)

**california_prescribed_fire.csv**

- 2019-20: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656)
- 2020-21: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656)
- 2021-22: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656)
- 2022-23: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656)
- 2023-24: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656)
- 2024-25: [source url](https://34c031f8-c9fd-4018-8c5a-4159cdff6b0d-cdn-endpoint.azureedge.net/-/media/calfire-website/our-impact/fire-statistics/combined-graphprescribedfire-71526.jpg?hash=AB64E6E5E9606346AF87DF5FD1DF9B81&rev=a3d73bb45d0645adbab116320869e656)

**bc_prescribed_projects.csv**

- 2023: [source url](https://news.gov.bc.ca/releases/2024emcr0015-000376)
- 2024: [source url](https://www2.gov.bc.ca/assets/gov/public-safety-and-emergency-services/wildfire-status/prescribed-burning/annual_summary_report_crx_fire_2024.pdf)
- 2025: [source url](https://www2.gov.bc.ca/assets/gov/public-safety-and-emergency-services/wildfire-status/prescribed-burning/annual_summary_report_crx_fire_2025.pdf)

**victoria_reporting.csv**

- 2019-20: [planned source url](https://www.ffm.vic.gov.au/fuel-management-report-2019-20/statewide-achievements/fuel-management-activities), [small fire source url](https://www.delwp.vic.gov.au/__data/assets/pdf_file/0025/494134/Annual-Report-2019-20-3.pdf#page=79)
- 2020-21: [planned source url](https://www.ffm.vic.gov.au/fuel-management-report-2020-21/statewide-achievements/fuel-management-activities), [small fire source url](https://deeca.vic.gov.au/__data/assets/pdf_file/0029/547760/AnnualReport2020-21.pdf#page=76)
- 2021-22: [planned source url](https://www.vic.gov.au/victorias-bushfire-risk-management-report-2021-22/fuel-management-delivery), [small fire source url](https://www.parliament.vic.gov.au/globalassets/tabled-paper-documents/tabled-paper-7673/annual-report-2022_23.pdf#page=79)
- 2022-23: [planned source url](https://www.vic.gov.au/victorias-bushfire-risk-management-report-2023-2024/ffmvic-bushfire-risk-management-statewide), [small fire source url](https://www.parliament.vic.gov.au/globalassets/tabled-paper-documents/tabled-paper-7673/annual-report-2022_23.pdf#page=79)
- 2023-24: [planned source url](https://www.vic.gov.au/victorias-bushfire-risk-management-report-2023-2024/ffmvic-bushfire-risk-management-statewide), [small fire source url](https://www.deeca.vic.gov.au/__data/assets/pdf_file/0033/722769/2023-24-deeca-annual-report.pdf#page=62)
- 2024-25: [planned source url](https://www.ffm.vic.gov.au/monitoring-evaluation-and-reporting/ffmvic-bushfire-risk-mitigation-update-2024-25), [small fire source url](https://www.deeca.vic.gov.au/__data/assets/pdf_file/0036/769941/DEECA-Annual-Report-2024-25.pdf)

## Final notebook citation checklist

- Include the source overview near the first research question; label each data table and figure with its source(s), coverage period, units and filtering method.
- Cite the actual data product and provider, not just an organization name. Include original links, exact request IDs or version/snapshot and documented acquisition dates.
- Retain the original files or reproducible retrieval instructions and preserve the source metadata. Original burned-area acquisition date was not recorded; subsequent exact-source verification and boundary authority credits are in the reuse notices.
- Cite any source-specific license/acknowledgment when publishing; keep direct source data and derived tables distinguishable.
- Use the same reference register in both English and Persian notebooks. Translate descriptions, not URLs, product names or identifiers.
