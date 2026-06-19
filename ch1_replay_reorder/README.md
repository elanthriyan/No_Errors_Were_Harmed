# Challenge 1: Replay Reorder

**Category:** Silent Data Corruption — Crash Recovery
**Files:** `replay_engine.py`, `corrupted_ledger.json`, `checker.py`

## Scenario
A finance audit flagged that an account's recovered balance after a
crash doesn't match what a clean replay of the full transaction log
produces. The recovery code resumes from a checkpoint instead of
replaying everything, for performance reasons.

## Task
1. Read `replay_engine.py` to understand how recovery works.
2. Run it against `corrupted_ledger.json` and observe the recovered balance.
3. Figure out exactly what's wrong with the resume logic relative to a
   full from-scratch replay.
4. Compute what the CORRECT final balance should be.
5. Run: `python3 checker.py <your_answer>`

The flag is only produced if your answer is correct. It is not stored
anywhere in this folder.
