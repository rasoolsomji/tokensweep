# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1x0BchpoMp` | [Pure Earth BOTEC (public)](https://docs.google.com/spreadsheets/d/1x0BchpoMphvAqSe71hJqM2gBByeRIf2oaz3WGVrVdow) | Pure Earth BOTEC (Simple) (80), Pure earth BOTEC (more detailed (333), Pure Earth budget (334), US BLLs historical (131), Mortality BOTEC (979), IHME live births forecast (9868). Links: gid 1344390889 is "Pure earth BOTEC (more detailed" | ToC #2 Stronger local teams !D66 |

Not included:

- https://docs.google.com/spreadsheets/d/12k5t3xJMGXYqS2AOAT01JBAe-xzrtFeIpSfWNWg5jKQ: could not be downloaded (HTTP Error 401: Unauthorized)
