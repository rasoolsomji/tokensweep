# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1epyGHcuM9` | [Steady-state Fortify Health iron fortification CEA [June 2019]](https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA) | Notes (17), User inputs (56), Moral weights (149), FH (India) Iron fortification (113), Counterfactual (601), Results - fortification (102), Annual cost per person (151), InclusionExclusion (95), Spreadsheet settings (58). Links: gid 171561146 is "Moral weights" | CEA - Lebanon (50% tax increase!C29, CEA - Lebanon (75% tax)!C28, CEA - Mongolia (50% tax increas!C29, CEA - Mongolia (75% tax)!C28 |
