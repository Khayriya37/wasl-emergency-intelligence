import unittest,threading,socket,json
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from server import make_server
class Integration(unittest.TestCase):
    def setUp(self):
        self.s=make_server(0,True);self.t=threading.Thread(target=self.s.serve_forever,daemon=True);self.t.start();self.url=f"http://127.0.0.1:{self.s.server_port}"
    def tearDown(self):self.s.shutdown();self.s.server_close();self.t.join(timeout=2)
    def req(self,op,p=None,h=None):
        headers=dict(h or {})
        if p is not None:headers.update({"Content-Type":"application/json","X-Wasl-Request":"local"})
        r=Request(self.url+"/api/"+op,data=None if p is None else json.dumps(p).encode(),headers=headers)
        with urlopen(r,timeout=15) as q:return json.load(q)
    def test_local_idle_and_guards(self):
        with socket.create_connection(("127.0.0.1",self.s.server_port)):self.assertTrue(self.req("health")["test"])
        with self.assertRaises(HTTPError):self.req("health",h={"Host":"malicious.invalid"})
        with self.assertRaises(HTTPError):self.req("step",{},{"Origin":"https://malicious.invalid"})
        with self.assertRaises(HTTPError):self.req("classify",{"text":"fictional medical request","synthetic":False})
    def test_workflow(self):
        c=self.req("bootstrap")["config"];c.update(steps=12,devices=8);s=self.req("new",{"config":c});self.assertEqual(len(s["devices"]),8)
        x=self.req("classify",{"text":"fictional medical emergency","synthetic":True});self.assertEqual(x["category"],"medical")
        m=self.req("message",{"source_id":"DEV-01","destination_id":"DEV-02","text":"fictional shelter request","synthetic":True,"language":"en"});msg=m["messages"][-1]
        self.assertEqual(msg["source"],"DEV-01")
        m=self.req("override",{"message_id":msg["id"],"priority":"critical","reason":"Fictional review"});self.assertEqual(m["messages"][-1]["priority"],"critical")
        f=self.req("device",{"device_id":"DEV-01","available":False});self.assertTrue(f["devices"][0]["manual_offline"])
        f=self.req("location",{"device_id":"DEV-01","x":3,"y":4});self.assertEqual(f["devices"][0]["x"],3)
        self.req("device",{"device_id":"DEV-01","available":True})
        s=self.req("step",{});self.assertEqual(s["tick"],1)
        self.assertEqual(s["metrics"]["delivered"]+s["metrics"]["pending"]+s["metrics"]["dropped"],s["metrics"]["total_messages"])
        self.assertEqual(self.req("replay",{"tick":0})["tick"],0);self.assertEqual(self.req("state")["tick"],1)
        exp=self.req("experiment",{"config":c,"runs":2});self.assertEqual(len(exp["result"]["summary"]),3);self.assertTrue(exp["report"]["ar"]);self.assertTrue(exp["csv"])
if __name__=="__main__":unittest.main()
