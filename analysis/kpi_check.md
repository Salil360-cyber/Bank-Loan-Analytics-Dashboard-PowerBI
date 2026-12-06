# KPI check (Python vs Power BI dashboard)

| KPI | Python result |
| --- | --- |
| Total loan applications | 38,576 |
| Total funded amount | $435.8M |
| Total amount received | $473.1M |
| Average interest rate | 12.05% |
| Average DTI | 13.33% |
| Good loan % | 86.18% (33,243 loans, $370.2M funded) |
| Bad loan % | 13.82% (5,333 loans, $65.5M funded, $37.3M received) |

## Month-to-date (December 2021) vs November

- Applications: 4,314 (+6.9% MoM)
- Funded: $54.0M (+13.0% MoM)

## Data quality notes

- 1,438 loans have a blank EMP_TITLE (job title); not used in any KPI.
- TERM values had a leading space (' 36 months'); trimmed.
- PURPOSE mixed upper and lower case ('Debt consolidation' vs 'car'); made lower case.
- Loan IDs are unique: True.

## Charge-off rate by grade

| grade | Loans | Charged off |
| --- | --- | --- |
| G | 313 | 31.3% |
| F | 1,028 | 30.3% |
| E | 2,786 | 24.8% |
| D | 5,182 | 20.7% |
| C | 7,904 | 16.0% |
| B | 11,674 | 11.5% |
| A | 9,689 | 5.7% |

## Charge-off rate by term

| term | Loans | Charged off |
| --- | --- | --- |
| 60 months | 10,339 | 22.3% |
| 36 months | 28,237 | 10.7% |

## Charge-off rate by purpose

| purpose | Loans | Charged off |
| --- | --- | --- |
| small business | 1,776 | 25.6% |
| renewable_energy | 94 | 18.1% |
| educational | 315 | 15.9% |
| house | 366 | 15.6% |
| other | 3,824 | 15.4% |
| moving | 559 | 15.0% |
| medical | 667 | 15.0% |
| debt consolidation | 18,214 | 14.6% |
| vacation | 352 | 14.2% |
| home improvement | 2,876 | 11.4% |
| car | 1,497 | 10.4% |
| credit card | 4,998 | 10.2% |
| major purchase | 2,110 | 9.8% |
| wedding | 928 | 9.3% |

## Charge-off rate by verification status

| verification status | Loans | Charged off |
| --- | --- | --- |
| Verified | 12,335 | 15.7% |
| Source Verified | 9,777 | 14.1% |
| Not Verified | 16,464 | 12.2% |
