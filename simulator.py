"""WASL: bounded fictional classroom communications model, not a radio simulator."""
from __future__ import annotations
import copy, math, random, statistics
from collections import Counter

STRATEGIES = ("direct", "store_forward", "adaptive")
SCENARIOS = ("normal", "mobility", "outage", "battery_constraint", "congestion", "combined")
PRIORITIES = ("critical", "high", "normal", "low")
KINDS = ("emergency_responder", "medical_team", "vehicle", "shelter", "coordination_centre")
NAMES = ("Responder", "Medical team", "Vehicle", "Shelter", "Coordination centre")
AR = ("مستجيب", "فريق طبي", "مركبة", "مأوى", "مركز تنسيق")
CATEGORIES = ("medical", "rescue", "resource", "safety", "routine")
ASSUMPTIONS = [
    "All entities, messages, coordinates, contacts, energy and interruptions are fictional classroom abstractions.",
    "Range is an abstract adjacency radius, not kilometres, frequency, radio performance or coverage.",
    "Energy is a dimensionless budget; processing and storage are simulated message slots.",
    "One tick is a teaching time interval. Acknowledgment is a fictional receipt event, not a network protocol.",
    "No real device communication, geography, locations, routing, radio configuration, emergency dispatch or operational recommendations.",
    "Experiments use matched exogenous random draws. Results are conditional on the toy model, not real emergency system performance.",
    "Recovery time observes completed interruption episodes only; censored episodes are reported separately.",
]

def default_config():
    return dict(name="WASL classroom exercise", seed=42, steps=36, interval_minutes=5,
                devices=18, strategy="adaptive", scenario="combined", message_rate=4,
                battery=100, processing=3, storage=12, range=3.5, uncertainty=1.0)

def _num(name,v,lo,hi,integer=False):
    if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or not lo<=v<=hi or (integer and int(v)!=v):
        raise ValueError(f"{name} must be {'an integer' if integer else 'a number'} in {lo}..{hi}")
    return int(v) if integer else float(v)

def validate(config=None):
    if config is not None and not isinstance(config,dict): raise ValueError("config must be an object")
    c=default_config()
    if config:
        unknown=set(config)-set(c)
        if unknown: raise ValueError("Unknown fields: "+", ".join(sorted(unknown)))
        c.update(config)
    if c["strategy"] not in STRATEGIES or c["scenario"] not in SCENARIOS: raise ValueError("Unknown strategy or scenario")
    if not isinstance(c["name"],str) or len(c["name"])>120: raise ValueError("name must be text up to 120 characters")
    for key,lo,hi in (("seed",0,2**32-1),("steps",1,120),("interval_minutes",1,30),("devices",8,40),
                      ("message_rate",1,12),("processing",1,12),("storage",1,80)):
        c[key]=_num(key,c[key],lo,hi,True)
    for key,lo,hi in (("battery",10,300),("range",.5,8),("uncertainty",0,2)):
        c[key]=_num(key,c[key],lo,hi)
    return c

def _rng(seed,*parts):
    return random.Random(str(seed)+":"+":".join(map(str,parts)))

def _device(c,i):
    g=_rng(c["seed"],"device",i)
    k=i%5
    x,y=g.uniform(0,10),g.uniform(0,10)
    energy=round(c["battery"]*g.uniform(.85,1),3)
    return dict(id=f"DEV-{i+1:02d}",name=f"{NAMES[k]} {i//5+1}",name_ar=f"{AR[k]} {i//5+1}",
                kind=KINDS[k],type=KINDS[k],x=round(x,4),y=round(y,4),
                battery=energy,battery_initial=energy,energy_used=0.0,
                capacity=c["processing"],processing=c["processing"],storage=c["storage"],range=c["range"],
                online=True,available=True,outage_until=0,queue=[],seen=[],received=[],acknowledged=[],
                processed=0,queue_size=0,initial_x=round(x,4),initial_y=round(y,4))

