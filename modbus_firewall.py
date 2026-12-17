import socket, threading, datetime
LISTEN=("127.0.0.1",5020)
PLC=("172.20.20.10",502)
ALLOWLIST={"10.0.0.99"}          # authorized SCADA host(s) only
WRITE_FUNCS={5,6,15,16,22,23}    # Modbus write function codes
LOG="firewall_log.txt"
def ts(): return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def log(line):
    print(line)
    with open(LOG,"a") as f: f.write(line+"\n")
def handle(client, addr):
    cip=addr[0]
    try:
        plc=socket.socket(); plc.connect(PLC)
    except Exception as e:
        log(f"[{ts()}] [FW] PLC unreachable: {e}"); client.close(); return
    def c2p():
        while True:
            try: data=client.recv(1024)
            except: break
            if not data: break
            if len(data)>=8:
                fc=data[7]
                if fc in WRITE_FUNCS and cip not in ALLOWLIST:
                    log(f"[{ts()}] [FW] BLOCKED write (func {fc}) from {cip} - not on allowlist")
                    try:
                        resp=data[0:4]+b'\x00\x03'+data[6:7]+bytes([fc|0x80,0x01])
                        client.sendall(resp)
                    except: pass
                    continue
                else:
                    log(f"[{ts()}] [FW] ALLOWED func {fc} from {cip}")
            try: plc.sendall(data)
            except: break
    def p2c():
        while True:
            try: data=plc.recv(1024)
            except: break
            if not data: break
            try: client.sendall(data)
            except: break
    t1=threading.Thread(target=c2p,daemon=True); t2=threading.Thread(target=p2c,daemon=True)
    t1.start(); t2.start(); t1.join()
    client.close()
    try: plc.close()
    except: pass
log(f"[{ts()}] [FW] Modbus firewall active on {LISTEN[0]}:{LISTEN[1]} -> PLC {PLC[0]}:{PLC[1]}")
log(f"[{ts()}] [FW] Policy: reads allowed; writes allowed only from allowlist {sorted(ALLOWLIST)}")
s=socket.socket(); s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); s.bind(LISTEN); s.listen(5)
while True:
    c,a=s.accept()
    threading.Thread(target=handle,args=(c,a),daemon=True).start()
