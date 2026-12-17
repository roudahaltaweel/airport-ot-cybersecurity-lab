# Airport OT/ICS Cybersecurity Lab

A hands-on Operational Technology (OT) security lab that simulates a **critical
infrastructure attack** against an airport **Baggage Handling System** — then
detects, investigates, and documents it. Built on Kali Linux, Docker, and a
real PLC speaking **Modbus TCP**.

> The lab is **sector-flexible**: edit `config.env` to re-skin the same scenario
> for Aviation, Oil & Gas, Banking, or Defense — the attack, detection, and
> forensics stay identical.

## Why this project
OT protocols like Modbus have **no authentication or encryption**, yet they
control physical, safety-critical systems. This lab shows the full lifecycle an
OT defender must understand: recon -> attack -> detection -> forensics -> defense.

## Architecture

## Attack chain
| Phase      | Tool            | Result                                   |
|------------|-----------------|------------------------------------------|
| Recon      | nmap            | Discovered PLC + open Modbus port 502    |
| Read       | read_plc.py     | Read Belt Motor / Sorting Gate coils     |
| Attack     | attack_belt.py  | Unauthorized Modbus write — forced system ON |
| Detection  | ids_detector.py | [ALERT] on unauthorized state change     |
| Forensics  | run_incident.py | Logged baseline, attack time, evidence   |

Full ATT&CK mapping: `docs/MITRE_ATTACK.md` — Findings & defenses: `docs/FINDINGS.md`

## Repo structure

## How to run
```bash
# 1. Start the PLC (Docker)
docker start baggage-plc

# 2. Read normal state
python3 read_plc.py

# 3. Run the attack
python3 attack_belt.py

# 4. In another terminal, run detection, then re-run the attack
python3 ids_detector.py

# 5. Full incident (baseline -> attack -> evidence)
python3 run_incident.py
```

## Tech stack
Kali Linux (ARM64) · Docker · SimplePLC · Modbus TCP · pymodbus · nmap · Python

## Author
Rawda Ali — Cybersecurity student, Higher Colleges of Technology (HCT), UAE
