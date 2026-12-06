# DAX measures and columns

Measure names as used in the report. Table name: `Financial_loan_data`.

## Calculated column

```DAX
Good_vs_Bad_Loan =
IF (
    Financial_loan_data[LOAN_STATUS] IN { "Fully Paid", "Current" },
    "Good Loan",
    "Bad Loan"
)
```

## Measures

```DAX
Total Loan Application = COUNT ( Financial_loan_data[ID] )

Total Funded Amount = SUM ( Financial_loan_data[LOAN_AMOUNT] )

Total Amount Received = SUM ( Financial_loan_data[TOTAL_PAYMENT] )

Average Interest Rate = AVERAGE ( Financial_loan_data[INT_RATE] )

Average DTI Ratio = AVERAGE ( Financial_loan_data[DTI] )

Good Loan % =
DIVIDE (
    CALCULATE ( [Total Loan Application], Financial_loan_data[Good_vs_Bad_Loan] = "Good Loan" ),
    [Total Loan Application]
)

Bad Loan % = 1 - [Good Loan %]
```

## Why "Current" counts as a good loan

`Current` loans are still being repaid on time, so they are grouped with `Fully Paid`.
Only `Charged Off` (the bank stopped expecting repayment) is a bad loan.
