"""
Daily Billing Aggregator
--------------------------
Sums per-second micro-usage costs into a daily total in integer cents
for invoicing. A customer complained their bill is suspiciously low.

Determine the CORRECT daily total in cents.
"""
import json


def aggregate_daily_total_cents(usage_events):
    """
    Roll up per-second usage costs (in dollars, fractional) into a
    daily total expressed in integer cents.
    """
    total_cents = 0
    for event in usage_events:
        cost_dollars = event["cost"]
        cost_cents = round(cost_dollars * 100)
        total_cents += cost_cents
    return total_cents


if __name__ == "__main__":
    with open("corrupted_ledger.json") as f:
        data = json.load(f)

    total = aggregate_daily_total_cents(data["usage_events"])
    print("Production aggregator result (cents):", total)
    print("Ledger reported daily total:", data["ledger_reported_daily_total_cents"])
    print("Number of usage events:", len(data["usage_events"]))
