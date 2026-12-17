# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1wJaWPx1wp` | [Helen Keller International cost per supplement [2020] (public)](https://docs.google.com/spreadsheets/d/1wJaWPx1wpseVbqkNYapIdc3V2plHjLy-8RhU78053lg) | Summary (103), Cost per supplement Guinea 2018 (143), Cost per supplement Burkina Fas (142), Cost per supplement Niger 2019 (129), Cost per supplement Mali 2018-2 (181), Supplements delivered in HKI-su (306), HKI 2018-2019 spending (349), Budgets of other organizations (404), HKI population targets 2018 (127), Inflation adjustment (411). Links: gid 1325491090 is "Summary" | Calculations!C5 |
