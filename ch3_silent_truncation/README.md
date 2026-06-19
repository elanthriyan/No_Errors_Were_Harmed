# Challenge 3: Silent Truncation

**Category:** Silent Data Corruption — Billing Aggregation
**Files:** `billing_aggregator.py`, `corrupted_ledger.json`, `checker.py`

## Scenario
A customer's daily bill came out suspiciously low. Usage is billed at
a fractional-cent rate per second and aggregated into a daily total in
integer cents.

## Task
1. Read `billing_aggregator.py` to see how the daily total is computed.
2. Run it against `corrupted_ledger.json`.
3. Think carefully about WHEN rounding happens in the aggregation and
   what effect that has across thousands of small values.
4. Compute the CORRECT daily total in cents.
5. Run: `python3 checker.py <your_total_cents>`
