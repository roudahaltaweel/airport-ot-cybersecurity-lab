#!/usr/bin/env python3
"""Automated security tests for the airport OT lab. Prints numeric pass/fail results."""
import subprocess, time, sys
from pymodbus.client import ModbusTcpClient

PLC = ("172.20.20.10", 502)
FW  = ("127.0.0.1", 5020)
results = []

def record(name, passed, detail=""):
    results.append(passed)
    print(f"[{'PASS' if passed else 'FAIL'}] {name}  {detail}")

# T1: PLC reachable + baseline read
c = ModbusTcpClient(PLC[0], port=PLC[1]); c.connect()
r = c.read_coils(0, count=2)
record("T1 PLC baseline read", not r.isError(), f"coils={r.bits[:2] if not r.isError() else 'err'}")
c.close()

# T2: direct unauthenticated write is accepted (vulnerability confirmed)
c = ModbusTcpClient(PLC[0], port=PLC[1]); c.connect()
w = c.write_coil(0, True)
rr = c.read_coils(0, count=1)
vuln = (not w.isError()) and (not rr.isError()) and rr.bits[0]
record("T2 Unauthenticated write accepted", vuln, "attacker forced coil 0 ON (no auth)")
c.write_coil(0, False); c.close()

# Start the firewall for T3/T4
fw = subprocess.Popen([sys.executable, "modbus_firewall.py"],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(2)

# T3: read through firewall is allowed (with latency number)
c = ModbusTcpClient(FW[0], port=FW[1]); ok = c.connect()
t0 = time.time(); r = c.read_coils(0, count=2); ms = (time.time()-t0)*1000
record("T3 Read allowed via firewall", ok and not r.isError(), f"latency={ms:.1f} ms")
c.close()

# T4: write through firewall is blocked
c = ModbusTcpClient(FW[0], port=FW[1]); c.connect()
w = c.write_coil(0, True)
record("T4 Write blocked via firewall", w.isError(), "unauthorized source rejected")
c.close()

fw.terminate()

passed = sum(results); total = len(results)
print(f"\nRESULT: {passed}/{total} tests passed")
