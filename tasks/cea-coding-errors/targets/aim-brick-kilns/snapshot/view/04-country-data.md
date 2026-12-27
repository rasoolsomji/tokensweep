# Country data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="INSTRUCTIONS:" [note] | B="0. Using this tab is optional" [note] | D="1. Add data" [note] | E="2. Do NOT do calc in this tab." [note] | G="3. Run script" [note] | I="Headline result:" | M="Link to GA:"
    J  ='CEA-Health'!$B$313   <- as written in J1  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: J=314.558381
    K  ='CEA-Health'!$C$313   <- as written in K1  (pattern 2 of 2 in this row)
        values: K=$/[DALY]
[2]
    C  entered values: C=506.7095651
[3] I="CO2Headline result Co2"
    J  ='CEA-GHG'!$B$321   <- as written in J3  fmt [$$]#,##0.0
        values: J=2.158609867
[5] A="Country" [note] | B="Region" | C="RESULTS" | D="Multiplication Factor" [note] | E="Estimated Cost" [note] | F="Total kilns (ZZ + FCBTK)" [note] | G="DALYs" | H="Population growth rate" [note] | I="Results - GHG" | J="Results - DALY"
[6] A="Bangladesh" | B="South Asia"
    D,L  entered values: D=1, L=174.8072716  fmt #,##0.00
    E  =VLOOKUP(A6, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E6  fmt [$$]#,##0
        values: E=388.8
    F:G  entered values: F=11989, G=1188379.231  fmt #,##0
    K  entered values: K=1.932177317  fmt 0.00
    H:J  EMPTY (no value, no formula)
[7] A="India" | B="South Asia"
    D,L  entered values: D=2.557377049, L=174.8072716  fmt #,##0.00
    E  =VLOOKUP(A7, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E7  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: E=570.452459
    F:G  =SUM(F10:F18)   <- as written in F7  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=33520, G=12941351.5
    K  entered values: K=2.274452294  fmt 0.00
    H:J  EMPTY (no value, no formula)
[8] A="Nepal" | B="South Asia"
    D,L  entered values: D=1.595355191, L=174.8072716  fmt #,##0.00
    E  =VLOOKUP(A8, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E8  fmt [$$]#,##0
        values: E=458.2422295
    F:G  entered values: F=1499, G=363339.4547  fmt #,##0
    K  entered values: K=2.063022435  fmt 0.00
    H:J  EMPTY (no value, no formula)
[9] A="Pakistan" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=174.8072716  fmt #,##0.00
    E  =VLOOKUP(A9, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E9  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: E=367.7665574
    F  =SUM(F19:F27)   <- as written in F9  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=12590
    G  =SUM(G19:G24)   <- as written in G9  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=4376825.034
    K  entered values: K=1.892545477  fmt 0.00
    H:J  EMPTY (no value, no formula)
[10] A="IND-Uttar Pradesh" | B="South Asia"
    D,L  entered values: D=2.557377049, L=165.9039859  fmt #,##0.00
    E  =VLOOKUP(A10, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E10  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=11684, G=5603980.748  fmt #,##0
    H,K  entered values: H=1, K=2.158609867  fmt 0.00
    I:J  EMPTY (no value, no formula)
[11] A="IND-Bihar" | B="South Asia"
    D,L  entered values: D=2.557377049, L=162.2969488  fmt #,##0.00
    E  =VLOOKUP(A11, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E11  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=7593, G=1028352  fmt #,##0
    H,K  entered values: H=1.42, K=2.111677988  fmt 0.00
    I:J  EMPTY (no value, no formula)
[12] A="IND-Haryana" | B="South Asia"
    D,L  entered values: D=2.557377049, L=164.3486985  fmt #,##0.00
    E  =VLOOKUP(A12, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E12  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=4565, G=869342.5574  fmt #,##0
    H,K  entered values: H=1.18, K=2.138373713  fmt 0.00
    I:J  EMPTY (no value, no formula)
[13] A="IND-Punjab" | B="South Asia"
    D,L  entered values: D=2.557377049, L=169.145852  fmt #,##0.00
    E  =VLOOKUP(A13, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E13  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=4372, G=953977.1203  fmt #,##0
    H,K  entered values: H=0.63, K=2.200790433  fmt 0.00
    I:J  EMPTY (no value, no formula)
[14] A="IND-West Bengal" | B="South Asia"
    D,L  entered values: D=2.557377049, L=170.4775113  fmt #,##0.00
    E  =VLOOKUP(A14, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E14  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=3917, G=1816109.427  fmt #,##0
    H,K  entered values: H=0.48, K=2.218116919  fmt 0.00
    I:J  EMPTY (no value, no formula)
[15] A="IND-Jharkhand" | B="South Asia"
    D,L  entered values: D=2.557377049, L=163.8334161  fmt #,##0.00
    E  =VLOOKUP(A15, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E15  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=423, G=412218.1  fmt #,##0
    H,K  entered values: H=1.24, K=2.131669271  fmt 0.00
    I:J  EMPTY (no value, no formula)
[16] A="IND-Uttarakhand" | B="South Asia"
    D,L  entered values: D=2.557377049, L=165.9039859  fmt #,##0.00
    E  =VLOOKUP(A16, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E16  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=397, G=451425.2697  fmt #,##0
    H,K  entered values: H=1, K=2.158609867  fmt 0.00
    I:J  EMPTY (no value, no formula)
[17] A="IND-Madhya Pradesh" | B="South Asia"
    D,L  entered values: D=2.557377049, L=164.4347315  fmt #,##0.00
    E  =VLOOKUP(A17, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E17  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=285, G=1651685.725  fmt #,##0
    H,K  entered values: H=1.17, K=2.139493105  fmt 0.00
    I:J  EMPTY (no value, no formula)
[18] A="IND-Himachal Pradesh" | B="South Asia"
    D,L  entered values: D=2.557377049, L=170.3884194  fmt #,##0.00
    E  =VLOOKUP(A18, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E18  fmt [$$]#,##0
        values: E=570.452459
    F:G  entered values: F=284, G=154260.5546  fmt #,##0
    H,K  entered values: H=0.49, K=2.216957727  fmt 0.00
    I:J  EMPTY (no value, no formula)
[19] A="PAK-Azad Kashmir" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=154.0931849  fmt #,##0.00
    E  =VLOOKUP(A19, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E19  fmt [$$]#,##0
        values: E=367.7665574
    F:G  entered values: F=60, G=81489.25154  fmt #,##0
    H,K  entered values: H=2.41, K=1.668285064  fmt 0.00
    I:J  EMPTY (no value, no formula)
[20] A="PAK-Islamabad" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=150.973355  fmt #,##0.00
    E  =VLOOKUP(A20, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E20  fmt [$$]#,##0
        values: E=367.7665574
    F:G  entered values: F=29, G=35876.79482  fmt #,##0
    H,K  entered values: H=2.8, K=1.634508323  fmt 0.00
    I:J  EMPTY (no value, no formula)
[21] A="PAK-Balochistan" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=147.837473  fmt #,##0.00
    E  =VLOOKUP(A21, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E21  fmt [$$]#,##0
        values: E=367.7665574
    F:G  entered values: F=10, G=171505.7376  fmt #,##0
    H,K  entered values: H=3.2, K=1.600557794  fmt 0.00
    I:J  EMPTY (no value, no formula)
[22] A="PAK-Khyber-Pakhtunkhwa" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=154.3357541  fmt #,##0.00
    E  =VLOOKUP(A22, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E22  fmt [$$]#,##0
        values: E=367.7665574
    F:G  entered values: F=858, G=761460.9956  fmt #,##0
    H,K  entered values: H=2.38, K=1.670911231  fmt 0.00
    I:J  EMPTY (no value, no formula)
[23] A="PAK-Punjab" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=153.1266127  fmt #,##0.00
    E  =VLOOKUP(A23, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E23  fmt [$$]#,##0
        values: E=367.7665574
    F:G  entered values: F=10790, G=2105530.318  fmt #,##0
    H,K  entered values: H=2.53, K=1.657820499  fmt 0.00
    I:J  EMPTY (no value, no formula)
[24] A="PAK-Sindh" | B="South Asia"
    D,L  entered values: D=0.8196721311, L=152.8057351  fmt #,##0.00
    E  =VLOOKUP(A24, 'Data Engineer costs'!$A$4:$G$23, 7, FALSE)   <- as written in E24  fmt [$$]#,##0
        values: E=367.7665574
    F:G  entered values: F=843, G=1220961.936  fmt #,##0
    H,K  entered values: H=2.57, K=1.654346529  fmt 0.00
    I:J  EMPTY (no value, no formula)
[28] J="min"
    K:L  =MIN(K6:K24)   <- as written in K28  fmt 0.00
        values: K=1.600557794, L=147.837473
[29] J="max"
    K:L  =MAX(K5:K24)   <- as written in K29  fmt #,##0.00
        values: K=2.274452294, L=174.8072716
[30] J="ave"
    K:L  =AVERAGE(K6:K24)   <- as written in K30  fmt 0.00
        values: K=1.974890834, L=163.6386711
```
