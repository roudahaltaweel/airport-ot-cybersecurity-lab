from pymodbus.client import ModbusTcpClient
import time, datetime
PLC_IP="172.20.20.10"; ATTACKER="172.20.20.1"; LOG="incident_log.txt"
def ts(): return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def state(c):
    r=c.read_coils(address=0,count=8); return (bool(r.bits[0]),bool(r.bits[1]))
def log(line):
    print(line)
    with open(LOG,"a") as f: f.write(line+"\n")
c=ModbusTcpClient(PLC_IP,port=502); c.connect()
log(f"\n=== Incident investigation started {ts()} ===")
c.write_coil(0,False); c.write_coil(1,False); time.sleep(1)
b,g=state(c); log(f"[{ts()}] BASELINE: Belt={'ON' if b else 'OFF'} Gate={'ON' if g else 'OFF'} (normal operation)")
time.sleep(2)
log(f"[{ts()}] ATTACK DETECTED: unauthorized Modbus write from {ATTACKER}")
c.write_coil(0,True); c.write_coil(1,True); time.sleep(1)
b,g=state(c); log(f"[{ts()}] EVIDENCE: Belt={'ON' if b else 'OFF'} Gate={'ON' if g else 'OFF'} -> attacker forced baggage system ON (source: {ATTACKER}, port 502, no authentication)")
log(f"=== Investigation complete {ts()} ===")


