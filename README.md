# Silent Data Corruption — CTF Set (3 Challenges)

Each challenge ships a piece of production-style code with a *silent*
logic bug — nothing crashes, nothing throws, the system just quietly
produces a wrong number. Your job is to find the bug by reading and
running the code, then correctly recompute the right answer.

## Rules
- No flag text exists anywhere in any file. Flags are only produced by
  `checker.py` once you submit the CORRECT computed value.
- All three challenges use the SAME flag for every participant — the
  flag depends only on the correct ground-truth answer, not on you.
- Everything runs fully offline with the Python 3 standard library.
  No internet access or external services required.
- Each challenge has its own salt, so flags don't overlap across
  challenges.

## Challenges
| # | Folder | Theme |
|---|--------|-------|
| 1 | `ch1_replay_reorder` | Crash-recovery checkpoint off-by-one |
| 2 | `ch2_cascading_rollback` | Rollback that misses dependent transactions |
| 3 | `ch3_silent_truncation` | Rounding at the wrong stage of aggregation |

## Requirements
- Python 3.9+ (stdlib only, no pip installs needed)
- Works on macOS / Linux / Windows

## How to start
```
cd ch1_replay_reorder
python3 replay_engine.py
# ... investigate, compute the correct value ...
python3 checker.py <your_answer>
```
Repeat for `ch2_cascading_rollback` and `ch3_silent_truncation`.

## All the Best
