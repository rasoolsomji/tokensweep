# Initial Correction

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Data from the Philippines comes from MiracleFeet, Philippines Quality Metrics. Global data comes from MiracleFeet Overall KPIs. Yellow highlighted cells indicate calculations made by GiveWell."
[2] A="Philippines" | I="Global"
[3] B="# of New Patients" | C="% of New Patients <12 Mo. at First Visit" | D="Average # of casts per patient" | E="Tenotomy Rate (%)" | F="Casting Dropouts (%)" | G="Bracing Dropouts (%)" | I="Tenotomy Rate (%)" | J="Casting Dropouts (%)" | K="Bracing Dropouts (%)"
[4] A="FY20"
    B,D  entered values: B=557, D=5.2
    C,E:G,I:K  entered values: C=0.64, E=0.72, F=0.2, G=0.26, I=0.84, J=0.13, K=0.26  fmt 0%
    H  EMPTY (no value, no formula)
[5] A="FY21 (heavy Covid impact)"
    B,D  entered values: B=433, D=5.4
    C,E:G,I:K  entered values: C=0.69, E=0.74, F=0.2, G=0.39, I=0.82, J=0.16, K=0.28  fmt 0%
    H  EMPTY (no value, no formula)
[6] A="FY22 (heavy Covid impact)"
    B,D  entered values: B=545, D=5.2
    C,E:G,I:K  entered values: C=0.69, E=0.67, F=0.29, G=0.33, I=0.89, J=0.11, K=0.24  fmt 0%
    H  EMPTY (no value, no formula)
[7] A="FY23 (as of Dec 2022)"
    B,D  entered values: B=337, D=5.5
    C,E:G,I:K  entered values: C=0.76, E=0.72, F=0.25, G=0.29, I=0.88, J=0.12, K=0.24  fmt 0%
    H  EMPTY (no value, no formula)
[8] A="4 year average"
    E:G,I:K  =AVERAGE(E2:E7)   <- as written in E8  fmt 0%
        values: E=0.7125, F=0.235, G=0.3175, I=0.8575, J=0.13, K=0.255
    H  EMPTY (no value, no formula)
[10] B="Initial correction rate" [note] | C="Weights" [note]
[11] A="Philippines"
    B  =average(E8,(1-F8))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.73875
    C  =2/3   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=0.6666666667
[12] A="Global"
    B  =average(I8,(1-J8))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.86375
    C  =1-C11   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=0.3333333333
[14] A="Initial correction rate for CEA"
    B  =AVERAGE.WEIGHTED(B11:B12,C11:C12)   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt 0%
        values: B=0.7804166667
```
