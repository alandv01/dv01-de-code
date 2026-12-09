-- Example only: reads every job_a remit file into one relation and keeps the file name.
-- The period and delivery date are in the file name, not in the rows.
select
    regexp_extract(filename, 'remit_(\d{4}-\d{2}-\d{2})_(\d{8})\.csv', 1) as period,
    regexp_extract(filename, 'remit_(\d{4}-\d{2}-\d{2})_(\d{8})\.csv', 2) as delivered,
    *
from read_csv_auto(
    '{{ var("data_dir") }}/job_a/remit/remit_*.csv',
    filename = true,
    union_by_name = true,
    types = {'Loan_Number': 'VARCHAR', 'Delinquent_Code': 'VARCHAR'}
)
