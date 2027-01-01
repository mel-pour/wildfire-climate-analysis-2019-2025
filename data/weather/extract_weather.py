"""Read the public Earthmover ERA5 Icechunk snapshot in spatial tiles.
See https://registry.opendata.aws/earthmover-era5/ (CC BY 4.0).
Tiles are restartable; never fill missing values in the source with zero.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse, time, json
import icechunk, xarray as xr, zarr, pandas as pd, numpy as np
ROOT=Path(__file__).resolve().parent
SNAPSHOT='VKGPX45BPEQJMVZZXZEG'
START='2019-01-01'; END='2026-01-01'
COLS=['temp_mean_6h_c','temp_max_6h_c','rh_mean_6h_pct','wind_mean_6h_m_s','precip_24h_mm']
MASK=ROOT/'era5_grid_region_mask.csv'
PILOT=ROOT/'original_jul1_pilot.csv'
DAYS=pd.date_range(START,'2025-12-31',freq='D'); N=len(DAYS)
mask=pd.read_csv(MASK)
mask['i']=np.rint((90-mask.latitude)*4).astype(int); mask['j']=np.rint((mask.longitude%360)*4).astype(int)
mask['ti']=mask.i//12; mask['tj']=mask.j//12
regions=sorted(mask.region_id.unique())
weights=mask.groupby('region_id').area_weight.sum().reindex(regions).to_numpy()
OUT=ROOT/'tile_summaries'; OUT.mkdir(exist_ok=True)
zarr.config.set({'async.concurrency':4,'threading.max_workers':4})
storage=icechunk.s3_storage(bucket='earthmover-icechunk-era5',prefix='icechunkV2',region='us-east-1',anonymous=True)
repo=icechunk.Repository.open(storage)
sess=repo.readonly_session(snapshot_id=SNAPSHOT)
ds=xr.open_zarr(sess.store,group='single/temporal',consolidated=False,chunks=None)
assert sess.snapshot_id==SNAPSHOT
assert np.allclose(ds.latitude.values[mask.i],mask.latitude)
assert np.allclose(ds.longitude.values[mask.j],mask.longitude%360)
idx=ds.indexes['valid_time']; a=idx.get_loc(pd.Timestamp(START)); b=idx.get_loc(pd.Timestamp(END))
assert b-a==N*24 and (idx[a:b+1]==pd.date_range(START,END,freq='h')).all()
assert ds.tp.attrs['accumulation_comment'].startswith('accumulations are over 1 hour ending')
for v,unit in [('t2m','K'),('d2m','K'),('u10','m s**-1'),('v10','m s**-1'),('tp','m')]:
 assert ds[v].attrs['units']==unit

def tile(item):
 (ti,tj),g=item
 p=OUT/f'{ti}_{tj}.npz'
 if p.exists():
  with np.load(p) as data:
   assert data['snapshot'].item()==SNAPSHOT and data['sums'].shape==(len(regions),N,len(COLS))
  return str(p.name),'cached'
 t0=time.monotonic(); iloc=g.i.to_numpy()%12; jloc=g.j.to_numpy()%12
 def read(var,sl):
  x=ds[var].isel(valid_time=sl,latitude=slice(ti*12,ti*12+12),longitude=slice(tj*12,tj*12+12)).values[:,iloc,jloc].astype('float64')
  if not np.isfinite(x).all(): raise ValueError(f'Nonfinite {var} at tile {ti},{tj}')
  return x
 sl=slice(a,b,6)
 temp=read('t2m',sl).reshape(N,4,-1)-273.15
 dew=read('d2m',sl).reshape(N,4,-1)-273.15
 rh=np.clip(100*np.exp(17.625*dew/(243.04+dew)-17.625*temp/(243.04+temp)),0,100)
 u=read('u10',sl).reshape(N,4,-1); v=read('v10',sl).reshape(N,4,-1)
 precip=read('tp',slice(a+1,b+1)).reshape(N,24,-1)
 raw_precip_min=float(precip.min()); raw_precip_negative=int((precip<0).sum())
 metrics=np.stack([temp.mean(axis=1),temp.max(axis=1),rh.mean(axis=1),np.hypot(u,v).mean(axis=1),precip.sum(axis=1)*1000],axis=-1)
 sums=np.zeros((len(regions),N,len(COLS)),dtype='float64'); w=np.zeros(len(regions)); counts=np.zeros(len(regions),dtype=int)
 for r,region in enumerate(regions):
  selected=g.region_id.to_numpy()==region; w[r]=g.area_weight.to_numpy()[selected].sum(); counts[r]=selected.sum()
  if selected.any(): sums[r]=(metrics[:,selected,:]*g.area_weight.to_numpy()[selected][None,:,None]).sum(axis=1)
 part=p.with_suffix('.partial.npz'); np.savez_compressed(part,snapshot=SNAPSHOT,sums=sums,weights=w,counts=counts,precip_min=raw_precip_min,precip_negative=raw_precip_negative); part.replace(p)
 return p.name,round(time.monotonic()-t0,1)

def aggregate(only):
 sums=np.zeros((len(regions),N,len(COLS))); w=np.zeros(len(regions)); counts=np.zeros(len(regions),dtype=int); mn=0; neg=0
 for p in sorted(OUT.glob('*.npz')):
  with np.load(p) as d:
   assert d['snapshot'].item()==SNAPSHOT
   sums+=d['sums']; w+=d['weights']; counts+=d['counts']; mn=min(mn,float(d['precip_min'])); neg+=int(d['precip_negative'])
 expected=mask.groupby('region_id').size().reindex(regions).to_numpy()
 completed=np.isclose(w,weights,rtol=0,atol=1e-8)&(counts==expected)
 print('covered',dict(zip(regions,counts)), 'completed', [r for r,x in zip(regions,completed) if x], 'minimum raw hourly precip m',mn,'negative hourly grid values',neg,flush=True)
 result=[]
 for i,region in enumerate(regions):
  if not completed[i]: continue
  f=pd.DataFrame(sums[i]/w[i],columns=COLS); f.insert(0,'day_utc',DAYS); f.insert(1,'region_id',region); f['grid_cells']=counts[i]; result.append(f)
 if not result: return
 result=pd.concat(result,ignore_index=True); result.to_csv(ROOT/'region_weather_completed.csv',index=False,float_format='%.8f')
 old=pd.read_csv(PILOT).set_index('region_id'); current=result[result.day_utc==pd.Timestamp('2022-07-01')].set_index('region_id'); diff=current[COLS]-old.loc[current.index,COLS]
 print('pilot differences',diff.to_string(), 'maximum abs',diff.abs().max().to_dict(),flush=True)
 diff.to_csv(ROOT/'pilot_difference.csv')
 # The old pilot is rounded to 3 decimals; confirm tolerance allowing for float32 precision only.
 assert (diff.abs()<0.0015).all().all(), 'Weather values do not reproduce the original pilot'
 if not only:
  assert completed.all() and len(result)==23013 and not result.duplicated(['day_utc','region_id']).any()
  assert result[COLS].notna().all().all()
  assert (result.precip_24h_mm>=0).all()
  assert (result.temp_max_6h_c>=result.temp_mean_6h_c).all()
  assert result.rh_mean_6h_pct.between(0,100).all() and (result.wind_mean_6h_m_s>=0).all()
  (ROOT/'source_metadata.json').write_text(json.dumps({'snapshot':SNAPSHOT,'dataset_attrs':ds.attrs,'variable_attrs':{v:ds[v].attrs for v in ['t2m','d2m','u10','v10','tp']},'grid_counts':dict(zip(regions,counts.tolist())),'negative_hourly_grid_precip_values':neg,'min_hourly_precip_m':mn,'rows':len(result)},indent=2,default=str))

if __name__=='__main__':
 parser=argparse.ArgumentParser(); parser.add_argument('--region'); parser.add_argument('--workers',type=int,default=2); args=parser.parse_args()
 groups=list(mask.groupby(['ti','tj'])); jobs=[item for item in groups if not args.region or args.region in item[1].region_id.to_numpy()]
 print('Snapshot',SNAPSHOT,'tiles',len(jobs),'workers',args.workers,flush=True)
 start=time.monotonic()
 with ThreadPoolExecutor(max_workers=args.workers) as pool:
  futures=[pool.submit(tile,item) for item in jobs]
  for n,f in enumerate(as_completed(futures),1): print(n,len(jobs),f.result(),'elapsed',round(time.monotonic()-start,1),flush=True)
 aggregate(args.region)
