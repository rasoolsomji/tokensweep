# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1gMS_XmXwT` | [GiveWell's CEA of insecticide-treated net (ITN) distributions, Dec 2024 (public)](https://docs.google.com/spreadsheets/d/1gMS_XmXwTdChAGzR6Emo-cp9dqpGCWwSpFmKTCXD1sk) | Key (123), Main CEA (1687), Malaria mortality (429), Coverage (582), Insecticide resistance (459), Durability (514), LeverageFunging (700), Inputs (1712), GBD estimates (21503), Simple CEA (891), Confidence intervals (1019), Sensitivity analysis (11771). Links: gid 1499825091 is "Malaria mortality" | Chad!A5, DRC - Ituri!A5, DRC - Ituri!F2, DRC - KO!A5, DRC - KO!F2, Zambia!A5 |
