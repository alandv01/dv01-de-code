#!/usr/bin/env python
"""Compare a loan-month table to checks/expected_aggregates.csv.

    python checks/tie_out.py path/to/loan_month.csv [more.csv ...]

Standard library only, CSV input only.  Expects the column names and formats in docs/target_schema.md
(dates as YYYY-MM-DD, booleans as true/false or True/False).  Several files are read as one
table, so one file per job is fine.
"""
from __future__ import annotations

import csv
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = os.path.join(HERE, "expected_aggregates.csv")
MONEY_TOL = 0.05
RATE_TOL = 0.000002

COMPARE = [
    ("loan_count", 0),
    ("active_loan_count", 0),
    ("ending_balance", MONEY_TOL),
    ("pool_factor", RATE_TOL),
    ("scheduled_principal", MONEY_TOL),
    ("unscheduled_principal", MONEY_TOL),
    ("paid_off_count", 0),
    ("dq60_plus_count", 0),
    ("dq60_plus_rate", RATE_TOL),
    ("loss_amount", MONEY_TOL),
    ("cumulative_loss", MONEY_TOL),
]


def num(x: str) -> float:
    return float(x) if x not in ("", None) else 0.0


def aggregate(paths: list[str], pool_orig: dict) -> dict:
    """pool_orig: job -> sum of original_balance over every loan on the closing tape, from expected_aggregates.csv."""
    sums = defaultdict(lambda: defaultdict(float))
    for path in paths:
        with open(path, newline="") as fh:
            for r in csv.DictReader(fh):
                k = (r["job_id"], r["report_month"])
                s = sums[k]
                end = num(r["ending_balance"])
                s["loan_count"] += 1
                s["active_loan_count"] += 1 if end > 0 else 0
                s["ending_balance"] += end
                s["scheduled_principal"] += num(r["scheduled_principal"])
                s["unscheduled_principal"] += num(r["unscheduled_principal"])
                s["paid_off_count"] += 1 if r["loan_status"] == "Paid Off" else 0
                s["dq60_plus_count"] += 1 if r["delinquency_bucket"] in ("60", "90+") else 0
                s["loss_amount"] += num(r["loss_amount"])
    out = {}
    cum = defaultdict(float)
    for k in sorted(sums):
        s = sums[k]
        job = k[0]
        denom = pool_orig.get(job, 0.0)
        cum[job] += s["loss_amount"]
        out[k] = dict(
            s,
            pool_factor=s["ending_balance"] / denom if denom else 0.0,
            dq60_plus_rate=s["dq60_plus_count"] / s["active_loan_count"] if s["active_loan_count"] else 0.0,
            cumulative_loss=cum[job],
        )
    return out


def main(paths: list[str]) -> int:
    with open(EXPECTED, newline="") as fh:
        expected = {(r["job_id"], r["report_month"]): r for r in csv.DictReader(fh)}
    pool_orig = {job: num(r["pool_original_balance"]) for (job, _), r in expected.items()}
    mine = aggregate(paths, pool_orig)
    bad_months = 0
    print(f"{'job':6} {'report_month':12} {'status':8} details")
    for k in sorted(set(expected) | set(mine)):
        job, month = k
        if k not in mine:
            print(f"{job:6} {month:12} MISSING  no rows in your output")
            bad_months += 1
            continue
        if k not in expected:
            print(f"{job:6} {month:12} EXTRA    {int(mine[k]['loan_count'])} rows for a period with no expected totals")
            bad_months += 1
            continue
        misses = []
        for col, tol in COMPARE:
            e, m = num(expected[k][col]), mine[k][col]
            if abs(e - m) > tol:
                misses.append(f"{col} expected {e:,.6g} got {m:,.6g}")
        if misses:
            bad_months += 1
            print(f"{job:6} {month:12} OFF      " + "; ".join(misses))
        else:
            print(f"{job:6} {month:12} TIE")
    total = len(set(expected) | set(mine))
    print(f"\n{total - bad_months} of {total} job-months tie.")
    return 1 if bad_months else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
