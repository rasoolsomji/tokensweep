# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] C="Rajasthan" | D="MP" | E="Jharkhand" | F="Haryana" | G="Uttarakhand"
[3] A="Target Populations: Public School & Out-of-school"
[4] B="0-5 year olds"
    C:G  ='Inputs & Assumptions'!C11   <- as written in C4  fmt #,##0
        values: C=5434534, D=7284616, E=3630580, F=2392578, G=1691140
[5] B="5-9 year olds in-school"
    C:G  ='Inputs & Assumptions'!C12   <- as written in C5  fmt #,##0
        values: C=4241481, D=4167545, E=3176789, F=968795, G=799576
[6] B="10-19 year olds in-school girls"
    C:G  ='Inputs & Assumptions'!C13   <- as written in C6  fmt #,##0
        values: C=2288866, D=2527577, E=1203401, F=649381, G=540064
[7] B="10-19 year olds in-school boys"
    C:G  ='Inputs & Assumptions'!C14   <- as written in C7  fmt #,##0
        values: C=2184843, D=2458390, E=1170461, F=598747, G=574912
[8] B="10-19 year old out-of-school (girls only)"
    C:G  ='Inputs & Assumptions'!C15   <- as written in C8  fmt #,##0
        values: C=587452, D=743617, E=2453941, F=12783, G=49276
[9] B="Total target population (public and out-of-school)"
    C:G  ='Inputs & Assumptions'!C16   <- as written in C9  fmt #,##0
        values: C=14737176, D=17181745, E=11635172, F=4622284, G=3654968
[10] A="Baseline Coverage"
[11] B="Coverage 0-5s"
    C:G  ='Inputs & Assumptions'!C28   <- as written in C11  fmt 0%
        values: C=0.435, D=0.321, E=0.036, F=0.449, G=0.001
[12] B="Coverage in-school 10-19"
    C:G  ='Inputs & Assumptions'!C29   <- as written in C12  fmt 0%
        values: C=0.285, D=0.299, E=0.156, F=0.313, G=0.278
[13] B="Coverage out-of-school 10-19"
    C:G  ='Inputs & Assumptions'!C30   <- as written in C13  fmt 0%
        values: C=0.312, D=0.493, E=0.129, F=0.01, G=0.16
[14] A="Technical Assistance Program Coverage Inputs"
[15] B="Coverage Increase Year 1"
    C:G  ='Inputs & Assumptions'!C3   <- as written in C15  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07
[16] B="Coverage Increase Year 2 relative to baseline"
    C:G  ='Inputs & Assumptions'!C4   <- as written in C16  fmt 0%
        values: C=0.14, D=0.14, E=0.14, F=0.14, G=0.14
[17] B="Coverage Increase Year 3 relative to baseline"
    C:G  ='Inputs & Assumptions'!C5   <- as written in C17  fmt 0%
        values: C=0.21, D=0.21, E=0.21, F=0.21, G=0.21
[18] A="Government Program Coverage Inputs (Counterfactual)"
[19] B="Coverage Increase Year 1"
    C:G  ='Inputs & Assumptions'!C7   <- as written in C19  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0
[20] B="Coverage Increase Year 2 relative to baseline"
    C:G  ='Inputs & Assumptions'!C8   <- as written in C20  fmt 0%
        values: C=0.02, D=0.02, E=0.02, F=0.02, G=0.02
[21] B="Coverage Increase Year 3 relative to baseline"
    C:G  ='Inputs & Assumptions'!C9   <- as written in C21  fmt 0%
        values: C=0.04, D=0.04, E=0.04, F=0.04, G=0.04
[22] A="Target Populations for Weighted Coverage Calc"
[23] B="0-5 year olds"
    C:G  =C4   <- as written in C23  fmt #,##0
        values: C=5434534, D=7284616, E=3630580, F=2392578, G=1691140
[24] B="in-school 5-19"
    C:G  =SUM(C5:C7)   <- as written in C24  fmt #,##0
        values: C=8715190, D=9153512, E=5550651, F=2216923, G=1914552
[25] B="out-of-school 10-19"
    C:G  =C8   <- as written in C25  fmt #,##0
        values: C=587452, D=743617, E=2453941, F=12783, G=49276
[26] B="Total"
    C:G  =SUM(C23:C25)   <- as written in C26  fmt #,##0
        values: C=14737176, D=17181745, E=11635172, F=4622284, G=3654968
[27] A="Coverage with EA Y1"
[28] B="Coverage 0-5s"
    C:G  =C11+C$15   <- as written in C28  fmt 0%
        values: C=0.505, D=0.391, E=0.106, F=0.519, G=0.071
[29] B="Coverage in-school 10-19"
    C:G  =C12+C$15   <- as written in C29  fmt 0%
        values: C=0.355, D=0.369, E=0.226, F=0.383, G=0.348
[30] B="Coverage out-of-school 10-19"
    C:G  =C13+C$15   <- as written in C30  fmt 0%
        values: C=0.382, D=0.563, E=0.199, F=0.08, G=0.23
[31] A="Coverage with EA Y2"
[32] B="Coverage 0-5s"
    C:G  =C11+C$16   <- as written in C32  fmt 0%
        values: C=0.575, D=0.461, E=0.176, F=0.589, G=0.141
[33] B="Coverage in-school 10-19"
    C:G  =C12+C$16   <- as written in C33  fmt 0%
        values: C=0.425, D=0.439, E=0.296, F=0.453, G=0.418
