"""Recompute the dashboard KPIs from the raw data and add a few risk cuts.

Run:  python analysis/verify_kpis.py data/Financial_loan_data.xlsx
Output: analysis/kpi_check.md
"""
import sys
from pathlib import Path

import pandas as pd

src = Path(sys.argv[1] if len(sys.argv) > 1 else "data/Financial_loan_data.xlsx")
df = pd.read_excel(src)

# Light cleaning: trim spaces (TERM has a leading space) and make PURPOSE lower case
df["TERM"] = df["TERM"].str.strip()
df["PURPOSE"] = df["PURPOSE"].str.strip().str.lower()

good = df["LOAN_STATUS"].isin(["Fully Paid", "Current"])
df["Good_vs_Bad_Loan"] = good.map({True: "Good Loan", False: "Bad Loan"})
df["charged_off"] = (df["LOAN_STATUS"] == "Charged Off").astype(int)

M = 1_000_000
lines = ["# KPI check (Python vs Power BI dashboard)", ""]
lines += ["| KPI | Python result |", "| --- | --- |"]
lines += [
    f"| Total loan applications | {len(df):,} |",
    f"| Total funded amount | ${df.LOAN_AMOUNT.sum()/M:,.1f}M |",
    f"| Total amount received | ${df.TOTAL_PAYMENT.sum()/M:,.1f}M |",
    f"| Average interest rate | {df.INT_RATE.mean():.2%} |",
    f"| Average DTI | {df.DTI.mean():.2%} |",
    f"| Good loan % | {good.mean():.2%} ({good.sum():,} loans, ${df[good].LOAN_AMOUNT.sum()/M:,.1f}M funded) |",
    f"| Bad loan % | {(~good).mean():.2%} ({(~good).sum():,} loans, ${df[~good].LOAN_AMOUNT.sum()/M:,.1f}M funded, ${df[~good].TOTAL_PAYMENT.sum()/M:,.1f}M received) |",
]

dec = df[df.ISSUE_DATE.dt.month == 12]
nov = df[df.ISSUE_DATE.dt.month == 11]
lines += [
    "",
    "## Month-to-date (December 2021) vs November",
    "",
    f"- Applications: {len(dec):,} ({len(dec)/len(nov)-1:+.1%} MoM)",
    f"- Funded: ${dec.LOAN_AMOUNT.sum()/M:,.1f}M ({dec.LOAN_AMOUNT.sum()/nov.LOAN_AMOUNT.sum()-1:+.1%} MoM)",
    "",
    "## Data quality notes",
    "",
    f"- {df.EMP_TITLE.isna().sum():,} loans have a blank EMP_TITLE (job title); not used in any KPI.",
    "- TERM values had a leading space (' 36 months'); trimmed.",
    "- PURPOSE mixed upper and lower case ('Debt consolidation' vs 'car'); made lower case.",
    f"- Loan IDs are unique: {df.ID.is_unique}.",
]


def rate_table(col, title):
    t = df.groupby(col).agg(loans=("ID", "count"), charged_off_rate=("charged_off", "mean"))
    t = t.sort_values("charged_off_rate", ascending=False)
    out = ["", f"## Charge-off rate by {title}", "", f"| {title} | Loans | Charged off |", "| --- | --- | --- |"]
    out += [f"| {i} | {int(r.loans):,} | {r.charged_off_rate:.1%} |" for i, r in t.iterrows()]
    return out


lines += rate_table("GRADE", "grade")
lines += rate_table("TERM", "term")
lines += rate_table("PURPOSE", "purpose")
lines += rate_table("VERIFICATION_STATUS", "verification status")

out = Path(__file__).with_name("kpi_check.md")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
