# Northbank monthly remit layout

Used by both `job_a` and `job_b`. One file per reporting period, one row per loan the trustee is
reporting that period.

File name: `remit_<period>_<delivered>.csv`, where `<period>` is the last calendar day of the
reporting month (`YYYY-MM-DD`) and `<delivered>` is the date the file was sent (`YYYYMMDD`).
A period may be delivered more than once. The latest delivery supersedes the earlier one in full.

Dates are `YYYY-MM-DD`. Money is USD to the cent. Blank means not reported.

| column | type | notes |
|---|---|---|
| `Loan_Number` | string | Trustee's loan number. Matches the tape's loan id once formatting differences are removed. |
| `Servicer_Name` | string | |
| `Original_Balance` | decimal | |
| `Current_Balance` | decimal | **Scheduled** ending balance: where the balance would be if every payment had been made on time. |
| `Actual_Current_Balance` | decimal | **Actual** ending balance owed by the borrower. |
| `Current_Loan_Rate` | decimal | Percent. |
| `Current_PI` | decimal | Scheduled principal and interest payment. |
| `Scheduled_Principal` | decimal | Scheduled principal collected this period. Includes catch-up payments when a delinquent loan cures. |
| `Partial_Prepayments` | decimal | Curtailments. |
| `Prepayments_In_Full` | decimal | Balance paid off this period. |
| `Interest_Paid` | decimal | |
| `Borrower_Next_Due_Date` | date | The next contractual payment due. Advances by one month for each payment made. |
| `Paid_In_Full_Effective_Date` | date | Set in the period the loan paid off. |
| `Delinquent_Code` | string | See below. |
| `Loss_On_Liquidated_Property` | decimal | Realized loss, reported in the period of liquidation. |
| `FICO_Raw_Score_Number` | integer | Borrower score at origination, as the servicer has it. |
| `First_Payment_Date` | date | |
| `Maturity_Date` | date | |
| `Remaining_Term` | integer | |

## Delinquent_Code

| code | meaning |
|---|---|
| `0` | none |
| `15` | bankruptcy |
| `30` | foreclosure |
| `40` | REO (treat as foreclosure) |
| `60` | liquidated this period |

The code reports a legal status. It does not tell you how many payments are missed. Derive that
from `Borrower_Next_Due_Date` as described in `target_schema.md`.
