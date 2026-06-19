"""
Crash-Recovery Replay Engine
-----------------------------
This module replays a transaction log against a starting balance after
a crash, resuming from the last checkpoint. It is used in production
to recover account state after unexpected restarts.

A finance audit flagged that the recovered balance for one account
does not match what a clean re-run of the FULL transaction log produces.
Find out why, determine what the balance SHOULD have been, and report it.
"""
import json


def replay_from_checkpoint(transactions, checkpoint_index, balance_at_checkpoint):
    """
    Resume replay from the checkpoint.

    `checkpoint_index` is the index of the last transaction that was
    confirmed applied before the crash. `balance_at_checkpoint` is the
    balance that was persisted at that point.
    """
    balance = balance_at_checkpoint
    for tx in transactions[checkpoint_index:]:
        if tx["type"] == "credit":
            balance += tx["amount"]
        else:
            balance -= tx["amount"]
    return balance


def replay_full(transactions, starting_balance=10000):
    """Clean replay of the entire log from scratch (ground truth, slow path)."""
    balance = starting_balance
    for tx in transactions:
        if tx["type"] == "credit":
            balance += tx["amount"]
        else:
            balance -= tx["amount"]
    return balance


if __name__ == "__main__":
    with open("corrupted_ledger.json") as f:
        data = json.load(f)

    recovered = replay_from_checkpoint(
        data["transactions"],
        data["checkpoint_index"],
        data["balance_at_checkpoint"],
    )
    print("Recovered balance (production code path):", recovered)
    print("Ledger reported final balance:", data["ledger_reported_final_balance"])
