# Wildfire Activity, Weather & Management
### A seven-year regional data analysis · 2019–2025

**9 regions · 3 countries · 7 years · English & فارسی**

How do wildfire activity and mapped burning change with the seasons, weather conditions and reported fire-management practices? This data analysis course project brings together satellite observations, mapped burned area, reanalysis weather and official management reports to investigate that question.

![Bobcat Fire burn scar, California, September 21, 2020](assets/bobcat_burn_scar.jpg)

*Landsat 8 OLI false-color image of the Bobcat Fire, California, September 21, 2020. Bright red shows active fire and darker red identifies burned land. Credit: NASA Earth Observatory / Lauren Dauphin; USGS. [Original image and explanation](https://science.nasa.gov/earth/earth-observatory/bobcat-fire-scorches-southern-california-147324/). Image is illustrative, not the source of individual area calculations.*

[**Read the reports**](#read-the-research) · [**Explore the findings**](#key-findings) · [**Run the analysis**](#run-the-project) · [**Sources & reproducibility**](#data-and-methods)

## Read the research

| For | Open |
|---|---|
| Anyone interested in the findings | [English reader report](Wildfire_Analysis_Report_EN.html) · [گزارش فارسی](Wildfire_Analysis_Report_FA.html) |
| Technical readers / course assessment | [English notebook](wildfire_final_en.ipynb) · [نوت‌بوک فارسی](wildfire_final_fa.ipynb) |
| Interactive exploration | [Annual regional comparison (EN)](regional_comparison_en.html) · [مقایسه سالانه (FA)](regional_comparison_fa.html) · [Seasonal heatmap (EN)](seasonality_interactive.html) · [الگوی فصلی (FA)](seasonality_interactive_fa.html) |
| Historical event context | [Satellite image gallery](wildfire_visual_event_gallery.html) |

Download/extract the whole project. Open the self-contained HTML reports and interactive charts in any browser; no Python, MySQL or internet connection is necessary to read them. In GitHub, download HTML files before opening them locally. To produce PDF copies, print the reader report from your browser and choose **Save as PDF**. Both language notebooks contain the same analysis and data. Persian text and labels are localized for readability.

## The study in numbers

| Data | Scope |
|---|---:|
| Original satellite records (three national archives) | 16,156,039 |
| Selected primary vegetation-fire detections | 5,993,100 |
| Expected daily region observations | 23,013 |
| Monthly mapped-area observations | 756 |
| Annual management measures | 35 |

**Regions:** California, Oregon, Washington (United States); British Columbia, Alberta, Northwest Territories (Canada); New South Wales, Victoria, Western Australia (Australia). January 2019 – December 2025.

## Key findings

1. **Extreme months matter.** All nine peak monthly mapped areas exceed their own regional IQR thresholds. Genuine extreme observations remain in the analysis rather than being removed as errors.
2. **Weather and season must be separated.** After adjusting for typical calendar-month conditions, higher humidity and rainfall are negatively associated with daily satellite detections in all nine regions. Northwest Territories' temperature association changes from +0.68 to +0.25 after adjustment.
3. **Regional preparedness should reflect local seasons.** In an exploratory paired Wilcoxon comparison of Northwest Territories, July–August exceeded May–June in all seven years (median difference 308,915 ha; two-sided p=0.0156). Small sample and exploratory selection limit inference.
4. **Prevention is not the same as containment.** The California, BC and Victoria agencies report different small-fire thresholds, populations and periods. The data support within-agency trends, not an international ranking.

### Coverage at a glance

![Detection-day coverage and uncertain-day counts by region](assets/coverage_preview.jpg)

The full calendar is preserved, rather than replacing unknown observations with zero. 22,935 known detection-days (99.66%) and 78 uncertain days (0.34%).

### Agency-specific response trends

![Reported small-fire percentages across three separate management reporting systems](assets/management_preview.jpg)

Each panel follows a different agency's own definition. The 80–100% axis emphasizes changes within each reporting system; the lines must not be used to rank countries.

## Research questions

- **When and where?** How did hotspot detections and burned hectares change over nine regions, seasons and years?
- **Weather:** How do temperature, humidity, rainfall and wind relate to detected activity and mapped burning, before and after calendar-month adjustment?
- **Management:** What do documented prevention and small-fire outcomes reveal within each reporting system?

## Data and methods

| Source | Measure |
|---|---|
| NASA FIRMS NOAA-20 VIIRS | Primary nominal/high-confidence vegetation-fire detections, not individual fires |
| JRC GWIS / MODIS MCD64A1 | Monthly mapped burned area in hectares (including possible planned or agricultural burning) |
| Copernicus ERA5 / Earthmover | Five daily weather metrics over 14,575 grid points |
| CAL FIRE / BC Wildfire Service / FFMVic | Agency-specific prevention and small-fire outcomes |

**Workflow:** source quality checks → preparation and relational keys → descriptive statistics and IQR → annual/seasonal patterns → covariance, Pearson & Spearman → case studies → weather adjustment & paired Wilcoxon → real MySQL reconciliation → conclusions.

Read the detailed [source register](DATA_SOURCES_AND_PROVENANCE.md), [weather provenance](data/weather/SOURCES.md) and [management definitions](data/management/SOURCES.md). All source and image credits are retained; national raw archives are documented but aren't needed for running the project.

## Run the project

**Tools:** Python · Pandas · NumPy · Matplotlib · Seaborn · Plotly · SciPy · MySQL 8 · SQLAlchemy

1. Extract the complete project with the data/ and sql/ folders beside both notebooks.
2. Install dependencies into the notebook environment:

       python -m pip install -r requirements.txt

   In a notebook cell, use %pip install -r requirements.txt and restart the kernel.
3. With the existing local MySQL database wildfire_course_2019_2025 populated, leave RUN_IMPORT = False. For a **new empty local database only**, execute [schema.sql](sql/schema.sql) in Workbench, then set the notebook's one-time import switch to True for the first run. Return it to False before rerunning. The notebook checks table emptiness to prevent duplicate imports.
4. Open either notebook and choose Restart Kernel & Run All. Enter your own local MySQL password at the private prompt. The database section performs read-only queries after setup.
5. The final validation should match 756 monthly keys, 23,013 daily keys and 35 management records; 78 unknown count values are preserved. Maximum monthly differences are zero.

The optional script **python regional_comparison.py** reproduces both interactive annual figures, with exact hectare values in hover labels and 12 source months per region-year.

## Verification and release

- December 29, 2026: both original final notebooks completed Restart Kernel & Run All on the student's Windows/PyCharm computer. Live MySQL 8.0.34 verified all monthly, daily and management key/value checks; maximum monthly differences were 0.0. See [verified local SQL output](SQL_VALIDATION.txt).
- December 31, 2026: final presentation revision improves the agency outcome line plots, overall coverage donut and regional uncertain-day chart, and academic Persian prose. All pre-database analytical code cells were executed independently in both languages against the same source-derived inputs, with all assertions passing; updated plot values and rendered Persian labels were checked. Live MySQL was not rerun in the separate environment, because this presentation revision does not change any SQL or analytical data.
- The interactive annual chart was checked against all 63 region-year totals; the original master branch and working data remain intact.
- [Correction and revision log](CORRECTIONS.md) · [File guide](START_HERE.txt).

## Responsible interpretation

Satellite detections are not unique fire incidents. Regional mapped hectares do not measure damage severity or attributable policy outcomes; repeated burning can contribute to cumulative totals. Weather reanalysis represents broad regional conditions rather than conditions at every ignition. Seven years of observations cannot establish long-term climate-change attribution or causal management effects. This is an independent educational project, not an agency-endorsed publication. [Data and image reuse notices](PUBLIC_RELEASE_NOTICES.md) document provider attribution, terms and transformations.
