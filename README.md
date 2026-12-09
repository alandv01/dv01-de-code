# Data Engineer code challenge: loan performance pipeline

Thanks for taking the time to do this. It is modeled on the work the team does every day: taking
monthly loan files from trustees, each in its own layout, and turning them into one clean table that
analysts can query.

Plan on four to six hours. We would rather see a smaller piece done carefully, with a clear write-up,
than everything done in a hurry. Use whatever tools you are comfortable with. The repo has an optional
dbt scaffold that runs locally on DuckDB, but pandas, Spark, plain SQL or anything else is fine.

## The problem

Two mortgage pools, `job_a` and `job_b`, are serviced and reported by the same trustee, Northbank.
For each pool you get:

- `data/<job>/closing_tape.csv`: one row per loan as of the pool's cutoff date. Static loan
  attributes plus the balance and status on that date. Each pool's tape comes from a different
  originator, so the two tapes have different column names, units and formats.
- `data/<job>/remit/remit_<period>_<delivered>.csv`: one file per monthly reporting period, one
  row per loan. Both pools use the same Northbank layout. `<period>` is the last day of the
  reporting month. `<delivered>` is the date the trustee sent the file. If a period was delivered
  more than once, the latest delivery replaces the earlier one in full.

Build the **loan-month table**: one row per loan per reporting period, for both jobs, with the
columns and rules in `docs/target_schema.md`. The remit files carry the monthly numbers, the tape
carries the static attributes, and a handful of columns are derived.

## How this runs for real

The closing tape arrives once. A new remit file arrives every month, and the pipeline runs again
after each one. Design for that. A run should add the new period, cope with a resend of an earlier
period, and produce the same table whether it is run once over all the files or once a month as
they arrived. You do not need to build a scheduler, but your write-up should say how a monthly run
would work.

Files can be late or missing. The output rule is fixed: a period with no file has no rows (see
`docs/target_schema.md`). What you decide is how the pipeline should behave when it happens, for
example fail the run, carry on and flag it, or carry on silently. Say what you chose and why in
your notes.

## Checking your work

`checks/expected_aggregates.csv` has pool-level totals by month computed from our reference
output. `checks/tie_out.py` compares your loan-month table to it and prints, per job and month,
which totals tie and which do not:

```bash
python checks/tie_out.py path/to/your/loan_month.csv
```

It needs only the Python standard library and expects the column names and formats in
`docs/target_schema.md`. The totals do not have to tie on the first pass, but when they do not,
we want to know what you found.

## Tests

Include tests with your pipeline, in whatever framework fits your tools. At a minimum:

- the key (`job_id`, `loan_id`, `report_month`) is unique
- `beginning_balance` equals the previous row's `ending_balance` for every loan
- no negative balances and no negative `principal_paid`
- every loan in the output is on the closing tape

Beyond that, test the rules that bit you. A test that catches a problem you found in this data is
worth more to us than ten that cannot fail.

## What to hand in

1. Your code, with whatever structure you would use if a third pool arrived next month.
2. The loan-month table for both jobs as CSV, one file per job or one combined file. The tie-out script reads CSV only, with the column names and formats in `docs/target_schema.md`.
3. Your tests, and how to run them.
4. A short write-up (`NOTES.md`, about a page) covering:
   - how you laid out the pipeline, and how a monthly run works, including a resend and a
     missing file
   - every place the data did not behave as documented, and what you decided to do about it
   - which aggregates tied and which did not, and why
   - one design question: analysts sometimes need to correct a single loan's value in a single
     month, for example a balance the trustee got wrong. How would you support that without
     editing the source files or hard-coding loan ids into the pipeline, so that the correction
     survives next month's run?

Please do not spend time on infrastructure, orchestration or dashboards. We are looking at how you
read data, how you structure transformation code, and how you tell us what you found.

## How to submit

1. Click **Use this template** on this repository and create your own copy under your GitHub
   account. Name it whatever you like. Public or private is your choice.
2. Work in that copy and commit as you go. We read the history as well as the result.
3. When you are done, reply to the email you received with the link to your repository. If it is
   private, invite the GitHub users named in that email so we can read it.
4. Do not open a pull request against this template repository.

## Files

```
README.md
data/job_a/closing_tape.csv
data/job_a/remit/remit_YYYY-MM-DD_YYYYMMDD.csv   (one per period)
data/job_b/closing_tape.csv
data/job_b/remit/...
docs/target_schema.md          the output table, column by column, with rules
docs/job_a_closing_tape.md     field dictionary for job_a's tape
docs/job_b_closing_tape.md     field dictionary for job_b's tape
docs/northbank_remit.md        field dictionary for the monthly remit layout
checks/expected_aggregates.csv pool-level totals by month
checks/tie_out.py              compares your output to the totals
dbt/                           optional dbt + DuckDB scaffold (see dbt/README.md)
```

## Notes

- All data is synthetic. Pools, servicers, trustees and loans are invented.
- Numbers are in US dollars. Balances are rounded to cents.
- If a rule in the docs seems ambiguous, pick an interpretation, state it in your notes, and
  keep going. That is what we would do.
- Questions are welcome.  If something blocks you, or you are unsure what we are asking for, raise the questions.
