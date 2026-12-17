from pymodbus.client import ModbusTcpClient
PLC="172.20.20.10"
c=ModbusTcpClient(PLC,port=502); c.connect()
r=c.read_holding_registers(address=0,count=2)
reg=r.registers if not r.isError() else [0,0]
belt="ON" if reg[0] else "OFF"
gate="ON" if reg[1] else "OFF"
print("==== OPERATOR HMI (reads display registers) ====")
print(f"  Belt Motor  : {belt}")
print(f"  Sorting Gate: {gate}")
print("  System status: NORMAL" if belt=="OFF" and gate=="OFF" else "  System status: ALARM")
c.close()
