# SPEND SENSE — Expense Categorizer & Cashflow Insights

SpendSense reads a bank-export CSV, assigns explainable categories, spots possible recurring payments, and summarizes spending by month. It runs locally and does not connect to a bank.

## Features
- Categorize merchants using editable rules.
- Summarize monthly spending and category totals.
- Identify recurring merchant charges with similar amounts.
- Export a categorized CSV for budgeting and bookkeeping.

## CSV format
Required columns: `date`, `description`, `amount` (positive amounts are treated as spend).

## Run
```bash
python -m unittest discover -s tests -v
python main.py report samples/transactions.csv
python main.py report samples/transactions.csv --ai
python main.py categorize samples/transactions.csv --output build/categorized.csv
```
Python 3.10+, standard library only. Categories are estimates; check classifications before accounting or tax decisions.

Author: Anike-Moses Melie Jesse. MIT License.
