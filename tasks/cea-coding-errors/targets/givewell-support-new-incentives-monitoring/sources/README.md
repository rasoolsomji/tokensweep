# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1d6r-QJ6m1` | [New Incentives cost per infant immunized [May 2024] (public)](https://docs.google.com/spreadsheets/d/1d6r-QJ6m1oBlSKBJBPYxDXlFHRoSeAiniqtmvIWSWfM) | Summary (9), Projected 2024 cost per child (37), 2020-2023 per-year analysis (95), Government and Gavi costs (82), Baseline vaccine coverage and p (84), Source NI Nov 2017 - Dec 2023 m (4814), Source WHO total expenditure ro (2337), Source WHO gov expenditure rout (2431), Sources (11), Summary (1) (30). Links: gid 1656187820 is "2020-2023 per-year analysis" | Summary through Dec 2023!M7 |
