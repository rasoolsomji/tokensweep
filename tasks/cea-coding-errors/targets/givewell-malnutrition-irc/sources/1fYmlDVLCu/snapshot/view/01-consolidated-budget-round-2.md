# Consolidated Budget ROUND 2

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="International Rescue Committee"
[2] B="PROJECT NAME" | C="CMAM Avancé"
[3] B="FROM / TO PROJECT DATES:" | C="June 1 2023 - August 31, 2026"
[6] B="1. By Categories"
[7] B="Budget Categories" | C="3 Months Implementations Cost" | D="3 Months GiveWell Data Collection Costs" | E="Year 4 Implementations Cost" | F="Year 4 GiveWell Data Collection Costs" | G="Year 5 Implementations Cost" | H="Year 5 GiveWell Data Collection Costs" | I="Project Total Implementation" | J="Project Total Data Collection" | K="Project Total"
[8] B="A. PERSONNEL"
    C:K  =SUM(C9:C14)   <- as written in C8  fmt #,##0;[Red](#,##0)
        values: C=498510.0397, D=0, E=2094456.816, F=60546.72, G=1450205.256, H=0, I=4043172.112, J=60546.72, K=4103718.832
[9] A="A" | B="A.1 HQ Personnel Costs"
    C  ='HQ SUMMARY BUDGET'!D6   <- as written in C9  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=79808.334
    E  ='HQ SUMMARY BUDGET'!E6-F9   <- as written in E9  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=452298.0518
    F  entered values: F=60546.72  fmt #,##0;[Red](#,##0)
    G  ='HQ SUMMARY BUDGET'!F6   <- as written in G9  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=469590.2939
    I:J  =SUM(C9,E9,G9)   <- as written in I9  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=1001696.68, J=60546.72
    K  =SUM(I9,J9,)   <- as written in K9  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1062243.4
    D,H  EMPTY (no value, no formula)
[10] A="A" | B="A.2 Niger Personnel Costs"
    C  ='NIGER SUMMARY BUDGET'!C6   <- as written in C10  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: C=82867.67659
    E  ='NIGER SUMMARY BUDGET'!D6   <- as written in E10  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=368682.4105
    G  entered values: G=341489.3658  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C10,E10,G10)   <- as written in I10  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=793039.4529, J=0
    K  =SUM(I10,J10,)   <- as written in K10  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=793039.4529
    D,F,H  EMPTY (no value, no formula)
[11] A="A" | B="A.3 Burkina Faso Personnel Costs"
    C,E,G  entered values: C=115456.6083, E=481232.7764, G=451526.5963  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C11,E11,G11)   <- as written in I11  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=1048215.981, J=0
    K  =SUM(I11,J11,)   <- as written in K11  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1048215.981
    D,F,H  EMPTY (no value, no formula)
[12] A="A" | B="A.4 Somalia Personnel Costs"
    C,E,G  entered values: C=72619.28597, E=303017.0339, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C12,E12,G12)   <- as written in I12  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=375636.3199, J=0
    K  =SUM(I12,J12,)   <- as written in K12  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=375636.3199
    D,F,H  EMPTY (no value, no formula)
[13] A="A" | B="A.5 Chad Personnel Costs"
    C  ='SUMMARY CHAD BUDGET'!C6   <- as written in C13  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=43813
    E  ='SUMMARY CHAD BUDGET'!D6   <- as written in E13  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=180385
    G  ='SUMMARY CHAD BUDGET'!E6   <- as written in G13  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=187599
    I:J  =SUM(C13,E13,G13)   <- as written in I13  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=411797, J=0
    K  =SUM(I13,J13,)   <- as written in K13  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=411797
    D,F,H  EMPTY (no value, no formula)
[14] A="A" | B="A.6 DRC Personnel Costs"
    C,E,G  entered values: C=103945.1349, E=308841.5433, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C14,E14,G14)   <- as written in I14  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=412786.6782, J=0
    K  =SUM(I14,J14,)   <- as written in K14  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=412786.6782
    D,F,H  EMPTY (no value, no formula)
[15] B="B. BENEFITS"
    C:K  =SUM(C16:C21)   <- as written in C15  fmt #,##0;[Red](#,##0)
        values: C=257646.8797, D=0, E=992182.307, F=17746.24363, G=737300.7535, H=0, I=1987129.94, J=17746.24363, K=2004876.184
[16] A="B" | B="B.1 HQ Benefits Costs"
    C  ='HQ SUMMARY BUDGET'!D7   <- as written in C16  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: C=52406.74938
    E  ='HQ SUMMARY BUDGET'!E7-F16   <- as written in E16  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=251480.0445
    F  entered values: F=17746.24363  fmt #,##0;[Red](#,##0)
    G  ='HQ SUMMARY BUDGET'!F7   <- as written in G16  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=269539.2462
    I  =SUM(C16,G16+E16)   <- as written in I16  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: I=573426.0401
    J  =SUM(D16,F16,H16)   <- as written in J16  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=17746.24363
    K  =SUM(I16,J16,)   <- as written in K16  (pattern 6 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=591172.2837
    D,H  EMPTY (no value, no formula)
[17] A="B" | B="B.2 Niger Benefits Costs"
    C  ='NIGER SUMMARY BUDGET'!C7   <- as written in C17  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=53317.44315
    E  ='NIGER SUMMARY BUDGET'!D7   <- as written in E17  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=226413.3204
    G  entered values: G=210112.9084  fmt #,##0;[Red](#,##0)
    I  =SUM(C17,G17+E17)   <- as written in I17  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=489843.672
    J  =SUM(D17,F17,H17)   <- as written in J17  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I17,J17,)   <- as written in K17  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=489843.672
    D,F,H  EMPTY (no value, no formula)
