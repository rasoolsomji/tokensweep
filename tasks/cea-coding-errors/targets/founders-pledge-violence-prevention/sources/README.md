# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1mvL49ESIG` | [BOTEC: VAWG impacts](https://docs.google.com/spreadsheets/d/1mvL49ESIGLWWQc3ugH8DhDfpmeThZv1uV1xu1jdxhGY) | Sheet1 (546), Sheet2 (700). Links: gid 0 is "Sheet1" | Sheet1!M2, Sheet1!M3, Sheet1!M4, Sheet1!M5, Sheet1!M6 |

Not included:

- https://docs.google.com/spreadsheets/d/1A64o26kMcmpp1mKbpda4JRB93j3FqAlmiUEMwnVmT2s: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1KFi1YrBzwXIgcs-Q_epufZKOWV2LgJ5PcrtBT0GyZHQ (Charity Entrepreneurship's "VAWG CEA"): public at that address, but no copy is kept here, because its publisher has not said that copies are allowed
