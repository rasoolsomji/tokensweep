# Source workbooks

Snapshots of the public spreadsheets this target cites. Each folder has the same layout as the target's own `snapshot/`, so the tools work on it: for example `python3 tools/trace.py $T/sources/<folder> 'Tab!A1'`, or `grep` its `snapshot/cells/*.tsv`. They are here so that an entered value can be compared with the sheet it was taken from. They are not themselves being audited in this target. Each was downloaded on the date in its `snapshot/meta.json` (`fetched`), which may be later than the date the value was copied from it.

| Folder | Workbook | Tabs (cells), and the tab each cited link points at | Cited from |
|---|---|---|---|
| `1OmY1mWyOZ` | [Education- Copy of GW Development effects estimation model](https://docs.google.com/spreadsheets/d/1OmY1mWyOZAzP3MsjjqyxDbJBG8-MZz3nMM7tYC3nWmk) | Vadims methodology Deworming vs (42), GWs methodology combining all i (162). Links: gid 742384018 is "Vadims methodology Deworming vs" | Income benefits of Education!C3 |
| `1n3UPqnYP6` | [Income Effects of Education Interventions](https://docs.google.com/spreadsheets/d/1n3UPqnYP669EpfyyG9aDB1vQI9aUr-MUEXDXwUI8ZCc) | Effect sizes (163), graph (56), Preschool Effect Sizes Estimate (38), School Spending effect size est (26). Links: gid 95714170 is "Effect sizes" | Income benefits of Education!C2 |
| `1xFvjzL8eM` | [Copy of 2017 GiveWell Cost-Effectiveness Analysis — "standard" moral weights version](https://docs.google.com/spreadsheets/d/1xFvjzL8eM2Mg8yH9Jr3EJH1iE2ZedOEiNPKBCHgJJC4) | Notes (21), Parameters (823), Moral weights (275), Deworming (903), Cash (386), Bed Nets (891), SMC (604), Results (551), ART (183), "Standard" vs actual results co (863), YLL per death (122), Values explorer (17), Intensity of worms (545), Sources (109), Spreadsheet settings (124). Links: gid 324518670 is "YLL per death" | Moral weights!E6, Moral weights!E7 |

Not included:

- https://docs.google.com/spreadsheets/d/18nZFcWRCQ07e-ArniPKw1_fd8RbqUN2O_0yRbEF4U1A: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1BiUJBtch3lgvWNEs8UXJINa5tTx1BCxM9dcr6xhmJK0: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1MzVNMe2fa1c_mdhgQKM-9w1abplTZmFemtLx8mC_khU: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1Ut1EurGgvjdPf1pdW7TCU5FJ4SzIbJ_rvplWQJ_6vPw: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1f0UxVPYJdEfI1sVIcMD1btWEJalzzxdOB0eDa8C-HVU: could not be downloaded (HTTP Error 401: Unauthorized)
- https://docs.google.com/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU: could not be downloaded (HTTP Error 410: Gone)
