#!/bin/bash
BAR="======================================================"
clear
echo "$BAR"; echo "   AIRPORT OT/ICS CYBERSECURITY LAB - LIVE DEMO"; echo "   Rawda Ali"; echo "$BAR"
sleep 3
echo; echo ">>> [1/6] Active sector profile"; sleep 1
python3 lab_profile.py; sleep 4
echo; echo ">>> [2/6] Normal operation - reading the baggage PLC"; sleep 1
python3 read_plc.py; sleep 4
echo; echo ">>> [3/6] RECON - scanning the OT asset for Modbus"; sleep 1
nmap -p 502 172.20.20.10; sleep 3
echo; echo ">>> [4/6] ATTACK - unauthorized Modbus write forces system ON"; sleep 1
python3 attack_belt.py; sleep 4
echo; echo ">>> [5/6] DEFENSE - protective controller reverts the attack"; sleep 1
timeout 4 python3 defense_monitor.py
python3 read_plc.py; sleep 4
echo; echo ">>> [6/6] FORENSIC EVIDENCE - logged with time, source, port"; sleep 1
tail -n 5 defense_log.txt; sleep 4
echo; echo "$BAR"; echo "   Recon -> Attack -> Detect -> Defend -> Investigate"; echo "   github.com/roudahaltaweel/airport-ot-cybersecurity-lab"; echo "$BAR"
