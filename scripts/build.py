#!/usr/bin/env python3
"""What the US government pays in interest on its debt each month, by kind of debt, from the US Treasury.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import calendar, csv, datetime, gzip, json, sys, time, urllib.request
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "interest_expense.csv.gz"
URL = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/interest_expense?sort=record_date,expense_catg_desc,expense_group_desc,expense_type_desc&page%5Bsize%5D=10000&page%5Bnumber%5D={}"
KEEP = ["record_date", "expense_catg_desc", "expense_group_desc", "expense_type_desc", "month_expense_amt", "fytd_expense_amt"]
live = "--offline" not in sys.argv
def fetch(url):
    for i in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180))
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
if live:
    got, page = [], 1
    while True:
        j = fetch(URL.format(page)); got += j["data"]
        if page >= j["meta"]["total-pages"]: break
        page += 1; time.sleep(1)
    assert len(got) == j["meta"]["total-count"], ("rows missing", len(got), j["meta"]["total-count"])
    import io
    s = io.StringIO(); w = csv.writer(s, lineterminator="\n"); w.writerow(KEEP); w.writerows([r[k] for k in KEEP] for r in got); RAW.write_bytes(gzip.compress(s.getvalue().encode(), 9, mtime=0))
rows = list(csv.DictReader(gzip.open(RAW, "rt")))

PUBLIC, OWN = "INTEREST EXPENSE ON PUBLIC ISSUES", "INTEREST EXPENSE ON GOVT ACCOUNT SERIES"
KIND = {"Treasury Notes": "notes", "Treasury Bonds": "bonds", "Treasury Bills": "bills", "Inflation Protected Securities (TIPS)": "inflation_linked", "Treasury Inflation Protected Securities (TIPS)": "inflation_linked",
        "Int. Expense Inflation Compensation (TIPS)": "inflation_linked", "Treasury Floating Rate Notes (FRN)": "floating_rate", "Series E and EE": "savings_bonds", "Series H and HH": "savings_bonds", "Series I": "savings_bonds"}
OTHER = {"Domestic Series - C/I's & Demand Deposits", "Foreign Series - C/I, Notes & Bonds", "Matured Debt", "REA Series", "State & Local Government-C/I's, Notes & Bonds", "Domestic Series Bonds", "Foreign Series Bills", "Foreign Series Notes & Bonds", "Limited Payability", "Recertified Agency Payments", "Other"}
COLS = ["bills", "notes", "bonds", "inflation_linked", "floating_rate", "savings_bonds", "other"]
month, year, seen = defaultdict(lambda: defaultdict(Decimal)), defaultdict(lambda: defaultdict(Decimal)), set()
num = lambda v: Decimal(0) if v in ("null", "") else Decimal(v)
for r in rows:
    k = tuple(r[c] for c in KEEP[:4]); assert k not in seen, ("row twice", k); seen.add(k)
    d, cat, t = r["record_date"], r["expense_catg_desc"], r["expense_type_desc"]
    if cat == OWN: assert r["expense_group_desc"] in ("CASH BASIS GAS PAYMENTS", "ACCRUAL BASIS GAS EXPENSE"), ("new kind of own-funds interest", k); col = "to_own_funds"
    else:
        assert cat == PUBLIC and (t in KIND or t in OTHER), ("new kind of debt", cat, t); col = KIND.get(t, "other")
    month[d[:7] + "-01"][col] += num(r["month_expense_amt"]); year[d[:7] + "-01"][col] += num(r["fytd_expense_amt"])
months = sorted(month); n = lambda m: int(m[:4]) * 12 + int(m[5:7])
assert months[0] == "2010-05-01" and all(n(b) - n(a) == 1 for a, b in zip(months, months[1:])), "a month missing"
if live: assert (datetime.date.today() - datetime.date.fromisoformat(months[-1])).days <= 80, ("source has stopped", months[-1])
bn = lambda v: f"{v / 10**9:.3f}"
out = []
for i, m in enumerate(months):
    v = month[m]; lenders = sum(v[c] for c in COLS); total = lenders + v["to_own_funds"]
    assert 10**10 < lenders < 5 * 10**11 and -(10**11) < v["to_own_funds"] < 3 * 10**11 and v["notes"] > 0 and v["bonds"] > 0, ("implausible", m, lenders, v["to_own_funds"])
    if i:   # the year's running total must grow by the month's figure; in October it starts again
        gap = sum(year[m].values()) - (0 if m[5:7] == "10" else sum(year[months[i - 1]].values())) - total; assert abs(gap) < 10**9, ("month and running total disagree", m, gap)
    last = months[i - 11:i + 1] if i >= 11 else []
    out.append({"month": m, "total": bn(total), "to_lenders": bn(lenders), "to_own_funds": bn(v["to_own_funds"]), **{c: bn(v[c]) for c in COLS},
                "to_lenders_last_12_months": bn(sum(month[x][c] for x in last for c in COLS)) if last else "", "total_last_12_months": bn(sum(sum(month[x].values()) for x in last)) if last else ""})
yearly = []
for m in months:
    if m[5:7] != "09": continue
    y = year[m]; lenders = sum(y[c] for c in COLS); days = 366 if calendar.isleap(int(m[:4])) else 365
    yearly.append({"fiscal_year": m[:4], "total": bn(lenders + y["to_own_funds"]), "to_lenders": bn(lenders), "to_own_funds": bn(y["to_own_funds"]), "to_lenders_a_day": bn(lenders / days), **{c: bn(y[c]) for c in COLS}})
for name, rs, least in (("monthly", out, 199), ("yearly", yearly, 17)):
    assert len(rs) >= least, ("short file", name, len(rs))
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rs[0]), lineterminator="\n"); w.writeheader(); w.writerows(rs)
print(len(out), "months to", out[-1]); print(yearly[-1])
