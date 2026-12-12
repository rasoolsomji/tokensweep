# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1Egi812gFK` | [GBD 2021 - Net usage estimates](https://docs.google.com/spreadsheets/d/1Egi812gFKPY0ZUsApC2zh7l9qW9RvBhh5nSiFXMR4AA) | National_level_model (3192), selected_A0 (288), Nigeria_A1 (1495) | Nigeria!C24 |
