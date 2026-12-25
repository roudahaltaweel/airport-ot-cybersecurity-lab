#!/usr/bin/env python3
"""Train an Isolation Forest on NORMAL traffic only, evaluate on held-out normal + attacks."""
import csv, numpy as np, pickle
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
FEATURES=["n_commands","cmd_rate","read_ratio","write_count","unique_fc","distinct_targets","mean_iat","std_iat"]
rows=list(csv.DictReader(open("data/modbus_traffic.csv")))
X=np.array([[float(r[c]) for c in FEATURES] for r in rows])
y=np.array([int(r["label"]) for r in rows]); atype=np.array([r["attack_type"] for r in rows])
rng=np.random.default_rng(42); norm_idx=np.where(y==0)[0]; rng.shuffle(norm_idx)
cut=int(len(norm_idx)*0.7); train_idx=norm_idx[:cut]
test_idx=np.concatenate([norm_idx[cut:], np.where(y==1)[0]])
scaler=StandardScaler().fit(X[train_idx])
clf=IsolationForest(n_estimators=200,contamination=0.02,random_state=42).fit(scaler.transform(X[train_idx]))
pred=(clf.predict(scaler.transform(X[test_idx]))==-1).astype(int)
yte=y[test_idx]; ate=atype[test_idx]
TP=int(((pred==1)&(yte==1)).sum()); FN=int(((pred==0)&(yte==1)).sum())
FP=int(((pred==1)&(yte==0)).sum()); TN=int(((pred==0)&(yte==0)).sum())
print("=== Isolation Forest (trained on normal only) ===")
print(f"Confusion:  TP={TP}  FN={FN}  FP={FP}  TN={TN}")
print(f"Detection rate: {TP/(TP+FN)*100:.1f}%   False positive rate: {FP/(FP+TN)*100:.1f}%   Precision: {TP/(TP+FP)*100:.1f}%")
print("Detection by attack type:")
for k in ["recon","flood","write","stealth"]:
    m=(ate==k)
    if m.sum(): print(f"  {k:8} {int(pred[m].sum())}/{int(m.sum())} ({pred[m].mean()*100:.0f}%)")
pickle.dump({"clf":clf,"scaler":scaler,"features":FEATURES}, open("data/model.pkl","wb"))
print("saved data/model.pkl")
