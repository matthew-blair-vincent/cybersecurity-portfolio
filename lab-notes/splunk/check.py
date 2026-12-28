"""Check the synthetic exercise independently of Splunk. Python 3.9+."""
import csv
from datetime import datetime, timedelta
from pathlib import Path

with Path(__file__).with_name("auth_events.csv").open(encoding="utf-8") as handle:
    events = list(csv.DictReader(handle))
for event in events:
    event["time"] = datetime.strptime(event["utc"], "%Y-%m-%dT%H:%M:%S%z")


def counts(success):
    prior = [
        row for row in events
        if row["outcome"] == "failure"
        and row["src_ip"] == success["src_ip"]
        and timedelta(0) < success["time"] - row["time"] <= timedelta(minutes=5)
    ]
    matched = [row for row in prior if row["account"] == success["account"]]
    return len(prior), len(matched)


results = {row["account"]: counts(row) for row in events if row["outcome"] == "success"}
assert len(events) == 18 and results == {"finch": (5, 5), "robin": (5, 3), "tern": (3, 3)}
for name, (source, pair) in results.items():
    print(f"{name}: source={source}, source_and_account={pair}, flag={pair >= 5}")
