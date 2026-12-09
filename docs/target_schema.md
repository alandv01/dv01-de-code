# Target: the loan-month table

One row per loan per reporting period. Key: `job_id`, `loan_id`, `report_month`.

## Which rows exist

- A loan has a row for every reporting period in which the trustee delivered it, from the first
  period after the cutoff date onward.
- A loan's history ends in the period its ending balance first reaches zero (paid off or
  liquidated). That period's row is included. Any rows the trustee delivers for that loan in later
  periods are excluded.
- If no file was delivered for a period, there are no rows for that period. Do not invent them.
- If a period was delivered more than once, use the latest delivery only.
- Loans on the tape that never appear in a remit, and remit loans not on the tape, are excluded.
  Report the counts in your notes.

## Identifiers

| column | type | rule |
|---|---|---|
| `job_id` | string | `job_a` or `job_b` |
| `loan_id` | string | The loan number as a string with no leading zeros. The tape and the remit may format it differently; they refer to the same loan. |
| `report_month` | date | Last day of the reporting period, from the remit file name. |

## Static columns

From the closing tape. Carried unchanged onto every row of the loan. Where the tape and the remit
both report a static value and disagree, **the tape wins**; note the loans affected in your
write-up.

| column | type | rule |
|---|---|---|
| `pool_id` | string | Deal or pool name from the tape. |
| `origination_date` | date | Tape origination date. If missing on the tape, use the remit's first payment date minus one month. |
| `original_balance` | decimal | Tape original balance. |
| `original_rate` | decimal | Tape note rate **as a decimal** (0.03375, not 3.375). |
| `original_term` | integer | Months. |
| `loan_purpose` | string | `Purchase`, `Rate/Term Refinance` or `Cash-Out Refinance`. |
| `fico` | integer | The primary borrower's score from the tape. If missing on the tape, use the first remit value for the loan. |
| `ltv` | decimal | Loan-to-value **as a percent** (72.5, not 0.725), one decimal. |

## Monthly columns

From the remit row for that period.

| column | type | rule |
|---|---|---|
| `beginning_balance` | decimal | The loan's `ending_balance` from its previous row in your table. For the first row, the tape's cutoff balance. |
| `ending_balance` | decimal | The **actual** ending balance (what the borrower owes), not the scheduled one. |
| `scheduled_principal` | decimal | Scheduled principal collected in the period. |
| `unscheduled_principal` | decimal | Partial prepayments plus prepayments in full. Zero if none. |
| `next_due_date` | date | The borrower's next due date as reported. |
| `paid_in_full_date` | date | Null unless the loan paid in full. |
| `loss_amount` | decimal | Realized loss in the period. Zero if none. |

## Derived columns

| column | type | rule |
|---|---|---|
| `loan_age` | integer | Months from `origination_date` to `report_month`, counting calendar months: `(year(report_month) * 12 + month(report_month)) - (year(origination_date) * 12 + month(origination_date))`. |
| `months_delinquent` | integer | `0` if `ending_balance` is zero. Otherwise `(year(report_month)*12 + month(report_month)) - (year(next_due_date)*12 + month(next_due_date)) + 1`, floored at zero. A loan whose next due date falls in the month after `report_month` is current. |
| `delinquency_bucket` | string | Null when `ending_balance` is zero. Otherwise `Current` (0 months), `30` (1), `60` (2), `90+` (3 or more). |
| `loan_status` | string | First rule that matches: `Paid Off` if `paid_in_full_date` is set; `Liquidated`, `Foreclosure` or `Bankruptcy` from the remit status code (see `docs/northbank_remit.md`); `Delinquent` if `months_delinquent` is 1 or more; else `Current`. |
| `principal_paid` | decimal | `beginning_balance - ending_balance - loss_amount`. |
| `cumulative_loss` | decimal | Running sum of `loss_amount` over the loan's rows, ordered by `report_month`. |

Round money columns to cents and rates to five decimals.

## The aggregates file

`checks/expected_aggregates.csv` has one row per `job_id` and `report_month`:

| column | definition |
|---|---|
| `loan_count` | rows in the loan-month table for that period |
| `active_loan_count` | rows with `ending_balance > 0` |
| `ending_balance` | sum of `ending_balance` |
| `pool_original_balance` | sum of `original_balance` over every loan on the closing tape; the same value on every row of a job |
| `pool_factor` | `ending_balance / pool_original_balance` |
| `scheduled_principal`, `unscheduled_principal`, `loss_amount` | sums |
| `paid_off_count` | rows with `loan_status = 'Paid Off'` |
| `dq60_plus_count` | rows with `delinquency_bucket` in (`60`, `90+`) |
| `dq60_plus_rate` | `dq60_plus_count / active_loan_count` |
| `cumulative_loss` | running sum of the period `loss_amount`, by job |
