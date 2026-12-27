# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `16czhbk2xj` | [[External] Taimaka CMAM CEA - Q1 2024 v2](https://docs.google.com/spreadsheets/d/16czhbk2xjA1EkhQxebnTV_49cwVC9XYFE23Jal2Yhu4) | Main (353), Mortality + Treatment (Scratch) (455), Mortality Ceiling Analysis (Scr (153), Overhead Costs (Scratch) (51), Vaccination Benefits (Scratch) (56). Links: gid 0 is "Main" | CEA 2 - Health best buys!E124 |
| `1qp0I0djz4` | [Lesson plans CEA](https://docs.google.com/spreadsheets/d/1qp0I0djz4P3lFmQXKjkBtRi2ECpNEkLMX_0bfcx80gM) | Summary (23), CEA (Rwanda) (660), CEA (SSA) (648), Calculations (749). Links: gid 621551329 is "CEA (Rwanda)", gid 1647976699 is "CEA (SSA)" | CEA 1 - Education best buys!A143, CEA 1 - Education best buys!E36, CEA 2 - Health best buys!A142, CEA 3 - Cash!A118 |

Not included:

- https://docs.google.com/spreadsheets/d/12k5t3xJMGXYqS2AOAT01JBAe-xzrtFeIpSfWNWg5jKQ: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/12ypIFzQcw9BCaNXnszpP0mf57DXF1ay7PETuB9QJDxA: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1rdHjPV4Xtbu1Gy3KTXxZb-uKMsnJtoobrI1ZElFBUI0: could not be downloaded (HTTP Error 401: Unauthorized)
