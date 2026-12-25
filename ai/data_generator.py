#!/usr/bin/env python3
"""Generate labelled Modbus-traffic feature windows for the airport OT lab.
Normal operation plus four attack types, summarised as behavioural features.
Uses our own OT data (unlike the borrowed 2015 dataset used in the SOC course)."""
import csv, os, random
import numpy as np
rng = np.random.default_rng(42); random.seed(42)
os.makedirs("data", exist_ok=True)
READS = [1, 2, 3, 4]; WRITES = [5, 6, 15, 16]

def window_features(cmds, duration):
    n = len(cmds); times = sorted(c[2] for c in cmds)
    iats = np.diff(times) if n > 1 else np.array([duration])
    reads = sum(1 for c in cmds if c[0] in READS)
    writes = sum(1 for c in cmds if c[0] in WRITES)
    fcs = {c[0] for c in cmds}; targets = {c[1] for c in cmds}
    return {"n_commands": n, "cmd_rate": round(n/duration,3),
            "read_ratio": round(reads/n,3) if n else 0.0, "write_count": writes,
            "unique_fc": len(fcs), "distinct_targets": len(targets),
            "mean_iat": round(float(np.mean(iats)),4), "std_iat": round(float(np.std(iats)),4)}

def gen_normal():
    duration = rng.uniform(2.0,3.0); rate = rng.uniform(1.0,3.0); n = max(2,int(rate*duration))
    base = np.sort(rng.uniform(0,duration,n)); times = np.clip(base+rng.normal(0,0.02,n),0,duration)
    cmds=[]
    for t in times:
        if rng.random()<0.03: cmds.append((random.choice(WRITES), rng.integers(0,2), t))
        else: cmds.append((random.choice([1,3]), rng.integers(0,4), t))
    return window_features(cmds,duration),0,"normal"

def gen_recon():
    duration=rng.uniform(2.0,3.0); n=int(rng.uniform(15,40)); times=np.sort(rng.uniform(0,duration,n))
    cmds=[(random.choice(READS),int(rng.integers(0,30)),t) for t in times]
    return window_features(cmds,duration),1,"recon"

def gen_flood():
    duration=rng.uniform(2.0,3.0); n=int(rng.uniform(60,150)); times=np.sort(rng.uniform(0,duration,n))
    cmds=[(random.choice(READS+WRITES),int(rng.integers(0,4)),t) for t in times]
    return window_features(cmds,duration),1,"flood"

def gen_write():
    duration=rng.uniform(2.0,3.0); n=int(rng.uniform(4,12)); times=np.sort(rng.uniform(0,duration,n))
    cmds=[(random.choice(WRITES),int(rng.integers(0,2)),t) for t in times]
    return window_features(cmds,duration),1,"write"

def gen_stealth():
    duration=rng.uniform(2.0,3.0); n=int(rng.uniform(3,8)); times=np.sort(rng.uniform(0,duration,n))
    cmds=[]
    for i,t in enumerate(times):
        if i in (1,) and len(times)>2: cmds.append((random.choice(WRITES),int(rng.integers(0,2)),t))
        else: cmds.append((random.choice([1,3]),int(rng.integers(0,6)),t))
    return window_features(cmds,duration),1,"stealth"

rows=[]
for _ in range(2000): rows.append(gen_normal())
for _ in range(300): rows.append(gen_recon())
for _ in range(300): rows.append(gen_flood())
for _ in range(300): rows.append(gen_write())
for _ in range(300): rows.append(gen_stealth())
rng.shuffle(rows)
cols=["n_commands","cmd_rate","read_ratio","write_count","unique_fc","distinct_targets","mean_iat","std_iat","src_authorized","label","attack_type"]
with open("data/modbus_traffic.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for feat,label,atype in rows:
        feat=dict(feat); feat["label"]=label; feat["attack_type"]=atype
        feat["src_authorized"]=1 if label==0 else 0
        w.writerow(feat)
n_norm=sum(1 for r in rows if r[1]==0)
print(f"wrote data/modbus_traffic.csv  rows={len(rows)}  normal={n_norm}  attack={len(rows)-n_norm}")
