# Optional dbt scaffold

A minimal dbt project that runs on DuckDB and reads the CSVs in `../data` directly. Use it if you
want to, ignore it if you would rather work another way.

```bash
cd dbt
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
dbt build --profiles-dir .
```

`models/example/stg_job_a_remit_files.sql` shows how to read every remit file for a job in one
model and keep the file name, which you will need. `models/example/schema.yml` and
`tests/assert_remit_file_key_unique.sql` show the two kinds of dbt test (column-level and
singular SQL). Everything else is yours to design.

The profile writes to `challenge.duckdb` in this directory. Delete the file to start over.
