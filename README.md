# Airport OT/ICS Cybersecurity Lab

A hands-on Operational Technology (OT) security lab that simulates a **critical
infrastructure attack** on an airport **Baggage Handling System** (a PLC speaking
**Modbus TCP**), then **detects, defends against, investigates, and visualizes** it.

> **Sector-flexible:** edit `config.env` to re-skin the same scenario for
> Aviation, Oil & Gas, Banking, or Defense — the attack and defense logic stay identical.

## What this project demonstrates
- A full OT security lifecycle: **Recon -> Attack -> Detect -> Defend -> Investigate**
- Both offense and defense, including two defensive controls built from scratch
- A live SOC dashboard, forensic evidence collection, and MITRE ATT&CK mapping
- Reusable across critical-infrastructure sectors via a single config file

## Architecture

## Security lifecycle
| Phase       | Component          | Result                                            |
|-------------|--------------------|---------------------------------------------------|
| Recon       | nmap               | Discovered the PLC and open Modbus port 502       |
| Read        | read_plc.py        | Read Belt Motor / Sorting Gate coils              |
| Attack      | attack_belt.py     | Unauthorized Modbus write forced the system ON    |
| Detect      | ids_detector.py    | [ALERT] on unauthorized state change              |
| Defend      | defense_monitor.py | Auto-reverted the system to a safe state          |
| Prevent     | modbus_firewall.py | Blocked unauthorized writes at the protocol level |
| Visualize   | soc_dashboard.py   | Live threat console (SECURE / UNDER ATTACK)       |
| Investigate | run_incident.py    | Logged baseline, attack time, and evidence        |

## Defensive controls
- **Detective - IDS (`ids_detector.py`)**: polls the PLC and alerts on any unauthorized state change.
- **Responsive - Protective controller (`defense_monitor.py`)**: detects and reverts unauthorized writes, neutralizing the attack in real time.
- **Preventive - Modbus firewall (`modbus_firewall.py`)**: a protocol-aware allowlist proxy that inspects Modbus function codes, permits reads, and blocks write commands from non-allowlisted hosts.

## Components
| File | Purpose |
|------|---------|
| config.env | Active sector profile |
| config_aviation.env / config_oilgas.env | Swappable sector profiles |
| lab_profile.py | Loads and displays the active profile |
| main.st | PLC program (Structured Text, IEC 61131-3) |
| read_plc.py | Read PLC coils over Modbus |
| attack_belt.py | Unauthorized Modbus write (the attack) |
| ids_detector.py | SOC detector - alerts on unauthorized writes |
| defense_monitor.py | Protective controller - reverts unauthorized writes |
| modbus_firewall.py | Protocol-aware Modbus allowlist firewall |
| firewall_demo.py | Demonstrates the firewall blocking a write |
| soc_dashboard.py | Live SOC web dashboard |
| run_incident.py | Forensic incident logger |
| demo.sh | End-to-end demo of the whole lifecycle |
| docs/ | MITRE ATT&CK mapping, findings and recommendations |

## How to run

## Tech stack
Kali Linux (ARM64) · Docker · SimplePLC · Modbus TCP · pymodbus · nmap · Python

## Author
Rawda Ali — Cybersecurity student, Higher Colleges of Technology (HCT), UAE
