#!/usr/bin/env python3
"""Compare RULE vs AI vs BOTH on the same held-out test set."""
import csv, numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
FEATURES=["n_commands","cmd_rate","read_ratio","write_count","unique_fc","distinct_targets","mean_iat","std_iat"]
rows=list(csv.DictReader(open("data/modbus_traffic.csv")))
X=np.array([[float(r[c]) for c in FEATURES] for r in rows])
y=np.array([int(r["label"]) for r in rows]); atype=np.array([r["attack_type"] for r in rows])
wcount=np.array([float(r["write_count"]) for r in rows]); authz=np.array([int(r["src_authorized"]) for r in rows])
rng=np.random.default_rng(42); norm_idx=np.where(y==0)[0]; rng.shuffle(norm_idx)
cut=int(len(norm_idx)*0.7); train_idx=norm_idx[:cut]
test_idx=np.concatenate([norm_idx[cut:], np.where(y==1)[0]])
scaler=StandardScaler().fit(X[train_idx])
clf=IsolationForest(n_estimators=200,contamination=0.02,random_state=42).fit(scaler.transform(X[train_idx]))
yte=y[test_idx]; ate=atype[test_idx]
rule=((wcount[test_idx]>0)&(authz[test_idx]==0)).astype(int)
ai=(clf.predict(scaler.transform(X[test_idx]))==-1).astype(int)
both=((rule==1)|(ai==1)).astype(int)
def sc(p):
    TP=int(((p==1)&(yte==1)).sum()); FN=int(((p==0)&(yte==1)).sum())
    FP=int(((p==1)&(yte==0)).sum()); TN=int(((p==0)&(yte==0)).sum())
    return TP/(TP+FN)*100, FP/(FP+TN)*100
print(f"{'Detector':10} {'Detection':>10} {'FalsePos':>9}")
for name,p in [("RULE",rule),("AI",ai),("BOTH",both)]:
    d,f=sc(p); print(f"{name:10} {d:>9.1f}% {f:>8.1f}%")
print(f"\n{'Attack':9} {'RULE':>6} {'AI':>6} {'BOTH':>6}")
for k in ["recon","flood","write","stealth"]:
    m=(ate==k); print(f"{k:9} {rule[m].mean()*100:>5.0f}% {ai[m].mean()*100:>5.0f}% {both[m].mean()*100:>5.0f}%")
