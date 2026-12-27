"""WASL isolated civilian emergency message simulation. No network device I/O."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from urllib.parse import urlsplit
from pathlib import Path
import argparse,json,threading,webbrowser
from simulator import Simulator,default_config,validate
from research import run_experiment,export_csv,report
from classification import classify

ROOT=Path(__file__).resolve().parent
VERSION="0.1.0"
MIME={"/":("index.html","text/html; charset=utf-8"),"/app.js":("app.js","application/javascript; charset=utf-8"),"/style.css":("style.css","text/css; charset=utf-8")}
CSP="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; font-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'"
class Lab:
    def __init__(self,test=False):
        self.test=test;self.lock=threading.RLock();self.sim=Simulator(default_config())
    def use(self,route,p):
        if route=="/api/classify":
            if p.get("synthetic") is not True:raise ValueError("Confirm fictional message only.")
            return classify(str(p["text"])[:500],language=p.get("language","auto"))
        if route=="/api/experiment":
            c=validate(p.get("config",{}));r=run_experiment(c,runs=int(p.get("runs",12)),seed=c["seed"])
            return {"result":r,"csv":export_csv(r),"report":report(r)}
        with self.lock:
            if route=="/api/new":self.sim=Simulator(validate(p.get("config",{})))
            elif route=="/api/step":self.sim.step()
            elif route=="/api/pause":self.sim.pause()
            elif route=="/api/replay":return self.sim.replay(int(p["tick"]))
            elif route=="/api/override":self.sim.override_priority(str(p["message_id"]),str(p["priority"]),str(p["reason"])[:240])
            elif route=="/api/message":
                if p.get("synthetic") is not True:raise ValueError("Confirm fictional message only.")
                self.sim.add_message(str(p["source_id"]),str(p["destination_id"]),str(p["text"])[:500],p.get("language","auto"))
            elif route=="/api/device":
                self.sim.set_device_available(str(p["device_id"]),p["available"])
            elif route=="/api/location":
                self.sim.set_location(str(p["device_id"]),p["x"],p["y"])
            else:raise ValueError("Unknown operation.")
            return self.sim.snapshot()
class Handler(BaseHTTPRequestHandler):
    server_version="WASL/0.1"
    def setup(self):super().setup();self.connection.settimeout(10)
    def log_message(self,*args):pass
    def allowed(self):
        host=f"127.0.0.1:{self.server.server_port}"
        return self.headers.get("Host")==host and self.headers.get("Origin",f"http://{host}")==f"http://{host}"
    def send(self,code,kind,data):
        self.send_response(code);self.send_header("Content-Type",kind);self.send_header("Content-Length",str(len(data)));self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff");self.send_header("Content-Security-Policy",CSP);self.send_header("Referrer-Policy","no-referrer");self.end_headers();self.wfile.write(data)
    def out(self,x,code=200):self.send(code,"application/json; charset=utf-8",json.dumps(x,ensure_ascii=False,allow_nan=False).encode("utf-8"))
    def do_GET(self):
        if not self.allowed():return self.out({"error":"Local origin required"},403)
        route=urlsplit(self.path).path
        if route in MIME:
            f,kind=MIME[route];self.send(200,kind,(ROOT/"web"/f).read_bytes())
        elif route=="/api/health":self.out({"app":"WASL","version":VERSION,"offline":True,"synthetic_only":True,"test":self.server.lab.test})
        elif route=="/api/bootstrap":self.out({"config":default_config(),"test":self.server.lab.test})
        elif route=="/api/state":
            with self.server.lab.lock:self.out(self.server.lab.sim.snapshot())
        else:self.out({"error":"Not found"},404)
    def do_POST(self):
        if not self.allowed() or self.headers.get("X-Wasl-Request")!="local":return self.out({"error":"Local application required"},403)
        if self.headers.get("Content-Type","").split(";")[0]!="application/json":return self.out({"error":"JSON required"},415)
        try:
            n=int(self.headers.get("Content-Length","0"))
            if not 0<n<=100000:raise ValueError("Invalid request length")
            p=json.loads(self.rfile.read(n))
            if not isinstance(p,dict):raise ValueError("Object required")
            self.out(self.server.lab.use(urlsplit(self.path).path,p))
        except (ValueError,TypeError,KeyError,OverflowError) as e:self.out({"error":str(e)[:240]},400)
        except Exception:self.out({"error":"Local fictional simulation failed; no message sent to real devices."},500)
def make_server(port=8788,test=False):
    s=ThreadingHTTPServer(("127.0.0.1",port),Handler);s.lab=Lab(test);return s
def main():
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=8788);p.add_argument("--test-server",action="store_true");p.add_argument("--no-open",action="store_true");a=p.parse_args()
    try:s=make_server(a.port,a.test_server)
    except OSError:
        if not a.no_open and not a.test_server:
            from urllib.request import urlopen
            try:
                with urlopen(f"http://127.0.0.1:{a.port}/api/health",timeout=3) as r:h=json.load(r)
                if h.get("app")=="WASL" and not h.get("test"):webbrowser.open(f"http://127.0.0.1:{a.port}/");return
            except Exception:pass
        raise SystemExit("WASL port unavailable")
    url=f"http://127.0.0.1:{s.server_port}/";print("WASL fictional exercise:",url,flush=True)
    if not a.no_open:threading.Timer(.5,lambda:webbrowser.open(url)).start()
    try:s.serve_forever()
    except KeyboardInterrupt:pass
    finally:s.server_close()
if __name__=="__main__":main()
