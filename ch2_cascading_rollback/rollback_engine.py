"""
Optimistic Transfer Rollback Engine
------------------------------------
Transfers are applied optimistically (before validation completes) for
latency reasons. If a transfer later fails validation, it is rolled back.

A finance audit flagged that account balances after a rollback don't
reconcile with a from-scratch replay that simply excludes the failed
transfer entirely. Find out what's wrong, determine the CORRECT final
balances, and compute the checksum the audit tool expects.
"""
import json


def rollback(state_before_rollback, transfers, failed_tx_id):
    """
    Undo the effect of the failed transaction.
    """
    state = dict(state_before_rollback)
    failed = next(t for t in transfers if t["id"] == failed_tx_id)
    state[failed["from"]] += failed["amount"]
    state[failed["to"]] -= failed["amount"]
    return state


def compute_checksum(state):
    """Deterministic weighted checksum over account balances, sorted by account name."""
    return sum(state[k] * (idx + 1) for idx, k in enumerate(sorted(state)))


def replay_optimistic(initial_balances, transfers):
    state = dict(initial_balances)
    for tx in transfers:
        state[tx["from"]] -= tx["amount"]
        state[tx["to"]] += tx["amount"]
    return state


if __name__ == "__main__":
    with open("corrupted_ledger.json") as f:
        data = json.load(f)

    state_before = replay_optimistic(data["initial_balances"], data["transfers"])
    after_rollback = rollback(state_before, data["transfers"], data["failed_transaction_id"])

    print("State before rollback:", state_before)
    print("State after rollback (production code path):", after_rollback)
    print("Ledger reported state:", data["ledger_reported_state_after_rollback"])
    print("Checksum of production rollback result:", compute_checksum(after_rollback))
