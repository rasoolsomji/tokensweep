# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1cvydkOgMl` | https://docs.google.com/spreadsheets/d/1cvydkOgMlXr5kbHx9m4CU_d9r3j8nYUvddRY6DE0FVw | Chad analysis (95), Coverage projection (23), Source Summary 2026-27 (237), Source 2026 Budget (78), Source 2027 Budget (78), Source Target population 2026_2 (256), Source SPAQ 2026 (236), Source SPAQ 2027 (321). Links: gid 38603178 is "Chad analysis", gid 881389477 is "Source Summary 2026-27", gid 1662297406 is "Source Target population 2026_2" | Chad (currently funded areas)!A6 |
