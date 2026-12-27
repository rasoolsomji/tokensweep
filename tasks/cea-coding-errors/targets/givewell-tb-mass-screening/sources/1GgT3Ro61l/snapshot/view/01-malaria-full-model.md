# Malaria full model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Against Malaria Foundation (AMF) geographies" | J="Malaria Consortium (MC) geographies"
[2] C="DRC" | D="Guinea" | E="Togo" | F="Uganda" | G="Nigeria (PMI states)" | H="Nigeria (Global Fund states)" | I="Chad" | J="Burkina Faso" | K="Nigeria" | L="Togo" | M="Chad" | N="FCT, Nigeria" | O="Oyo, Nigeria" | P="Mozambique" | Q="AMF mean" | R="MC mean"
[3] B="Cost of malaria illness averted"
[4] B="Cost incurred by households"
[5] B="Annual household cost of malaria illness, per person in general population (2022 USD)" [note]
    C:P  ='Cost estimates from IHME'!C15   <- as written in C5  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=3.20016, D=3.9872, E=2.84568, F=4.55168, G=4.37344, H=4.37344, I=1.2672, J=7.05376, K=4.37344, L=2.84568, M=1.2672, N=4.37344, O=4.37344, P=1.2384
    Q  =AVERAGE(C5:I5)   <- as written in Q5  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=3.514114286
    R  =average(J5:P5)   <- as written in R5  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=3.64648
