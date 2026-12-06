# Bank Loan Analytics Dashboard (Power BI)

A two-page Power BI dashboard that helps a bank's lending team track loan volume, money lent and repaid, and how many loans go bad: on 38,576 loans issued in 2021.

**Type:** guided project. I built it by following the Wexllent YouTube tutorial on a bank loan dataset, then checked every KPI in Python and added a risk analysis of my own (see [What I added](#what-i-added)).
**Tools:** Power BI (Power Query, DAX, Azure Map), Excel, Python (pandas)

![Summary page](images/dashboard_summary.png)

## Business problem

The lending team needs one place to answer:

- How many loans did we give, how much money went out and how much came back?
- What share of loans are **good** (Fully Paid or Current) and what share are **bad** (Charged Off)?
- How do loans differ by month, state, term, home ownership, purpose and risk grade?

## Key numbers

| KPI | Value |
| --- | --- |
| Loan applications | **38,576** |
| Total funded | **$435.8M** |
| Total received | **$473.1M** |
| Average interest rate | **12.05%** |
| Average debt-to-income (DTI) | **13.33%** |
| Good loans | **86.18%** (33,243 loans, $370.2M funded, $435.8M received) |
| Bad loans | **13.82%** (5,333 loans, $65.5M funded, only $37.3M received) |

## Insights

1. **Bad loans lose money.** $65.5M was lent on charged-off loans but only $37.3M came back, a gap of about **$28.2M**.
2. **Demand kept growing.** Applications rose almost every month, from about 2.3K in January to 4.3K in December (+6.9% vs November).
3. **Risk grade works as expected.** Charge-off rate climbs from **5.7%** for grade A to **31.3%** for grade G.
4. **Longer loans fail twice as often.** 60-month loans: **22.3%** charged off vs **10.7%** for 36-month loans.
5. **Small business loans are the riskiest purpose** at **25.6%** charged off; debt consolidation is the biggest purpose (18,214 loans, 47%) at 14.6%.

## Recommendations

- Apply stricter checks or higher pricing to **grade E–G** and **60-month** loans, where charge-offs are highest.
- Review the approval rules for **small business** loans before growing that segment.
- Track the good-loan % every month next to volume, so growth does not come from riskier loans.

## Dashboard pages

| Page | What it shows |
| --- | --- |
| **Summary** | 5 KPI cards; good vs bad loan split (count, funded, received); funded vs received, applications, interest rate and DTI by loan status |
| **Overview** | Applications by month (line), by state (map), by term (donut), by home ownership (bar) and by purpose (treemap) |

Both pages share slicers for **grade (A–G)** and **purpose**, a reset-filter button and page navigation.

![Overview page](images/dashboard_overview.png)

## What I did

1. **Loaded** the Excel data into Power BI with Power Query and checked the column types.
2. **Created DAX** measures and a Good vs Bad loan column ([DAX_measures.md](powerbi/DAX_measures.md)).
3. **Designed** a dark, two-page layout with KPI cards, charts, slicers and navigation buttons.

## What I added

- **KPI check in Python:** [`analysis/verify_kpis.py`](analysis/verify_kpis.py) recomputes every dashboard KPI from the raw file; all match ([results](analysis/kpi_check.md)). It also checks data quality: loan IDs are unique, 1,438 job titles are blank (not used in any KPI), and TERM / PURPOSE text needed trimming and consistent case.
- **Risk analysis:** charge-off rate by grade, term, purpose and verification status, which the tutorial dashboard does not show. Insights 3–5 come from this.

## Repository structure

```
data/       Financial_loan_data.xlsx + DATA_DICTIONARY.md
powerbi/    Bank_Loan_Analytics_Dashboard.pbix + DAX_measures.md
analysis/   verify_kpis.py + kpi_check.md
images/     dashboard screenshots
```

## How to open

1. Install **Power BI Desktop** (free, Windows).
2. Open `powerbi/Bank_Loan_Analytics_Dashboard.pbix`. If it asks for the data file, point it to `data/Financial_loan_data.xlsx`.
3. To rerun the check: `pip install pandas openpyxl`, then `python analysis/verify_kpis.py data/Financial_loan_data.xlsx`.

## Credits

Dataset and dashboard idea from the [Wexllent YouTube channel](https://youtube.com/@c_wexllent) tutorial. The data is a public, anonymised US consumer-loan sample used for learning.

**Author:** Salil Gokhale · [LinkedIn](https://www.linkedin.com/in/salil-gokhale-analytics) · [GitHub](https://github.com/Salil360-cyber)
