# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1qp0I0djz4` | [Lesson plans CEA](https://docs.google.com/spreadsheets/d/1qp0I0djz4P3lFmQXKjkBtRi2ECpNEkLMX_0bfcx80gM) | Summary (23), CEA (Rwanda) (660), CEA (SSA) (648), Calculations (749). Links: gid 621551329 is "CEA (Rwanda)" | CEA!F63, CEA!F64 |

Not included:

- https://docs.google.com/spreadsheets/d/12ypIFzQcw9BCaNXnszpP0mf57DXF1ay7PETuB9QJDxA: could not be downloaded (HTTP Error 401: Unauthorized)
