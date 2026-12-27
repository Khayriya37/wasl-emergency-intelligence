"""WASL lexical classifier tests: generated exercise messages only."""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from classification import classify
class ClassifierTests(unittest.TestCase):
    def test_categories_en_and_ar(self):
        samples=[
            ("Fictional patient cannot breathe","medical","critical"),
            ("Synthetic message: medical assistance requested","medical","high"),
            ("Fictional person trapped","rescue","critical"),
            ("Fictional water shortage","resource","high"),
            ("Synthetic fire report","safety","critical"),
            ("Exercise status update","routine","low"),
            ("مساعدة طبية افتراضية","medical","high"),
            ("مُصَاب فَاقِد الوَعْي في تمرين افتراضي","medical","critical"),
            ("شخص عالق في تمرين افتراضي","rescue","critical"),
            ("نقص المياه في تمرين افتراضي","resource","high"),
            ("بلاغ حريق افتراضي","safety","critical"),
            ("رسالة اختبار افتراضية","routine","low"),
        ]
        for text,cat,p in samples:
            with self.subTest(text=text):
                r=classify(text)
                self.assertEqual((r["category"],r["priority"]),(cat,p))
                self.assertTrue(r["requires_review"])
                self.assertFalse(r["overridden"])
                self.assertTrue(r["evidence"])
                self.assertTrue(r["rationale_ar"])
                self.assertIn("not",r["confidence_basis"])
    def test_ambiguity_negation_and_unknown(self):
        r=classify("No fire reported; status update")
        self.assertEqual(r["priority"],"critical")
        self.assertIn("possible_negation",r["uncertainty_flags"])
        r=classify("Fictional rescue and medical assistance")
        self.assertIn("multiple_categories",r["uncertainty_flags"])
        s=classify("Synthetic firewall maintenance")
        self.assertEqual(s["priority"],"normal")
        self.assertEqual(s["evidence"],[])
        self.assertIn("unknown_vocabulary",s["uncertainty_flags"])
        self.assertEqual(classify("لا يوجد حريق")["priority"],"critical")
    def test_human_override_keeps_evidence(self):
        first=classify("Fictional fire alert")
        r=classify("Fictional fire alert",override={"category":"routine","priority":"normal","reason":"Exercise reviewer clarified test."})
        self.assertEqual(r["priority"],"normal")
        self.assertEqual(r["original_priority"],"critical")
        self.assertEqual(r["original_category"],first["category"])
        self.assertTrue(r["overridden"])
        self.assertTrue(r["requires_review"])
        self.assertEqual(r["evidence"],first["evidence"])
        with self.assertRaises(ValueError):classify("Fictional fire",override={"priority":"normal"})
        with self.assertRaises(ValueError):classify("Fictional fire",override={"priority":"invalid","reason":"test"})
    def test_mixed_language_and_validation(self):
        x=classify("Fictional status: حريق",language="en")
        self.assertEqual(x["detected_language"],"mixed")
        self.assertEqual(x["priority"],"critical")
        with self.assertRaises(ValueError):classify("")
        with self.assertRaises(ValueError):classify("x"*2001)
        with self.assertRaises(ValueError):classify("Fictional",language="zz")
        self.assertEqual(classify("Fictional fire"),classify("Fictional fire"))
if __name__=="__main__":unittest.main()
