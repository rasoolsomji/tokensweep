# Prevalence estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Predicted SAM prevalence" | D="Measured SAM prevalence" [note] | E="Predicted vs measured" | F="Number of children 6-59 months 2021" [note] | G="Weighted average"
[2] A="Burkina" | B="Bogodogo"
    C  entered values: C=0.017  fmt 0.00%
    D  =0.3%/1.2%*0.6%   <- as written in D2  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.0015
    E  =C2/D2   <- as written in E2  (pattern 2 of 3 in this row)  fmt 0%
        values: E=11.33333333
    F  entered values: F=111258  fmt #,##0
    G  =AVERAGE.WEIGHTED(E2:E4,F2:F4)   <- Google-only formula recovered from the export wrapper, as in G2; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00%
        values: G=7.812905671
[3] B="Boulmiougou"
    C:D  entered values: C=0.017, D=0.003  fmt 0.00%
    E  =C3/D3   <- as written in E3  fmt 0%
        values: E=5.666666667
    F  entered values: F=133775  fmt #,##0
[4] B="Sig-Noghin"
    C  entered values: C=0.017  fmt 0.00%
    D  =0.3%/1.2%*1.2%   <- as written in D4  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.003
    E  =C4/D4   <- as written in E4  (pattern 2 of 2 in this row)  fmt 0%
        values: E=5.666666667
    F  entered values: F=48719  fmt #,##0
[5] A="Chad" | B="Baro"
    C:D  entered values: C=0.035, D=0.025  fmt 0.00%
    E  =C5/D5   <- as written in E5  (pattern 1 of 2 in this row)  fmt 0%
        values: E=1.4
    F  entered values: F=11576  fmt #,##0
    G  =AVERAGE.WEIGHTED(E5:E7,F5:F7)   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=1.937258025
[6] B="Mangalme"
    C:D  entered values: C=0.035, D=0.016  fmt 0.00%
    E  =C6/D6   <- as written in E6  fmt 0%
        values: E=2.1875
    F  entered values: F=24299  fmt #,##0
[7] B="Melfi"
    C:D  entered values: C=0.035, D=0.018  fmt 0.00%
    E  =C7/D7   <- as written in E7  fmt 0%
        values: E=1.944444444
    F  entered values: F=19296  fmt #,##0
[8] A="DRC" | B="Kalemie"
    C:D  entered values: C=0.039, D=0.027  fmt 0.00%
    E  =C8/D8   <- as written in E8  (pattern 1 of 2 in this row)  fmt 0%
        values: E=1.444444444
    F  entered values: F=48357  fmt #,##0
    G  =AVERAGE.WEIGHTED(E8:E9,F8:F9)   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=1.930214037
[9] B="Nyemba"
    C:D  entered values: C=0.039, D=0.013  fmt 0.00%
    E  =C9/D9   <- as written in E9  fmt 0%
        values: E=3
    F  entered values: F=21958  fmt #,##0
[10] A="Niger" | B="Balleyara"
    C  entered values: C=0.021  fmt 0.00%
    D  =0.8%/1.6%* 1.5%   <- as written in D10  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.0075
    E  =C10/D10   <- as written in E10  (pattern 2 of 3 in this row)  fmt 0%
        values: E=2.8
    F  entered values: F=26661  fmt #,##0
    G  =AVERAGE.WEIGHTED(E10:E12,F10:F12)   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00%
        values: G=2.423302209
[11] B="Filingué"
    C:D  entered values: C=0.021, D=0.008  fmt 0.00%
    E  =C11/D11   <- as written in E11  fmt 0%
        values: E=2.625
    F  entered values: F=63759  fmt #,##0
[12] B="Ouallam"
    C  entered values: C=0.021  fmt 0.00%
    D  =0.8%/1.6%*2.1%   <- as written in D12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.0105
    E  =C12/D12   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0%
        values: E=2
    F  entered values: F=54106  fmt #,##0
[13] A="Somalia" | C="n/a" [note]
[14]
    G  =AVERAGE.WEIGHTED(E2:E12,F2:F12)   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  fmt 0.00%
        values: G=5.122516344
```
