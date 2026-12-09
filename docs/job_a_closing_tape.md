# job_a closing tape (ALDER 2021-1)

`data/job_a/closing_tape.csv`. One row per loan as of the cutoff date. Produced by the originator.

| column | type | notes |
|---|---|---|
| `Loan ID` | string | Ten characters, zero-padded on the left. |
| `Deal Name` | string | |
| `Origination Date` | date | `YYYY-MM-DD` |
| `Original Balance` | decimal | USD |
| `Note Rate` | decimal | **Percent** (3.375 means 3.375%). |
| `Original Term` | integer | Months |
| `Amortization Type` | string | `Fixed` or `ARM` |
| `Maturity Date` | date | `YYYY-MM-DD` |
| `First Payment Date` | date | `YYYY-MM-DD` |
| `Loan Purpose` | string | `Purchase`, `Rate/Term Refinance`, `Cash-Out Refinance` |
| `Occupancy` | string | Code: `P` primary, `S` second home, `I` investor |
| `Property Type` | string | Code: `SFR`, `PUD`, `CONDO`, `2-4` |
| `Lien Position` | integer | |
| `Documentation Type` | string | |
| `ARM Index` | string | Blank for fixed-rate loans |
| `ARM Margin` | decimal | Percent. Blank for fixed-rate loans |
| `FICO` | integer | Primary borrower. May be blank. |
| `DTI` | decimal | Percent |
| `LTV` | decimal | Percent |
| `State` | string | |
| `Zip3` | integer | First three digits of the property zip code |
| `Cutoff Date` | date | Same for every loan in the pool |
| `Cutoff Balance` | decimal | Balance owed on the cutoff date |
| `Cutoff Status` | string | |
