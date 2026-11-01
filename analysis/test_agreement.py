import math, random, numpy as np, pandas as pd, krippendorff
from agreement import kripp_alpha, gwet_ac1, pct_agreement
from irrCAC.raw import CAC
N=None
# Krippendorff (2011) "Computing Krippendorff's Alpha-Reliability", 4 observers x 12 units
A=[1,2,3,3,2,1,4,1,2,N,N,N]; B=[1,2,3,3,2,2,4,1,2,5,N,3]; C=[N,3,3,3,2,3,4,2,2,5,1,N]; D=[1,2,3,3,2,4,4,1,2,5,1,N]
units=[[A[i],B[i],C[i],D[i]] for i in range(12)]
rel=np.array([[np.nan if v is None else v for v in r] for r in (A,B,C,D)],dtype=float)
for lvl in ("nominal","ordinal","interval"):
    mine=kripp_alpha(units,lvl); ref=krippendorff.alpha(reliability_data=rel,level_of_measurement=lvl)
    print(f"{lvl:9s} mine={mine:.4f} package={ref:.4f}")
    assert abs(mine-ref)<1e-9
# AC1 vs irrCAC on random data with missing, 3 raters, categories 0..2
rng=random.Random(1)
for trial in range(5):
    truth=[rng.choice([0,0,0,1,2]) for _ in range(210)]
    us=[]
    for t in truth:
        row=[]
        for r in range(3):
            v=t if rng.random()<0.75 else rng.choice([0,1,2])
            if rng.random()<0.08: v=None
            row.append(v)
        us.append(row)
    df=pd.DataFrame([[np.nan if v is None else v for v in u] for u in us],columns=["r1","r2","r3"])
    ref=CAC(df,categories=[0,1,2]).gwet()["est"]["coefficient_value"]
    mine=gwet_ac1(us,[0,1,2])
    a_mine=kripp_alpha(us,"ordinal"); a_ref=krippendorff.alpha(reliability_data=df.T.values.astype(float),level_of_measurement="ordinal")
    print(f"trial {trial}: AC1 mine={mine:.4f} irrCAC={ref:.4f} | alpha mine={a_mine:.4f} pkg={a_ref:.4f}")
    assert abs(mine-ref)<1e-3 and abs(a_mine-a_ref)<1e-9
# perfect agreement
us=[[v,v,v] for v in [0,1,2]*70]
print("perfect:",kripp_alpha(us,"ordinal"),gwet_ac1(us,[0,1,2]),pct_agreement(us))
# no variation: alpha undefined (NaN), as the krippendorff package refuses such data
z=[[0,0,0] for _ in range(35)]
assert math.isnan(kripp_alpha(z,"ordinal")), "alpha must be undefined without variation"
print("no variation: alpha =", kripp_alpha(z,"ordinal"), "(undefined)")
print("ALL TESTS PASSED")
