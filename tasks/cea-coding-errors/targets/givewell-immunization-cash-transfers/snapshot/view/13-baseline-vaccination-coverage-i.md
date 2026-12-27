# Baseline vaccination coverage i

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A:C  ='CEA Main'!A1   <- as written in A1
        values: A=Main calculations, B=High coverage districts, C=Low coverage districts
[3] A="Best guess of counterfactual coverage in the near future among all infants in Sindh"
[4] A="BCG"
    B:C  =B45   <- as written in B4  fmt 0%
        values: B=0.784905, C=0.623569
[5] A="PCV1"
    B:C  =B46   <- as written in B5  fmt 0%
        values: B=0.823772, C=0.640913
[6] A="PCV2"
    B:C  =B47   <- as written in B6  fmt 0%
        values: B=0.734423, C=0.545392
[7] A="PCV3"
    B:C  =B48   <- as written in B7  fmt 0%
        values: B=0.658441, C=0.470158
[8] A="DTP1"
    B:C  =B5   <- as written in B8  fmt 0%
        values: B=0.823772, C=0.640913
[9] A="DTP2"
    B:C  =B6   <- as written in B9  fmt 0%
        values: B=0.734423, C=0.545392
[10] A="DTP3"
    B:C  =B7   <- as written in B10  fmt 0%
        values: B=0.658441, C=0.470158
[11] A="HiB1"
    B:C  =B5   <- as written in B11  fmt 0%
        values: B=0.823772, C=0.640913
[12] A="HiB2"
    B:C  =B6   <- as written in B12  fmt 0%
        values: B=0.734423, C=0.545392
[13] A="HiB3"
    B:C  =B7   <- as written in B13  fmt 0%
        values: B=0.658441, C=0.470158
[14] A="Rota1"
    B:C  =B5   <- as written in B14  fmt 0%
        values: B=0.823772, C=0.640913
[15] A="Rota2"
    B:C  =B6   <- as written in B15  fmt 0%
        values: B=0.734423, C=0.545392
[16] A="MCV1"
    B:C  =B49   <- as written in B16  fmt 0%
        values: B=0.464611, C=0.315159
[17] A="MCV2"
    B:C  =B50   <- as written in B17  fmt 0%
        values: B=0.109576, C=0.062784
[19] A="Best guess of counterfactual coverage in the near future among infants enrolled in ZM"
[20] A="BCG"
    B:C  =B54   <- as written in B20  fmt 0%
        values: B=0.867714, C=0.836848
[21] A="PCV1"
    B:C  =B55   <- as written in B21  fmt 0%
        values: B=0.843302, C=0.796513
[22] A="PCV2"
    B:C  =B56   <- as written in B22  fmt 0%
        values: B=0.751835, C=0.677802
[23] A="PCV3"
    B:C  =B57   <- as written in B23  fmt 0%
        values: B=0.670682, C=0.584303
[24] A="DTP1"
    B:C  =B21   <- as written in B24  fmt 0%
        values: B=0.843302, C=0.796513
[25] A="DTP2"
    B:C  =B22   <- as written in B25  fmt 0%
        values: B=0.751835, C=0.677802
[26] A="DTP3"
    B:C  =B23   <- as written in B26  fmt 0%
        values: B=0.670682, C=0.584303
[27] A="HiB1"
    B:C  =B21   <- as written in B27  fmt 0%
        values: B=0.843302, C=0.796513
[28] A="HiB2"
    B:C  =B22   <- as written in B28  fmt 0%
        values: B=0.751835, C=0.677802
[29] A="HiB3"
    B:C  =B23   <- as written in B29  fmt 0%
        values: B=0.670682, C=0.584303
[30] A="Rota1"
    B:C  =B21   <- as written in B30  fmt 0%
        values: B=0.843302, C=0.796513
[31] A="Rota2"
    B:C  =B22   <- as written in B31  fmt 0%
        values: B=0.751835, C=0.677802
[32] A="MCV1"
    B:C  =B58   <- as written in B32  fmt 0%
        values: B=0.475626, C=0.391674
[33] A="MCV2"
    B:C  =B59   <- as written in B33  fmt 0%
        values: B=0.112174, C=0.078027
[35] A="Coverage adjustment for those without a cell phone" [note]
    B:C  entered values: B=1, C=1.025  fmt 0.00
[37] A="Share of population in each group" [note]
    B  =1-C37   <- as written in B37  fmt 0.00%
        values: B=0.7205
    C  entered values: C=0.2795  fmt 0.00%
[39] A="Coverage estimates by group"
[41] A="Source: IRD, Coverage estimates for mCCTs extension"
[43] A="All infants" [note]
[44] B="High coverage" | C="Low coverage"
[45] A="BCG"
    B:C  entered values: B=0.784905, C=0.623569  fmt 0%
