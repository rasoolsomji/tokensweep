# 2018 Vietnam targets and treatm

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source:"
    C  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_target_and_treatment_figures_2018.xlsx","Deworm the World target and treatment figures 2018")   <- as written in C1
        values: C=Deworm the World target and treatment fi…
[3] B="Vietnam" | D="STH (PSAC + SAC)" | G="STH Enrolled" | J="STH Nonenrolled" | M="Notes"
[4] B="Summary" | D="Total Targeted for STH treatment" | E="Total Treated for STH" | F="Percentage Coverage for STH" | G="Total Enrolled Targeted for STH treatment" | H="Total Enrolled Treated for STH" | I="Percentage Coverage for STH" | J="Total Nonenrolled Targeted for STH treatment" | K="Total Nonenrolled Treated for STH" | L="Percentage Coverage for STH" | M="PSAC (2-5 ys), SAC (6-14 yrs)"
[5] B="Y1" | M="In 2016 (Y1), Vietnam performed two rounds of MDA (April & November). In 2017 (Y2), the program reduced to an annual strategy per year with MDA occuring in November."
    C  entered values: C=42461  fmt fmt#17
    D,J,L  =D14   <- as written in D5  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=Not reported, J=Not reported, L=Not reported
    E,G:I,K  =E18   <- as written in E5  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: E=693162, G=702129, H=690121, I=0.9828977296, K=3041
    F  entered values: F=0.983  fmt 0.0%
[6] B="Y1"
    C  entered values: C=42675  fmt fmt#17
    D:L  =D27   <- as written in D6  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=725948, E=715812, F=0.9860375674, G=724528, H=714524, I=0.9861923901, J=1420, K=1288, L=0.9070422535
[7] B="Y2"
    C  entered values: C=43040  fmt fmt#17
    D:L  =D36   <- as written in D7  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=750349, E=740406, F=0.9867488329, G=747401, H=737735, I=0.9870671835, J=2948, K=2671, L=0.9060379919
[8] B="Y3"
    C  entered values: C=43405  fmt fmt#17
    D:M  =D45   <- as written in D8  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=802568, E=794874, F=0.9904132734, G=800457, H=793407, I=0.9911925313, J=2111, K=1467, L=0.6949313122, M=
[11] D="Y1 April 2016"
[12] D="STH (enrolled + nonenrolled)" | G="STH Enrolled" | J="STH Nonenrolled" | M="Notes"
[13] B="Country" | C="Province" | D="Total Targeted for STH treatment" | E="Total Treated for STH" | F="Percentage Coverage for STH" | G="Total Enrolled Targeted for STH treatment" | H="Total Enrolled Treated for STH" | I="Percentage Coverage for STH" | J="Total Nonenrolled Targeted for STH treatment" | K="Total Nonenrolled Treated for STH" | L="Percentage Coverage for STH" | M="SAC (6-11 years)"
[14] B="Vietnam" | C="Thanh Hóa" | D="Not reported" | J="Not reported" | L="Not reported"
    E,G:H,K  entered values: E=263136, G=266347, H=261938, K=1198  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H14/G14   <- as written in I14  fmt 0.0%
        values: I=0.9834464064
    F  EMPTY (no value, no formula)
[15] B="Vietnam" | C="Hòa Bình"
    E,G:H,K  entered values: E=68831, G=69311, H=68831, K=0  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H15/G15   <- as written in I15  fmt 0.0%
        values: I=0.9930746923
    F,J  EMPTY (no value, no formula)
[16] B="Vietnam" | C="Phú Thọ"
    E,G:H,K  entered values: E=111265, G=114615, H=111013, K=252  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H16/G16   <- as written in I16  fmt 0.0%
        values: I=0.9685730489
    F,J  EMPTY (no value, no formula)
[17] B="Vietnam" | C="Nghệ An"
    E,G:H,K  entered values: E=249930, G=251856, H=248339, K=1591  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    I  =H17/G17   <- as written in I17  fmt 0.0%
        values: I=0.9860356712
    F,J  EMPTY (no value, no formula)
[18] B="Vietnam" | C="Total" | M="In 2016 (Y1), Vietnam performed two rounds of MDA (April & November). In 2017 (Y2), the program reduced to an annual strategy per year with MDA occuring in November."
    D:E,G:H,K  =SUM(D14:D17)   <- as written in D18  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=0, E=693162, G=702129, H=690121, K=3041
    F,I  =E18/D18   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0%
        values: F=#DIV/0!, I=0.9828977296
    J  EMPTY (no value, no formula)
[20] D="Y1 November 2016"
[21] D="STH (enrolled + nonenrolled)" | G="STH Enrolled" | J="STH Nonenrolled" | M="Notes"
[22] B="Country" | C="Province" | D="Total Targeted for STH treatment" | E="Total Treated for STH" | F="Percentage Coverage for STH" | G="Total Enrolled Targeted for STH treatment" | H="Total Enrolled Treated for STH" | I="Percentage Coverage for STH" | J="Total Nonenrolled Targeted for STH treatment" | K="Total Nonenrolled Treated for STH" | L="Percentage Coverage for STH" | M="SAC (6-11 years)"
[23] B="Vietnam" | C="Thanh Hóa"
    D:E,G:H,J:K  entered values: D=282633, E=277829, G=282126, H=277352, J=507, K=477  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E23/D23   <- as written in F23  fmt 0.0%
        values: F=0.9830026925, I=0.9830784827, L=0.9408284024
