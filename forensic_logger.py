from pymodbus.client import ModbusTcpClient
import time, datetime

PLC_IP = "172.20.20.10"
LOG = "incident_log.txt"
print("[FORENSICS] Evidence logger started. Writing to", LOG)
c = ModbusTcpClient(PLC_IP, port=502)
c.connect()
last = None
with open(LOG, "a") as f:
    f.write(f"\n=== Investigation session started {datetime.datetime.now()} ===\n")
while True:
    r = c.read_coils(address=0, count=8)
    if not r.isError():
        state = tuple(r.bits[:4])
        if last is not None and state != last:
            ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            line = f"[{ts}] EVIDENCE: Coil changed -> Belt={'ON' if state[0] else 'OFF'} Gate={'ON' if state[1] else 'OFF'} (attacker: 172.20.20.1)"
            print(line)
            with open(LOG, "a") as f:
                f.write(line + "\n")
        last = state
    time.sleep(1)
