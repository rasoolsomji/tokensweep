# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1wWl8Ncqz2` | [Rethink Priorities, VAS DHS coverage data (public)](https://docs.google.com/spreadsheets/d/1wWl8Ncqz2fmv835iZtaVWW3a7NP2DZaH5g9YN667dmg) | Summary (139), Country priorities (139), DHS By country (188), DHS By region (3109), DHS By age (1213), Vit A Questions (1250), DHS & SPA (812), HKI Coverage Surveys (88), GiveWell VAS grants (115) | Sheet1!B2 |
