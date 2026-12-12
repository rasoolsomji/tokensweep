# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1Ojn4JAcmK` | [GiveWell's CEA of seasonal malaria chemoprevention (SMC) — 2025 version 1 (public)](https://docs.google.com/spreadsheets/d/1Ojn4JAcmKkggPe7IpGbqKhMcpF05OJLWWlm7IZkIlnk) | Key (94), Main CEA (3242), Counterfactual malaria (719), LeverageFunging (1652), Inputs (1850), GBD estimates (26191), Simple CEA (2017), Confidence intervals (2884), Sensitivity analysis (11772). Links: gid 1266854728 is "Main CEA" | Vaccine adjustment for SMC CEA!AD22 |
