# Main parameters

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2]
    B  =DSW!$B$1   <- as written in B2  (pattern 1 of 3 in this row)
        values: B=Kenya
    C  =DSW!$C$1   <- as written in C2  (pattern 2 of 3 in this row)
        values: C=Uganda
    D  =DSW!$D$1   <- as written in D2  (pattern 3 of 3 in this row)
        values: D=Malawi
[3] A="Percent reduction in under-5 all-cause mortality"
    B:D  =DSW!B10   <- as written in B3  fmt 0.0%
        values: B=0.056, C=0.06130476429, D=0.109
[4] A="Percent reduction in over-5 all-cause mortality"
    B:D  =DSW!B24   <- as written in B4  fmt 0%
        values: B=0.01126082026, C=0.03463446248, D=0.04151153294
[6]
    B  =DSW!$B$1   <- as written in B6  (pattern 1 of 3 in this row)
        values: B=Kenya
    C  =DSW!$C$1   <- as written in C6  (pattern 2 of 3 in this row)
        values: C=Uganda
    D  =DSW!$D$1   <- as written in D6  (pattern 3 of 3 in this row)
        values: D=Malawi
[7] A="Percent reduction in morbidity"
    B:D  =DSW!B33   <- as written in B7  fmt 0.0%
        values: B=0.08574519788, C=0.1378068194, D=0.1784998775
[9]
    B  =DSW!$B$1   <- as written in B9  (pattern 1 of 3 in this row)
        values: B=Kenya
    C  =DSW!$C$1   <- as written in C9  (pattern 2 of 3 in this row)
        values: C=Uganda
    D  =DSW!$D$1   <- as written in D9  (pattern 3 of 3 in this row)
        values: D=Malawi
[10] A="Development effects - annual units of value per 100,000 covered"
    B:D  =DSW!B49   <- as written in B10  fmt #,##0
        values: B=555.0866184, C=553.2601254, D=1097.470286
[12]
    B  =DSW!$B$1   <- as written in B12  (pattern 1 of 3 in this row)
        values: B=Kenya
    C  =DSW!$C$1   <- as written in C12  (pattern 2 of 3 in this row)
        values: C=Uganda
    D  =DSW!$D$1   <- as written in D12  (pattern 3 of 3 in this row)
        values: D=Malawi
[13] A="Total annual cost of illness averted, per person served"
    B:D  =DSW!B62   <- as written in B13  fmt "$"#,##0.00
        values: B=4.212399549, C=3.197444631, D=4.544095436
[14]
    A:D  =DSW!A70   <- as written in A14
        values: A=Units of value per 100,000 covered, B=906.3713038, C=736.9747971, D=1632.356923
[16]
    B  =DSW!$B$1   <- as written in B16  (pattern 1 of 3 in this row)
        values: B=Kenya
    C  =DSW!$C$1   <- as written in C16  (pattern 2 of 3 in this row)
        values: C=Uganda
    D  =DSW!$D$1   <- as written in D16  (pattern 3 of 3 in this row)
        values: D=Malawi
[17]
    A:D  =DSW!A74   <- as written in A17
        values: A=Annual cost per person served, B=1.676032735, C=1.216049303, D=1.857356006
```
