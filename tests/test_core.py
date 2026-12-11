import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import categorize,analyze
class SpendSenseTests(unittest.TestCase):
 def test_category_rules(self): self.assertEqual(categorize("Bolt ride"),"transport")
 def test_monthly_total(self):
  r=analyze([{"date":"2026-11-01","description":"Bolt ride","amount":"10"},{"date":"2026-11-10","description":"Bolt ride","amount":"10"}]); self.assertEqual(r["monthly_spend"]["2026-11"],20)
 def test_recurring_charge(self): self.assertEqual(len(analyze([{"date":"2026-01-01","description":"Netflix subscription","amount":"9"},{"date":"2026-02-01","description":"Netflix subscription","amount":"9"}])["possible_recurring"]),1)
