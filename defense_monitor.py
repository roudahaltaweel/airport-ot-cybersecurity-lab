from pymodbus.client import ModbusTcpClient
import time, datetime, sys
PLC_IP="172.20.20.10"; SAFE=(False,False); LOG="defense_log.txt"
def ts(): return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
c=ModbusTcpClient(PLC_IP,port=502); c.connect()
print("[DEFENSE] Protective controller active. Safe state = Belt OFF / Gate OFF")
runtime=int(sys.argv[1]) if len(sys.argv)>1 else 0
start=time.time()
while True:
    r=c.read_coils(address=0,count=8)
    if not r.isError():
        belt,gate=bool(r.bits[0]),bool(r.bits[1])
        if (belt,gate)!=SAFE:
            c.write_coil(0,SAFE[0]); c.write_coil(1,SAFE[1])
            line=f"[{ts()}] [DEFENSE] Unauthorized write blocked -> reverted Belt/Gate to SAFE (OFF)"
            print(line)
            with open(LOG,"a") as f: f.write(line+"\n")
    if runtime and time.time()-start>runtime: break
    time.sleep(0.5)
c.close()
