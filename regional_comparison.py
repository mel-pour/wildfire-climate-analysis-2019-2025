"""Optional presentation chart; reads the same committed GWIS data as the notebooks."""
from pathlib import Path

import pandas as pd
import plotly.express as px

BASE = Path(__file__).resolve().parent
monthly = pd.read_csv(BASE / "data" / "monthly_burned_area_2019_2025.csv")

# Keep the data in hectares; use millions only for the display axis.
annual = monthly.groupby(["country_iso3", "region", "year"], as_index=False).agg(
    burned_area_ha=("burned_area_ha", "sum"),
    months=("burned_area_ha", "count")
)
annual["area_million_ha"] = annual["burned_area_ha"] / 1_000_000

# Confirm that each regional annual total is based on all twelve months.
assert len(annual) == 63 and annual["months"].eq(12).all()
assert not monthly.duplicated(["region_id", "date"]).any()

country_names = {"USA": "United States", "CAN": "Canada", "AUS": "Australia"}
annual["country"] = annual["country_iso3"].map(country_names)

region_fa = {
    "California": "کالیفرنیا", "Oregon": "اورگن", "Washington": "واشینگتن",
    "British Columbia": "بریتیش کلمبیا", "Alberta": "آلبرتا",
    "Northwest Territories": "قلمروهای شمال غربی",
    "New South Wales": "نیو ساوت ولز", "Victoria": "ویکتوریا",
    "Western Australia": "استرالیای غربی"
}
country_fa = {"USA": "ایالات متحده", "CAN": "کانادا", "AUS": "استرالیا"}

fig = px.line(
    annual, x="year", y="area_million_ha", color="region",
    markers=True, custom_data=["country", "burned_area_ha", "months"],
    title="Annual mapped burned area across nine study regions (2019–2025)",
    labels={"year": "Calendar year", "area_million_ha": "Mapped burned area (million ha)",
            "region": "Study region"}
)
fig.update_traces(hovertemplate=(
    "%{fullData.name}<br>Country: %{customdata[0]}<br>Year: %{x}<br>"
    "Mapped burned area: %{customdata[1]:,.2f} ha<br>"
    "Monthly records: %{customdata[2]}<extra></extra>"
))
fig.update_xaxes(dtick=1)
fig.update_layout(hovermode="closest")
fig.write_html(BASE / "regional_comparison_en.html", include_plotlyjs=True)

# Use native Persian text in the browser. The underlying data is unchanged.
annual_fa = annual.copy()
annual_fa["region"] = annual_fa["region"].map(region_fa)
annual_fa["country"] = annual_fa["country_iso3"].map(country_fa)
assert annual_fa["region"].notna().all() and annual_fa["country"].notna().all()
fig_fa = px.line(
    annual_fa, x="year", y="area_million_ha", color="region",
    markers=True, custom_data=["country", "burned_area_ha", "months"],
    title="مساحت سوخته سالانه در نه منطقه مطالعه (۲۰۱۹ تا ۲۰۲۵)",
    labels={"year": "سال تقویمی", "area_million_ha": "مساحت سوخته (میلیون هکتار)",
            "region": "منطقه مطالعه"}
)
fig_fa.update_traces(hovertemplate=(
    "%{fullData.name}<br>کشور: %{customdata[0]}<br>سال: %{x}<br>"
    "مساحت سوخته: %{customdata[1]:,.2f} هکتار<br>"
    "تعداد رکورد ماهانه: %{customdata[2]}<extra></extra>"
))
fig_fa.update_xaxes(dtick=1)
fig_fa.update_layout(hovermode="closest")
fig_fa.write_html(BASE / "regional_comparison_fa.html", include_plotlyjs=True)

print("Saved English and Persian interactive charts (63 region-years, twelve monthly records each).")
