![Airport OT/ICS Cybersecurity Lab](banner.png)

![License](https://img.shields.io/badge/License-MIT-2ea44f) ![Python](https://img.shields.io/badge/Python-3.x-3776ab) ![Platform](https://img.shields.io/badge/Platform-Kali%20%2B%20Docker-2496ed) ![Protocol](https://img.shields.io/badge/Protocol-Modbus%20TCP-e67e22) ![MITRE](https://img.shields.io/badge/MITRE%20ATT%26CK-ICS-c0392b)

# Airport OT/ICS Cybersecurity Lab

A hands-on Operational Technology (OT) security lab that simulates a **critical
infrastructure attack** on an airport **Baggage Handling System** (a PLC speaking
**Modbus TCP**), then **detects, defends against, investigates, and visualizes** it.

> **Sector-flexible:** edit config.env to re-skin the same scenario for Aviation,
> Oil & Gas, Banking, or Defense — the attack and defense logic stay identical.

## Demo video

[Watch the narrated walkthrough](airport_ot_lab_demo_motion2.mp4) - recon, attack, detection, response, prevention, stealth (T0832), forensics, and the IEC 62443 mapping.

[![Watch the demo](banner.png)](airport_ot_lab_demo_motion2.mp4)

## What this project demonstrates
- A full OT security lifecycle: **Recon -> Attack -> Detect -> Defend -> Investigate**
- Both offense and defense, including three defensive controls built from scratch
- A live SOC dashboard, forensic evidence collection, and MITRE ATT&CK mapping
- Reusable across critical-infrastructure sectors via a single config file

## Architecture
![Architecture](architecture.png)

## Attack lifecycle
![Attack lifecycle](attack-chain.png)

| Phase       | Component          | Result                                            |
|-------------|--------------------|---------------------------------------------------|
| Recon       | nmap               | Discovered the PLC and open Modbus port 502       |
| Read        | read_plc.py        | Read Belt Motor / Sorting Gate coils              |
| Attack      | attack_belt.py     | Unauthorized Modbus write forced the system ON    |
| Detect      | ids_detector.py    | Alert on unauthorized state change                |
| Defend      | defense_monitor.py | Auto-reverted the system to a safe state          |
| Prevent     | modbus_firewall.py | Blocked unauthorized writes at the protocol level |
| Visualize   | soc_dashboard.py   | Live threat console (SECURE / UNDER ATTACK)       |
| Investigate | run_incident.py    | Logged baseline, attack time, and evidence        |

## Defensive controls
![Protective controller](defense.png)

- **Detective — IDS (ids_detector.py):** polls the PLC and alerts on any unauthorized state change.
- **Responsive — Protective controller (defense_monitor.py):** detects and reverts unauthorized writes in real time.
- **Preventive — Modbus firewall (modbus_firewall.py):** a protocol-aware allowlist proxy that permits reads and blocks unauthorized writes.

## Live SOC dashboard
![SOC dashboard](soc-dashboard.png)

A real-time threat console showing system status (SECURE / UNDER ATTACK) and the security event log.

## Components
| File | Purpose |
|------|---------|
| config.env / config_aviation.env / config_oilgas.env | Sector profiles (swappable) |
| lab_profile.py | Loads and displays the active profile |
| read_plc.py | Read PLC coils over Modbus |
| attack_belt.py | Unauthorized Modbus write (the attack) |
| stealth_attack.py / hmi_view.py | Manipulation of View (spoofs the HMI display) |
| ids_detector.py | SOC detector — alerts on unauthorized writes |
| defense_monitor.py | Protective controller — reverts unauthorized writes |
| modbus_firewall.py / firewall_demo.py | Protocol-aware Modbus firewall |
| soc_dashboard.py | Live SOC web dashboard |
| run_incident.py | Forensic incident logger |
| demo.sh / setup.sh | End-to-end demo and one-command setup |
| docs/ | MITRE mapping, findings, and incident report |

## How to run

    bash setup.sh                     # build networks + PLC (fresh machine)
    python3 attack_belt.py            # run the attack
    python3 defense_monitor.py        # active defense
    python3 modbus_firewall.py        # protocol-aware firewall
    python3 soc_dashboard.py          # SOC dashboard at http://127.0.0.1:8000
    bash demo.sh                      # full end-to-end demo

## Tech stack
Kali Linux (ARM64) · Docker · SimplePLC · Modbus TCP · pymodbus · nmap · Python

## Author
Rawda Ali — Cybersecurity student, Higher Colleges of Technology (HCT), UAE
