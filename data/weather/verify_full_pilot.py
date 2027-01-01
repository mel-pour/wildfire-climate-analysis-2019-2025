from pathlib import Path
import pandas as pd,numpy as np
root=Path(__file__).resolve().parent
w=pd.read_csv(root/'weather_daily_2019_2025.csv');p=pd.read_csv(root/'original_july_2022_pilot.csv')
key=['day_utc','region_id']; cols=['temp_mean_6h_c','temp_max_6h_c','rh_mean_6h_pct','wind_mean_6h_m_s','precip_24h_mm']
assert len(w)==23013 and not w.duplicated(key).any() and not w[cols].isna().any().any()
calendar=pd.read_csv(root.parent/'expected_region_days_2019_2025.csv')
assert len(calendar.merge(w,on=key,validate='one_to_one'))==23013
m=w.merge(p,on=key,validate='one_to_one',suffixes=('_new','_pilot'))
assert len(m)==279 and m.grid_cells_new.eq(m.grid_cells_pilot).all()
for c in cols: m[c]=m[c+'_new']-m[c+'_pilot']
print('Maximum absolute differences for all 279 July pilot rows:');print(m[cols].abs().max())
m[key+cols].to_csv(root/'pilot_all_279_difference.csv',index=False)
assert (m[cols].abs()<0.0015).all().all(), 'Review differences before treating the archive as equivalent.'
print('All 1,395 values match within tolerance (original rounded to three decimals).')
