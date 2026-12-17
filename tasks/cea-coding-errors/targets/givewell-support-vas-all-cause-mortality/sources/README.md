# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1M8oDu73Yc` | https://docs.google.com/spreadsheets/d/1M8oDu73Yce2dxgyjPLvlDVpL-E7p1sof1nuhBQ3f2Co | Chad (272), Nigeria (885). Links: gid 430906804 is "Chad", gid 472490601 is "Nigeria". Left out as too large: GBD estimates (58121 cells) | Estimated ACM in Nigeria!C6 |

Not included:

- https://docs.google.com/spreadsheets/d/1jhDiy2BBPIye5nxi5yFnfhOZkdBOaHvAAPzq_j38kaA: could not be downloaded (HTTP Error 401: Unauthorized)
