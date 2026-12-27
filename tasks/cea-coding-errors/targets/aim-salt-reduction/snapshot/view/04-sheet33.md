# Sheet33

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2012 2016"
    B  =SPLIT(A1," ")   <- Google-only formula recovered from the export wrapper, as in B1; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2012
    C  entered values: C=2016
    D  =C1-B1   <- as written in D1  (pattern 2 of 2 in this row)
        values: D=4
[2] A="2013 2019"
    B  =SPLIT(A2," ")   <- Google-only formula recovered from the export wrapper, as in B2; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2013
    C  entered values: C=2019
    D  =C2-B2   <- as written in D2  (pattern 2 of 2 in this row)
        values: D=6
[3] A="2015 2016"
    B  =SPLIT(A3," ")   <- Google-only formula recovered from the export wrapper, as in B3; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2015
    C  entered values: C=2016
    D  =C3-B3   <- as written in D3  (pattern 2 of 2 in this row)
        values: D=1
[4] A="2017 2024"
    B  =SPLIT(A4," ")   <- Google-only formula recovered from the export wrapper, as in B4; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2017
    C  entered values: C=2024
    D  =C4-B4   <- as written in D4  (pattern 2 of 2 in this row)
        values: D=7
[5] A="2017 2024"
    B  =SPLIT(A5," ")   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2017
    C  entered values: C=2024
    D  =C5-B5   <- as written in D5  (pattern 2 of 2 in this row)
        values: D=7
[6] A="2018 2022"
    B  =SPLIT(A6," ")   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2018
    C  entered values: C=2022
    D  =C6-B6   <- as written in D6  (pattern 2 of 2 in this row)
        values: D=4
[7] A="2019 2022"
    B  =SPLIT(A7," ")   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2019
    C  entered values: C=2022
    D  =C7-B7   <- as written in D7  (pattern 2 of 2 in this row)
        values: D=3
[8] A="2019 2025"
    B  =SPLIT(A8," ")   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2019
    C  entered values: C=2025
    D  =C8-B8   <- as written in D8  (pattern 2 of 2 in this row)
        values: D=6
[9] A="2022 2023"
    B  =SPLIT(A9," ")   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: B=2022
    C  entered values: C=2023
    D  =C9-B9   <- as written in D9  (pattern 2 of 2 in this row)
        values: D=1
[10]
    D  =AVERAGE(D1:D9)   <- as written in D10
        values: D=4.333333333
[11]
    D  =MIN(D1:D9)   <- as written in D11
        values: D=1
[12]
    D  =MAX(D1:D9)   <- as written in D12
        values: D=7
```