[46] A="PCV1"
    B:C  entered values: B=0.823772, C=0.640913  fmt 0%
[47] A="PCV2"
    B:C  entered values: B=0.734423, C=0.545392  fmt 0%
[48] A="PCV3"
    B:C  entered values: B=0.658441, C=0.470158  fmt 0%
[49] A="MCV1"
    B:C  entered values: B=0.464611, C=0.315159  fmt 0%
[50] A="MCV2"
    B:C  entered values: B=0.109576, C=0.062784  fmt 0%
[52] A="ZM-enrolled" [note]
[53] B="High coverage" | C="Low coverage"
[54] A="BCG"
    B:C  entered values: B=0.867714, C=0.836848  fmt 0%
[55] A="PCV1"
    B:C  entered values: B=0.843302, C=0.796513  fmt 0%
[56] A="PCV2"
    B:C  entered values: B=0.751835, C=0.677802  fmt 0%
[57] A="PCV3"
    B:C  entered values: B=0.670682, C=0.584303  fmt 0%
[58] A="MCV1"
    B:C  entered values: B=0.475626, C=0.391674  fmt 0%
[59] A="MCV2"
    B:C  entered values: B=0.112174, C=0.078027  fmt 0%
[61] A="Coverage rates used in 2021 CEA" | E="2023 vs 2021 estimate, % decrease"
[62] B="High coverage districts" | C="Low coverage districts" | E="High coverage districts" | F="Low coverage districts" | G="Average decrease in coverage across vaccines"
[63] A="Best guess of counterfactual coverage in the near future among all infants in Sindh"
[64] A="BCG"
    B:C  entered values: B=0.91, C=0.68  fmt 0%
    E:F  =(B4-B64)/B64   <- as written in E64  (pattern 1 of 2 in this row)  fmt 0%
        values: E=-0.137467033, F=-0.08298676471
    G  =average(E64:F93)   <- as written in G64  (pattern 2 of 2 in this row)  fmt 0%
        values: G=-0.06969576191
    D  EMPTY (no value, no formula)
[65] A="PCV1"
    B:C  entered values: B=0.94, C=0.68  fmt 0%
    E:F  =(B5-B65)/B65   <- as written in E65  fmt 0%
        values: E=-0.1236468085, F=-0.05748088235
    D  EMPTY (no value, no formula)
[66] A="PCV2"
    B:C  entered values: B=0.83, C=0.56  fmt 0%
    E:F  =(B6-B66)/B66   <- as written in E66  fmt 0%
        values: E=-0.115153012, F=-0.02608571429
    D  EMPTY (no value, no formula)
[67] A="PCV3"
    B:C  entered values: B=0.69, C=0.46  fmt 0%
    E:F  =(B7-B67)/B67   <- as written in E67  fmt 0%
        values: E=-0.04573768116, F=0.0220826087
    D  EMPTY (no value, no formula)
[68] A="DTP1"
    B:C  entered values: B=0.94, C=0.68  fmt 0%
    E:F  =(B8-B68)/B68   <- as written in E68  fmt 0%
        values: E=-0.1236468085, F=-0.05748088235
    D  EMPTY (no value, no formula)
[69] A="DTP2"
    B:C  entered values: B=0.83, C=0.56  fmt 0%
    E:F  =(B9-B69)/B69   <- as written in E69  fmt 0%
        values: E=-0.115153012, F=-0.02608571429
    D  EMPTY (no value, no formula)
[70] A="DTP3"
    B:C  entered values: B=0.69, C=0.46  fmt 0%
    E:F  =(B10-B70)/B70   <- as written in E70  fmt 0%
        values: E=-0.04573768116, F=0.0220826087
    D  EMPTY (no value, no formula)
[71] A="HiB1"
    B:C  entered values: B=0.94, C=0.68  fmt 0%
    E:F  =(B11-B71)/B71   <- as written in E71  fmt 0%
        values: E=-0.1236468085, F=-0.05748088235
    D  EMPTY (no value, no formula)
[72] A="HiB2"
    B:C  entered values: B=0.83, C=0.56  fmt 0%
    E:F  =(B12-B72)/B72   <- as written in E72  fmt 0%
        values: E=-0.115153012, F=-0.02608571429
    D  EMPTY (no value, no formula)
[73] A="HiB3"
    B:C  entered values: B=0.69, C=0.46  fmt 0%
    E:F  =(B13-B73)/B73   <- as written in E73  fmt 0%
        values: E=-0.04573768116, F=0.0220826087
    D  EMPTY (no value, no formula)
[74] A="Rota1"
    B:C  entered values: B=0.94, C=0.68  fmt 0%
    E:F  =(B14-B74)/B74   <- as written in E74  fmt 0%
        values: E=-0.1236468085, F=-0.05748088235
    D  EMPTY (no value, no formula)
