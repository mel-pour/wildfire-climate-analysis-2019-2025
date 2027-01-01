# Correction and revision log

- Cell 12: round only the numeric hectare columns, not the datetime column.
- Plotly inline rendering: install nbformat in the active kernel; the HTML fallback remains available.
- British Columbia: explicitly validate ignition and out dates in 2018–2026 and chronological order; positive area, source FIRE_YEAR retained. 8,777 eligible / 101 exclusions. The committed management and annual CSVs already match this corrected filter.
- SQLAlchemy: wrap query text in `text()` to avoid PyMySQL interpreting DATE_FORMAT percent characters as placeholders.
- MySQL: original local service 8.0.34 and five tables actually verified. Prevent duplicate append on Restart & Run All; one-time import is False by default. Compare daily, monthly, and management keys and values; the original 756 monthly comparisons matched with zero differences.
- Course alignment: remove custom year-permutation test from final variants; use paired Wilcoxon from class, with small-sample/exploratory caveats. Add Seaborn pairplot, per-variable weather distributions, land-cover composition, explicit field dictionary, conclusion and limitations.
- Persian version: same analytical code, input data and numerical results, translated explanations and display-only chart labels using a small RTL helper. No changes to measurement units or statistics.
- Persian chart rendering on Matplotlib 3.11+: native right-to-left text support means the older reshaping workaround reverses text twice. The helper now selects native layout on 3.11+ and preserves legacy reshaping on older versions. No analytical changes. Milad confirmed a fresh complete Persian run on December 29 with no errors and all charts rendering correctly.
- Live English notebook: all monthly, daily and management key/value validation checks passed on the user's MySQL server (756 months, 23,013 days, 35 management rows; all reported monthly differences 0.0). Persian notebook also ran without errors after the RTL correction.
- Presentation polish: README now includes navigation, research questions, dataset scope and key findings; optional bilingual regional Plotly chart validated against all 63 annual totals (zero differences), with exact hover values and monthly sample sizes. No notebooks or analytical data were changed.
- Earlier versions are retained separately; this release contains the final verified analysis.

- December 31 final walkthrough: approved Section 3.2 small-fire line panels (80–100% scale, separate agency definitions) and Section 4.2 coverage donut plus regional uncertain-day counts; same underlying values. Persian narrative polished for natural academic wording. Both language reports refreshed to match. All pre-MySQL analysis cells rerun independently; original live SQL verification retained, with no new import or SQL change.

- January 1, 2027: public portfolio preparation. Removed the internal course acceptance checklist from both notebooks; their data, code, saved outputs and all other narrative cells are unchanged. Source reuse notices document the verified data and image attribution.