[18] A="B" | B="B.3 Burkina Faso Benefits Costs"
    C,E,G  entered values: C=43285.2828, E=161705.4646, G=152335.5989  fmt #,##0;[Red](#,##0)
    I  =SUM(C18,G18+E18)   <- as written in I18  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=357326.3463
    J  =SUM(D18,F18,H18)   <- as written in J18  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I18,J18,)   <- as written in K18  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=357326.3463
    D,F,H  EMPTY (no value, no formula)
[19] A="B" | B="B.4 Somalia Benefits Costs"
    C,E,G  entered values: C=12701.85824, E=52473.56476, G=0  fmt #,##0;[Red](#,##0)
    I  =SUM(C19,G19+E19)   <- as written in I19  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=65175.423
    J  =SUM(D19,F19,H19)   <- as written in J19  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I19,J19,)   <- as written in K19  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=65175.423
    D,F,H  EMPTY (no value, no formula)
[20] A="B" | B="B.5 Chad Benefits Costs"
    C  ='SUMMARY CHAD BUDGET'!C7   <- as written in C20  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: C=31447
    E  ='SUMMARY CHAD BUDGET'!D7   <- as written in E20  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=104370
    G  ='SUMMARY CHAD BUDGET'!E7   <- as written in G20  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=105313
    I  =SUM(C20,G20+E20)   <- as written in I20  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: I=241130
    J  =SUM(D20,F20,H20)   <- as written in J20  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I20,J20,)   <- as written in K20  (pattern 6 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=241130
    D,F,H  EMPTY (no value, no formula)
[21] A="B" | B="B.6 DRC Benefits Costs"
    C,E,G  entered values: C=64488.54616, E=195739.9127, G=0  fmt #,##0;[Red](#,##0)
    I  =SUM(C21,G21+E21)   <- as written in I21  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=260228.4589
    J  =SUM(D21,F21,H21)   <- as written in J21  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I21,J21,)   <- as written in K21  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=260228.4589
    D,F,H  EMPTY (no value, no formula)
[22] B="C. TRAVEL"
    C:K  =SUM(C23:C28)   <- as written in C22  fmt #,##0;[Red](#,##0)
        values: C=19041.26716, D=0, E=151368.4113, F=9020, G=81312.73873, H=0, I=251722.4172, J=9020, K=260742.4172
[23] A="C" | B="C.1 HQ Travel Costs"
    C,F  entered values: C=0, F=9020  fmt #,##0;[Red](#,##0)
    E  ='HQ SUMMARY BUDGET'!E8-F23   <- as written in E23  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=91020
    G  ='HQ SUMMARY BUDGET'!F8   <- as written in G23  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=56284.8
    I  =SUM(C23,G23+E23)   <- as written in I23  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=147304.8
    J  =SUM(D23,F23,H23)   <- as written in J23  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: J=9020
    K  =SUM(I23,J23,)   <- as written in K23  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=156324.8
    D,H  EMPTY (no value, no formula)
[24] A="C" | B="C.2 Niger Travel Costs"
    C  ='NIGER SUMMARY BUDGET'!C8   <- as written in C24  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=1008.024513
    E  ='NIGER SUMMARY BUDGET'!D8   <- as written in E24  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=9564.943684
    G  entered values: G=8381.017455  fmt #,##0;[Red](#,##0)
    I  =SUM(C24,G24+E24)   <- as written in I24  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=18953.98565
    J  =SUM(D24,F24,H24)   <- as written in J24  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I24,J24,)   <- as written in K24  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=18953.98565
    D,F,H  EMPTY (no value, no formula)
[25] A="C" | B="C.3 Burkina Faso Travel Costs"
    C,E,G  entered values: C=1690.949768, E=10043.32478, G=9481.921272  fmt #,##0;[Red](#,##0)
    I  =SUM(C25,G25+E25)   <- as written in I25  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=21216.19582
    J  =SUM(D25,F25,H25)   <- as written in J25  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I25,J25,)   <- as written in K25  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=21216.19582
    D,F,H  EMPTY (no value, no formula)
[26] A="C" | B="C.4 Somalia Travel Costs"
    C,E,G  entered values: C=10616.29288, E=25118.52044, G=0  fmt #,##0;[Red](#,##0)
    I  =SUM(C26,G26+E26)   <- as written in I26  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=35734.81332
    J  =SUM(D26,F26,H26)   <- as written in J26  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I26,J26,)   <- as written in K26  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=35734.81332
    D,F,H  EMPTY (no value, no formula)
