from http.server import BaseHTTPRequestHandler, HTTPServer
from pymodbus.client import ModbusTcpClient
import datetime, html, os
PLC_IP="172.20.20.10"; PORT=8000
def read_plc():
    try:
        c=ModbusTcpClient(PLC_IP,port=502)
        if not c.connect(): return None,None,False
        r=c.read_coils(address=0,count=8); c.close()
        if r.isError(): return None,None,False
        return bool(r.bits[0]),bool(r.bits[1]),True
    except Exception: return None,None,False
def tail(path,n=10):
    if not os.path.exists(path): return []
    with open(path) as f:
        lines=[l.rstrip() for l in f if l.strip() and not l.startswith("===")]
    return lines[-n:]
def page():
    belt,gate,online=read_plc()
    if not online: status,color="PLC OFFLINE","#888"
    elif belt is False and gate is False: status,color="SECURE","#2ecc71"
    else: status,color="UNDER ATTACK","#e74c3c"
    rows=""
    for l in (tail("incident_log.txt")+tail("defense_log.txt"))[-20:]:
        rows+=f"<tr><td>{html.escape(l)}</td></tr>"
    now=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    bs="ON" if belt else "OFF" if belt is not None else "?"
    gs="ON" if gate else "OFF" if gate is not None else "?"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta http-equiv="refresh" content="2"><title>Airport SOC</title>
<style>body{{background:#0d1117;color:#e6edf3;font-family:monospace;margin:0;padding:24px}}h1{{color:#58a6ff}}
.cards{{display:flex;gap:16px;margin:16px 0}}.card{{background:#161b22;border:1px solid #30363d;border-radius:8px;padding:16px;flex:1}}
.status{{font-size:28px;font-weight:bold;color:{color}}}.lbl{{color:#8b949e;font-size:12px;text-transform:uppercase}}
.val{{font-size:22px;font-weight:bold}}table{{width:100%;border-collapse:collapse;margin-top:12px;font-size:13px}}
td{{border-bottom:1px solid #21262d;padding:6px 8px}}.foot{{color:#8b949e;font-size:11px;margin-top:16px}}</style></head><body>
<h1>Airport SOC — Baggage Handling System Monitor</h1>
<div class="cards"><div class="card"><div class="lbl">Threat Status</div><div class="status">{status}</div></div>
<div class="card"><div class="lbl">Belt Motor</div><div class="val">{bs}</div></div>
<div class="card"><div class="lbl">Sorting Gate</div><div class="val">{gs}</div></div></div>
<div class="lbl">Security Event Log</div><table>{rows or '<tr><td>No events yet</td></tr>'}</table>
<div class="foot">Auto-refresh every 2s · {now} · PLC {PLC_IP}:502</div></body></html>"""
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        p=page().encode(); self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8"); self.end_headers(); self.wfile.write(p)
    def log_message(self,*a): pass
print(f"[SOC] Dashboard running at http://127.0.0.1:{PORT}")
HTTPServer(("127.0.0.1",PORT),H).serve_forever()
