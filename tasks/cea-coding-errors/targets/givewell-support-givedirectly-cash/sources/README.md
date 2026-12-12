# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1GAcGQSyBQ` | https://docs.google.com/spreadsheets/d/1GAcGQSyBQxcB6oGJFGGWCYqwY-jW7oahJJK-cTZOkMc | GiveWells moral weights and dis (108), Comparison to conventional valu (134) | Inputs!K26, Inputs!K35, Inputs!K36 |
| `1L03SQuAeR` | [GiveWell's analysis of GiveDirectly financial summary through February 2018](https://docs.google.com/spreadsheets/d/1L03SQuAeRRfjyuxy20QIJByOx6PEzyJ-x4edz2fSiQ4) | GiveWells summary (57), Aug 2016 - July 2017 (1217), Mar 2017 - Feb 2018 (1221), Rate of transfers per year (21). Links: gid 537899494 is "GiveWells summary" | Inputs!E9, Inputs!K9 |
| `1YgMgML21R` | https://docs.google.com/spreadsheets/d/1YgMgML21RLKFHb0QlHphR-KwfJiukMdlIJ7Oub_TyQE | Key (39), Deworming (125), Immunizations (159), ITNs (127), SMC (127), Cash (59), VAS (104) | Inputs!K54, Inputs!K55, Inputs!K56, Inputs!K57 |
