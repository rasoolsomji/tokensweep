# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `16HZNRlHh-` | [GiveWell's room for more funding analysis for Malaria Consortium's SMC program [2021] (public)](https://docs.google.com/spreadsheets/d/16HZNRlHh-5S-i7mvlPIVZuCt_6XLaQ7xYPFORVQSEk4) | RFMF projections (68), Scratch Difference in RFMF (34), Available and expected funding (62), Funding commitments (16), Not completed For CEA analysis (47), Spending opportunities (574), Maintenance (118), Source 2021-24 projections (254), Source Funds in bank & committe (36), Source Room for funding (17), Source Workings (246), Source OP grants (40), From 2020 Source 2020-23 Projec (238), Calculations 2023 RFMF differen (339). Links: gid 1047447528 is "Source Workings" | Source Workings!B57 |
