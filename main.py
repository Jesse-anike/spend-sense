from __future__ import annotations
import argparse,csv,json,re
from collections import defaultdict
from datetime import date
from pathlib import Path
from ai_client import complete
RULES={"food":["restaurant","cafe","market","grocer","pizza","food"],"transport":["uber","bolt","fuel","taxi","bus","transport"],"utilities":["electric","water","internet","airtime","data plan"],"housing":["rent","landlord","property"],"subscriptions":["netflix","spotify","icloud","adobe","subscription"],"shopping":["store","shop","fashion","amazon"]}
def categorize(description: str) -> str:
 d=description.lower(); return next((cat for cat,words in RULES.items() if any(w in d for w in words)),"other")
def analyze(rows: list[dict]) -> dict:
 monthly=defaultdict(float); categories=defaultdict(float); merchants=defaultdict(list); normalized=[]
 for row in rows:
  amount=abs(float(row["amount"])); d=date.fromisoformat(row["date"]); cat=categorize(row["description"]); merchant=re.sub(r"[^a-z0-9 ]","",row["description"].lower()).strip()
  monthly[d.strftime("%Y-%m")]+=amount; categories[cat]+=amount; merchants[merchant].append((d,amount)); normalized.append({**row,"category":cat})
 recurring=[]
 for merchant,items in merchants.items():
  if len(items)>=2 and max(x[1] for x in items)-min(x[1] for x in items)<=max(1.0,0.1*sum(x[1] for x in items)/len(items)):
   recurring.append({"merchant":merchant,"occurrences":len(items),"average_amount":round(sum(x[1] for x in items)/len(items),2)})
 return {"transaction_count":len(rows),"total_spend":round(sum(categories.values()),2),"monthly_spend":{k:round(v,2) for k,v in sorted(monthly.items())},"category_spend":{k:round(v,2) for k,v in sorted(categories.items())},"possible_recurring":recurring,"categorized_rows":normalized}
def read_csv(path):
 with open(path,newline="",encoding="utf-8") as f: return list(csv.DictReader(f))
def ai_insights(report):
 payload={k:v for k,v in report.items() if k!="categorized_rows"}
 return complete("Explain this expense summary for a small-business owner. Point out the largest categories, possible recurring spend, and practical budget questions. Do not make tax or investment claims.\n\nDATA:\n"+json.dumps(payload),"You are a practical bookkeeping assistant. Use only the supplied figures.")
def main():
 p=argparse.ArgumentParser(); s=p.add_subparsers(dest="cmd",required=True); r=s.add_parser("report"); r.add_argument("file"); r.add_argument("--ai",action="store_true"); c=s.add_parser("categorize"); c.add_argument("file"); c.add_argument("--output",required=True); a=p.parse_args(); report=analyze(read_csv(a.file))
 if a.cmd=="report": print(ai_insights(report) if a.ai else json.dumps({k:v for k,v in report.items() if k!="categorized_rows"},indent=2))
 else:
  path=Path(a.output); path.parent.mkdir(parents=True,exist_ok=True)
  with path.open("w",newline="",encoding="utf-8") as f:
   fields=list(report["categorized_rows"][0].keys()) if report["categorized_rows"] else ["date","description","amount","category"]; w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(report["categorized_rows"])
  print(path)
if __name__=="__main__":main()
