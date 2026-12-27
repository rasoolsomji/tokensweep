# old Source 2020 SMC cycles rece

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, 2020 SMC coverage report, Burkina Faso, Chad, Nigeria, Togo"
[3] A="Table 21: Proportions of eligible children (3–59 months) who received day 1 SPAQ from community distributors by number of cycles during 2020 (EoR survey), by country"
[4] A="Number of cycles" | B="Number of children sampled" | C="Number of children covered" | D="Percent coverage" [note] | E="Corrected total sample (added by GW)" | F="Corrected percent coverage (added by GW)"
[5] A="Burkina Faso (excluding Mangodara)" [note]
[6] A="None" | D="N/A"
    B  entered values: B=2155  fmt #,##0
    C  entered values: C=0
    F  =C6/E$10   <- as written in F6  fmt 0.0%
        values: F=0
    E  EMPTY (no value, no formula)
[7] A="One"
    C  entered values: C=3
    D  entered values: D=0.001  fmt 0.00%
    F  =C7/E$10   <- as written in F7  fmt 0.0%
        values: F=0.001416430595
    E  EMPTY (no value, no formula)
[8] A="Two"
    C  entered values: C=76
    D  entered values: D=0.035  fmt 0.00%
    F  =C8/E$10   <- as written in F8  fmt 0.0%
        values: F=0.0358829084
    E  EMPTY (no value, no formula)
[9] A="Three"
    C  entered values: C=92
    D  entered values: D=0.042  fmt 0.00%
    F  =C9/E$10   <- as written in F9  fmt 0.0%
        values: F=0.04343720491
    E  EMPTY (no value, no formula)
[10] A="Four"
    C  entered values: C=1947  fmt #,##0
    D  entered values: D=0.969  fmt 0.00%
    E  =sum(C6:C10)   <- as written in E10  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=2118
    F  =C10/E$10   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9192634561
[11] A="Chad"
[12] A="None" | D="N/A"
    B  entered values: B=2420  fmt #,##0
    C  entered values: C=0
    F  =C12/E$16   <- as written in F12  fmt 0.0%
        values: F=0
    E  EMPTY (no value, no formula)
[13] A="One"
    C  entered values: C=48
    D  entered values: D=0.02  fmt 0.00%
    F  =C13/E$16   <- as written in F13  fmt 0.0%
        values: F=0.01983471074
    E  EMPTY (no value, no formula)
[14] A="Two"
    C  entered values: C=115
    D  entered values: D=0.048  fmt 0.00%
    F  =C14/E$16   <- as written in F14  fmt 0.0%
        values: F=0.04752066116
    E  EMPTY (no value, no formula)
[15] A="Three"
    C  entered values: C=274
    D  entered values: D=0.113  fmt 0.00%
    F  =C15/E$16   <- as written in F15  fmt 0.0%
        values: F=0.1132231405
    E  EMPTY (no value, no formula)
[16] A="Four"
    C  entered values: C=1983  fmt #,##0
    D  entered values: D=0.819  fmt 0.00%
    E  =sum(C12:C16)   <- as written in E16  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=2420
    F  =C16/E$16   <- as written in F16  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8194214876
[17] A="Nigeria (total, weighted proportion)"
[18] A="None"
    B  entered values: B=7898  fmt #,##0
    C  entered values: C=507
    D  entered values: D=0.06  fmt 0.00%
    F  =C18/E$22   <- as written in F18  fmt 0.0%
        values: F=0.0641934667
    E  EMPTY (no value, no formula)
[19] A="One"
    C  entered values: C=411
    D  entered values: D=0.052  fmt 0.00%
    F  =C19/E$22   <- as written in F19  fmt 0.0%
        values: F=0.05203849076
    E  EMPTY (no value, no formula)
[20] A="Two"
    C  entered values: C=1066  fmt #,##0
    D  entered values: D=0.133  fmt 0.00%
    F  =C20/E$22   <- as written in F20  fmt 0.0%
        values: F=0.1349708787
    E  EMPTY (no value, no formula)
[21] A="Three"
    C  entered values: C=1198  fmt #,##0
    D  entered values: D=0.153  fmt 0.00%
    F  =C21/E$22   <- as written in F21  fmt 0.0%
        values: F=0.1516839706
    E  EMPTY (no value, no formula)
[22] A="Four"
    C  entered values: C=4716  fmt #,##0
    D  entered values: D=0.602  fmt 0.00%
    E  =sum(C18:C22)   <- as written in E22  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=7898
    F  =C22/E$22   <- as written in F22  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.5971131932
[23] A="Togo"
[24] A="None" | D="N/A"
    B  entered values: B=1980  fmt #,##0
    C  entered values: C=0
    F  =C24/E$28   <- as written in F24  fmt 0.0%
        values: F=0
    E  EMPTY (no value, no formula)