[6] B="DALYs rate attributable to malaria in the general population, IHME 2019"
    C,M  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Democratic Republic of the Congo",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in C6  (pattern 1 of 10 in this row)  fmt #,##0
        values: C=5485.589, M=5485.589
    D  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Guinea",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in D6  (pattern 2 of 10 in this row)  fmt #,##0
        values: D=7017.713
    E,L  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Togo",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in E6  (pattern 3 of 10 in this row)  fmt #,##0
        values: E=4283.32, L=4283.32
    F  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Uganda",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in F6  (pattern 4 of 10 in this row)  fmt #,##0
        values: F=4641.883
    G:H,K,N:O  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Nigeria",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in G6  (pattern 5 of 10 in this row)  fmt #,##0
        values: G=6027.553, H=6027.553, K=6027.553, N=6027.553, O=6027.553
    I  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Chad",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in I6  (pattern 6 of 10 in this row)  fmt #,##0
        values: I=3258.957
    J  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Burkina Faso",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in J6  (pattern 7 of 10 in this row)  fmt #,##0
        values: J=8483.706
    P  =INDEX('IHME malaria burden data'!$C12:$K19,MATCH("Mozambique",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in P6  (pattern 8 of 10 in this row)  fmt #,##0
        values: P=4812.162
    Q  =AVERAGE(C6:I6)   <- as written in Q6  (pattern 9 of 10 in this row)  fmt #,##0
        values: Q=5248.938286
    R  =average(J6:P6)   <- as written in R6  (pattern 10 of 10 in this row)  fmt #,##0
        values: R=5878.205143
[7] B="DALYs rate attributable to malaria in children under 5, IHME 2019"
    C  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Democratic Republic of the Congo",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in C7  (pattern 1 of 16 in this row)  fmt #,##0
        values: C=28696.43
    D  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Guinea",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in D7  (pattern 2 of 16 in this row)  fmt #,##0
        values: D=33804.3
    E  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Togo",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in E7  (pattern 3 of 16 in this row)  fmt #,##0
        values: E=15261.27
    F  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Uganda",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in F7  (pattern 4 of 16 in this row)  fmt #,##0
        values: F=21877.12
    G  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Nigeria",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in G7  (pattern 5 of 16 in this row)  fmt #,##0
        values: G=25206.53
    H  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Nigeria",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in H7  (pattern 6 of 16 in this row)  fmt #,##0
        values: H=25206.53
    I  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Chad",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in I7  (pattern 7 of 16 in this row)  fmt #,##0
        values: I=12008.83
    J  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Burkina Faso",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in J7  (pattern 8 of 16 in this row)  fmt #,##0
        values: J=35938.63
    K  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Nigeria",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in K7  (pattern 9 of 16 in this row)  fmt #,##0
        values: K=25206.53
    L  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Togo",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in L7  (pattern 10 of 16 in this row)  fmt #,##0
        values: L=15261.27
    M  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Chad",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in M7  (pattern 11 of 16 in this row)  fmt #,##0
        values: M=12008.83
    N  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Nigeria",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in N7  (pattern 12 of 16 in this row)  fmt #,##0
        values: N=25206.53
    O  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Nigeria",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in O7  (pattern 13 of 16 in this row)  fmt #,##0
        values: O=25206.53
    P  =INDEX('IHME malaria burden data'!C4:K11,MATCH("Mozambique",'IHME malaria burden data'!$B4:$B19,0),MATCH("val",'IHME malaria burden data'!$C3:$K3,0))   <- as written in P7  (pattern 14 of 16 in this row)  fmt #,##0
        values: P=15866.4
    Q  =AVERAGE(C7:I7)   <- as written in Q7  (pattern 15 of 16 in this row)  fmt #,##0
        values: Q=23151.57286
    R  =average(J7:P7)   <- as written in R7  (pattern 16 of 16 in this row)  fmt #,##0
        values: R=22099.24571
[8] B="Cost adjustment for under-5 population (MC geographies only)" [note]
    C:I  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1  fmt 0.0
    J:P  =J7/J6   <- as written in J8  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: J=4.236194654, K=4.181884423, L=3.562953503, M=2.189159633, N=4.181884423, O=4.181884423, P=3.297145857
    Q  =AVERAGE(C8:I8)   <- as written in Q8  (pattern 2 of 3 in this row)  fmt 0.0
        values: Q=1
    R  =average(J8:P8)   <- as written in R8  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: R=3.690158131
[9] B="Annual household cost of malaria illness, per person covered by intervention (2022 USD)"
    C:P  =C5*C8   <- as written in C9  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=3.20016, D=3.9872, E=2.84568, F=4.55168, G=4.37344, H=4.37344, I=1.2672, J=29.8811004, K=18.28922061, L=10.13902553, M=2.774103086, N=18.28922061, O=18.28922061, P=4.083185429
    Q  =AVERAGE(C9:I9)   <- as written in Q9  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=3.514114286
    R  =average(J9:P9)   <- as written in R9  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=14.5350109
[10] B="Reduction in malaria illness due to intervention" [note]
    C:P  entered values: C=0.34, D=0.24, E=0.24, F=0.31, G=0.31, H=0.31, I=0.26, J=0.79, K=0.79, L=0.79, M=0.79, N=0.79, O=0.79, P=0.53  fmt 0%
    Q  =AVERAGE(C10:I10)   <- as written in Q10  (pattern 1 of 2 in this row)  fmt 0%
        values: Q=0.2871428571
    R  =average(J10:P10)   <- as written in R10  (pattern 2 of 2 in this row)  fmt 0%
        values: R=0.7528571429
[11] B="Total units of value from mortality reduction among treated population (MC only)" [note] | C:I="N/A" | Q="N/A"
    J:P  entered values: J=6575, K=4010, L=2625, M=1738, N=1694, O=3924, P=1844  fmt #,##0
    R  =average(J11:P11)   <- as written in R11  fmt #,##0
        values: R=3201.428571
[12] B="Total units of value from mortality reduction among untreated population (MC only)" [note] | C:I="N/A" | Q="N/A"
    J:P  entered values: J=434, K=255, L=490, M=113, N=171, O=395, P=257
    R  =average(J12:P12)   <- as written in R12  fmt 0
        values: R=302.1428571
[13] B="Mutiplier for malaria reduction in untreated population (MC only)"
    C:I  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1
    J:P  =(J11+J12)/J11   <- as written in J13  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: J=1.066007605, K=1.063591022, L=1.186666667, M=1.065017261, N=1.10094451, O=1.100662589, P=1.139370933
    Q  =AVERAGE(C13:I13)   <- as written in Q13  (pattern 2 of 3 in this row)  fmt 0.00
        values: Q=1
    R  =average(J13:P13)   <- as written in R13  (pattern 3 of 3 in this row)  fmt 0.00
        values: R=1.103180084
[14] B="Adjustment for share of deaths occurring during high-transmission season (MC only)" [note]
    C:I  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1
    J:P  entered values: J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7  fmt #,##0.00
    Q  =AVERAGE(C14:I14)   <- as written in Q14  (pattern 1 of 2 in this row)  fmt 0.00
        values: Q=1
    R  =average(J14:P14)   <- as written in R14  (pattern 2 of 2 in this row)  fmt 0.00
        values: R=0.7
[15] B="Annual reduction in malaria illness due to intervention (MC only)" [note]
    C:P  =C10*C13*C14   <- as written in C15  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.34, D=0.24, E=0.24, F=0.31, G=0.31, H=0.31, I=0.26, J=0.5895022053, K=0.5881658354, L=0.6562266667, M=0.5889545455, N=0.608822314, O=0.6086664118, P=0.4227066161
    Q  =AVERAGE(C15:I15)   <- as written in Q15  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=0.2871428571
    R  =average(J15:P15)   <- as written in R15  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.5804349421
[16] B="Annual household cost of malaria illness averted, per person covered by intervention (2022 USD)"
    C:P  =C9*C15   <- as written in C16  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.0880544, D=0.956928, E=0.6829632, F=1.4110208, G=1.3557664, H=1.3557664, I=0.329472, J=17.61497458, K=10.75709472, L=6.653498924, M=1.633820622, N=11.13488561, O=11.13203428, P=1.725989495
    Q  =AVERAGE(C16:I16)   <- as written in Q16  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.025710171
    R  =average(J16:P16)   <- as written in R16  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=8.664614035
[18] B="Cost incurred by the medical system"
[19] B="Annual medical system cost of malaria illness, per person in general population (2022 USD)"
    C:P  ='Cost estimates from IHME'!C16   <- as written in C19  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.7471552, D=2.870784, E=3.9744096, F=3.7431296, G=2.6506368, H=2.6506368, I=1.661184, J=3.2777472, K=2.6506368, L=3.9744096, M=1.661184, N=2.6506368, O=2.6506368, P=4.469248
    Q  =AVERAGE(C19:I19)   <- as written in Q19  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=2.756848
    R  =average(J19:P19)   <- as written in R19  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=3.0477856
[20] B="Cost adjustment for under-5 population (MC only)" [note]
    C:P  =C8   <- as written in C20  (pattern 1 of 3 in this row)  fmt 0.0
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=4.236194654, K=4.181884423, L=3.562953503, M=2.189159633, N=4.181884423, O=4.181884423, P=3.297145857
    Q  =AVERAGE(C20:I20)   <- as written in Q20  (pattern 2 of 3 in this row)  fmt 0.0
        values: Q=1
    R  =average(J20:P20)   <- as written in R20  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: R=3.690158131
[21] B="Annual medical system cost of malaria illness, per person covered by intervention (2022 USD)"
    C:P  =C19*C20   <- as written in C21  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.7471552, D=2.870784, E=3.9744096, F=3.7431296, G=2.6506368, H=2.6506368, I=1.661184, J=13.88517516, K=11.08465675, L=14.16063661, M=3.636596955, N=11.08465675, O=11.08465675, P=14.73576253
    Q  =AVERAGE(C21:I21)   <- as written in Q21  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=2.756848
    R  =average(J21:P21)   <- as written in R21  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=11.3817345
[22] B="Annual reduction in malaria illness due to intervention (MC only)" [note]
    C:P  =C15   <- as written in C22  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.34, D=0.24, E=0.24, F=0.31, G=0.31, H=0.31, I=0.26, J=0.5895022053, K=0.5881658354, L=0.6562266667, M=0.5889545455, N=0.608822314, O=0.6086664118, P=0.4227066161
    Q  =AVERAGE(C22:I22)   <- as written in Q22  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=0.2871428571
    R  =average(J22:P22)   <- as written in R22  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.5804349421
[23] B="Annual medical system cost of malaria illness averted, per person covered (2022 USD)"
    C:P  =C21*C22   <- as written in C23  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.594032768, D=0.68898816, E=0.953858304, F=1.160370176, G=0.821697408, H=0.821697408, I=0.43190784, J=8.185341381, K=6.519616395, L=9.292587359, M=2.141790307, N=6.74858637, O=6.746858247, P=6.228904312
    Q  =AVERAGE(C23:I23)   <- as written in Q23  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=0.781793152
    R  =average(J23:P23)   <- as written in R23  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=6.55195491
[25] B="Benefit of costs averted"
[26] B="Household costs averted"
[27] B="Annual household cost of malaria illness averted, per person covered by intervention (2022 USD)"
    C:P  =C16   <- as written in C27  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.0880544, D=0.956928, E=0.6829632, F=1.4110208, G=1.3557664, H=1.3557664, I=0.329472, J=17.61497458, K=10.75709472, L=6.653498924, M=1.633820622, N=11.13488561, O=11.13203428, P=1.725989495
    Q  =AVERAGE(C27:I27)   <- as written in Q27  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.025710171
    R  =average(J27:P27)   <- as written in R27  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=8.664614035
[28] B="Multiplier for non-malarial illness averted due to intervention" [note]
    C:P  entered values: C=1.5, D=1.5, E=1.5, F=1.5, G=1.5, H=1.5, I=1.5, J=1.5, K=1.5, L=1.5, M=1.5, N=1.5, O=1.5, P=1.5  fmt #,##0.0
    Q  =AVERAGE(C28:I28)   <- as written in Q28  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: Q=1.5
    R  =average(J28:P28)   <- as written in R28  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: R=1.5
[29] B="Total annual household cost of illness averted, per person covered (2022 USD)"
    C:P  =C27*C28   <- as written in C29  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.6320816, D=1.435392, E=1.0244448, F=2.1165312, G=2.0336496, H=2.0336496, I=0.494208, J=26.42246187, K=16.13564208, L=9.980248386, M=2.450730934, N=16.70232842, O=16.69805143, P=2.588984243
    Q  =AVERAGE(C29:I29)   <- as written in Q29  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.538565257
    R  =average(J29:P29)   <- as written in R29  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=12.99692105
[30] B="Internal validity adjustment for costs of illness averted" [note]
    C:P  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt 0.0
    Q  =AVERAGE(C30:I30)   <- as written in Q30  (pattern 1 of 2 in this row)  fmt 0.0
        values: Q=1
    R  =average(J30:P30)   <- as written in R30  (pattern 2 of 2 in this row)  fmt 0.0
        values: R=1
[31] B="External validity adjustment for costs of illness averted" [note]
    C:R  entered values: C=1.1, D=1.1, E=1.1, F=1.1, G=1.1, H=1.1, I=1.1, J=1.1, K=1.1, L=1.1, M=1.1, N=1.1, O=1.1, P=1.1, Q=1.1, R=1.1  fmt 0.0
[32] B="Adjusted total annual household cost of illness averted, per person covered (2022 USD)"
    C:P  =C29*C30*C31   <- as written in C32  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.79528976, D=1.5789312, E=1.12688928, F=2.32818432, G=2.23701456, H=2.23701456, I=0.5436288, J=29.06470806, K=17.74920629, L=10.97827322, M=2.695804027, N=18.37256126, O=18.36785657, P=2.847882667
    Q  =AVERAGE(C32:I32)   <- as written in Q32  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.692421783
    R  =average(J32:P32)   <- as written in R32  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=14.29661316
[33] B="Annual per capita income, national median (2017 USD)" [note]
    C  =1.46*365   <- as written in C33  (pattern 1 of 10 in this row)  fmt "$"#,##0
        values: C=532.9
    D  =3.8*365   <- as written in D33  (pattern 2 of 10 in this row)  fmt "$"#,##0
        values: D=1387
    E,L  =3.21*365   <- as written in E33  (pattern 3 of 10 in this row)  fmt "$"#,##0
        values: E=1171.65, L=1171.65
    F  =2.47*365   <- as written in F33  (pattern 4 of 10 in this row)  fmt "$"#,##0
        values: F=901.55
    G:H,K,N:O  =2.95*365   <- as written in G33  (pattern 5 of 10 in this row)  fmt "$"#,##0
        values: G=1076.75, H=1076.75, K=1076.75, N=1076.75, O=1076.75
    I,M  =2.88*365   <- as written in I33  (pattern 6 of 10 in this row)  fmt "$"#,##0
        values: I=1051.2, M=1051.2
    J  =3*365   <- as written in J33  (pattern 7 of 10 in this row)  fmt "$"#,##0
        values: J=1095
    P  =1.6*365   <- as written in P33  (pattern 8 of 10 in this row)  fmt "$"#,##0
        values: P=584
    Q  =AVERAGE(C33:I33)   <- as written in Q33  (pattern 9 of 10 in this row)  fmt "$"#,##0
        values: Q=1028.257143
    R  =average(J33:P33)   <- as written in R33  (pattern 10 of 10 in this row)  fmt "$"#,##0
        values: R=1018.871429
[34] B="Inflation adjustment" [note]
    C:P  entered values: C=1.16, D=1.16, E=1.16, F=1.16, G=1.16, H=1.16, I=1.16, J=1.16, K=1.16, L=1.16, M=1.16, N=1.16, O=1.16, P=1.16  fmt #,##0.00
    Q  =AVERAGE(C34:I34)   <- as written in Q34  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: Q=1.16
    R  =average(J34:P34)   <- as written in R34  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: R=1.16
[35] B="Annual per capita income, national median (2022 USD)"
    C:P  =C33*C34   <- as written in C35  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=618.164, D=1608.92, E=1359.114, F=1045.798, G=1249.03, H=1249.03, I=1219.392, J=1270.2, K=1249.03, L=1359.114, M=1219.392, N=1249.03, O=1249.03, P=677.44
    Q  =AVERAGE(C35:I35)   <- as written in Q35  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: Q=1192.778286
    R  =average(J35:P35)   <- as written in R35  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: R=1181.890857
[36] B="Multiplier for household size (MC only)" [note]
    C:P  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=4.7, K=4.7, L=4.7, M=4.7, N=4.7, O=4.7, P=4.7  fmt #,##0.0
    Q  =AVERAGE(C36:I36)   <- as written in Q36  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: Q=1
    R  =average(J36:P36)   <- as written in R36  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: R=4.7
[37] B="Annual per capita consumption, adjusted for household size"
    C:P  =C35*C36   <- as written in C37  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=618.164, D=1608.92, E=1359.114, F=1045.798, G=1249.03, H=1249.03, I=1219.392, J=5969.94, K=5870.441, L=6387.8358, M=5731.1424, N=5870.441, O=5870.441, P=3183.968
    Q  =AVERAGE(C37:I37)   <- as written in Q37  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1192.778286
    R  =average(J37:P37)   <- as written in R37  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=5554.887029
[38] B="Per capita increase in ln(consumption) resulting from intervention"
    C:P  =ln(C37+C32)-ln(C37)   <- as written in C38  (pattern 1 of 3 in this row)  fmt 0.0000
        values: C=0.002900019785, D=0.0009808796931, E=0.0008287916733, F=0.002223753178, G=0.001789399534, H=0.001789399534, I=0.000445720208, J=0.004856696376, K=0.003018926175, L=0.00171714656, M=0.0004702675337, N=0.003124785864, O=0.003123986943, P=0.0008940447234
    Q  =AVERAGE(C38:I38)   <- as written in Q38  (pattern 2 of 3 in this row)  fmt 0.0000
        values: Q=0.001565423372
    R  =average(J38:P38)   <- as written in R38  (pattern 3 of 3 in this row)  fmt 0.0000
        values: R=0.002457979168
[39] B="Units of value assigned to doubling consumption for one person for one year" [note]
    C:P  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt 0.0
    Q  =AVERAGE(C39:I39)   <- as written in Q39  (pattern 1 of 2 in this row)  fmt 0.0
        values: Q=1
    R  =average(J39:P39)   <- as written in R39  (pattern 2 of 2 in this row)  fmt 0.0
        values: R=1
[40] B="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    C:P  =C39/ln(2)   <- as written in C40  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
    Q  =AVERAGE(C40:I40)   <- as written in Q40  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: Q=1.442695041
    R  =average(J40:P40)   <- as written in R40  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: R=1.442695041
[41] B="Units of value from costs of illness averted per person, per year"
    C:P  =C38*C40   <- as written in C41  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: C=0.004183844162, D=0.001415110269, E=0.001195693637, F=0.003208197682, G=0.002581557834, H=0.002581557834, I=0.0006430383337, J=0.007006731776, K=0.004355389822, L=0.002477318827, M=0.0006784526388, N=0.00450811307, O=0.004506960471, P=0.001289833889
    Q  =AVERAGE(C41:I41)   <- as written in Q41  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: Q=0.002258428536
    R  =average(J41:P41)   <- as written in R41  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: R=0.003546114356
[42] B="Beneficiaries per $100,000 donation" [note]
    C:P  entered values: C=70933, D=76501, E=75035, F=67481, G=66468, H=66468, I=76501, J=17632, K=14899, L=16925, M=13969, N=12680, O=12680, P=13969  fmt #,##0
    Q  =AVERAGE(C42:I42)   <- as written in Q42  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=71341
    R  =average(J42:P42)   <- as written in R42  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=14679.14286
[43] B="Coverage-years per beneficiary" [note]
    C:P  entered values: C=1.74, D=2.11, E=2.11, F=2.11, G=2.11, H=2.11, I=2.11, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt #,##0.0
    Q  =AVERAGE(C43:I43)   <- as written in Q43  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: Q=2.057142857
    R  =average(J43:P43)   <- as written in R43  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: R=1
[44] B="Total coverage-years per $100,000 donation"
    C:P  =C42*C43   <- as written in C44  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=123423.42, D=161417.11, E=158323.85, F=142384.91, G=140247.48, H=140247.48, I=161417.11, J=17632, K=14899, L=16925, M=13969, N=12680, O=12680, P=13969
    Q  =AVERAGE(C44:I44)   <- as written in Q44  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=146780.1943
    R  =average(J44:P44)   <- as written in R44  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=14679.14286
[45] B="Units of value from household costs averted, per $100,000 donation"
    C:P  =C41*C36*C44   <- as written in C45  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=516.3843552, D=228.4230099, E=189.30682, F=456.7989382, G=362.0569808, H=362.0569808, I=103.7973894, J=580.650665, K=304.9874789, L=197.0645194, M=44.54333309, N=268.6655065, O=268.5968162, P=84.68314108
    Q  =AVERAGE(C45:I45)   <- as written in Q45  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=316.9749249
    R  =average(J45:P45)   <- as written in R45  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=249.8844943
[47] B="Medical system costs averted"
[48] B="Annual medical system cost of malaria illness averted, per person covered (2022 USD)"
    C:P  =C23   <- as written in C48  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.594032768, D=0.68898816, E=0.953858304, F=1.160370176, G=0.821697408, H=0.821697408, I=0.43190784, J=8.185341381, K=6.519616395, L=9.292587359, M=2.141790307, N=6.74858637, O=6.746858247, P=6.228904312
    Q  =AVERAGE(C48:I48)   <- as written in Q48  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=0.781793152
    R  =average(J48:P48)   <- as written in R48  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=6.55195491
[49] B="Multiplier for non-malarial illness averted due to intervention" [note]
    C:P  entered values: C=1.5, D=1.5, E=1.5, F=1.5, G=1.5, H=1.5, I=1.5, J=1.5, K=1.5, L=1.5, M=1.5, N=1.5, O=1.5, P=1.5  fmt #,##0.0
    Q  =AVERAGE(C49:I49)   <- as written in Q49  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: Q=1.5
    R  =average(J49:P49)   <- as written in R49  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: R=1.5
[50] B="Total annual medical system cost of malaria illness averted, per person covered (2022 USD)"
    C:P  =C48*C49   <- as written in C50  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.891049152, D=1.03348224, E=1.430787456, F=1.740555264, G=1.232546112, H=1.232546112, I=0.64786176, J=12.27801207, K=9.779424592, L=13.93888104, M=3.21268546, N=10.12287956, O=10.12028737, P=9.343356468
    Q  =AVERAGE(C50:I50)   <- as written in Q50  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: Q=1.172689728
    R  =average(J50:P50)   <- as written in R50  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: R=9.827932365
[51] B="Internal validity adjustment for medical costs averted" [note]
    C:P  entered values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1  fmt 0.0
    Q  =AVERAGE(C51:I51)   <- as written in Q51  (pattern 1 of 2 in this row)  fmt 0.0
        values: Q=1
    R  =average(J51:P51)   <- as written in R51  (pattern 2 of 2 in this row)  fmt 0.0
        values: R=1
[52] B="External validity adjustment for medical costs averted" [note]
    C:P  entered values: C=1.1, D=1.1, E=1.1, F=1.1, G=1.1, H=1.1, I=1.1, J=1.1, K=1.1, L=1.1, M=1.1, N=1.1, O=1.1, P=1.1  fmt 0.0
    Q  =AVERAGE(C52:I52)   <- as written in Q52  (pattern 1 of 2 in this row)  fmt 0.0
        values: Q=1.1
    R  =average(J52:P52)   <- as written in R52  (pattern 2 of 2 in this row)  fmt 0.0
        values: R=1.1
[53] B="Units of value per government health dollar spent" [note]
    C:P  entered values: C=0.0056, D=0.0056, E=0.0056, F=0.0056, G=0.0056, H=0.0056, I=0.0056, J=0.0056, K=0.0056, L=0.0056, M=0.0056, N=0.0056, O=0.0056, P=0.0056  fmt #,##0.0000
    Q  =AVERAGE(C53:I53)   <- as written in Q53  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: Q=0.0056
    R  =average(J53:P53)   <- as written in R53  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: R=0.0056
[54] B="Units of value from reduced government health spending, per $100,000 donation"
    C:P  =C51*C52*C50*C53*C44   <- as written in C54  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=677.4542158, D=1027.621773, E=1395.411116, F=1526.625436, G=1064.826755, H=1064.826755, I=644.1879935, J=1333.553198, K=897.5344655, L=1453.239859, M=276.4484997, N=790.6859746, O=790.4835022, P=803.9868545
    Q:R  =Q51*Q52*Q50*Q53*Q42   <- as written in Q54  (pattern 2 of 2 in this row)  fmt #,##0
        values: Q=515.3508846, R=888.6762388
[56] B="Results"
[57] B="Total units of value from costs averted, per $100,000 donation"
    C:P  =C45+C54   <- as written in C57  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=1193.838571, D=1256.044783, E=1584.717936, F=1983.424375, G=1426.883736, H=1426.883736, I=747.985383, J=1914.203863, K=1202.521944, L=1650.304379, M=320.9918327, N=1059.351481, O=1059.080318, P=888.6699956
    Q  =AVERAGE(C57:I57)   <- as written in Q57  (pattern 2 of 3 in this row)  fmt #,##0
        values: Q=1374.254074
    R  =average(J57:P57)   <- as written in R57  (pattern 3 of 3 in this row)  fmt #,##0
        values: R=1156.446259
[58] B="Total units of value from other benefits, per $100,000 donation" [note]
    C:P  entered values: C=9988, D=11130, E=6647, F=10986, G=9407, H=8494, I=4047, J=9200, K=5724, L=5020, M=2323, N=2515, O=6038, P=2912  fmt #,##0
    Q  =AVERAGE(C58:I58)   <- as written in Q58  (pattern 1 of 2 in this row)  fmt #,##0
        values: Q=8671.285714
    R  =average(J58:P58)   <- as written in R58  (pattern 2 of 2 in this row)  fmt #,##0
        values: R=4818.857143
[59] B="Percentage of total benefits coming from costs averted"
    C:P  =C57/(C57+C58)   <- as written in C59  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1067658564, D=0.1014080609, E=0.1925136343, F=0.1529307946, G=0.1317056533, H=0.1438262733, I=0.1559932561, J=0.1722304078, K=0.1736112228, L=0.2474106555, M=0.1214042452, N=0.2963758564, O=0.1492276078, P=0.2338192994
    Q  =AVERAGE(C59:I59)   <- as written in Q59  (pattern 2 of 3 in this row)  fmt 0%
        values: Q=0.1407347898
    R  =average(J59:P59)   <- as written in R59  (pattern 3 of 3 in this row)  fmt 0%
        values: R=0.199154185
[61] B="Average percentage of total benefits coming from costs averted, AMF"
    C  =AVERAGE(C59:I59)   <- as written in C61  fmt 0%
        values: C=0.1407347898
[62] B="Average percentage of total benefits coming from costs averted, MC"
    C  =AVERAGE(J59:P59)   <- as written in C62  fmt 0%
        values: C=0.199154185
```
