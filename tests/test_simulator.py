import json, math, unittest
import simulator as w

class SimulatorTests(unittest.TestCase):
    def test_config(self):
        self.assertEqual(w.validate()["strategy"],"adaptive")
        for bad in ({"devices":3},{"range":float("inf")},{"storage":0},{"steps":121},{"strategy":"radio"},{"x":1},{"seed":True},{"name":1}):
            with self.assertRaises(ValueError):w.validate(bad)
        s=w.initial_state()
        self.assertEqual(len(s["devices"]),18)
        self.assertEqual(set(d["kind"] for d in s["devices"]),set(w.KINDS))
        self.assertEqual(len(set(d["id"] for d in s["devices"])),18)
        self.assertTrue(all(0<=d["x"]<=10 and 0<=d["y"]<=10 for d in s["devices"]))

    def test_deterministic_and_fast(self):
        c={"seed":27,"steps":15,"scenario":"combined"}
        a=w.simulate(c);b=w.simulate(c)
        self.assertEqual(a,b)
        self.assertEqual(a["metrics"],w.simulate_metrics(c))
        self.assertEqual(len(a["history"]),16)
        json.dumps(a,allow_nan=False)
        self.assertNotEqual(a,w.simulate(dict(c,seed=28)))

    def test_conservation(self):
        sim=w.Simulator({"seed":8,"steps":25,"storage":3,"battery":10,"scenario":"combined"})
        for _ in range(25):
            s=sim.step();m=s["metrics"]
            self.assertEqual(m["total_messages"],m["delivered"]+m["pending"]+m["dropped"])
            queues=[mid for d in s["devices"] for mid in d["queue"]]
            self.assertEqual(len(queues),len(set(queues)))
            self.assertEqual(set(queues),{x["id"] for x in s["messages"] if x["status"]=="pending"})
            self.assertTrue(all(len(d["queue"])<=d["storage"] and 0<=d["battery"]<=d["battery_initial"]+.0001 for d in s["devices"]))
            self.assertAlmostEqual(sum(d["battery_initial"] for d in s["devices"]),m["energy_used"]+m["energy_remaining"],places=2)
            self.assertEqual(m["acknowledged"],m["delivered"])
            self.assertTrue(all(x["delivery_minutes"]>=0 for x in s["messages"] if x["status"]=="delivered"))
        self.assertGreater(s["metrics"]["dropped"],0)

    def test_exogenous_match(self):
        runs=[w.simulate({"seed":3,"steps":12,"strategy":p}) for p in w.STRATEGIES]
        def inp(s):return [(m["id"],m["source"],m["destination"],m["category"],m["created_tick"]) for m in s["messages"]]
        self.assertEqual(inp(runs[0]),inp(runs[1]));self.assertEqual(inp(runs[0]),inp(runs[2]))
        self.assertEqual(runs[0]["outages"],runs[2]["outages"])
        self.assertEqual(runs[0]["metrics"]["duplicates_suppressed"],0)
        self.assertTrue(any(x["metrics"]["duplicates_suppressed"]>0 for x in runs[1:]))
        self.assertEqual(set(w.compare({"steps":3})),set(w.STRATEGIES))

    def test_manual_controls(self):
        sim=w.Simulator({"steps":6,"range":.5,"scenario":"normal"})
        sim.set_device_available("DEV-01",False)
        sim.set_location("DEV-01",1,1);sim.set_location("DEV-02",1,1)
        sim.enqueue_message("DEV-01","DEV-02","Fictional medical drill","en","medical","high")
        sim.override_priority("USER-001","critical","Exercise reviewer selected priority")
        s=sim.step();m=next(m for m in s["messages"] if m["id"]=="USER-001")
        self.assertEqual(m["status"],"pending")
        self.assertFalse(s["devices"][0]["online"])
        sim.set_device_available("DEV-01",True)
        s=sim.step();m=next(m for m in s["messages"] if m["id"]=="USER-001")
        self.assertEqual(m["status"],"delivered");self.assertTrue(m["acknowledged"])
        self.assertEqual(m["delivery_minutes"],10)
        self.assertEqual(len(s["overrides"]),1)
        with self.assertRaises(ValueError):sim.override_priority("USER-001","low")
        for bad in ((-1,3),(4,11)):
            with self.assertRaises(ValueError):sim.set_location("DEV-01",*bad)
        with self.assertRaises(ValueError):sim.set_device_available("DEV-01","yes")
        with self.assertRaises(ValueError):sim.enqueue_message("DEV-01","DEV-01","test")

    def test_replay_resume_and_pause(self):
        sim=w.Simulator({"seed":29,"steps":8})
        sim.set_device_available("DEV-01",False);sim.run(2)
        sim.set_device_available("DEV-01",True)
        sim.enqueue_message("DEV-01","DEV-02","Exercise","en","routine","normal")
        recorded=sim.run(2)
        self.assertEqual(recorded["status"],"paused")
        earlier=sim.replay(2);self.assertEqual(earlier["tick"],2)
        self.assertEqual(earlier["metrics"],recorded["history"][2]["metrics"])
        replay=sim.replay(4);self.assertEqual(replay["metrics"],recorded["metrics"])
        self.assertEqual(replay["messages"],recorded["messages"])
        self.assertEqual(sim.snapshot(),recorded)
        rebuilt=w.Simulator.from_state(json.loads(json.dumps(recorded)))
        self.assertEqual(sim.run(),rebuilt.run())

    def test_outage_observations(self):
        a=w.simulate({"scenario":"normal","steps":7})
        self.assertIsNone(a["metrics"]["mean_outage_recovery_minutes"])
        b=w.simulate({"scenario":"outage","steps":18,"battery":200})
        self.assertGreater(b["metrics"]["outage_recovery_count"],0)
        self.assertLess(b["metrics"]["availability"],100)
        self.assertTrue(all(e["recovery_minutes"] is None or e["recovery_minutes"]==(e["recovered_tick"]-e["start_tick"])*b["config"]["interval_minutes"] for e in b["outage_episodes"]))

    def test_scenarios_and_bounds(self):
        for scenario in w.SCENARIOS:
            s=w.simulate({"scenario":scenario,"steps":5,"devices":8,"message_rate":2})
            self.assertEqual(s["tick"],5)
            self.assertTrue(all(math.isfinite(x) for x in s["metrics"].values() if isinstance(x,(int,float))))
            self.assertLessEqual(s["metrics"]["delivery_success"],100)
            self.assertLessEqual(s["metrics"]["availability"],100)

    def test_resource_effects(self):
        c={"scenario":"battery_constraint","seed":11,"steps":25,"message_rate":6}
        low=w.simulate_metrics(dict(c,battery=10,processing=1,storage=1,range=.5))
        high=w.simulate_metrics(dict(c,battery=150,processing=6,storage=24,range=8))
        self.assertGreater(high["delivered"],low["delivered"])
        self.assertGreater(low["dropped"],high["dropped"])

if __name__=="__main__":unittest.main()
