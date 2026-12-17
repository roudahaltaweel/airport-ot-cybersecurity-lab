from pymodbus.client import ModbusTcpClient
import time, datetime

PLC_IP = "172.20.20.10"
print("[SOC] Baggage System IDS started. Monitoring Modbus coils...")
c = ModbusTcpClient(PLC_IP, port=502)
c.connect()
last = None
while True:
    r = c.read_coils(address=0, count=8)
    if not r.isError():
        state = tuple(r.bits[:4])
        if last is not None and state != last:
            ts = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[ALERT] {ts} Unauthorized Modbus write detected!")
            print(f"         Belt Motor: {'ON' if state[0] else 'OFF'}  Sorting Gate: {'ON' if state[1] else 'OFF'}")
        last = state
    time.sleep(1)
