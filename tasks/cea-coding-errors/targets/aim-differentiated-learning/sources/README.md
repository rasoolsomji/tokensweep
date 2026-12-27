# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1epyGHcuM9` | [Steady-state Fortify Health iron fortification CEA [June 2019]](https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA) | Notes (17), User inputs (56), Moral weights (149), FH (India) Iron fortification (113), Counterfactual (601), Results - fortification (102), Annual cost per person (151), InclusionExclusion (95), Spreadsheet settings (58). Links: gid 171561146 is "Moral weights" | Main CEA!E45 |
| `1ufzA6eJHr` | [ 2024 - I&G - #71 Differential Learning - Geographic assessment ](https://docs.google.com/spreadsheets/d/1ufzA6eJHrxmUamEPF0kZFjHiyVi4V_6AtcIu8JNAzCo) | Info (271), Geographic Assesment (3057), Data summary (2400), Countries (1209), Cost-effectiveness (3596), Data Population (4773), Data Primary school attendance (3043), Data Learning deprivation (3136), Data GDPcapita (2676), Data Other orgs (2751), Data Edu spend (3233), Data Elite consult (3300), Data FSI (2660). Links: gid 1008735260 is "Data Population" | Country data!E5 |

Not included:

- https://docs.google.com/spreadsheets/d/12k5t3xJMGXYqS2AOAT01JBAe-xzrtFeIpSfWNWg5jKQ: could not be downloaded (HTTP Error 401: Unauthorized)
