# Five failed sign-ins, then a success

**Detection exercise · Splunk SPL and Python · 18 synthetic events**

I wanted to know which successful sign-ins followed at least five failures for the **same account and source IP** in the previous five minutes. Counting by IP alone gave me two candidates. Checking the accounts left one.

[View the events](./auth_events.csv) · [Open the Python check](./check.py) · [Jump to the SPL](#splunk-search)

![Five-minute counts. Finch has five matching failures, robin has three plus two from another user, and tern has three in the window.](./sign-in-comparison.svg)

## What changed the decision?

| Successful sign-in (UTC) | Same IP | Same IP and account | Decision |
| --- | ---: | ---: | --- |
| 09:00:45 · `finch` | 5 | 5 | Review |
| 09:01:10 · `robin` | 5 | 3 | Below threshold |
| 09:09:00 · `tern` | 3 | 3 | Below threshold |

**Finch crossed a time boundary.** Events 01, 02, 03, 06 and 08 all fell within 4 minutes 45 seconds of the successful sign-in. Splitting the log into fixed five-minute blocks at 09:00 would have missed the sequence.

**Robin shared an IP address.** Two of the five failures, events 07 and 09, belonged to `wren`. Counting them against `robin` would have created a false positive for this rule.

**Tern had five failures in total.** By the time the account signed in, the first two failures were more than five minutes old. Only three counted.

## Analyst handover

> Review the 09:00:45 UTC sign-in for `finch` from `192.0.2.11`. Five failed attempts from that address preceded the success. Check the failure reasons, device history, MFA result and activity after sign-in. A user retrying a password could produce the same pattern.

I’d investigate activity across multiple accounts separately. Grouping by account helps with this question, but can hide a pattern spread across users.

## Splunk search

This is my proposed SPL for the exercise. To try it, upload `auth_events.csv` as a CSV lookup in Splunk. It contains 15 failures and three successes, each with a distinct UTC timestamp.

```spl
| inputlookup auth_events.csv
| eval _time=strptime(utc,"%Y-%m-%dT%H:%M:%S%z")
| eval failed=if(outcome="failure",1,0)
| sort 0 + _time
| streamstats time_window=5m sum(failed) AS source_failures BY src_ip
| streamstats time_window=5m sum(failed) AS pair_failures BY src_ip account
| where outcome="success"
| eval decision=if(pair_failures>=5,"review","below threshold")
| table utc account src_ip source_failures pair_failures decision
```

Both counts need the failed events, so I filter for successful sign-ins only after calculating the rolling totals. A success adds zero to each count.

## Reproducing the result

From the repository root, run the following with Python 3.9 or later.

```bash
python3 lab-notes/splunk/check.py
```

The [Python script](./check.py) compares each success directly with earlier failures and checks both counts against the table. It uses only the standard library. The results above were verified in Python. The SPL is untested in Splunk.

[Back to the portfolio](../../README.md) · [Wireless capture review](../wireless-capture-review.md)