[24] B="Vietnam" | C="Hòa Bình"
    D:E,G:H,J:K  entered values: D=71715, E=71518, G=71696, H=71501, J=19, K=17  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E24/D24   <- as written in F24  fmt 0.0%
        values: F=0.9972530154, I=0.997280183, L=0.8947368421
[25] B="Vietnam" | C="Phú Thọ"
    D:E,G:H,J:K  entered values: D=120489, E=118269, G=120237, H=118058, J=252, K=211  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E25/D25   <- as written in F25  fmt 0.0%
        values: F=0.9815750815, I=0.9818774587, L=0.8373015873
[26] B="Vietnam" | C="Nghệ An"
    D:E,G:H,J:K  entered values: D=251111, E=248196, G=250469, H=247613, J=642, K=583  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E26/D26   <- as written in F26  fmt 0.0%
        values: F=0.9883915878, I=0.9885973913, L=0.9080996885
[27] B="Vietnam" | C="Total"
    D:E,G:H,J:K  =SUM(D23:D26)   <- as written in D27  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=725948, E=715812, G=724528, H=714524, J=1420, K=1288
    F,I,L  =E27/D27   <- as written in F27  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9860375674, I=0.9861923901, L=0.9070422535
[29] D="Y2 November 2017"
[30] D="STH (enrolled + nonenrolled)" | G="STH Enrolled" | J="STH Nonenrolled" | M="Notes"
[31] B="Country" | C="Province" | D="Total Targeted for STH treatment" | E="Total Treated for STH" | F="Percentage Coverage for STH" | G="Total Enrolled Targeted for STH treatment" | H="Total Enrolled Treated for STH" | I="Percentage Coverage for STH" | J="Total Nonenrolled Targeted for STH treatment" | K="Total Nonenrolled Treated for STH" | L="Percentage Coverage for STH" | M="SAC (6-11 years)"
[32] B="Vietnam" | C="Thanh Hóa"
    D:E,G:H,J:K  entered values: D=282198, E=277600, G=281168, H=276591, J=1030, K=1009  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E32/D32   <- as written in F32  fmt 0.0%
        values: F=0.9837064756, I=0.9837214761, L=0.9796116505
[33] B="Vietnam" | C="Hòa Bình"
    D:E,G:H,J:K  entered values: D=76002, E=75388, G=75992, H=75379, J=10, K=9  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E33/D33   <- as written in F33  fmt 0.0%
        values: F=0.9919212652, I=0.9919333614, L=0.9
[34] B="Vietnam" | C="Phú Thọ"
    D:E,G:H,J:K  entered values: D=127571, E=125186, G=127015, H=124687, J=556, K=499  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E34/D34   <- as written in F34  fmt 0.0%
        values: F=0.9813045285, I=0.9816714561, L=0.8974820144
[35] B="Vietnam" | C="Nghệ An"
    D:E,G:H,J:K  entered values: D=264578, E=262232, G=263226, H=261078, J=1352, K=1154  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E35/D35   <- as written in F35  fmt 0.0%
        values: F=0.9911330496, I=0.9918397119, L=0.8535502959
[36] B="Vietnam" | C="Total"
    D:E,G:H,J:K  =SUM(D32:D35)   <- as written in D36  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=750349, E=740406, G=747401, H=737735, J=2948, K=2671
    F,I,L  =E36/D36   <- as written in F36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9867488329, I=0.9870671835, L=0.9060379919
[38] D="Y3 November 2018"
[39] D="STH (enrolled + nonenrolled)" | G="STH Enrolled" | J="STH Nonenrolled" | M="Notes"
[40] B="Country" | C="Province" | D="Total Targeted for STH treatment" | E="Total Treated for STH" | F="Percentage Coverage for STH" | G="Total Enrolled Targeted for STH treatment" | H="Total Enrolled Treated for STH" | I="Percentage Coverage for STH" | J="Total Nonenrolled Targeted for STH treatment" | K="Total Nonenrolled Treated for STH" | L="Percentage Coverage for STH" | M="SAC (6-11 years)"
[41] B="Vietnam" | C="Thanh Hóa"
    D:E,G:H,J:K  entered values: D=299988, E=297288, G=298966, H=296707, J=1022, K=581  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E41/D41   <- as written in F41  fmt 0.0%
        values: F=0.99099964, I=0.9924439568, L=0.5684931507
[42] B="Vietnam" | C="Hòa Bình"
    D:E,G:H,J:K  entered values: D=80910, E=80490, G=80884, H=80464, J=26, K=26  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E42/D42   <- as written in F42  fmt 0.0%
        values: F=0.9948090471, I=0.9948073785, L=1
[43] B="Vietnam" | C="Phú Thọ"
    D:E,G:H,J:K  entered values: D=135938, E=135045, G=135355, H=134526, J=583, K=519  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E43/D43   <- as written in F43  fmt 0.0%
        values: F=0.9934308288, I=0.9938753648, L=0.8902229846
[44] B="Vietnam" | C="Nghệ An"
    D:E,G:H,J:K  entered values: D=285732, E=282051, G=285252, H=281710, J=480, K=341  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F,I,L  =E44/D44   <- as written in F44  fmt 0.0%
        values: F=0.9871172987, I=0.9875829091, L=0.7104166667
[45] B="Vietnam" | C="Total"
    D:E,G:H,J:K  =SUM(D41:D44)   <- as written in D45  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: D=802568, E=794874, G=800457, H=793407, J=2111, K=1467
    F,I,L  =E45/D45   <- as written in F45  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9904132734, I=0.9911925313, L=0.6949313122
```