[27] A="C" | B="C.5 Chad Travel Costs"
    C  ='SUMMARY CHAD BUDGET'!C8   <- as written in C27  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: C=1507
    E  ='SUMMARY CHAD BUDGET'!D8   <- as written in E27  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=6633
    G  ='SUMMARY CHAD BUDGET'!E8   <- as written in G27  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=7165
    I  =SUM(C27,G27+E27)   <- as written in I27  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: I=15305
    J  =SUM(D27,F27,H27)   <- as written in J27  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I27,J27,)   <- as written in K27  (pattern 6 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=15305
    D,F,H  EMPTY (no value, no formula)
[28] A="C" | B="C.6 DRC Travel Costs"
    C,E,G  entered values: C=4219, E=8988.6224, G=0  fmt #,##0;[Red](#,##0)
    I  =SUM(C28,G28+E28)   <- as written in I28  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=13207.6224
    J  =SUM(D28,F28,H28)   <- as written in J28  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =SUM(I28,J28,)   <- as written in K28  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=13207.6224
    D,F,H  EMPTY (no value, no formula)
[29] B="D. EQUIPMENT"
    C:K  =SUM(C30:C35)   <- as written in C29  fmt #,##0;[Red](#,##0)
        values: C=22959.14893, D=0, E=207706.3227, F=0, G=106201.4516, H=0, I=336866.9233, J=0, K=336866.9233
[30] A="D" | B="D.1 HQ Equipment Costs"
    E  ='HQ SUMMARY BUDGET'!E9   <- as written in E30  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=4500
    G  ='HQ SUMMARY BUDGET'!F9   <- as written in G30  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: G=0
    I:J  =SUM(C30,E30,G30)   <- as written in I30  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=4500, J=0
    K  =SUM(I30,J30,)   <- as written in K30  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=4500
    F,H  EMPTY (no value, no formula)
[31] A="D" | B="D.2 Niger Equipment Costs"
    C  ='NIGER SUMMARY BUDGET'!C11   <- as written in C31  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: C=1708.226678
    E  ='NIGER SUMMARY BUDGET'!D11   <- as written in E31  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=17874.15563
    G  entered values: G=7434.504274  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C31,E31,G31)   <- as written in I31  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=27016.88658, J=0
    K  =SUM(I31,J31,)   <- as written in K31  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=27016.88658
    D,F,H  EMPTY (no value, no formula)
[32] A="D" | B="D.3 Burkina Faso Equipment Costs"
    C,E,G  entered values: C=7801, E=62213.2807, G=33424.94737  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C32,E32,G32)   <- as written in I32  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=103439.2281, J=0
    K  =SUM(I32,J32,)   <- as written in K32  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=103439.2281
    D,F,H  EMPTY (no value, no formula)
[33] A="D" | B="D.4 Somalia Equipment Costs"
    C,E,G  entered values: C=1991.922251, E=7862.88636, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C33,E33,G33)   <- as written in I33  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=9854.808611, J=0
    K  =SUM(I33,J33,)   <- as written in K33  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=9854.808611
    D,F,H  EMPTY (no value, no formula)
[34] A="D" | B="D.5 Chad Equipment Costs"
    C  ='SUMMARY CHAD BUDGET'!C11   <- as written in C34  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=11458
    E  ='SUMMARY CHAD BUDGET'!D11   <- as written in E34  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=115256
    G  ='SUMMARY CHAD BUDGET'!E11   <- as written in G34  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=65342
    I:J  =SUM(C34,E34,G34)   <- as written in I34  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=192056, J=0
    K  =SUM(I34,J34,)   <- as written in K34  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=192056
    D,F,H  EMPTY (no value, no formula)
[35] A="D" | B="D.6 DRC Equipment Costs"
    C,E,G  entered values: C=0, E=0, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C35,E35,G35)   <- as written in I35  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=0, J=0
    K  =SUM(I35,J35,)   <- as written in K35  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=0
    D,F,H  EMPTY (no value, no formula)
[36] B="E. SUPPLIES"
    C:K  =SUM(C37:C42)   <- as written in C36  fmt #,##0;[Red](#,##0)
        values: C=266884.6533, D=0, E=2110278.468, F=170884.2105, G=880076.8358, H=0, I=3257239.957, J=170884.2105, K=3428124.168
[37] A="E" | B="E.1 HQ Supplies Costs"
    C  ='HQ SUMMARY BUDGET'!D10   <- as written in C37  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=1140
    E  ='HQ SUMMARY BUDGET'!E10   <- as written in E37  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=11788
    G  ='HQ SUMMARY BUDGET'!F10   <- as written in G37  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=12259.52
    I:J  =SUM(C37,E37,G37)   <- as written in I37  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=25187.52, J=0
    K  =SUM(I37,J37,)   <- as written in K37  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=25187.52
    D,F,H  EMPTY (no value, no formula)
[38] A="E" | B="E.2 Niger Supplies Costs"
    C  ='NIGER SUMMARY BUDGET'!C12   <- as written in C38  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: C=74491.22807
    E  ='NIGER SUMMARY BUDGET'!D12-F38   <- as written in E38  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=536594.7368
    F:G  entered values: F=60992.98246, G=390217.5439  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C38,E38,G38)   <- as written in I38  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=1001303.509, J=60992.98246
    K  =SUM(I38,J38,)   <- as written in K38  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1062296.491
    D,H  EMPTY (no value, no formula)
[39] A="E" | B="E.3 Burkina Faso Supplies Costs"
    C:D,F:G  entered values: C=12049.30748, D=0, F=71394.73684, G=116308.7719  fmt #,##0;[Red](#,##0)
    E  =248619.298245614-F39   <- as written in E39  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: E=177224.5614
    I:J  =SUM(C39,E39,G39)   <- as written in I39  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: I=305582.6408, J=71394.73684
    K  =SUM(I39,J39,)   <- as written in K39  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: K=376977.3777
    H  EMPTY (no value, no formula)
[40] A="E" | B="E.4 Somalia Supplies Costs"
    C,E,G  entered values: C=66500.1677, E=488912.9209, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C40,E40,G40)   <- as written in I40  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=555413.0887, J=0
    K  =SUM(I40,J40,)   <- as written in K40  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=555413.0887
    D,F,H  EMPTY (no value, no formula)