[75] A="Rota2"
    B:C  entered values: B=0.83, C=0.56  fmt 0%
    E:F  =(B15-B75)/B75   <- as written in E75  fmt 0%
        values: E=-0.115153012, F=-0.02608571429
    D  EMPTY (no value, no formula)
[76] A="MCV1"
    B:C  entered values: B=0.49, C=0.31  fmt 0%
    E:F  =(B16-B76)/B76   <- as written in E76  fmt 0%
        values: E=-0.05181428571, F=0.01664193548
    D  EMPTY (no value, no formula)
[77] A="MCV2"
    B:C  entered values: B=0.13, C=0.06  fmt 0%
    E:F  =(B17-B77)/B77   <- as written in E77  fmt 0%
        values: E=-0.1571076923, F=0.0464
    D  EMPTY (no value, no formula)
[79] A="Best guess of counterfactual coverage in the near future among infants enrolled in ZM"
[80] A="BCG"
    B:C  entered values: B=0.97, C=0.98  fmt 0%
    E:F  =(B20-B80)/B80   <- as written in E80  fmt 0%
        values: E=-0.1054494845, F=-0.1460734694
    D  EMPTY (no value, no formula)
[81] A="PCV1"
    B:C  entered values: B=0.93, C=0.9  fmt 0%
    E:F  =(B21-B81)/B81   <- as written in E81  fmt 0%
        values: E=-0.09322365591, F=-0.1149855556
    D  EMPTY (no value, no formula)
[82] A="PCV2"
    B:C  entered values: B=0.81, C=0.75  fmt 0%
    E:F  =(B22-B82)/B82   <- as written in E82  fmt 0%
        values: E=-0.07180864198, F=-0.096264
    D  EMPTY (no value, no formula)
[83] A="PCV3"
    B:C  entered values: B=0.68, C=0.61  fmt 0%
    E:F  =(B23-B83)/B83   <- as written in E83  fmt 0%
        values: E=-0.01370294118, F=-0.04212622951
    D  EMPTY (no value, no formula)
[84] A="DTP1"
    B:C  entered values: B=0.93, C=0.9  fmt 0%
    E:F  =(B24-B84)/B84   <- as written in E84  fmt 0%
        values: E=-0.09322365591, F=-0.1149855556
    D  EMPTY (no value, no formula)
[85] A="DTP2"
    B:C  entered values: B=0.81, C=0.75  fmt 0%
    E:F  =(B25-B85)/B85   <- as written in E85  fmt 0%
        values: E=-0.07180864198, F=-0.096264
    D  EMPTY (no value, no formula)
[86] A="DTP3"
    B:C  entered values: B=0.68, C=0.61  fmt 0%
    E:F  =(B26-B86)/B86   <- as written in E86  fmt 0%
        values: E=-0.01370294118, F=-0.04212622951
    D  EMPTY (no value, no formula)
[87] A="HiB1"
    B:C  entered values: B=0.93, C=0.9  fmt 0%
    E:F  =(B27-B87)/B87   <- as written in E87  fmt 0%
        values: E=-0.09322365591, F=-0.1149855556
    D  EMPTY (no value, no formula)
[88] A="HiB2"
    B:C  entered values: B=0.81, C=0.75  fmt 0%
    E:F  =(B28-B88)/B88   <- as written in E88  fmt 0%
        values: E=-0.07180864198, F=-0.096264
    D  EMPTY (no value, no formula)
[89] A="HiB3"
    B:C  entered values: B=0.68, C=0.61  fmt 0%
    E:F  =(B29-B89)/B89   <- as written in E89  fmt 0%
        values: E=-0.01370294118, F=-0.04212622951
    D  EMPTY (no value, no formula)
[90] A="Rota1"
    B:C  entered values: B=0.93, C=0.9  fmt 0%
    E:F  =(B30-B90)/B90   <- as written in E90  fmt 0%
        values: E=-0.09322365591, F=-0.1149855556
    D  EMPTY (no value, no formula)
[91] A="Rota2"
    B:C  entered values: B=0.81, C=0.75  fmt 0%
    E:F  =(B31-B91)/B91   <- as written in E91  fmt 0%
        values: E=-0.07180864198, F=-0.096264
    D  EMPTY (no value, no formula)
[92] A="MCV1"
    B:C  entered values: B=0.48, C=0.41  fmt 0%
    E:F  =(B32-B92)/B92   <- as written in E92  fmt 0%
        values: E=-0.0091125, F=-0.04469756098
    D  EMPTY (no value, no formula)
[93] A="MCV2"
    B:C  entered values: B=0.12, C=0.09  fmt 0%
    E:F  =(B33-B93)/B93   <- as written in E93  fmt 0%
        values: E=-0.06521666667, F=-0.1330333333
    D  EMPTY (no value, no formula)
```
