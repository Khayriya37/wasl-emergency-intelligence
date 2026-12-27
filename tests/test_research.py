"""WASL tests: actual toy-engine outcomes, no external communications."""
import csv,io,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from simulator import default_config
from research import run_experiment,interval,_row,export_csv,report,STRATEGIES
class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.c=default_config();self.c.update(steps=10,devices=8,message_rate=2)
    def test_matched_seeds_real_output_and_ci(self):
        a=run_experiment(self.c,3,42)
        self.assertEqual(a,run_experiment(self.c,3,42))
        self.assertEqual(a["strategies"],list(STRATEGIES))
        self.assertEqual(len(a["rows"]),9)
        for s in STRATEGIES:
            rows=[r for r in a["rows"] if r["strategy"]==s]
            self.assertEqual([r["seed"] for r in rows],a["seeds"])
            self.assertAlmostEqual(a["summary"][s]["delivery_success"]["mean"],sum(r["delivery_success"] for r in rows)/3)
            self.assertTrue(all(r["message_count_consistent"] is True for r in rows))
            for r in rows:
                if r["delivered"]==0:self.assertIsNone(r["mean_delivery_minutes"])
                if r["outage_recovery_count"]==0:self.assertIsNone(r["mean_outage_recovery_minutes"])
        base={r["seed"]:r for r in a["rows"] if r["strategy"]=="direct"}
        adaptive=[r for r in a["rows"] if r["strategy"]=="adaptive"]
        delta=[r["delivery_success"]-base[r["seed"]]["delivery_success"] for r in adaptive]
        self.assertAlmostEqual(a["paired_differences"]["adaptive"]["delivery_success"]["mean"],sum(delta)/3)
        self.assertEqual(len(list(csv.DictReader(io.StringIO(export_csv(a))))),9)
        text=report(a);self.assertIn("Paired-seed comparison",text["en"]);self.assertIn("المقارنة بالبذور المقترنة",text["ar"])
        self.assertIn("not real-world",text["en"])
    def test_censor_missing_and_count_consistency(self):
        x=_row({"total_messages":1,"delivered":0,"pending":1,"dropped":0,"mean_delivery_minutes":0,
                "p95_delivery_minutes":0,"outage_recovery_count":0,"outage_recovery_censored":2,"mean_outage_recovery_minutes":0},"direct",1,1)
        self.assertIsNone(x["mean_delivery_minutes"]);self.assertIsNone(x["p95_delivery_minutes"])
        self.assertIsNone(x["mean_outage_recovery_minutes"]);self.assertEqual(x["outage_observation_fraction"],0)
        self.assertTrue(x["message_count_consistent"])
        self.assertIsNone(interval([None])["mean"]);self.assertIsNone(interval([0])["low"])
        self.assertAlmostEqual(interval([1,2,3])["low"],2-4.303/(3**.5))
    def test_validation(self):
        for runs,seed,strategies in [(0,1,None),(101,1,None),(1,-1,None),(1,1,["unknown"]),(1,1,["direct","direct"])]:
            with self.assertRaises(ValueError):run_experiment(self.c,runs,seed,strategies)
if __name__=="__main__":unittest.main()
