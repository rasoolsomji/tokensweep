# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1EOOqxiWJI` | [Road traffic CEAs - Country advocacy - Brazil](https://docs.google.com/spreadsheets/d/1EOOqxiWJIDZtxpj0nyc1ZFE5Fkho8utr5fuV9NpM2cU) | Summary (35), Speed limit-Improved law (witho (430), Child restraints - Improved law (433), Calculations (133), Future growth rates (11178). Links: gid 0 is "Summary" | Summary!E9 |
| `1U0WdV5stB` | [Road traffic CEAs - country advocacy - Egypt](https://docs.google.com/spreadsheets/d/1U0WdV5stBgY8PAuDT49TS-Mz6e4bjN5uI_j2BBw0ed8) | Egypt (35), Seat belts - Improved law (423), Child restraints - New law (427), Speed limit-Improved law (witho (428), Drink driving - Improved law (424), Calculations (143), Future growth rates (11178). Links: gid 288754074 is "Egypt" | Summary!E8 |
| `1epyGHcuM9` | [Steady-state Fortify Health iron fortification CEA [June 2019]](https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA) | Notes (17), User inputs (56), Moral weights (149), FH (India) Iron fortification (113), Counterfactual (601), Results - fortification (102), Annual cost per person (151), InclusionExclusion (95), Spreadsheet settings (58). Links: gid 171561146 is "Moral weights" | Child restraints - New law!C31, Drink driving - Improved law!C30, Seat belts - Improved law!C28, Seat belts - New law!C34, Speed limit-Improved law (witho!C31, Speed limits - Improved law (wi!C36 |

Not included:

- https://docs.google.com/spreadsheets/d/12sdONI4fa8sK-rNUu-Jptw0UANF_uV3DospH3eFXcs8: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1FSI8_FoO_XJ10kaM9P7dnC5SeqexXmyy4wo6irfdZC8: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1J7aIljnUgz6tZ0fohdkik8EQEXrJPpKL0RCYDipyVbU: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1e-HNbwh616bC3cHFNct_MYxEzEXFLWVRClKH8-mwx40: could not be downloaded (HTTP Error 401: Unauthorized)
