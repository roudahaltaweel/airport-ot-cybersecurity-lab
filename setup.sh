#!/bin/bash
# One-command setup for the Airport OT/ICS Cybersecurity Lab
set -e
echo "[setup] Creating IT and OT Docker networks..."
docker network create --subnet=172.20.10.0/24 airport-it 2>/dev/null || echo "  airport-it already exists"
docker network create --subnet=172.20.20.0/24 airport-ot 2>/dev/null || echo "  airport-ot already exists"
echo "[setup] Starting the baggage handling PLC (SimplePLC)..."
docker rm -f baggage-plc 2>/dev/null || true
docker run -d --name baggage-plc --network airport-ot --ip 172.20.20.10 -p 502:502 -p 8080:8080 -p 4840:4840 tommyhbe/simpleplc:2.0.0-dev
echo "[setup] Installing Python dependencies..."
pip install --break-system-packages pymodbus >/dev/null 2>&1 || pip install pymodbus
echo "[setup] Done. PLC ready at 172.20.20.10 (Modbus 502, web 8080, OPC UA 4840)."
echo "[setup] Next: load main.st into the PLC web panel at http://127.0.0.1:8080"
