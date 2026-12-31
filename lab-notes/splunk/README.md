# Splunk investigation | Five failures before a successful sign-in

**Synthetic training exercise · SPL and Python · No production data**

Three accounts signed in successfully. Which success followed at least five failed attempts for the same account and source address in the previous five minutes?

**Result:** Only `finch` qualified. Counting by source alone also flagged `robin`. That second result came from combining two users' failures.

[View the 18 events (CSV)](./auth_events.csv) · [Independent Python check](./check.py)

## 1. Establish the timeline

The CSV uses fictional accounts and documentation IP ranges. Upload it to Splunk as a CSV lookup file named `auth_events.csv` in the search app. The searches use the timestamp in each row, so you don't need an index or a production log source.

```spl
| inputlookup auth_events.csv
| eval _time=strptime(utc,"%Y-%m-%dT%H:%M:%S%z")
| sort 0 + _time
| table event_id utc account src_ip outcome
```

Check for 18 rows, 15 failures and three successes. The times in the table are UTC. All event timestamps in this fixture are distinct.

## 2. Test the broader rule against the narrower one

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

I keep failures in the stream until both counts are calculated. Each success contributes zero to the sums. Filtering to successes earlier would discard the very events the rule needs.

## 3. Expected results

| Success (UTC) | Account | Source only | Source + account | Decision |
| --- | --- | ---: | ---: | --- |
| 09:00:45 | finch | 5 | 5 | Review |
| 09:01:10 | robin | 5 | 3 | Below threshold |
| 09:09:00 | tern | 3 | 3 | Below threshold |

- **finch** — events 01, 02, 03, 06 and 08 precede success 10. The first failure was 4 minutes 45 seconds earlier. Fixed five-minute buckets split this sequence at 09:00.
- **robin** — events 07 and 09 belong to `wren`. Both accounts used the same source. Only three failures belonged to `robin`.
- **tern** — five failures appear in the full history, but events 13 and 14 were already outside the window at success 18.

## 4. Analyst handover

> Review the 09:00:45 UTC sign-in for finch from 192.0.2.11. Five failures from the same address preceded it within five minutes. Check the authentication failure reasons, device history, MFA result and activity after sign-in. The available events don't establish who signed in.

A user struggling with a password could produce this sequence. The narrow rule also misses activity spread across accounts or addresses. Multi-account activity warrants a separate detection rule.

## 5. Reproduce the arithmetic

From the repository root, run `python3 lab-notes/splunk/check.py`. The script compares each successful sign-in directly with earlier failures, independently of the SPL. It checks both grouping methods against the table above.

**Validation:** The Python check was run on this fixture. The SPL is a proposed implementation; validation was performed using Python, not a live Splunk instance. Five failures is an exercise threshold, not a production baseline.

[Splunk streamstats reference](https://help.splunk.com/en/splunk-enterprise/spl-search-reference/9.4/search-commands/streamstats) · [Portfolio](../../README.md)
