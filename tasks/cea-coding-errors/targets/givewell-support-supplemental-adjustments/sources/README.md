# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1_rKbwvqAJ` | [Morbidity from malaria (shared publicly from CEA)](https://docs.google.com/spreadsheets/d/1_rKbwvqAJ_ixg_wSy6qLSy3hn-XPsFipbpARpv3nLZo) | Sheet1 (108) | ITNs!E11, SMC!E11 |
| `1lbKvHqO1l` | [HKI preschool-aged deworming copy of 2017 Worm Intensity Workbook — Version 2](https://docs.google.com/spreadsheets/d/1lbKvHqO1lblOUoqvoTtEbNaExk9FumCdCxXzYJ-eGgM) | Worm intensity by program (641), Treatments by location (305), Worm intensity adjustment calcu (109), Custom adjustment (341) | VAS!E14 |

Not included:

- https://docs.google.com/spreadsheets/d/1A5Ur_U9CLXELX8iawfj1o8aRp_Nm09M23HBUCCfGjig: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1Igt89pPBais7EP6sODpCj8JSulVJqLM2XSqbSxfa3NQ: could not be downloaded (HTTP Error 410: Gone)
