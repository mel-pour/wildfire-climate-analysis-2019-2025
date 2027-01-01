import re,subprocess
from pathlib import Path
import pandas as pd
r=Path(__file__).parent
base='https://openmaps.gov.bc.ca/geo/pub/WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_INCIDENTS_SP/ows'
n=int(re.search(r'numberMatched="(\d+)"',(r/'bc_wfs_full_count.xml').read_text()).group(1))
p=[]
for start in range(0,n,10000):
    o=r/f'bc_wfs_{start:05d}.csv'
    args=['curl','-fsSL','--max-time','90','-G',base]
    for x in ['service=WFS','version=2.0.0','request=GetFeature','typeNames=pub:WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_INCIDENTS_SP','CQL_FILTER=FIRE_YEAR BETWEEN 2019 AND 2025','propertyName=FIRE_NUMBER,FIRE_YEAR,RESPONSE_TYPE_DESC,IGNITION_DATE,FIRE_OUT_DATE,FIRE_TYPE,CURRENT_SIZE,FIRE_CAUSE','outputFormat=csv','sortBy=OBJECTID A',f'startIndex={start}','count=10000']:
        args+=['--data-urlencode',x]
    subprocess.run(args+['-o',str(o)],check=True)
    t=pd.read_csv(o);print(start,len(t),flush=True);p.append(t)
df=pd.concat(p,ignore_index=True)
assert len(df)==n and df.OBJECTID.nunique()==n,(len(df),df.OBJECTID.nunique(),n)
df.to_csv(r/'bc_wfs_verified_incidents.csv',index=False)
print('Verified',n,'unique records, year coverage',sorted(df.FIRE_YEAR.unique()))
