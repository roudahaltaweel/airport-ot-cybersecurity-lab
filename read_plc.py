from pymodbus.client import ModbusTcpClient

PLC_IP = "172.20.20.10"
c = ModbusTcpClient(PLC_IP, port=502)
c.connect()
print("=== Baggage Handling System - Live Status ===")
coils = c.read_coils(address=0, count=8)
if not coils.isError():
    print("Belt Motor   (coil 0):", "ON" if coils.bits[0] else "OFF")
    print("Sorting Gate (coil 1):", "ON" if coils.bits[1] else "OFF")
    print("Raw coils:", coils.bits[:8])
else:
    print("Read error:", coils)
c.close()
