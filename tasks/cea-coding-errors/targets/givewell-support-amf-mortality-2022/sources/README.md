# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1EwRxXKS1t` | [Cochrane 2018 Nets CEA Supplementary information [Dec 2021] (public)](https://docs.google.com/spreadsheets/d/1EwRxXKS1tdFUy-_29xV7hzjQd7P2EBFda2JsrGAPwdU) | Sheet1 (152), Additional calculations (128) | Child mortality meta-analysis!J9 |