def _schedule(c,ids):
    seed=c["seed"]; scen=c["scenario"]; out=[]
    if scen in ("outage","combined"):
        for n in range(2):
            g=_rng(seed,"outage",n)
            tick=1+int(c["steps"]*(.2+.35*n))
            targets=g.sample(ids,max(1,len(ids)//4))
            duration=max(1,round((3+2*n)*(.7+.3*c["uncertainty"])))
            if tick<=c["steps"]:
                for target in targets:
                    out.append(dict(id=f"OUT-{n+1}-{target}",tick=tick,device_id=target,
                                    duration=duration,end_tick=tick+duration,type="fictional_outage"))
    return sorted(out,key=lambda x:(x["tick"],x["device_id"]))

def _initial(c):
    nodes=[_device(c,i) for i in range(c["devices"])]
    return dict(engine_version="1.0",config=c,status="ready",tick=0,time_minutes=0,
                devices=nodes,messages=[],events=[],acknowledgements=[],outages=_schedule(c,[d["id"] for d in nodes]),
                overrides=[],history=[],metrics={},availability_sum=0.0,availability_observations=0,
                outage_episodes=[],assumptions=ASSUMPTIONS[:],links=[],duplicate_events=0)

def _event(s,kind,detail,device=None,message=None):
    s["events"].append(dict(id=f"EV-{len(s['events'])+1:06d}",tick=s["tick"],time_minutes=s["time_minutes"],
            event=kind,type=kind,detail=detail,device_id=device,message_id=message))
def _refresh(s):
    for d in s["devices"]:
        d["queue_size"]=len(d["queue"])
        d["available"]=d["online"]=(d["battery"]>.05 and s["tick"]>=d["outage_until"] and not d.get("manual_offline",False))
    s["metrics"]=_metrics(s)
def _metrics(s):
    msgs=s["messages"]; delivered=[m for m in msgs if m["status"]=="delivered"]
    delays=sorted(m["delivery_minutes"] for m in delivered)
    completed=[e["recovery_minutes"] for e in s["outage_episodes"] if e["recovery_minutes"] is not None]
    energy=sum(d["energy_used"] for d in s["devices"])
    pending=sum(m["status"]=="pending" for m in msgs)
    urgent=sum(m["priority"] in ("critical","high") and m["status"]!="delivered" for m in msgs)
    def mean(seq): return round(statistics.fmean(seq),4) if seq else None
    return dict(total_messages=len(msgs),delivered=len(delivered),dropped=sum(m["status"]=="dropped" for m in msgs),
                pending=pending,delivery_success=round(100*len(delivered)/len(msgs),4) if msgs else 0.0,
                mean_delivery_minutes=mean(delays),p95_delivery_minutes=delays[math.ceil(.95*len(delays))-1] if delays else None,
                energy_used=round(energy,4),energy_remaining=round(sum(d["battery"] for d in s["devices"]),4),
                urgent_undelivered=urgent,availability=round(100*s["availability_sum"]/s["availability_observations"],4) if s["availability_observations"] else 100.0,
                mean_outage_recovery_minutes=mean(completed),outage_recovery_count=len(completed),
                outage_recovery_censored=sum(e["recovery_minutes"] is None for e in s["outage_episodes"]),
                duplicates_suppressed=s["duplicate_events"],acknowledged=len(s["acknowledgements"]),
                online_devices=sum(d["online"] for d in s["devices"]),total_devices=len(s["devices"]),
                queued_copies=sum(len(d["queue"]) for d in s["devices"]))

def _spend(d,cost):
    if d["battery"]+1e-8<cost: return False
    d["battery"]=round(max(0,d["battery"]-cost),4);d["energy_used"]=round(d["energy_used"]+cost,4)
    return True

def _environment(s):
    c=s["config"]; t=s["tick"]; ds=s["devices"]
    for d in ds:
        g=_rng(c["seed"],"movement",t,d["id"])
        if d["kind"] in ("vehicle","medical_team","emergency_responder"):
            movement=.60 if c["scenario"] in ("mobility","combined") else .20
            d["x"]=round(max(0,min(10,d["x"]+g.uniform(-movement,movement)*(.5+.5*c["uncertainty"]))),4)
            d["y"]=round(max(0,min(10,d["y"]+g.uniform(-movement,movement)*(.5+.5*c["uncertainty"]))),4)
        # This bookkeeping drain is dimensionless and not a physical device model.
        drain=.24 if c["scenario"] in ("battery_constraint","combined") else .08
        _spend(d,min(d["battery"],drain))
    by={d["id"]:d for d in ds}
    for o in s["outages"]:
        if o["tick"]==t:
            d=by[o["device_id"]]
            d["outage_until"]=max(d["outage_until"],o["end_tick"])
            s["outage_episodes"].append(dict(id=o["id"],device_id=d["id"],start_tick=t,recovered_tick=None,recovery_minutes=None))
            _event(s,"offline","Fictional interruption begins.",d["id"])
    for d in ds:
        d["online"]=d["available"]=d["battery"]>.05 and t>=d["outage_until"] and not d.get("manual_offline",False)
    for e in s["outage_episodes"]:
        if e["recovered_tick"] is None and by[e["device_id"]]["online"]:
            e["recovered_tick"]=t;e["recovery_minutes"]=(t-e["start_tick"])*c["interval_minutes"]
            _event(s,"reconnected","Fictional interruption ends.",e["device_id"])
    s["links"]=[]
    for i,d in enumerate(ds):
        for other in ds[i+1:]:
            if d["online"] and other["online"] and math.hypot(d["x"]-other["x"],d["y"]-other["y"])<=min(d["range"],other["range"]):
                s["links"].append(dict(source=d["id"],target=other["id"],active=True))
    s["availability_sum"]+=sum(d["online"] for d in ds)
    s["availability_observations"]+=len(ds)

def _generate(s):
    c=s["config"];t=s["tick"];ds=s["devices"]
    g=_rng(c["seed"],"message_count",t)
    n=c["message_rate"]+int(c["uncertainty"]*g.choice((-1,0,1)))
    if c["scenario"] in ("congestion","combined") and t%4 in (1,2): n+=c["message_rate"]//2
    for j in range(max(1,n)):
        g=_rng(c["seed"],"message",t,j)
        a,b=g.sample(ds,2); cat=g.choices(CATEGORIES,[2,2,2,2,4])[0]
        p={"medical":"critical","rescue":"high","resource":"normal","safety":"high","routine":"low"}[cat]
        mid=f"MSG-{t:03d}-{j+1:02d}"
        m=dict(id=mid,source=a["id"],destination=b["id"],sender=a["id"],recipient=b["id"],
               category=cat,priority=p,original_priority=p,created_tick=t,created_minutes=(t-1)*c["interval_minutes"],
               status="pending",holder=a["id"],visited=[a["id"]],hops=0,
               delivered_tick=None,delivery_minutes=None,acknowledged=False,acknowledgement_tick=None,
               detail="Synthetic "+cat+" classroom message",drop_reason=None)
        s["messages"].append(m)
        if len(a["queue"])>=a["storage"]:
            m["status"]="dropped";m["holder"]=None;m["drop_reason"]="source storage full"
            _event(s,"dropped","Fictional source storage full.",a["id"],mid)
        else:
            a["queue"].append(mid);a["seen"].append(mid)
            _event(s,"queued","Fictional message queued.",a["id"],mid)

def _dispatch(s):
    c=s["config"]; t=s["tick"]; by={d["id"]:d for d in s["devices"]}; mb={m["id"]:m for m in s["messages"]}
    neighbours={d:[] for d in by}
    for l in s["links"]:
        a,b=l["source"],l["target"];neighbours[a].append(b);neighbours[b].append(a)
    slots={d["id"]:d["capacity"] for d in by.values()}
    originals=[(d["id"],mid) for d in by.values() for mid in d["queue"]]
    if c["strategy"]=="adaptive":
        originals.sort(key=lambda item:(PRIORITIES.index(mb[item[1]]["priority"]),mb[item[1]]["created_tick"],item[1]))
    else: originals.sort(key=lambda item:(mb[item[1]]["created_tick"],item[1]))
    for did,mid in originals:
        d=by[did]; m=mb[mid]
        if m["status"]!="pending" or m["holder"]!=did or mid not in d["queue"]: continue
        if not d["online"] or slots[did]<=0: continue
        ns=neighbours[did]
        if m["destination"] in ns:
            target=by[m["destination"]]
            if slots[target["id"]]<=0: continue
            if d["battery"]<.15 or target["battery"]<.05: continue
            _spend(d,.15);_spend(target,.05); slots[did]-=1;slots[target["id"]]-=1
            d["processed"]+=1;target["processed"]+=1
            d["queue"].remove(mid); target["received"].append(mid);target["seen"].append(mid)
            m["status"]="delivered";m["holder"]=None;m["hops"]+=1;m["delivered_tick"]=t
            m["delivery_minutes"]=s["time_minutes"]-m["created_minutes"]
            m["acknowledged"]=True;m["acknowledgement_tick"]=t
            by[m["source"]]["acknowledged"].append(mid)
            s["acknowledgements"].append(dict(message_id=mid,tick=t,time_minutes=s["time_minutes"],device_id=target["id"]))
            _event(s,"delivered","Fictional receipt recorded.",target["id"],mid)
            _event(s,"acknowledged","Abstract receipt bookkeeping; no communication protocol.",target["id"],mid)
            continue
        if c["strategy"]=="direct": continue
        # Abstract custody-transfer choices only, not a real routing algorithm.
        for nid in sorted(ns,key=lambda x:_rng(c["seed"],"peer",t,mid,x).random()):
            peer=by[nid]
            if mid in peer["seen"]:
                s["duplicate_events"]+=1; continue
            if len(peer["queue"])>=peer["storage"] or slots[nid]<=0: continue
            if c["strategy"]=="adaptive" and peer["battery"]<peer["battery_initial"]*.15: continue
            if d["battery"]<.10 or peer["battery"]<.05: continue
            _spend(d,.10);_spend(peer,.05);slots[did]-=1;slots[nid]-=1
            d["queue"].remove(mid);peer["queue"].append(mid);peer["seen"].append(mid)
            d["processed"]+=1;peer["processed"]+=1;m["holder"]=nid;m["hops"]+=1;m["visited"].append(nid)
            _event(s,"custody","Fictional message stored at another participant.",nid,mid)
            break

class Simulator:
    """Discrete synchronous classroom exercise with deterministic exogenous inputs."""
    def __init__(self,config=None,state=None,record_history=True):
        self.record_history=bool(record_history)
        if state is None:
            self.state=_initial(validate(config))
            self.state["interventions"]=[]
            for d in self.state["devices"]: d["manual_offline"]=False
            _refresh(self.state)
            self._frame()
        else:
            if not isinstance(state,dict) or state.get("engine_version")!="1.0": raise ValueError("Unknown snapshot")
            c=validate(state.get("config"))
            if len(state.get("devices",[]))!=c["devices"] or not 0<=state.get("tick",-1)<=c["steps"]: raise ValueError("Invalid snapshot")
            if len(state.get("messages",[]))>2700 or len(state.get("interventions",[]))>240: raise ValueError("Snapshot exceeds model limits")
            self.state=copy.deepcopy(state)
    @classmethod
    def from_state(cls,state): return cls(state=state)
    def snapshot(self): return copy.deepcopy(self.state)
    def _frame(self):
        if not self.record_history: return
        s=self.state
        frame=dict(tick=s["tick"],time_minutes=s["time_minutes"],metrics=copy.deepcopy(s["metrics"]),
                   devices=[{k:d[k] for k in ("id","x","y","battery","online","queue_size")} for d in s["devices"]])
        if s["history"] and s["history"][-1]["tick"]==s["tick"]: s["history"][-1]=frame
        else: s["history"].append(frame)
    def _intervention(self,method,args):
        if len(self.state["interventions"])>=240: raise ValueError("Exercise intervention limit reached")
        self.state["interventions"].append(dict(tick=self.state["tick"],method=method,args=copy.deepcopy(args)))
    def _device(self,id):
        for d in self.state["devices"]:
            if d["id"]==id:return d
        raise ValueError("Unknown fictional participant")
    def _message(self,id):
        for m in self.state["messages"]:
            if m["id"]==id:return m
        raise ValueError("Unknown fictional message")
    def step(self):
        s=self.state;c=s["config"]
        if s["tick"]>=c["steps"]:
            s["status"]="completed";return self.snapshot()
        s["tick"]+=1;s["time_minutes"]=s["tick"]*c["interval_minutes"];s["status"]="running"
        _environment(s);_generate(s);_dispatch(s);_refresh(s)
        if s["tick"]>=c["steps"]: s["status"]="completed"
        self._frame()
        return self.snapshot() if self.record_history else s
    def run(self,steps=None):
        limit=self.state["config"]["steps"]-self.state["tick"]
        if steps is not None: limit=min(limit,_num("steps",steps,0,120,True))
        for _ in range(limit):
            old=self.record_history
            self.record_history=False
            self.step()
            self.record_history=old
            self._frame()
        if self.state["tick"]<self.state["config"]["steps"]: self.state["status"]="paused"
        return self.snapshot()
    def pause(self):
        if self.state["status"]!="completed": self.state["status"]="paused"
        return self.snapshot()
    def replay(self,tick):
        tick=_num("tick",tick,0,self.state["tick"],True)
        sim=Simulator(self.state["config"],record_history=True)
        ops=self.state["interventions"]
        # Only locally generated and allow-listed operation names can be replayed.
        for now in range(tick+1):
            if now: sim.step()
            for op in ops:
                if op.get("tick")==now:
                    name=op.get("method")
                    if name not in ("override_priority","enqueue_message","set_device_available","set_location"):raise ValueError("Unknown replay operation")
                    getattr(sim,name)(**op.get("args",{}))
        return sim.snapshot()
    def override_priority(self,message_id,priority,reason="Human classroom review"):
        if priority not in PRIORITIES:raise ValueError("Unknown priority")
        if not isinstance(reason,str) or not reason.strip() or len(reason)>240:raise ValueError("Enter a short exercise reason")
        m=self._message(message_id)
        if m["status"]!="pending":raise ValueError("Only pending fictional messages may be changed")
        self._intervention("override_priority",dict(message_id=message_id,priority=priority,reason=reason))
        old=m["priority"];m["priority"]=priority
        self.state["overrides"].append(dict(message_id=message_id,from_priority=old,priority=priority,reason=reason,tick=self.state["tick"]))
        _event(self.state,"priority_override","Human classroom priority review.",message=message_id)
        _refresh(self.state);self._frame();return self.snapshot()
    def enqueue_message(self,source_id,destination_id,text,language="auto",category=None,priority=None):
        a=self._device(source_id);b=self._device(destination_id)
        if source_id==destination_id:raise ValueError("Select different fictional participants")
        if not isinstance(text,str) or not 1<=len(text.strip())<=500:raise ValueError("Exercise text must contain 1..500 characters")
        if language not in ("auto","en","ar"):raise ValueError("Unknown language")
        if self.state["tick"]>=self.state["config"]["steps"]:raise ValueError("Exercise completed")
        # The caller may supply classification from the locally run heuristic module.
        # Without it, use conservative neutral defaults; no inference is claimed.
        if category is None or priority is None:
            try:
                from classification import classify
            except ImportError:
                classified={}
            else:
                classified=classify(text,language=language)
            category=category or classified.get("category","routine")
            priority=priority or classified.get("priority","normal")
        if category not in CATEGORIES or priority not in PRIORITIES:raise ValueError("Unknown category or priority")
        s=self.state
        self._intervention("enqueue_message",dict(source_id=source_id,destination_id=destination_id,text=text,language=language,category=category,priority=priority))
        mid=f"USER-{sum(m['id'].startswith('USER-') for m in s['messages'])+1:03d}"
        m=dict(id=mid,source=source_id,destination=destination_id,sender=source_id,recipient=destination_id,
               category=category,priority=priority,original_priority=priority,created_tick=s["tick"],created_minutes=s["time_minutes"],
               status="pending",holder=source_id,visited=[source_id],hops=0,delivered_tick=None,delivery_minutes=None,
               acknowledged=False,acknowledgement_tick=None,detail=text,drop_reason=None,language=language,user_exercise=True)
        s["messages"].append(m)
        if len(a["queue"])>=a["storage"]:
            m.update(status="dropped",holder=None,drop_reason="source storage full")
            _event(s,"dropped","Fictional source storage full.",source_id,mid)
        else:
            a["queue"].append(mid);a["seen"].append(mid)
            _event(s,"queued","User-added fictional exercise message.",source_id,mid)
        _refresh(s);self._frame();return self.snapshot()
    add_message=enqueue_message
    def set_device_available(self,device_id,available):
        if not isinstance(available,bool):raise ValueError("availability must be true or false")
        d=self._device(device_id)
        self._intervention("set_device_available",dict(device_id=device_id,available=available))
        d["manual_offline"]=not available
        _event(self.state,"availability_override","Human changed fictional participant availability.",device_id)
        _refresh(self.state);self._frame();return self.snapshot()
    def set_location(self,device_id,x,y):
        x=_num("x",x,0,10);y=_num("y",y,0,10);d=self._device(device_id)
        self._intervention("set_location",dict(device_id=device_id,x=x,y=y))
        d["x"]=round(x,4);d["y"]=round(y,4)
        _event(self.state,"location_override","Human changed abstract classroom coordinates.",device_id)
        _refresh(self.state);self._frame();return self.snapshot()

def initial_state(config=None): return Simulator(config).snapshot()
def step(state):return Simulator.from_state(state).step()
def simulate(config=None):return Simulator(config).run()
def simulate_metrics(config=None):return Simulator(config,record_history=False).run()["metrics"]
def compare(config=None,strategies=None):
    c=validate(config);strategies=list(STRATEGIES if strategies is None else strategies)
    if not strategies or any(p not in STRATEGIES for p in strategies):raise ValueError("Unknown strategies")
    return {p:simulate_metrics(dict(c,strategy=p)) for p in strategies}
