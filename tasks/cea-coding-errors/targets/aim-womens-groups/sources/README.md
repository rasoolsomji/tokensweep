# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1epyGHcuM9` | [Steady-state Fortify Health iron fortification CEA [June 2019]](https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA) | Notes (17), User inputs (56), Moral weights (149), FH (India) Iron fortification (113), Counterfactual (601), Results - fortification (102), Annual cost per person (151), InclusionExclusion (95), Spreadsheet settings (58). Links: gid 171561146 is "Moral weights" | Standard inputs  tools  resourc!E42 |
| `1xFvjzL8eM` | [Copy of 2017 GiveWell Cost-Effectiveness Analysis — "standard" moral weights version](https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4) | Notes (21), Parameters (823), Moral weights (275), Deworming (903), Cash (386), Bed Nets (891), SMC (604), Results (551), ART (183), "Standard" vs actual results co (863), YLL per death (122), Values explorer (17), Intensity of worms (545), Sources (109), Spreadsheet settings (124). Links: gid 324518670 is "YLL per death" | Guinea CEA!O167, Guinea CEA!O168, Nigeria CEA!O167, Nigeria CEA!O168, Sierra Leone CEA!O168, Sierra Leone CEA!O169 and 8 more |

Not included:

- https://docs.google.com/spreadsheets/d/15pBoqao1aC7r8xlFjMmvVFL_tGGScH8iJGtiM2O0S3A: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1ubd3-ZmUGNbmquyiSzxRa31E-oP49YmAK4veS1_GFdA: could not be downloaded (HTTP Error 401: Unauthorized)
