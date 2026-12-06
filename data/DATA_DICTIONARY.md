# Data dictionary: Financial_loan_data.xlsx

38,576 loans issued from 1 January to 12 December 2021, one row per loan. Amounts are in US dollars.

| Column | Meaning |
| --- | --- |
| ID | Unique loan ID |
| MEMBER_ID | Unique borrower ID |
| ISSUE_DATE | Date the loan was given |
| PURPOSE | Why the borrower took the loan (debt consolidation, car, wedding…) |
| GRADE / SUB_GRADE | Risk grade set by the lender: A (lowest risk) to G (highest); sub-grades A1–G5 |
| TERM | Repayment period: 36 or 60 months |
| LOAN_STATUS | Fully Paid, Current (being repaid) or Charged Off (written off as unpaid) |
| LOAN_AMOUNT | Amount funded |
| TOTAL_PAYMENT | Amount the borrower has paid back so far |
| INT_RATE | Interest rate (0.12 = 12%) |
| INSTALLMENT | Monthly payment |
| ANNUAL_INCOME | Borrower's yearly income |
| DTI | Debt-to-income ratio: monthly debt payments ÷ monthly income |
| EMP_TITLE / EMP_LENGTH | Job title and years in the job (1,438 job titles are blank) |
| HOME_OWNERSHIP | Rent, Mortgage, Own, Other, None |
| ADDRESS_STATE | Borrower's US state |
| VERIFICATION_STATUS | Whether the lender checked the borrower's income |
| TOTAL_ACC | Number of credit accounts the borrower has |
| LAST_PAYMENT_DATE / NEXT_PAYMENT_DATE / LAST_CREDIT_PULL_DATE | Payment and credit-check dates |
