-- Singular test: a loan appears at most once per delivered file.
-- A singular test fails when it returns rows.  Pattern for your own multi-column checks.
select Loan_Number, period, delivered, count(*) as n
from {{ ref('stg_job_a_remit_files') }}
group by 1, 2, 3
having count(*) > 1
