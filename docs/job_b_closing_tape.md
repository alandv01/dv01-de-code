# job_b closing tape (BIRCH 2021-INV1)

`data/job_b/closing_tape.csv`. One row per loan as of the cutoff date. Produced by a different
originator than job_a, so the layout differs.

| column | type | notes |
|---|---|---|
| `loan_number` | integer | No padding. |
| `pool_name` | string | |
| `orig_date` | date | `MM/DD/YYYY` |
| `orig_balance` | decimal | USD |
| `orig_rate` | decimal | **Decimal** (0.04125 means 4.125%). |
| `orig_term` | integer | Months |
| `amort_type` | string | `FIXED` or `ARM` |
| `maturity_dt` | date | `MM/DD/YYYY` |
| `first_pay_dt` | date | `MM/DD/YYYY` |
| `purpose` | string | Code: `P` purchase, `R` rate/term refinance, `C` cash-out refinance |
| `occupancy` | string | `Primary`, `Second Home`, `Investor` |
| `prop_type` | string | `Single Family`, `PUD`, `Condominium`, `2-4 Family` |
| `lien` | integer | |
| `doc_type` | string | |
| `arm_index` | string | Blank for fixed-rate loans |
| `arm_margin` | decimal | Percent. Blank for fixed-rate loans |
| `borrower_fico` | integer | Primary borrower |
| `coborrower_fico` | integer | Blank when there is no co-borrower |
| `dti` | decimal | Percent |
| `ltv` | decimal | **Decimal** (0.725 means 72.5%). |
| `state` | string | |
| `zip3` | integer | |
| `cutoff_dt` | date | `MM/DD/YYYY` |
| `cutoff_bal` | decimal | Balance owed on the cutoff date |
| `cutoff_status` | string | |
