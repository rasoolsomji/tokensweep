# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `17H__081xn` | [Non-response adjustment calc](https://docs.google.com/spreadsheets/d/17H__081xnRBGbRNIFbEM9LA_XUhJaieU05khBNiuLrM) | Sheet1 (102), Results Summary (49), Results Net presence (255). Links: gid 0 is "Sheet1" | AMF PDMs!B6 |
| `1rpNurlVxA` | [What proportion of nets AMF purchased for Equateur reached households?](https://docs.google.com/spreadsheets/d/1rpNurlVxAbZ4wdLZrPGHFNcbtaFPQs4MBiqRuPvTKN8) | Results (41), Village weighting adjustment (23), Non-response adjustment (45), Self-report adjustment (21), Auditing adjustment (33), Methods DRC Equateur (2019) (62), Results Net presence (256), Source Allocated vs Distributed (426). Links: gid 1422303902 is "Self-report adjustment" | Self-report adjustment!B3, Self-report adjustment!C3 |