[41] A="E" | B="E.5 Chad Supplies Costs"
    C  ='SUMMARY CHAD BUDGET'!C12   <- as written in C41  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=73751
    E  ='SUMMARY CHAD BUDGET'!D12-F41   <- as written in E41  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=394621.5088
    F  entered values: F=38496.49123  fmt #,##0;[Red](#,##0)
    G  ='SUMMARY CHAD BUDGET'!E12   <- as written in G41  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=361291
    I:J  =SUM(C41,E41,G41)   <- as written in I41  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=829663.5088, J=38496.49123
    K  =SUM(I41,J41,)   <- as written in K41  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=868160
    D,H  EMPTY (no value, no formula)
[42] A="E" | B="E.6 DRC Supplies Costs"
    C,E,G  entered values: C=38952.95, E=501136.74, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C42,E42,G42)   <- as written in I42  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=540089.69, J=0
    K  =SUM(I42,J42,)   <- as written in K42  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=540089.69
    D,F,H  EMPTY (no value, no formula)
[43] B="F. CONTRACTED SERVICES"
    C:K  =SUM(C44:C49)   <- as written in C43  fmt #,##0;[Red](#,##0)
        values: C=73150.63423, D=0, E=313242.6939, F=0, G=231328.2895, H=0, I=617721.6176, J=0, K=617721.6176
[44] A="F" | B="F.1 HQ Contracted Services Costs"
    E  ='HQ SUMMARY BUDGET'!E11   <- as written in E44  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=5000
    G  ='HQ SUMMARY BUDGET'!F11   <- as written in G44  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: G=5000
    I:J  =SUM(C44,E44,G44)   <- as written in I44  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=10000, J=0
    K  =SUM(I44,J44,)   <- as written in K44  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=10000
    F,H  EMPTY (no value, no formula)
[45] A="F" | B="F.2 Niger Contracted Services Costs"
    C  ='NIGER SUMMARY BUDGET'!C13   <- as written in C45  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: C=0
    E  ='NIGER SUMMARY BUDGET'!D13   <- as written in E45  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=0
    G  entered values: G=0
    I:J  =SUM(C45,E45,G45)   <- as written in I45  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=0, J=0
    K  =SUM(I45,J45,)   <- as written in K45  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=0
    D,F,H  EMPTY (no value, no formula)
[46] A="F" | B="F.3 Burkina Faso Contracted Services Costs"
    C,E,G  entered values: C=54237.10526, E=230845.2632, G=191899.2895  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C46,E46,G46)   <- as written in I46  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=476981.6579, J=0
    K  =SUM(I46,J46,)   <- as written in K46  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=476981.6579
    D,F,H  EMPTY (no value, no formula)
[47] A="F" | B="F.4 Somalia Contracted Services Costs"
    C,E,G  entered values: C=10053.57897, E=42808.43074, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C47,E47,G47)   <- as written in I47  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=52862.0097, J=0
    K  =SUM(I47,J47,)   <- as written in K47  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=52862.0097
    D,F,H  EMPTY (no value, no formula)
[48] A="F" | B="F.5 Chad Contracted Services Costs"
    C  ='SUMMARY CHAD BUDGET'!C13   <- as written in C48  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=8153
    E  ='SUMMARY CHAD BUDGET'!D13   <- as written in E48  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=32789
    G  ='SUMMARY CHAD BUDGET'!E13   <- as written in G48  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=34429
    I:J  =SUM(C48,E48,G48)   <- as written in I48  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=75371, J=0
    K  =SUM(I48,J48,)   <- as written in K48  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=75371
    D,F,H  EMPTY (no value, no formula)
[49] A="F" | B="F.6 DRC Contracted Services Costs"
    C,E,G  entered values: C=706.95, E=1800, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C49,E49,G49)   <- as written in I49  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=2506.95, J=0
    K  =SUM(I49,J49,)   <- as written in K49  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=2506.95
    D,F,H  EMPTY (no value, no formula)
[50] B="G. OTHER DIRECT COSTS"
    C:K  =SUM(C51:C56)   <- as written in C50  fmt #,##0;[Red](#,##0)
        values: C=172820.2573, D=0, E=653276.7329, F=0, G=524140.4336, H=0, I=1350237.424, J=0, K=1350237.424
[51] A="G" | B="G.1 HQ Other Direct Costs"
    C  ='HQ SUMMARY BUDGET'!D12   <- as written in C51  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=495
    E  ='HQ SUMMARY BUDGET'!E12   <- as written in E51  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=46665
    G  ='HQ SUMMARY BUDGET'!F12   <- as written in G51  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=46665
    I:J  =SUM(C51,E51,G51)   <- as written in I51  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=93825, J=0
    K  =SUM(I51,J51,)   <- as written in K51  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=93825
    D,F,H  EMPTY (no value, no formula)
[52] A="G" | B="G.2 Niger Other Direct Costs"
    C  ='NIGER SUMMARY BUDGET'!C9+'NIGER SUMMARY BUDGET'!C14   <- as written in C52  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: C=46578.81845
    E  ='NIGER SUMMARY BUDGET'!D9+'NIGER SUMMARY BUDGET'!D14   <- as written in E52  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=189226.1164
    G  entered values: G=188108.0995  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C52,E52,G52)   <- as written in I52  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: I=423913.0343, J=0
    K  =SUM(I52,J52,)   <- as written in K52  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: K=423913.0343
    D,F,H  EMPTY (no value, no formula)
[53] A="G" | B="G.3 Burkina Faso Other Direct Costs"
    C,E,G  entered values: C=38573.65034, E=151876.7202, G=156122.3342  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C53,E53,G53)   <- as written in I53  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=346572.7047, J=0
    K  =SUM(I53,J53,)   <- as written in K53  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=346572.7047
    D,F,H  EMPTY (no value, no formula)
