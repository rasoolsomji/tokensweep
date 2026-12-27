# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Average cost-effectiveness (CE) by intervention" | B="Low SDI countries (SDI ≤ .4547)" | C="Low-Middle SDI countries (SDI <0.6)"
[2] A="Vouchers CE (x cash)"
    B  ='Cost-effectiveness VOUCHERS'!K77   <- as written in B2  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=18.4045213
    C  ='Cost-effectiveness VOUCHERS'!K76   <- as written in C2  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=11.39223765
[3] A="Dispensers for Safe Water (DWS) CE (x cash)"
    B  ='Cost-effectiveness DSW'!J75   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=9.993300187
    C  ='Cost-effectiveness DSW'!J74   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=6.315030423
[4] A="In-line chlorination (ILC) CE (x cash)"
    B  ='Cost-effectiveness ILC'!J75   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=12.56156498
    C  ='Cost-effectiveness ILC'!J74   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=7.894515162
[5] A="Total weighted CE (x cash)" [note]
    B:C  =0.5*B3+0.25*B2+0.25*B4   <- as written in B5  fmt 0.0
        values: B=12.73817166, C=7.979203415
```
