# Challenge 2: Cascading Rollback

**Category:** Silent Data Corruption — Transaction Rollback
**Files:** `rollback_engine.py`, `corrupted_ledger.json`, `checker.py`

## Scenario
Transfers between accounts are applied optimistically before validation
finishes. One transfer later fails validation and gets rolled back —
but other transfers that happened afterward may have depended on the
funds that the failed transfer brought in.

## Task
1. Read `rollback_engine.py` to see how a failed transaction is undone.
2. Run it and see the resulting account balances.
3. Determine which (if any) other transfers should ALSO have been
   undone because they depended on funds from the failed transfer.
4. Compute the CORRECT final balances and the checksum the audit tool
   expects: `sum(balance[account] * (rank+1))` where rank is the
   account's 0-indexed position when account names are sorted
   alphabetically.
5. Run: `python3 checker.py <your_checksum>`