[54] A="G" | B="G.4 Somalia Other Direct Costs"
    C,E,G  entered values: C=15087.71728, E=53863.05577, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C54,E54,G54)   <- as written in I54  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=68950.77305, J=0
    K  =SUM(I54,J54,)   <- as written in K54  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=68950.77305
    D,F,H  EMPTY (no value, no formula)
[55] A="G" | B="G.5 Chad Other Direct Costs"
    C  ='SUMMARY CHAD BUDGET'!C9+'SUMMARY CHAD BUDGET'!C14   <- as written in C55  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: C=35640
    E  ='SUMMARY CHAD BUDGET'!D9+'SUMMARY CHAD BUDGET'!D14   <- as written in E55  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=126903
    G  ='SUMMARY CHAD BUDGET'!E14+'SUMMARY CHAD BUDGET'!E9   <- as written in G55  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=133245
    I:J  =SUM(C55,E55,G55)   <- as written in I55  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: I=295788, J=0
    K  =SUM(I55,J55,)   <- as written in K55  (pattern 5 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: K=295788
    D,F,H  EMPTY (no value, no formula)
[56] A="G" | B="G.6 DRC Other Direct Costs"
    C,E,G  entered values: C=36445.07128, E=84742.84056, G=0  fmt #,##0;[Red](#,##0)
    I:J  =SUM(C56,E56,G56)   <- as written in I56  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: I=121187.9118, J=0
    K  =SUM(I56,J56,)   <- as written in K56  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: K=121187.9118
    D,F,H  EMPTY (no value, no formula)
[57] B="Direct Cost TOTAL"
    C:K  =C8+C15+C22+C29+C36+C43+C50   <- as written in C57  fmt #,##0;[Red](#,##0)
        values: C=1311012.88, D=0, E=6522511.752, F=258197.1742, G=4010565.759, H=0, I=11844090.39, J=258197.1742, K=12102287.57
[58] B="ICR 11.11%"
    C:K  =(C57-C29-C46)*11.11%   <- as written in C58  fmt #,##0;[Red](#,##0)
        values: C=137077.0272, D=0, E=675927.9744, F=28685.70605, G=412454.8635, H=0, I=1225459.865, J=28685.70605, K=1254145.571
[59] B="Total Project Cost"
    C,E,G  =C57+C58   <- as written in C59  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: C=1448089.908, E=7198439.726, G=4423020.622
    D,F,H:K  =SUM(D57:D58)   <- as written in D59  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=0, F=286882.8802, H=0, I=13069550.26, J=286882.8802, K=13356433.14
[61] D="2. CONSOLIDATION PER COUNTRY"
[63] D="3 Months BUDGET" | H="GW Data Collect° Costs" | I="% HQ LOE" | J="HQ COST SPLIT" | K="CALCULATION COST FOR CE" | L="TARGET" | M="Y4 CE"
[64] D="COUNTRY" | E="BUDGET DIRECT" | F="ICR" | G="TOTAL"
[65] D="HQ"
    E  =C9+C16+C23+C30+C37+C44+C51+D9+D16+D23+D51+D44+D37+D30   <- as written in E65  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: E=133850.0834
    F  =(E65-$C$30)*11.11%   <- as written in F65  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: F=14870.74426
    G  =E65+F65   <- as written in G65  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: G=148720.8276
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
[66] D="NIGER"
    E  =C10+C17+C24+C31+C38+C45+C52+D38   <- as written in E66  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=259971.4175
    F  =(E66-$C$31)*11.11%   <- as written in F66  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=28693.0405
    G  =E66+F66   <- as written in G66  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=288664.4579
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
    I  entered values: I=0.2  fmt 0%
    J  =$G$65*I66   <- as written in J66  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=29744.16553
    K  =J66+G66   <- as written in K66  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=318408.6235
    L  =L76/4   <- as written in L66  (pattern 6 of 7 in this row)  fmt 0
        values: L=3851
    M  =K66/L66   <- as written in M66  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=82.68206271
[67] D="BF"
    E  =C11+C18+C25+C32+C39+C46+C53+D39   <- as written in E67  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=273093.9039
    F  =(E67-$C$32-$C$46)*11.11%   <- as written in F67  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=23448.29923
    G  =E67+F67   <- as written in G67  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=296542.2031
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
    I  entered values: I=0.25  fmt 0%
    J  =$G$65*I67   <- as written in J67  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=37180.20691
    K  =J67+G67   <- as written in K67  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=333722.41
    L  =L77/4   <- as written in L67  (pattern 6 of 7 in this row)  fmt 0
        values: L=3394.5
    M  =K67/L67   <- as written in M67  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=98.31268524
[68] D="SOMALIA"
    E  =C12+C19+C26+C33+C40+C47+C54+D40   <- as written in E68  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=189570.8233
    F  =(E68-$C$33)*11.11%   <- as written in F68  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=20840.0159
    G  =E68+F68   <- as written in G68  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=210410.8392
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
    I  entered values: I=0.2  fmt 0%
    J  =$G$65*I68   <- as written in J68  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=29744.16553
    K  =J68+G68   <- as written in K68  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=240155.0047
    L  =L78/4   <- as written in L68  (pattern 6 of 7 in this row)  fmt 0
        values: L=2854.5
    M  =K68/L68   <- as written in M68  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=84.13207382
[69] D="CHAD"
    E  =C13+C20+C27+C34+C41+C48+C55+D41   <- as written in E69  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=205769
    F  =(E69-$C$34)*11.11%   <- as written in F69  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=21587.9521
    G  =E69+F69   <- as written in G69  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=227356.9521
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
    I  entered values: I=0.15  fmt 0%
    J  =$G$65*I69   <- as written in J69  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=22308.12415
    K  =J69+G69   <- as written in K69  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=249665.0762
    L  =L79/4   <- as written in L69  (pattern 6 of 7 in this row)  fmt 0
        values: L=3985.25
    M  =K69/L69   <- as written in M69  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=62.64728091
[70] D="DRC"
    E  =C14+C21+C28+C35+C42+C49+C56+D42   <- as written in E70  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=248757.6523
    F  =(E70-$C$35)*11.11%   <- as written in F70  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=27636.97517
    G  =E70+F70   <- as written in G70  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=276394.6275
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
    I  entered values: I=0.2  fmt 0%
    J  =$G$65*I70   <- as written in J70  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=29744.16553
    K  =J70+G70   <- as written in K70  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=306138.793
    L  =L80/4   <- as written in L70  (pattern 6 of 7 in this row)  fmt 0
        values: L=2643.5
    M  =K70/L70   <- as written in M70  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=115.8081305
[71] D="TOTAL"
    G  =SUM(G65:G70)   <- as written in G71  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1448089.908
    H  entered values: H=0  fmt #,##0;[Red](#,##0)
    I:L  =SUM(I66:I70)   <- as written in I71  (pattern 2 of 2 in this row)  fmt 0%
        values: I=1, J=148720.8276, K=1448089.908, L=16728.75
[73] D="Y4 BUDGET" | H="GW Data Collect° Costs" | I="% HQ LOE" | J="HQ COST SPLIT" | K="CALCULATION COST FOR CE" | L="TARGET" | M="Y4 CE"
[74] D="COUNTRY" | E="BUDGET DIRECT" | F="ICR" | G="TOTAL"
[75] D="HQ"
    E  =E9+E16+E23+E30+E37+E44+E51+F9+F16+F23+F30+F37+F44+F51   <- as written in E75  (pattern 1 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: E=950064.0599
    F  =(E75-$E$30)*11.11%   <- as written in F75  (pattern 2 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: F=105052.1671
    G  =E75+F75   <- as written in G75  (pattern 3 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1055116.227
    H  =F9+F16+F23   <- as written in H75  (pattern 4 of 4 in this row)  fmt #,##0;[Red](#,##0)
        values: H=87312.96363
[76] D="NIGER"
    E  =E10+E17+E24+E31+E38+E45+E52+F38   <- as written in E76  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1409348.666
    F  =(E76-$E$31)*11.11%   <- as written in F76  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=154592.8181
    G  =E76+F76   <- as written in G76  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1563941.484
    H  =F38   <- as written in H76  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: H=60992.98246
    I  entered values: I=0.2  fmt 0%
    J  =($G$75-$H$75)*I76   <- as written in J76  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=193560.6527
    K  =(G76+J76)-H76   <- as written in K76  (pattern 6 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1696509.154
    L  entered values: L=15404  fmt #,##0;[Red](#,##0)
    M  =IFERROR(K76/L76,0)   <- as written in M76  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=110.1343258
[77] D="BF"
    E  =E11+E18+E25+E32+E39+E46+E53+F39   <- as written in E77  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1346536.128
    F  =(E77-$E$32-$E$46)*11.11%   <- as written in F77  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=117041.3596
    G  =E77+F77   <- as written in G77  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1463577.488
    H  =F39   <- as written in H77  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: H=71394.73684
    I  entered values: I=0.25  fmt 0%
    J  =($G$75-$H$75)*I77   <- as written in J77  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=241950.8158
    K  =(G77+J77)-H77   <- as written in K77  (pattern 6 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1634133.567
    L  entered values: L=13578  fmt #,##0;[Red](#,##0)
    M  =IFERROR(K77/L77,0)   <- as written in M77  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=120.3515663
[78] D="SOMALIA"
    E  =E12+E19+E26+E33+E40+E47+E54+F40   <- as written in E78  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=974056.4129
    F  =(E78-$E$33)*11.11%   <- as written in F78  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=107344.1008
    G  =E78+F78   <- as written in G78  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1081400.514
    H  =F40   <- as written in H78  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: H=
    I  entered values: I=0.2  fmt 0%
    J  =($G$75-$H$75)*I78   <- as written in J78  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=193560.6527
    K  =(G78+J78)-H78   <- as written in K78  (pattern 6 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1274961.166
    L  entered values: L=11418  fmt #,##0;[Red](#,##0)
    M  =IFERROR(K78/L78,0)   <- as written in M78  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=111.6623898
[79] D="CHAD"
    E  =E13+E20+E27+E34+E41+E48+E55+F41   <- as written in E79  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=999454
    F  =(E79-$E$34)*11.11%   <- as written in F79  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=98234.3978
    G  =E79+F79   <- as written in G79  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1097688.398
    H  =F41   <- as written in H79  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: H=38496.49123
    I  entered values: I=0.15  fmt 0%
    J  =($G$75-$H$75)*I79   <- as written in J79  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=145170.4895
    K  =(G79+J79)-H79   <- as written in K79  (pattern 6 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1204362.396
    L  entered values: L=15941  fmt #,##0;[Red](#,##0)
    M  =IFERROR(K79/L79,0)   <- as written in M79  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=75.55124497
[80] D="DRC"
    E  =E14+E21+E28+E35+E42+E49+E56+F42   <- as written in E80  (pattern 1 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1101249.659
    F  =(E80-$E$35)*11.11%   <- as written in F80  (pattern 2 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: F=122348.8371
    G  =E80+F80   <- as written in G80  (pattern 3 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1223598.496
    H  =F42   <- as written in H80  (pattern 4 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: H=
    I  entered values: I=0.2  fmt 0%
    J  =($G$75-$H$75)*I80   <- as written in J80  (pattern 5 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: J=193560.6527
    K  =(G80+J80)-H80   <- as written in K80  (pattern 6 of 7 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1417159.149
    L  entered values: L=10574  fmt #,##0;[Red](#,##0)
    M  =IFERROR(K80/L80,0)   <- as written in M80  (pattern 7 of 7 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=134.022995
[81] D="TOTAL"
    G:H,J:L  =SUM(G75:G80)   <- as written in G81  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: G=7485322.606, H=258197.1742, J=967803.2633, K=7227125.432, L=66915
    I  =SUM(I76:I80)   <- as written in I81  (pattern 2 of 2 in this row)  fmt 0%
        values: I=1
[83] D="Y5 BUDGET" | H="GW Data Collect° Costs" | I="% HQ LOE" | J="HQ COST SPLIT" | K="CALCULATION COST FOR CE" | L="TARGET" | M="Y5 CE"
[84] D="COUNTRY" | E="BUDGET DIRECT" | F="ICR" | G="TOTAL"
[85] D="HQ"
    E  =G9+G16+G23+G30+G37+G44+G51+H9+H16+H23   <- as written in E85  (pattern 1 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: E=859338.8601
    F  =(E85-$G$30)*11.11%   <- as written in F85  (pattern 2 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: F=95472.54736
    G  =E85+F85   <- as written in G85  (pattern 3 of 3 in this row)  fmt #,##0;[Red](#,##0)
        values: G=954811.4075
    H  entered values: H=0
[86] D="NIGER"
    E  =G10+G17+G24+G31+G38+G45+G52+H38   <- as written in E86  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1145743.439
    F  =(E86-$G$31)*11.11%   <- as written in F86  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: F=126466.1227
    G  =E86+F86   <- as written in G86  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1272209.562
    H,L  entered values: H=0, L=16174
    I  entered values: I=0.35  fmt 0%
    J  =($G$85-$H$85)*I86   <- as written in J86  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=334183.9926
    K  =(G86+J86)-H86   <- as written in K86  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1606393.555
    M  =IFERROR(K86/L86,0)   <- as written in M86  (pattern 6 of 6 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=99.31949763
[87] D="BF"
    E  =G11+G18+G25+G32+G39+G46+G53+H39   <- as written in E87  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1111099.459
    F  =(E87-$E$32-$G$46)*11.11%   <- as written in F87  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: F=95211.2434
    G  =E87+F87   <- as written in G87  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1206310.703
    H,L  entered values: H=0, L=14257
    I  entered values: I=0.45  fmt 0%
    J  =($E$85-$H$85)*I87   <- as written in J87  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=386702.4871
    K  =(G87+J87)-H87   <- as written in K87  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1593013.19
    M  =IFERROR(K87/L87,0)   <- as written in M87  (pattern 6 of 6 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=111.7355117
[88] D="SOMALIA"
    E  =G12+G19+G26+G33+G40+G47+G54+H40   <- as written in E88  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=0
    F  =(E88-$G$33)*11.11%   <- as written in F88  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: F=0
    G  =E88+F88   <- as written in G88  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=0
    H,L  entered values: H=0, L=0
    J  =($E$85-$H$85)*I88   <- as written in J88  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =(G88+J88)-H88   <- as written in K88  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=0
    M  =IFERROR(K88/L88,0)   <- as written in M88  (pattern 6 of 6 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=0
    I  EMPTY (no value, no formula)
[89] D="CHAD"
    E  =G13+G20+G27+G34+G41+G48+G55+H41   <- as written in E89  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=894384
    F  =(E89-$G$34)*11.11%   <- as written in F89  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: F=92106.5662
    G  =E89+F89   <- as written in G89  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=986490.5662
    H,L  entered values: H=0, L=16738
    I  entered values: I=0.2  fmt 0%
    J  =($E$85-$H$85)*I89   <- as written in J89  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=171867.772
    K  =(G89+J89)-H89   <- as written in K89  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=1158358.338
    M  =IFERROR(K89/L89,0)   <- as written in M89  (pattern 6 of 6 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=69.2053016
[90] D="DRC"
    E  =G14+G21+G28+G35+G42+G49+G56+H42   <- as written in E90  (pattern 1 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: E=0
    F  =(E90-$G$35)*11.11%   <- as written in F90  (pattern 2 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: F=0
    G  =E90+F90   <- as written in G90  (pattern 3 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: G=0
    H,L  entered values: H=0, L=0
    J  =($E$85-$H$85)*I90   <- as written in J90  (pattern 4 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: J=0
    K  =(G90+J90)-H90   <- as written in K90  (pattern 5 of 6 in this row)  fmt #,##0;[Red](#,##0)
        values: K=0
    M  =IFERROR(K90/L90,0)   <- as written in M90  (pattern 6 of 6 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=0
    I  EMPTY (no value, no formula)
[91] D="TOTAL"
    G,I:L  =SUM(G85:G90)   <- as written in G91  fmt #,##0;[Red](#,##0)
        values: G=4419822.239, I=1, J=892754.2517, K=4357765.083, L=47169
    H  EMPTY (no value, no formula)
[93] D="ALL Round 2 BUDGET" | H="GW Data Collect° Costs" | I="% HQ LOE" | J="HQ COST SPLIT" | K="CALCULATION COST FOR CE" | L="TARGET" | M="TOTAL CE"
[94] D="COUNTRY" | E="BUDGET DIRECT" | F="ICR" | G="TOTAL"
[95] D="HQ"
    E  =K9+K16+K23+K30+K37+K44+K51   <- as written in E95  (pattern 1 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1943253.003
    F  =(E95-$K$30)*11.11%   <- as written in F95  (pattern 2 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: F=215395.4587
    G  =E95+F95   <- as written in G95  (pattern 3 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: G=2158648.462
    H  =H65+H75+H85   <- as written in H95  (pattern 4 of 5 in this row)  fmt #,##0;[Red](#,##0)
        values: H=87312.96363
    J:L  =J75+J85   <- as written in J95  (pattern 5 of 5 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: J=0, K=0, L=0
    I  EMPTY (no value, no formula)
[96] D="NIGER"
    E  =K10+K17+K24+K31+K38+K45+K52   <- as written in E96  (pattern 1 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: E=2815063.523
    F  =(E96-$K$31)*11.11%   <- as written in F96  (pattern 2 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: F=309751.9813
    G  =E96+F96   <- as written in G96  (pattern 3 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: G=3124815.504
    H  =H66+H76+H86   <- as written in H96  (pattern 4 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: H=60992.98246
    I  =AVERAGE(I76+I86)/2   <- as written in I96  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.275
    J  =J76+J86   <- as written in J96  (pattern 6 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: J=527744.6453
    K:L  =K76+K86+K66   <- as written in K96  (pattern 7 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: K=3621311.332, L=35429
    M  =IFERROR(K96/L96,0)   <- as written in M96  (pattern 8 of 8 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=102.2131963
[97] D="BF"
    E  =K11+K18+K25+K32+K39+K46+K53   <- as written in E97  (pattern 1 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: E=2730729.491
    F  =(E97-$K$32-$K$46)*11.11%   <- as written in F97  (pattern 2 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: F=238899.2861
    G  =E97+F97   <- as written in G97  (pattern 3 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: G=2969628.777
    H  =H67+H77+H87   <- as written in H97  (pattern 4 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: H=71394.73684
    I  =AVERAGE(I77+I87)/2   <- as written in I97  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.35
    J  =J77+J87   <- as written in J97  (pattern 6 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: J=628653.3029
    K:L  =K77+K87+K67   <- as written in K97  (pattern 7 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: K=3560869.167, L=31229.5
    M  =IFERROR(K97/L97,0)   <- as written in M97  (pattern 8 of 8 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=114.0226122
[98] D="SOMALIA"
    E  =K12+K19+K26+K33+K40+K47+K54   <- as written in E98  (pattern 1 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1163627.236
    F  =(E98-$K$33)*11.11%   <- as written in F98  (pattern 2 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: F=128184.1167
    G  =E98+F98   <- as written in G98  (pattern 3 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1291811.353
    H  =H68+H78+H88   <- as written in H98  (pattern 4 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: H=0
    I  =AVERAGE(I78+I88)/2   <- as written in I98  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.1
    J  =J78+J88   <- as written in J98  (pattern 6 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: J=193560.6527
    K:L  =K78+K88+K68   <- as written in K98  (pattern 7 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: K=1515116.171, L=14272.5
    M  =IFERROR(K98/L98,0)   <- as written in M98  (pattern 8 of 8 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=106.1563266
[99] D="CHAD"
    E  =K13+K20+K27+K34+K41+K48+K55   <- as written in E99  (pattern 1 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: E=2099607
    F  =(E99-$K$34)*11.11%   <- as written in F99  (pattern 2 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: F=211928.9161
    G  =E99+F99   <- as written in G99  (pattern 3 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: G=2311535.916
    H  =H69+H79+H89   <- as written in H99  (pattern 4 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: H=38496.49123
    I  =AVERAGE(I79+I89)/2   <- as written in I99  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.175
    J  =J79+J89   <- as written in J99  (pattern 6 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: J=317038.2615
    K:L  =K79+K89+K69   <- as written in K99  (pattern 7 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: K=2612385.811, L=36664.25
    M  =IFERROR(K99/L99,0)   <- as written in M99  (pattern 8 of 8 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=71.25158187
[100] D="DRC"
    E  =K14+K21+K28+K35+K42+K49+K56   <- as written in E100  (pattern 1 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: E=1350007.311
    F  =(E100-$K$34)*11.11%   <- as written in F100  (pattern 2 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: F=128648.3907
    G  =E100+F100   <- as written in G100  (pattern 3 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: G=1478655.702
    H  =H70+H80+H90   <- as written in H100  (pattern 4 of 8 in this row)  fmt #,##0;[Red](#,##0)
        values: H=0
    I  =AVERAGE(I80+I90)/2   <- as written in I100  (pattern 5 of 8 in this row)  fmt 0%
        values: I=0.1
    J  =J80+J90   <- as written in J100  (pattern 6 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: J=193560.6527
    K:L  =K80+K90+K70   <- as written in K100  (pattern 7 of 8 in this row)  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
        values: K=1723297.942, L=13217.5
    M  =IFERROR(K100/L100,0)   <- as written in M100  (pattern 8 of 8 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: M=130.3800221
[101] D="TOTAL"
    E:I  =SUM(E95:E100)   <- as written in E101  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: E=12102287.57, F=1232808.15, G=13335095.71, H=258197.1742, I=1
    J:L  =SUM(J96:J100)   <- as written in J101  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: J=1860557.515, K=13032980.42, L=130812.75
```
