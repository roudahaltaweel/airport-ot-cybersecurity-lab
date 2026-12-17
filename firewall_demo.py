from pymodbus.client import ModbusTcpClient
print(">>> Attacker connects THROUGH the firewall (127.0.0.1:5020)")
c=ModbusTcpClient("127.0.0.1",port=5020); c.connect()
r=c.read_coils(address=0,count=4)
print("READ  (monitoring)   :", "ALLOWED -> "+str(list(r.bits[:4])) if not r.isError() else "blocked")
w=c.write_coil(0,True)
print("WRITE (force Belt ON) :", "BLOCKED by firewall" if w.isError() else "WENT THROUGH (bad!)")
c.close()