[34] B="Coverage out-of-school 10-19"
    C:G  =C13+C$16   <- as written in C34  fmt 0%
        values: C=0.452, D=0.633, E=0.269, F=0.15, G=0.3
[35] A="Coverage with EA Y3"
[36] B="Coverage 0-5s"
    C:G  =C11+C$17   <- as written in C36  fmt 0%
        values: C=0.645, D=0.531, E=0.246, F=0.659, G=0.211
[37] B="Coverage in-school 10-19"
    C:G  =C12+C$17   <- as written in C37  fmt 0%
        values: C=0.495, D=0.509, E=0.366, F=0.523, G=0.488
[38] B="Coverage out-of-school 10-19"
    C:G  =C13+C$17   <- as written in C38  fmt 0%
        values: C=0.522, D=0.703, E=0.339, F=0.22, G=0.37
[39] A="Coverage without EA Y1"
[40] B="Coverage 0-5s"
    C:G  =C11+C$19   <- as written in C40  fmt 0%
        values: C=0.435, D=0.321, E=0.036, F=0.449, G=0.001
[41] B="Coverage in-school 10-19"
    C:G  =C12+C$19   <- as written in C41  fmt 0%
        values: C=0.285, D=0.299, E=0.156, F=0.313, G=0.278
[42] B="Coverage out-of-school 10-19"
    C:G  =C13+C$19   <- as written in C42  fmt 0%
        values: C=0.312, D=0.493, E=0.129, F=0.01, G=0.16
[43] A="Coverage without EA Y2"
[44] B="Coverage 0-5s"
    C:G  =C11+C$20   <- as written in C44  fmt 0%
        values: C=0.455, D=0.341, E=0.056, F=0.469, G=0.021
[45] B="Coverage in-school 10-19"
    C:G  =C12+C$20   <- as written in C45  fmt 0%
        values: C=0.305, D=0.319, E=0.176, F=0.333, G=0.298
[46] B="Coverage out-of-school 10-19"
    C:G  =C13+C$20   <- as written in C46  fmt 0%
        values: C=0.332, D=0.513, E=0.149, F=0.03, G=0.18
[47] A="Coverage without EA Y3"
[48] B="Coverage 0-5s"
    C:G  =C11+C$21   <- as written in C48  fmt 0%
        values: C=0.475, D=0.361, E=0.076, F=0.489, G=0.041
[49] B="Coverage in-school 10-19"
    C:G  =C12+C$21   <- as written in C49  fmt 0%
        values: C=0.325, D=0.339, E=0.196, F=0.353, G=0.318
[50] B="Coverage out-of-school 10-19"
    C:G  =C13+C$21   <- as written in C50  fmt 0%
        values: C=0.352, D=0.533, E=0.169, F=0.05, G=0.2
[51] A="Treatment # Outputs"
[52] A="# of Children Treated with Baseline Coverage"
    C:G  =SUMPRODUCT(C23:C25,C11:C13)   <- as written in C52  fmt #,##0
        values: C=5031136.464, D=5441865.005, E=1313160.825, F=1768292.251, G=541820.756
[54] A="# of Children Treated with EA TA Y1"
    C:G  =SUMPRODUCT(C23:C25,C28:C30)   <- as written in C54  fmt #,##0
        values: C=6062738.784, D=6644587.155, E=2127622.865, F=2091852.131, G=797668.516
[55] A="# of Children Treated with EA TA Y2"
    C:G  =SUMPRODUCT(C23:C25,C32:C34)   <- as written in C55  fmt #,##0
        values: C=7094341.104, D=7847309.305, E=2942084.905, F=2415412.011, G=1053516.276
[56] A="# of Children Treated with EA TA Y3"
    C:G  =SUMPRODUCT(C23:C25,C36:C38)   <- as written in C56  fmt #,##0
        values: C=8125943.424, D=9050031.455, E=3756546.945, F=2738971.891, G=1309364.036
[58] A="# of Children Treated without EA Y1"
    C:G  =SUMPRODUCT(C23:C25,C40:C42)   <- as written in C58  fmt #,##0
        values: C=5031136.464, D=5441865.005, E=1313160.825, F=1768292.251, G=541820.756
[59] A="# of Children Treated without EA Y2"
    C:G  =SUMPRODUCT(C23:C25,C44:C46)   <- as written in C59  fmt #,##0
        values: C=5325879.984, D=5785499.905, E=1545864.265, F=1860737.931, G=614920.116
[60] A="# of Children Treated without EA Y3"
    C:G  =SUMPRODUCT(C23:C25,C48:C50)   <- as written in C60  fmt #,##0
        values: C=5620623.504, D=6129134.805, E=1778567.705, F=1953183.611, G=688019.476
[62] A="Incremental # of Children Treated Y1"
    C:G  =C54-C58   <- as written in C62  fmt #,##0
        values: C=1031602.32, D=1202722.15, E=814462.04, F=323559.88, G=255847.76
[63] A="Incremental # of Children Treated Y2"
    C:G  =C55-C59   <- as written in C63  fmt #,##0
        values: C=1768461.12, D=2061809.4, E=1396220.64, F=554674.08, G=438596.16
[64] A="Incremental # of Children Treated Y3"
    C:G  =C56-C60   <- as written in C64  fmt #,##0
        values: C=2505319.92, D=2920896.65, E=1977979.24, F=785788.28, G=621344.56
```
