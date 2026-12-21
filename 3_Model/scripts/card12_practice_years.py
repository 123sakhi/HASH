"""Card 12 support: compare card 02, card 11 and three fixes on the validation year and two practice years,
and each model's Kaggle-year level against the actual 2017/18 level. Run from the repo root:
    uv run python 3_Model/scripts/card12_practice_years.py
"""
import numpy as np, pandas as pd
d=pd.read_csv("0_DataPreparation/prepared_data.csv",parse_dates=["Datum"])
d=d.merge(pd.read_csv("0_DataPreparation/saikiran-school-holidays-feature.csv",parse_dates=["Datum"]),on="Datum",how="left")
d["trend"]=(d.Datum-pd.Timestamp("2013-07-01")).dt.days/365.25
W=["Temperatur","Bewoelkung","Windgeschwindigkeit","precipitation"]; EV=["is_holiday","day_before_holiday","christmas_eve","new_years_eve","KielerWoche"]
def X(r,extra):
    wd=pd.get_dummies(r.weekday_num.astype(int),prefix="wd").reindex(columns=[f"wd_{i}" for i in range(1,7)],fill_value=0)
    m=pd.get_dummies(r.month.astype(int),prefix="m").reindex(columns=[f"m_{i}" for i in range(2,13)],fill_value=0)
    x=pd.concat([wd,m,r[extra]],axis=1).astype(float); x.insert(0,"const",1.0); return x
def model(tr,te,extra,anchor=False):
    end=tr.Datum.max(); frozen=tr.trend.max(); p=pd.Series(np.nan,index=te.index)
    for g in range(1,7):
        f=tr[tr.Warengruppe==g]; v=te[te.Warengruppe==g].copy()
        if "trend" in extra: v["trend"]=v.trend.clip(upper=frozen)
        xf=X(f,extra); keep=xf.columns[(xf!=0).any()]
        beta=np.linalg.lstsq(xf[keep].to_numpy(),np.log(f.Umsatz.to_numpy()),rcond=None)[0]
        shift=0.0
        if anchor:
            last=f[f.Datum>end-pd.Timedelta(days=365)]
            shift=np.mean(np.log(last.Umsatz.to_numpy())-xf.loc[last.index,keep].to_numpy()@beta)
        p[v.index]=np.exp(X(v,extra)[keep].to_numpy()@beta+shift)
    return p
def mape(p,y): return 100*((p-y).abs()/y).mean()
def bias(p,y,g): m=y.index.isin(g); return 100*(p[m].sum()/y[m].sum()-1)
splits=[("validation 2017/18","2016-07-31","2017-08-01","2018-07-31"),("practice 2016/17","2015-07-31","2016-08-01","2017-07-31"),("practice 2015/16","2014-07-31","2015-08-01","2016-07-31")]
models={"card 02":(EV,False),"card 11":(EV+W+["school_holiday","trend"],False),"A no trend":(EV+W+["school_holiday"],False),"B re-anchored trend":(EV+W+["school_holiday","trend"],True)}
tr_all=d[d.set=="train"]
for name,(extra,anc) in models.items():
    row=[]
    for lab,_,s,e in splits:
        tr=tr_all[tr_all.Datum<s]; te=tr_all[tr_all.Datum.between(s,e)]
        p=model(tr,te,extra,anc); row.append(f"{mape(p,te.Umsatz):5.2f} (bread {bias(p,te.Umsatz,te.index[te.Warengruppe==1]):+5.1f}%)")
    print(f"{name:22s}"," | ".join(row))
print("columns:", [s[0] for s in splits])
print()
for name,(extra,anc) in {"C no trend, level = last year":(EV+W+["school_holiday"],True)}.items():
    row=[]
    for lab,_,s,e in splits:
        tr=tr_all[tr_all.Datum<s]; te=tr_all[tr_all.Datum.between(s,e)]
        p=model(tr,te,extra,anc); row.append(f"{mape(p,te.Umsatz):5.2f} (bread {bias(p,te.Umsatz,te.index[te.Warengruppe==1]):+5.1f}%)")
    print(f"{name:22s}"," | ".join(row))
# Kaggle-year level of each model vs actual 2017/18 level
te=d[d.set=="test"]; last=tr_all[tr_all.Datum>="2017-08-01"]
for name,(extra,anc) in {**models,"C no trend, level = last year":(EV+W+["school_holiday"],True)}.items():
    p=model(tr_all,te,extra,anc)
    print(f"{name:30s} forecast 2018/19 vs actual 2017/18 daily mean: ", (100*(p.groupby(te.product_group).mean()/last.groupby('product_group').Umsatz.mean()-1)).round(1).to_dict())
