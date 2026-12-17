cfg={}
with open("config.env") as f:
    for line in f:
        line=line.strip()
        if line and "=" in line and not line.startswith("#"):
            k,v=line.split("=",1); cfg[k.strip()]=v.strip()
print("="*54)
print(f"  ACTIVE LAB PROFILE: {cfg.get('SECTOR','?')}")
print("="*54)
print(f"  Site        : {cfg.get('SITE_NAME','?')}")
print(f"  OT System   : {cfg.get('OT_SYSTEM','?')}")
print(f"  Coil 0 (OT) : {cfg.get('OT_ASSET_1','?')}")
print(f"  Coil 1 (OT) : {cfg.get('OT_ASSET_2','?')}")
print(f"  IT System 1 : {cfg.get('IT_SYSTEM_1','?')}")
print(f"  IT System 2 : {cfg.get('IT_SYSTEM_2','?')}")
print("="*54)
print("  Attack / detection / forensics logic is identical across")
print("  sectors; only config.env changes to re-skin the lab.")
print("="*54)