[25] A="One"
    C  entered values: C=56
    D  entered values: D=0.028  fmt 0.00%
    F  =C25/E$28   <- as written in F25  fmt 0.0%
        values: F=0.02828282828
    E  EMPTY (no value, no formula)
[26] A="Two"
    C  entered values: C=322
    D  entered values: D=0.162  fmt 0.00%
    F  =C26/E$28   <- as written in F26  fmt 0.0%
        values: F=0.1626262626
    E  EMPTY (no value, no formula)
[27] A="Three"
    C  entered values: C=316
    D  entered values: D=0.16  fmt 0.00%
    F  =C27/E$28   <- as written in F27  fmt 0.0%
        values: F=0.1595959596
    E  EMPTY (no value, no formula)
[28] A="Four"
    C  entered values: C=1286  fmt #,##0
    D  entered values: D=0.649  fmt 0.00%
    E  =sum(C24:C28)   <- as written in E28  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=1980
    F  =C28/E$28   <- as written in F28  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.6494949495
[32] A="Table 22: Proportions of eligible children (3–59 months) who received day 1 SPAQ from community distributors by number of cycles during 2020 (EoR survey), by Nigerian state"
[33] A="Number of cycles" | B="Number of children sampled" | C="Number of children covered" | D="Percent coverage" [note]
[34] A="Bauchi"
[35] A="None"
    B  entered values: B=997  fmt #,##0
    C:D  entered values: C=72, D=7.2
[36] A="One"
    C:D  entered values: C=63, D=6.3
[37] A="Two"
    C:D  entered values: C=68, D=6.8
[38] A="Three"
    C:D  entered values: C=121, D=12.1
[39] A="Four"
    C  entered values: C=673  fmt #,##0
    D  entered values: D=67.5
[40] A="Jigawa"
[41] A="None"
    B  entered values: B=1001  fmt #,##0
    C:D  entered values: C=17, D=1.7
[42] A="One"
    C  entered values: C=77
    D  entered values: D=7.7  fmt 0.0
[43] A="Two"
    C:D  entered values: C=82, D=8.2
[44] A="Three"
    C:D  entered values: C=187, D=18.7
[45] A="Four"
    C  entered values: C=638  fmt #,##0
    D  entered values: D=63.7
[46] A="Kano"
[47] A="None"
    B  entered values: B=1098  fmt #,##0
    C  entered values: C=62
    D  entered values: D=5.6  fmt 0.0
[48] A="One"
    C:D  entered values: C=56, D=5.1
[49] A="Two"
    C  entered values: C=164  fmt #,##0
    D  entered values: D=14.9
[50] A="Three"
    C  entered values: C=174  fmt #,##0
    D  entered values: D=15.8
[51] A="Four"
    C  entered values: C=642  fmt #,##0
    D  entered values: D=58.5
[52] A="Katsina"
[53] A="None"
    B  entered values: B=1203  fmt #,##0
    C:D  entered values: C=80, D=6.7
[54] A="One"
    C:D  entered values: C=38, D=3.2
[55] A="Two"
    C:D  entered values: C=119, D=9.9
[56] A="Three"
    C  entered values: C=159
    D  entered values: D=13.2  fmt 0.0
[57] A="Four"
    C  entered values: C=807  fmt #,##0
    D  entered values: D=67.1
[58] A="Kebbi"
[59] A="None"
    B  entered values: B=1182  fmt #,##0
    C:D  entered values: C=45, D=3.8
[60] A="One"
    C:D  entered values: C=56, D=4.7
[61] A="Two"
    C:D  entered values: C=270, D=22.8
[62] A="Three"
    C  entered values: C=242
    D  entered values: D=20.5  fmt 0.0
[63] A="Four"
    C  entered values: C=569  fmt #,##0
    D  entered values: D=48.1
[64] A="Sokoto"
[65] A="None"
    B  entered values: B=1194  fmt #,##0
    C:D  entered values: C=124, D=10.4
[66] A="One"
    C:D  entered values: C=79, D=6.6
[67] A="Two"
    C:D  entered values: C=175, D=14.7
[68] A="Three"
    C  entered values: C=110
    D  entered values: D=9.2  fmt 0.0
[69] A="Four"
    C  entered values: C=706  fmt #,##0
    D  entered values: D=59.1
[70] A="Yobe"
[71] A="None"
    B  entered values: B=1223  fmt #,##0
    C:D  entered values: C=107, D=8.7
[72] A="One"
    C:D  entered values: C=42, D=3.4
[73] A="Two"
    C:D  entered values: C=188, D=15.7
[74] A="Three"
    C  entered values: C=205
    D  entered values: D=16.8  fmt 0.0
[75] A="Four"
    C  entered values: C=681  fmt #,##0
    D  entered values: D=55.7
```
