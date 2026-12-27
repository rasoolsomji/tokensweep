# Deworming - DtW

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Deworm the World" | C="Overall" | D="Bihar" [note] | E="Rajasthan" [note] | F="Madhya Pradesh" [note] | G="Kenya" | H="Uttar Pradesh" [note] | I="Chhattisgarh" [note] | J="Pakistan" | K="Haryana" | L="Karnataka" | M="Uttarakhand" | N="Lagos" [note] | O="Oyo" [note] | P="Ogun" [note] | Q="Cross River" [note] | R="Rivers" [note]
    B  ="Active"   <- as written in B1
        values: B=Active
[2] A=""Active" column pulls data from:" [note]
[3]
    A  =Results!C9   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Long-term income effects from deworming"
[7] A="Treatment effect of deworming on ln(income) in the Miguel and Kremer 2004 study population" [note]
    B  =index(A7:R7,,match($A$3,$A$1:$R$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.109
    C  entered values: C=0.109  fmt #,##0.000
    D:R  =$C7   <- as written in D7  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: D=0.109, E=0.109, F=0.109, G=0.109, H=0.109, I=0.109, J=0.109, K=0.109, L=0.109, M=0.109, N=0.109, O=0.109, P=0.109, Q=0.109, R=0.109
[8] A="Coverage in the treatment group (Miguel and Kremer)" [note]
    B  =index(A8:R8,,match($A$3,$A$1:$R$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.75
    C  entered values: C=0.75  fmt 0%
    D:R  =$C8   <- as written in D8  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75
[9] A="Coverage in the control group (Miguel and Kremer)" [note]
    B  =index(A9:R9,,match($A$3,$A$1:$R$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:R  =$C9   <- as written in D9  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05
[10] A="Estimated treatment effect on the treated" [note]
    B  =index(A10:R10,,match($A$3,$A$1:$R$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.1569361457
    C:R  =C7/((C8-C9)-C9*C7)   <- as written in C10  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.1569361457, D=0.1569361457, E=0.1569361457, F=0.1569361457, G=0.1569361457, H=0.1569361457, I=0.1569361457, J=0.1569361457, K=0.1569361457, L=0.1569361457, M=0.1569361457, N=0.1569361457, O=0.1569361457, P=0.1569361457, Q=0.1569361457, R=0.1569361457
[11] A="Replicability adjustment for deworming"
    B  =index(A11:R11,,match($A$3,$A$1:$R$1,0))   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.13
    C  =index('User inputs'!$A$1:$ZZ$17,match($A11,'User inputs'!$A$1:$A$17,0),match(B$1,'User inputs'!$A$1:$ZZ$1,0))   <- as written in C11  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.13
    D:R  =$C11   <- as written in D11  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.13, E=0.13, F=0.13, G=0.13, H=0.13, I=0.13, J=0.13, K=0.13, L=0.13, M=0.13, N=0.13, O=0.13, P=0.13, Q=0.13, R=0.13
[12] A="Adjustment for El Niño"
    B  =index(A12:R12,,match($A$3,$A$1:$R$1,0))   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.65
    C  entered values: C=0.65  fmt 0%
    D:M  =$C12   <- as written in D12  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.65, E=0.65, F=0.65, G=0.65, H=0.65, I=0.65, J=0.65, K=0.65, L=0.65, M=0.65
    N:R  =$C$18   <- as written in N12  (pattern 3 of 3 in this row)  fmt 0%
        values: N=8, O=8, P=8, Q=8, R=8
[13] A="Adjustment for years of treatment in Miguel and Kremer vs. years of treatment in charities' programs"
    B  =index(A13:R13,,match($A$3,$A$1:$R$1,0))   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.9
    C  entered values: C=0.9  fmt 0%
    D:M  =$C13   <- as written in D13  (pattern 2 of 3 in this row)  fmt 0%
        values: D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9
    N:R  =$C$19   <- as written in N13  (pattern 3 of 3 in this row)  fmt 0%
        values: N=0.003619974273, O=0.003619974273, P=0.003619974273, Q=0.003619974273, R=0.003619974273
[14] A="Additional years of treatment assigned to the treatment group from Miguel and Kremer" [note]
    B  =index(A14:R14,,match($A$3,$A$1:$R$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.41
    C  entered values: C=2.41  fmt #,##0.00
    D:R  =$C14   <- as written in D14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=2.41, E=2.41, F=2.41, G=2.41, H=2.41, I=2.41, J=2.41, K=2.41, L=2.41, M=2.41, N=2.41, O=2.41, P=2.41, Q=2.41, R=2.41
[15] A="Estimated annual treatment effect on the treated after adjustments"
    B  =index(A15:R15,,match($A$3,$A$1:$R$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.004952279619
    C:M  =C10*C11/C14*C12*C13   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.004952279619, D=0.004952279619, E=0.004952279619, F=0.004952279619, G=0.004952279619, H=0.004952279619, I=0.004952279619, J=0.004952279619, K=0.004952279619, L=0.004952279619, M=0.004952279619
    N:R  =N10*N11/N14   <- as written in N15  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: N=0.008465435246, O=0.008465435246, P=0.008465435246, Q=0.008465435246, R=0.008465435246
[17] A="Discount rate"
    B  =index(A17:R17,,match($A$3,$A$1:$R$1,0))   <- as written in B17  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.03995
    C  =index('User inputs'!$A$1:$ZZ$17,match($A17,'User inputs'!$A$1:$A$17,0),match(B$1,'User inputs'!$A$1:$ZZ$1,0))   <- as written in C17  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.03995
    D:R  =$C17   <- as written in D17  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.03995, E=0.03995, F=0.03995, G=0.03995, H=0.03995, I=0.03995, J=0.03995, K=0.03995, L=0.03995, M=0.03995, N=0.03995, O=0.03995, P=0.03995, Q=0.03995, R=0.03995
[18] A="Average number of years between deworming and the beginning of long-term benefits" [note]
    B  =index(A18:R18,,match($A$3,$A$1:$R$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=8
    C  entered values: C=8  fmt #,##0
    D:R  =$C18   <- as written in D18  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=8, E=8, F=8, G=8, H=8, I=8, J=8, K=8, L=8, M=8, N=8, O=8, P=8, Q=8, R=8
[19] A="Benefit on one year's income (discounted back because of delay between deworming and working for income)" [note]
    B  =index(A19:R19,,match($A$3,$A$1:$R$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=0.003619974273
    C  =C15/(1+C17)^C18   <- as written in C19  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=0.003619974273
    D:R  =$C19   <- as written in D19  (pattern 3 of 3 in this row)  fmt 0.000
        values: D=0.003619974273, E=0.003619974273, F=0.003619974273, G=0.003619974273, H=0.003619974273, I=0.003619974273, J=0.003619974273, K=0.003619974273, L=0.003619974273, M=0.003619974273, N=0.003619974273, O=0.003619974273, P=0.003619974273, Q=0.003619974273, R=0.003619974273
[20] A="Duration of long-term benefits of deworming (in years)" [note]
    B  =index(A20:R20,,match($A$3,$A$1:$R$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=40
    C  entered values: C=40  fmt #,##0
    D:R  =$C20   <- as written in D20  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=40, E=40, F=40, G=40, H=40, I=40, J=40, K=40, L=40, M=40, N=40, O=40, P=40, Q=40, R=40
[22] A="Present value of lifetime benefits from a year of deworming (in terms of increases in ln(income))"
    B  =index(A22:R22,,match($A$3,$A$1:$R$1,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0.000
        values: B=0.07456719666
    C  =pv(C17,C20,-C19,,1)   <- as written in C22  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=0.07456719666
    D:R  =C$22   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0.000
        values: D=0.07456719666, E=0.07456719666, F=0.07456719666, G=0.07456719666, H=0.07456719666, I=0.07456719666, J=0.07456719666, K=0.07456719666, L=0.07456719666, M=0.07456719666, N=0.07456719666, O=0.07456719666, P=0.07456719666, Q=0.07456719666, R=0.07456719666
[24] A="Multiplier for resource sharing within households" [note]
    B  =index(A24:R24,,match($A$3,$A$1:$R$1,0))   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2
    C  entered values: C=2  fmt #,##0
    D:R  =C$24   <- as written in D24  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=2, E=2, F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2, P=2, Q=2, R=2
[26] A="Adjusted long-term benefits per year of deworming per person assigned to treatment in terms of ln(consumption)"
    B  =index(A26:R26,,match($A$3,$A$1:$R$1,0))   <- as written in B26  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C:R  =C24*C22   <- as written in C26  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1491343933, D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933, I=0.1491343933, J=0.1491343933, K=0.1491343933, L=0.1491343933, M=0.1491343933, N=0.1491343933, O=0.1491343933, P=0.1491343933, Q=0.1491343933, R=0.1491343933
[28] A="Funding allocation"
[30] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A30:R30,,match($A$3,$A$1:$R$1,0))   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D30:R30)   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:R  =D40*D42/sumproduct($D$40:$R$40,$D$42:$R$42)   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.222115017, E=0.08424174728, F=0.07240933679, G=0.1759840728, H=0.0756388733, I=0.03581814719, J=0.3337928056, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[32] A="Number of children dewormed per year with hypothetical donation (Deworm the World)"
[34] A="Arbitrary donation size" [note]
    B  =index(A34:R34,,match($A$3,$A$1:$R$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:R  =if($C$34*D30<>0,$C$34*D30,0.01)   <- as written in D34  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=22211.5017, E=8424.174728, F=7240.933679, G=17598.40728, H=7563.88733, I=3581.814719, J=33379.28056, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[35] A="Proportion of deworming going to children — DtW" [note]
    B  =index(A35:R35,,match($A$3,$A$1:$R$1,0))   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:R  =$C$35   <- as written in D35  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[36] A="Worm intensity adjustment — DtW" [note]
    B  =index(A36:R36,,match($A$3,$A$1:$R$1,0))   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1272735484
    C  =sumproduct(ifna(D36:R36,0),D42:R42)   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1272735484
    D:M  entered values: D=0.163, E=0.026, F=0.026, G=0.188, H=0.188, I=0.188, J=0.098, K=0.099, L=0.099, M=0.099  fmt 0.0%
    N:R  entered values: N=0.053, O=0.082, P=0.126, Q=0.084, R=0.072
[37] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B  =index(A37:R37,,match($A$3,$A$1:$R$1,0))   <- as written in B37  (pattern 1 of 3 in this row)  fmt 0.00000
        values: B=0.01898086342
    C  =$C$26*$C$35*C36   <- as written in C37  (pattern 2 of 3 in this row)  fmt 0.00000
        values: C=0.01898086342
    D:R  =D26*D35*D36   <- as written in D37  (pattern 3 of 3 in this row)  fmt 0.00000
        values: D=0.02430890611, E=0.003877494226, F=0.003877494226, G=0.02803726594, H=0.02803726594, I=0.02803726594, J=0.01461517055, K=0.01476430494, L=0.01476430494, M=0.01476430494, N=0.007904122846, O=0.01222902025, P=0.01879093356, Q=0.01252728904, R=0.01073767632
[38] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A38:R38,,match($A$3,$A$1:$R$1,0))   <- as written in B38  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZG$33,match($A38,'Moral weights'!$A$1:$A$33,0),match(B$1,'Moral weights'!$A$1:$ZG1,0))   <- as written in C38  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:R  =$C$38   <- as written in D38  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041
[39] A="Units of value from each year of deworming — DtW"
    B  =index(A39:R39,,match($A$3,$A$1:$R$1,0))   <- as written in B39  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.02738359753
    C  =(C37*$C$38)   <- as written in C39  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.02738359753
    D:R  =(D37*D38)   <- as written in D39  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.0350703383, E=0.005594041691, F=0.005594041691, G=0.04044922454, H=0.04044922454, I=0.04044922454, J=0.02108523407, K=0.02130038952, L=0.02130038952, M=0.02130038952, N=0.01140323883, O=0.01764274687, P=0.02710958666, Q=0.01807305777, R=0.01549119238
[40] A="Cost per person dewormed (per year) — DtW" [note]
    B  =index(A40:R40,,match($A$3,$A$1:$R$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4964078384
    C  =C34/C41   <- as written in C40  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4964078384
    D:R  entered values: D=0.3404432396, E=0.3208828502, F=0.357141634, G=0.6637640193, H=0.3730705459, I=0.4052889042, J=0.9802710804, K=0.3712426796, L=0.3313616913, M=0.3712426796, N=0.9802710804, O=1.033798683, P=2.033265643, Q=1.155073169, R=0.6910139835  fmt "$"#,##0.00
[41] A="Total number of children dewormed (per year) with hypothetical donation ($100,000) — DtW"
    B  =index(A41:R41,,match($A$3,$A$1:$R$1,0))   <- as written in B41  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=201447.2622
    C  =sum(D41:M41)   <- as written in C41  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=201447.2622
    D:R  =D34/D40   <- as written in D41  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=65242.89255, E=26253.11613, F=20274.68374, G=26513.04797, H=20274.68374, I=8837.682656, J=34051.07141, K=0.02693655808, L=0.03017850362, M=0.02693655808, N=0.01020125984, O=0.009673063204, P=0.004918196516, Q=0.008657460212, R=0.01447148717
[42] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A42:R42,,match($A$3,$A$1:$R$1,0))   <- as written in B42  (pattern 1 of 8 in this row)  fmt 0%
        values: B=1
    C  =sum(D42:ZZ42)   <- as written in C42  (pattern 2 of 8 in this row)  fmt 0%
        values: C=1
    D  =0.251/0.775   <- as written in D42  (pattern 3 of 8 in this row)  fmt 0.0%
        values: D=0.3238709677
    E  =0.101/0.775   <- as written in E42  (pattern 4 of 8 in this row)  fmt 0.0%
        values: E=0.1303225806
    F,H  =0.078/0.775   <- as written in F42  (pattern 5 of 8 in this row)  fmt 0.0%
        values: F=0.1006451613, H=0.1006451613
    G  =0.102/0.775   <- as written in G42  (pattern 6 of 8 in this row)  fmt 0.0%
        values: G=0.1316129032
    I  =0.034/0.775   <- as written in I42  (pattern 7 of 8 in this row)  fmt 0.0%
        values: I=0.04387096774
    J  =0.131/0.775   <- as written in J42  (pattern 8 of 8 in this row)  fmt 0.0%
        values: J=0.1690322581
    K:R  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt 0.0%
[44] A="Intuition check"
[46] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B  =index(A46:R46,,match($A$3,$A$1:$R$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.009679153355
    C:R  =product(C11:C13,C36)   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.009679153355, D=0.01239615, E=0.0019773, F=0.0019773, G=0.0142974, H=0.0142974, I=0.0142974, J=0.0074529, K=0.00752895, L=0.00752895, M=0.00752895, N=0.0001995329819, O=0.000308711406, P=0.0004743614288, Q=0.0003162409525, R=0.0002710636736
[48] A="Results before leverage / funging adjustment"
[50]
    A,C:R  =A37   <- as written in A50  (pattern 1 of 2 in this row)  fmt 0.000
        values: A=Present value of lifetime benefits from …, C=0.01898086342, D=0.02430890611, E=0.003877494226, F=0.003877494226, G=0.02803726594, H=0.02803726594, I=0.02803726594, J=0.01461517055, K=0.01476430494, L=0.01476430494, M=0.01476430494, N=0.007904122846, O=0.01222902025, P=0.01879093356, Q=0.01252728904, R=0.01073767632
    B  =index(A50:R50,,match($A$3,$A$1:$R$1,0))   <- as written in B50  (pattern 2 of 2 in this row)  fmt 0.00000
        values: B=0.01898086342
[51]
    A,C:R  =A38   <- as written in A51  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041
    B  =index(A51:R51,,match($A$3,$A$1:$R$1,0))   <- as written in B51  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[52]
    A,C:R  =A41   <- as written in A52  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, C=201447.2622, D=65242.89255, E=26253.11613, F=20274.68374, G=26513.04797, H=20274.68374, I=8837.682656, J=34051.07141, K=0.02693655808, L=0.03017850362, M=0.02693655808, N=0.01020125984, O=0.009673063204, P=0.004918196516, Q=0.008657460212, R=0.01447148717
    B  =index(A52:R52,,match($A$3,$A$1:$R$1,0))   <- as written in B52  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=201447.2622
[53] A="Total units of value generated with hypothetical donation ($100,000), before accounting for leverage/funging"
    B  =index(A53:R53,,match($A$3,$A$1:$R$1,0))   <- as written in B53  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5516.351043
    C  =sum(ifna(D53:ZZ53,0))   <- as written in C53  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5516.351043
    D:R  =product(D50:D52)   <- as written in D53  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=2288.090313, E=146.8610261, F=113.4174261, G=1072.43223, H=820.0952351, I=357.4774102, J=717.974811, K=0.0005737591793, L=0.000642813882, M=0.0005737591793, N=0.0001163274023, O=0.0001706594056, P=0.0001333302747, Q=0.0001564667786, R=0.0002241805918
[54] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, before accounting for leverage/funging"
    B  =index(A54:R54,,match($A$3,$A$1:$R$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5516.351043
    C:R  =$C34/C34*C53   <- as written in C54  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=5516.351043, D=10301.37604, E=1743.328348, F=1566.337038, G=6093.916416, H=10842.24552, I=9980.343435, J=2150.959514, K=5737.591793, L=6428.13882, M=5737.591793, N=1163.274023, O=1706.594056, P=1333.302747, Q=1564.667786, R=2241.805918
[56] A="Cost-effectiveness in multiples of cash, before accounting for leverage/funging"
    B  =index(C56:AA56,,match($A$3,$C$1:$AA$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=16.03475665
    C:R  =C54/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C56  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=16.03475665, D=29.94371761, E=5.067452308, F=4.552979504, G=17.71360561, H=31.51590011, I=29.01055009, J=6.25234183, K=16.67785234, L=18.68511284, M=16.67785234, N=3.381368541, O=4.960674216, P=3.875602716, Q=4.548127373, R=6.516411314
[58] A="Leverage/Funging adjustment" [note]
[60] A="Cost per treatment breakdown:" [note]
[61] A="Philanthropic actors"
    B  =index(A61:R61,,match($A$3,$A$1:$R$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2988828421
    C  =sumproduct(D61:Z61,D$30:Z$30)   <- as written in C61  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2988828421
    D:R  entered values: D=0.03255433449, E=0.0257387408, F=0.0363815077, G=0.4195302129, H=0.03996726732, I=0.08356431977, J=0.6201528644, K=0.04682312236, L=0.02063953889, M=0.04682312236, N=0.6201528644, O=0.6343617875, P=1.339908538, Q=0.722959011, R=0.4426757811  fmt "$"#,##0.00
[62] A="Government staff time"
    B  =index(A62:R62,,match($A$3,$A$1:$R$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2581124019
    C  =sumproduct(D62:Z62,D$30:Z$30)   <- as written in C62  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2581124019
    D:R  entered values: D=0.254795357, E=0.254795357, F=0.254795357, G=0.1991292058, H=0.254795357, I=0.254795357, J=0.2940814071, K=0.254795357, L=0.254795357, M=0.254795357, N=0.2940814071, O=0.3101396911, P=0.6099798946, Q=0.3465221083, R=0.2073042014  fmt "$"#,##0.00
[63] A="Government financial costs"
    B  =index(A63:R63,,match($A$3,$A$1:$R$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.02155834243
    C  =sumproduct(D63:Z63,D$30:Z$30)   <- as written in C63  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.02155834243
    D:R  entered values: D=0.03171155823, E=0.03077612305, F=0.05771616847, G=0.002210353595, H=0.06657154535, I=0.05977229804, J=0.0005320324029, K=0.05655483421, L=0.05100447573, M=0.05655483421, N=0.0005320324029, O=0, P=0, Q=0.002122904721, R=0  fmt "$"#,##0.00
[64] A="Donated drug costs"
    B  =index(A64:R64,,match($A$3,$A$1:$R$1,0))   <- as written in B64  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.03671075339
    C  =sumproduct(D64:Z64,D$30:Z$30)   <- as written in C64  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.03671075339
    D:R  entered values: D=0.0213819898, E=0.009572629271, F=0.008248600759, G=0.04289424699, H=0.01173637614, I=0.007156929299, J=0.06550477652, K=0.01306936601, L=0.004922319663, M=0.01306936601, N=0.06550477652, O=0.08929720439, P=0.08337721032, Q=0.08346914466, R=0.04103400104  fmt "$"#,##0.00
[65] A="Total costs"
    B  =index(A65:R65,,match($A$3,$A$1:$R$1,0))   <- as written in B65  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.6152643398
    C:R  =sum(C61:C64)   <- as written in C65  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.6152643398, D=0.3404432396, E=0.3208828502, F=0.357141634, G=0.6637640193, H=0.3730705459, I=0.4052889042, J=0.9802710804, K=0.3712426796, L=0.3313616913, M=0.3712426796, N=0.9802710804, O=1.033798683, P=2.033265643, Q=1.155073169, R=0.6910139835
[66] A="CHECKSUM"
    B  =index(A66:R66,,match($A$3,$A$1:$R$1,0))   <- as written in B66  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1931795714
    C:R  =(C65-C40)/C65   <- as written in C66  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1931795714, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[68] A="Total expenditure attributable to different actors:"
[69] A="Philanthropic actors"
    B  =index(A69:R69,,match($A$3,$A$1:$R$1,0))   <- as written in B69  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:R  =C34   <- as written in C69  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=22211.5017, E=8424.174728, F=7240.933679, G=17598.40728, H=7563.88733, I=3581.814719, J=33379.28056, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[70] A="Government staff time"
    B  =index(A70:R70,,match($A$3,$A$1:$R$1,0))   <- as written in B70  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=86359.05629
    C:E  =(C62/C61)*C69   <- as written in C70  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=86359.05629, D=173844.3619, E=83393.38061
    F:R  =(F62/F$61)*F$69   <- as written in F70  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=50711.37506, G=8353.050049, H=48220.54402, I=10921.2851, J=15828.71959, K=0.0544165669, L=0.1234501208, M=0.0544165669, N=0.004742079316, O=0.004889003361, P=0.004552399492, Q=0.004793108642, R=0.004682980416
[71] A="Government financial costs"
    B  =index(A71:R71,,match($A$3,$A$1:$R$1,0))   <- as written in B71  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=7212.974245
    C:E  =(C63/C61)*C69   <- as written in C71  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=7212.974245, D=21636.48376, E=10072.88741
    F:R  =(F63/F$61)*F$69   <- as written in F71  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=11487.12559, G=92.71966977, H=12598.80152, I=2562.018066, J=28.63626029, K=0.01207839874, L=0.02471202288, M=0.01207839874, N=8.579052577e-06, O=0, P=0, Q=2.9364109e-05, R=0
[72] A="Donated drug costs"
    B  =index(A72:R72,,match($A$3,$A$1:$R$1,0))   <- as written in B72  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=12282.65669
    C:E  =(C64/C61)*C69   <- as written in C72  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=12282.65669, D=14588.72098, E=3133.07874
    F:R  =(F64/F$61)*F$69   <- as written in F72  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: F=1641.701371, G=1799.323161, H=2221.133261, I=306.7672276, J=3525.747343, K=0.002791220523, L=0.002384898077, M=0.002791220523, N=0.001056268225, O=0.001407669979, P=0.0006222604602, Q=0.001154548783, R=0.0009269538291
[73] A="Total expenditure"
    B  =index(A73:R73,,match($A$3,$A$1:$R$1,0))   <- as written in B73  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=205854.6872
    C:R  =sum(C69:C72)   <- as written in C73  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=205854.6872, D=232281.0684, E=105023.5215, F=71081.13571, G=27843.50016, H=70604.36613, I=17371.88511, J=52762.38375, K=0.07928618616, L=0.1605470418, M=0.07928618616, N=0.01580692659, O=0.01629667334, P=0.01517465995, Q=0.01597702153, R=0.01560993425
[75] A="Upstream / downstream expenditure"
[76] A="Expenditure causally upstream of our donation" [note]
    B  =index(A76:R76,,match($A$3,$A$1:$R$1,0))   <- as written in B76  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=107212.9742
    C:R  =C69+C71   <- as written in C76  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=107212.9742, D=43847.98546, E=18497.06213, F=18728.05927, G=17691.12695, H=20162.68885, I=6143.832785, J=33407.91682, K=0.02207839874, L=0.03471202288, M=0.02207839874, N=0.01000857905, O=0.01, P=0.01, Q=0.01002936411, R=0.01
[77] A="Expenditure causally downstream of our donation" [note]
    B  =index(A77:R77,,match($A$3,$A$1:$R$1,0))   <- as written in B77  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=98641.71298
    C:R  =C70+C72   <- as written in C77  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=98641.71298, D=188433.0829, E=86526.45935, F=52353.07643, G=10152.37321, H=50441.67728, I=11228.05233, J=19354.46693, K=0.05720778742, L=0.1258350189, M=0.05720778742, N=0.005798347541, O=0.006296673339, P=0.005174659953, Q=0.005947657425, R=0.005609934246
[79] A="Counterfactual value of spending from non-philanthropic actors (units of value per $100,000)"
[80] A="Government staff time"
    B  =index(A80:R80,,match($A$3,$A$1:$R$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0
        values: B=357.7681507
    C  =100000/'Counterfactual non-philanthropi'!D32*'Moral weights'!B6   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0
        values: C=357.7681507
    D:R  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in D80  (pattern 3 of 3 in this row)  fmt 0
        values: D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507, M=357.7681507, N=357.7681507, O=357.7681507, P=357.7681507, Q=357.7681507, R=357.7681507
[81] A="Government financial costs"
    B  =index(A81:R81,,match($A$3,$A$1:$R$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt 0
        values: B=357.7681507
    C  =100000/'Counterfactual non-philanthropi'!D32*'Moral weights'!B6   <- as written in C81  (pattern 2 of 3 in this row)  fmt 0
        values: C=357.7681507
    D:R  =100000/'Counterfactual non-philanthropi'!$D$32*'Moral weights'!$B$6   <- as written in D81  (pattern 3 of 3 in this row)  fmt 0
        values: D=357.7681507, E=357.7681507, F=357.7681507, G=357.7681507, H=357.7681507, I=357.7681507, J=357.7681507, K=357.7681507, L=357.7681507, M=357.7681507, N=357.7681507, O=357.7681507, P=357.7681507, Q=357.7681507, R=357.7681507
[82] A="Donated drug costs"
    B  =index(A82:R82,,match($A$3,$A$1:$R$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt 0
        values: B=659.4129308
    C  =100000/'Counterfactual non-philanthropi'!D34*'Moral weights'!B6   <- as written in C82  (pattern 2 of 3 in this row)  fmt 0
        values: C=659.4129308
    D:R  =100000/'Counterfactual non-philanthropi'!$D$34*'Moral weights'!$B$6   <- as written in D82  (pattern 3 of 3 in this row)  fmt 0
        values: D=659.4129308, E=659.4129308, F=659.4129308, G=659.4129308, H=659.4129308, I=659.4129308, J=659.4129308, K=659.4129308, L=659.4129308, M=659.4129308, N=659.4129308, O=659.4129308, P=659.4129308, Q=659.4129308, R=659.4129308
[84] A="Probability of scenarios in absence of philanthropic funding" [note]
[85] A="1) Government costs would replace philanthropic costs" [note]
    B  =index(A85:R85,,match($A$3,$A$1:$R$1,0))   <- as written in B85  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1754888439
    C  =sumproduct(D85:Z85,D$30:Z$30)   <- as written in C85  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1754888439
    D:R  entered values: D=0.15, E=0.15, F=0.15, G=0.2, H=0.15, I=0.15, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2  fmt 0%
[86] A="2) Government financial costs would stay the same" [note]
    B  =index(A86:R86,,match($A$3,$A$1:$R$1,0))   <- as written in B86  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2941338729
    C  =sumproduct(D86:Z86,D$30:Z$30)   <- as written in C86  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2941338729
    D:R  entered values: D=0.6, E=0.6, F=0.6, G=0, H=0.6, I=0.6, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt 0%
[87] A="3) Distributions would go unfunded" [note]
    B  =index(A87:R87,,match($A$3,$A$1:$R$1,0))   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5303772831
    C  =sumproduct(D87:Z87,D$30:Z$30)   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5303772831
    D:R  entered values: D=0.25, E=0.25, F=0.25, G=0.8, H=0.25, I=0.25, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8, R=0.8  fmt 0%
[89] A="What fraction of the program would still happen?"
[90] A="1) Government costs would replace philanthropic costs"
    B  =index(A90:R90,,match($A$3,$A$1:$R$1,0))   <- as written in B90  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:R  =1   <- as written in C90  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[91] A="2) Government financial costs would stay the same"
    B  =index(A91:R91,,match($A$3,$A$1:$R$1,0))   <- as written in B91  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.06727706508
    C:R  =C71/C76   <- as written in C91  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.06727706508, D=0.4934430519, E=0.5445668795, F=0.6133644402, G=0.005241026759, H=0.624857211, I=0.4170064771, J=0.0008571698871, K=0.5470686023, L=0.7119153777, M=0.5470686023, N=0.0008571698871, O=0, P=0, Q=0.002927813637, R=0
[92] A="3) Distributions would go unfunded"
    B  =index(A92:R92,,match($A$3,$A$1:$R$1,0))   <- as written in B92  fmt 0%
        values: B=0
    C:R  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt 0%
[94] A="How many extra $ are spent on this intervention by non-philanthropic actors as a result of donation?"
[95] A="1) Government costs would replace philanthropic costs"
[96] A="Government staff"
    B  =index(A96:R96,,match($A$3,$A$1:$R$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D96:Z96,"<>#DIV/0!")   <- as written in C96  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:R  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt #,##0
[97] A="Government financial"
    B  =index(A97:R97,,match($A$3,$A$1:$R$1,0))   <- as written in B97  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-100000.08
    C  =sumif(D97:Z97,"<>#DIV/0!")   <- as written in C97  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-100000.08
    D:R  =-D69   <- as written in D97  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-22211.5017, E=-8424.174728, F=-7240.933679, G=-17598.40728, H=-7563.88733, I=-3581.814719, J=-33379.28056, K=-0.01, L=-0.01, M=-0.01, N=-0.01, O=-0.01, P=-0.01, Q=-0.01, R=-0.01
[98] A="Donated drugs"
    B  =index(A98:R98,,match($A$3,$A$1:$R$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D98:Z98,"<>#DIV/0!")   <- as written in C98  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:R  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt #,##0
[100] A="2) Government financial costs would stay the same"
[101] A="Government staff" [note]
    B  =index(A101:R101,,match($A$3,$A$1:$R$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=194230.1574
    C  =sumif(D101:Z101,"<>#DIV/0!")   <- as written in C101  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=194230.1574
    D:R  =D70-D91*D70   <- as written in D101  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=88062.06942, E=37980.10756, F=19606.82088, G=8309.271491, H=18089.58937, I=6367.038473, J=15815.15169, K=0.0246469717, L=0.03556408143, M=0.0246469717, N=0.004738014548, O=0.004889003361, P=0.004552399492, Q=0.004779075313, R=0.004682980416
[102] A="Government financial"
    B  =index(A102:R102,,match($A$3,$A$1:$R$1,0))   <- as written in B102  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D102:Z102,"<>#DIV/0!")   <- as written in C102  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0
    D:R  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt #,##0
[103] A="Donated drugs" [note]
    B  =index(A103:R103,,match($A$3,$A$1:$R$1,0))   <- as written in B103  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15776.37779
    C  =sumif(D103:Z103,"<>#DIV/0!")   <- as written in C103  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15776.37779
    D:R  =D72-D72*D91   <- as written in D103  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=7390.017979, E=1426.907828, F=634.7401284, G=1789.89286, H=833.2421262, I=178.8433067, J=3522.725178, K=0.001264231413, L=0.0006870524618, M=0.001264231413, N=0.001055362824, O=0.001407669979, P=0.0006222604602, Q=0.00115116848, R=0.0009269538291
[105] A="3) Distributions would go unfunded"
[106] A="Government staff" [note]
    B  =index(A106:R106,,match($A$3,$A$1:$R$1,0))   <- as written in B106  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=391272.9723
    C  =sumif(D106:Z106,"<>#DIV/0!")   <- as written in C106  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=391272.9723
    D:R  =D70   <- as written in D106  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=173844.3619, E=83393.38061, F=50711.37506, G=8353.050049, H=48220.54402, I=10921.2851, J=15828.71959, K=0.0544165669, L=0.1234501208, M=0.0544165669, N=0.004742079316, O=0.004889003361, P=0.004552399492, Q=0.004793108642, R=0.004682980416
[107] A="Government financial"
    B  =index(A107:R107,,match($A$3,$A$1:$R$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=58478.72119
    C  =sumif(D107:Z107,"<>#DIV/0!")   <- as written in C107  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=58478.72119
    D:R  =D71   <- as written in D107  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=21636.48376, E=10072.88741, F=11487.12559, G=92.71966977, H=12598.80152, I=2562.018066, J=28.63626029, K=0.01207839874, L=0.02471202288, M=0.01207839874, N=8.579052577e-06, O=0, P=0, Q=2.9364109e-05, R=0
[108] A="Donated drugs" [note]
    B  =index(A108:R108,,match($A$3,$A$1:$R$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=27216.48522
    C  =sumif(D108:Z108,"<>#DIV/0!")   <- as written in C108  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=27216.48522
    D:R  =D72   <- as written in D108  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=14588.72098, E=3133.07874, F=1641.701371, G=1799.323161, H=2221.133261, I=306.7672276, J=3525.747343, K=0.002791220523, L=0.002384898077, M=0.002791220523, N=0.001056268225, O=0.001407669979, P=0.0006222604602, Q=0.001154548783, R=0.0009269538291
[110] A="How many additional units of value are created/lost from more/less money being spent on this intervention as a result of donation?"
[111] A="1) Government costs would replace philanthropic costs"
[112] A="Government staff"
    B  =index(A112:R112,,match($A$3,$A$1:$R$1,0))   <- as written in B112  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D112:Z112,0))   <- as written in C112  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D:E  =D53/D34*D96   <- as written in D112  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0, E=0
    F:R  =F$53/F$34*F96   <- as written in F112  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[113] A="Government financial"
    B  =index(A113:R113,,match($A$3,$A$1:$R$1,0))   <- as written in B113  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-5516.351043
    C  =sum(ifna(D113:Z113,0))   <- as written in C113  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-5516.351043
    D:E  =D53/D34*D97   <- as written in D113  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-2288.090313, E=-146.8610261
    F:R  =F$53/F$34*F97   <- as written in F113  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=-113.4174261, G=-1072.43223, H=-820.0952351, I=-357.4774102, J=-717.974811, K=-0.0005737591793, L=-0.000642813882, M=-0.0005737591793, N=-0.0001163274023, O=-0.0001706594056, P=-0.0001333302747, Q=-0.0001564667786, R=-0.0002241805918
[114] A="Donated drugs"
    B  =index(A114:R114,,match($A$3,$A$1:$R$1,0))   <- as written in B114  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D114:Z114,0))   <- as written in C114  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D:E  =D53/D34*D98   <- as written in D114  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0, E=0
    F:R  =F$53/F$34*F98   <- as written in F114  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[116] A="2) Government financial costs would stay the same"
[117] A="Government staff"
    B  =index(A117:R117,,match($A$3,$A$1:$R$1,0))   <- as written in B117  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=13484.14486
    C  =sum(ifna(D117:Z117,0))   <- as written in C117  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=13484.14486
    D:E  =D53/D34*D101   <- as written in D117  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=9071.604916, E=662.1179818
    F:R  =F$53/F$34*F101   <- as written in F117  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=307.1088975, G=506.3600594, H=1961.317693, I=635.4523062, J=340.1775099, K=0.001414142626, L=0.002286108525, M=0.001414142626, N=5.511609244e-05, O=8.343544074e-05, P=6.069726747e-05, Q=7.477665187e-05, R=0.0001049833321
[118] A="Government financial"
    B  =index(A118:R118,,match($A$3,$A$1:$R$1,0))   <- as written in B118  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D118:Z118,0))   <- as written in C118  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D:E  =D53/D34*D102   <- as written in D118  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0, E=0
    F:R  =F$53/F$34*F102   <- as written in F118  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[119] A="Donated drugs"
    B  =index(A119:R119,,match($A$3,$A$1:$R$1,0))   <- as written in B119  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1089.129973
    C  =sum(ifna(D119:Z119,0))   <- as written in C119  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=1089.129973
    D:E  =D53/D34*D103   <- as written in D119  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=761.2735412, E=24.87568866
    F:R  =F$53/F$34*F103   <- as written in F119  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=9.942169726, G=109.0745748, H=90.34215708, I=17.84917622, J=75.77239238, K=7.253643778e-05, L=4.416468602e-05, M=7.253643778e-05, N=1.227676158e-05, O=2.402321218e-05, P=8.296615807e-06, Q=1.801196236e-05, R=2.07805058e-05
[121] A="3) Distributions would go unfunded"
[122] A="Government staff"
    B  =index(A122:R122,,match($A$3,$A$1:$R$1,0))   <- as written in B122  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=27324.17626
    C  =sum(ifna(D122:Z122,0))   <- as written in C122  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=27324.17626
    D:E  =(D53/D34)*D106   <- as written in D122  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=17908.36144, E=1453.820445
    F:R  =F$53/F$34*F106   <- as written in F122  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=794.3110502, G=509.0278882, H=5228.189772, I=1089.98176, J=340.46935, K=0.003122200476, L=0.007935545141, M=0.003122200476, N=5.516337683e-05, O=8.343544074e-05, P=6.069726747e-05, Q=7.499622685e-05, R=0.0001049833321
[123] A="Government financial"
    B  =index(A123:R123,,match($A$3,$A$1:$R$1,0))   <- as written in B123  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=4212.346542
    C  =sum(ifna(D123:Z123,0))   <- as written in C123  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=4212.346542
    D:E  =D53/D34*D107   <- as written in D123  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2228.855554, E=175.6035016
    F:R  =F$53/F$34*F107   <- as written in F123  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=179.9271027, G=5.650259177, H=1365.992994, I=255.6982018, J=0.6159543652, K=0.0006930092147, L=0.001588523136, M=0.0006930092147, N=9.979789004e-08, O=0, P=0, Q=4.594507541e-07, R=0
[124] A="Donated drugs"
    B  =index(A124:R124,,match($A$3,$A$1:$R$1,0))   <- as written in B124  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=2040.097783
    C  =sum(ifna(D124:Z124,0))   <- as written in C124  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=2040.097783
    D:E  =D53/D34*D108   <- as written in D124  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1502.839007, E=54.61984985
    F:R  =F$53/F$34*F108   <- as written in F124  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=25.71457662, G=109.6492495, H=240.8207214, I=30.61642286, J=75.83739791, K=0.0001601488396, L=0.0001533045591, M=0.0001601488396, N=1.228729387e-05, O=2.402321218e-05, P=8.296615807e-06, Q=1.806485288e-05, R=2.07805058e-05
[127] A="How many additional units of value are created/lost from more/less money being spent on their counterfactual use?"
[128] A="1) Government costs would replace philanthropic costs"
[129] A="Government staff"
    B  =index(A129:R129,,match($A$3,$A$1:$R$1,0))   <- as written in B129  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D129:Z129,"<>#DIV/0!")   <- as written in C129  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=0
    D  =-(D96*D80)/100000   <- as written in D129  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=0
    E  =-(E96*E80)/1000000   <- as written in E129  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=0
    F:R  =-F96*F$80/100000   <- as written in F129  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[130] A="Government financial"
    B  =index(A130:R130,,match($A$3,$A$1:$R$1,0))   <- as written in B130  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=357.7684369
    C  =sumif(D130:Z130,"<>#DIV/0!")   <- as written in C130  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=357.7684369
    D  =-(D97*D81)/100000   <- as written in D130  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=79.46567887
    E  =-E97*E81/100000   <- as written in E130  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=30.13901414
    F:R  =-F97*F$81/100000   <- as written in F130  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=25.90575452, G=62.96149629, H=27.06117982, I=12.81459228, J=119.4204348, K=3.577681507e-05, L=3.577681507e-05, M=3.577681507e-05, N=3.577681507e-05, O=3.577681507e-05, P=3.577681507e-05, Q=3.577681507e-05, R=3.577681507e-05
[131] A="Donated drugs"
    B  =index(A131:R131,,match($A$3,$A$1:$R$1,0))   <- as written in B131  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D131:Z131,"<>#DIV/0!")   <- as written in C131  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D:E  =-D98*D82/100000   <- as written in D131  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0, E=0
    F:R  =-F98*F$82/100000   <- as written in F131  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[133] A="2) Government financial costs would stay the same"
[134] A="Government staff"
    B  =index(A134:R134,,match($A$3,$A$1:$R$1,0))   <- as written in B134  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-694.8936422
    C  =sumif(D134:Z134,"<>#DIV/0!")   <- as written in C134  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-694.8936422
    D:E  =-D101*D80/100000   <- as written in D134  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-315.0580372, E=-135.8807285
    F:R  =-F101*F$80/100000   <- as written in F134  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=-70.14696049, G=-29.72792695, H=-64.71878935, I=-22.7792358, J=-56.58157573, K=-8.817901487e-05, L=-0.0001272369565, M=-8.817901487e-05, N=-1.695110703e-05, O=-1.749129691e-05, P=-1.628703548e-05, Q=-1.709800937e-05, R=-1.675421243e-05
[135] A="Government financial"
    B  =index(A135:R135,,match($A$3,$A$1:$R$1,0))   <- as written in B135  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D135:Z135,"<>#DIV/0!")   <- as written in C135  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=0
    D:E  =-D102*D81/100000   <- as written in D135  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=0, E=0
    F:R  =-F102*F$81/100000   <- as written in F135  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[136] A="Donated drugs"
    B  =index(A136:R136,,match($A$3,$A$1:$R$1,0))   <- as written in B136  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-104.0314751
    C  =sumif(D136:Z136,"<>#DIV/0!")   <- as written in C136  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-104.0314751
    D:E  =-D103*D82/100000   <- as written in D136  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-48.73073415, E=-9.409214726
    F:R  =-F103*F$82/100000   <- as written in F136  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=-4.185558484, G=-11.80278497, H=-5.494506325, I=-1.179315891, J=-23.22930534, K=-8.336505412e-06, L=-4.530512775e-06, M=-8.336505412e-06, N=-6.959198926e-06, O=-9.282357863e-06, P=-4.103265938e-06, Q=-7.590953811e-06, R=-6.112453412e-06
[138] A="3) Distributions would go unfunded"
[139] A="Government staff"
    B  =index(A139:R139,,match($A$3,$A$1:$R$1,0))   <- as written in B139  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-1399.850077
    C  =sumif(D139:Z139,"<>#DIV/0!")   <- as written in C139  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-1399.850077
    D:E  =-D106*D80/100000   <- as written in D139  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-621.9597587, E=-298.3549556
    F:R  =-F106*F$80/100000   <- as written in F139  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=-181.4291488, G=-29.88455269, H=-172.5177486, I=-39.07287972, J=-56.63011736, K=-0.0001946851451, L=-0.0004416652143, M=-0.0001946851451, N=-1.696564947e-05, O=-1.749129691e-05, P=-1.628703548e-05, Q=-1.714821615e-05, R=-1.675421243e-05
[140] A="Government financial"
    B  =index(A140:R140,,match($A$3,$A$1:$R$1,0))   <- as written in B140  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-209.2182393
    C  =sumif(D140:Z140,"<>#DIV/0!")   <- as written in C140  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-209.2182393
    D:E  =-D107*D81/100000   <- as written in D140  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-77.40844784, E=-36.03758299
    F:R  =-F107*F$81/100000   <- as written in F140  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=-41.0972768, G=-0.3317214479, H=-45.07449922, I=-9.166084654, J=-0.1024514189, K=-4.32126638e-05, L=-8.841174725e-05, M=-4.32126638e-05, N=-3.069311775e-08, O=0, P=0, Q=-1.050554298e-07, R=0
[141] A="Donated drugs"
    B  =index(A141:R141,,match($A$3,$A$1:$R$1,0))   <- as written in B141  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=-179.4690229
    C  =sumif(D141:Z141,"<>#DIV/0!")   <- as written in C141  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=-179.4690229
    D:E  =-D108*D82/100000   <- as written in D141  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=-96.19991262, E=-20.65992635
    F:R  =-F108*F$82/100000   <- as written in F141  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=-10.82559112, G=-11.86496959, H=-14.64643993, I=-2.022862767, J=-23.24923389, K=-1.840566906e-05, L=-1.572632631e-05, M=-1.840566906e-05, N=-6.96516926e-06, O=-9.282357863e-06, P=-4.103265938e-06, Q=-7.613243971e-06, R=-6.112453412e-06
[144] A="How many additional units of value are created/lost from leverage and funging of this donation?"
[145] A="1) Government costs would replace philanthropic costs"
    B  =index(A145:R145,,match($A$3,$A$1:$R$1,0))   <- as written in B145  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-5158.582606
    C  =sum(ifna(D145:Z145,0))   <- as written in C145  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-5158.582606
    D:R  =sum(D129:D131)+sum(D112:D114)   <- as written in D145  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-2208.624634, E=-116.722012, F=-87.51167161, G=-1009.470734, H=-793.0340552, I=-344.6628179, J=-598.5543762, K=-0.0005379823642, L=-0.000607037067, M=-0.0005379823642, N=-8.055058723e-05, O=-0.0001348825905, P=-9.755345959e-05, Q=-0.0001206899635, R=-0.0001884037767
[146] A="2) Government financial costs would stay the same"
    B  =index(A146:R146,,match($A$3,$A$1:$R$1,0))   <- as written in B146  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=13774.34971
    C  =sum(ifna(D146:Z146,0))   <- as written in C146  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13774.34971
    D:R  =sum(D134:D136)+sum(D117:D119)   <- as written in D146  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=9469.089685, E=541.7037273, F=242.7185483, G=573.9039223, H=1981.446554, I=629.3429308, J=336.1390213, K=0.001390163543, L=0.002198505742, M=0.001390163543, N=4.348254806e-05, O=8.068499815e-05, P=4.860358186e-05, Q=6.809965105e-05, R=0.0001028971721
[147] A="3) Distributions would go unfunded"
    B  =index(A147:R147,,match($A$3,$A$1:$R$1,0))   <- as written in B147  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=31788.08325
    C  =sum(ifna(D147:Z147,0))   <- as written in C147  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=31788.08325
    D:R  =sum(D139:D141)+sum(D122:D124)   <- as written in D147  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20844.48788, E=1328.991331, F=766.6007129, G=582.2461531, H=6602.7648, I=1326.034558, J=336.9408996, K=0.003719055053, L=0.009131569548, M=0.003719055053, N=4.358895674e-05, O=8.068499815e-05, P=4.860358186e-05, Q=6.865401494e-05, R=0.0001028971721
[149] A="How many units of value are created by this donation?"
[150] A="1) Government costs would replace philanthropic costs"
    B  =index(A150:R150,,match($A$3,$A$1:$R$1,0))   <- as written in B150  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=357.7684369
    C  =sum(ifna(D150:Z150,0))   <- as written in C150  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=357.7684369
    D:E  =D53+D145   <- as written in D150  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=79.46567887, E=30.13901414
    F:R  =F$53+F145   <- as written in F150  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=25.90575452, G=62.96149629, H=27.06117982, I=12.81459228, J=119.4204348, K=3.577681507e-05, L=3.577681507e-05, M=3.577681507e-05, N=3.577681507e-05, O=3.577681507e-05, P=3.577681507e-05, Q=3.577681507e-05, R=3.577681507e-05
[151] A="2) Government financial costs would stay the same"
    B  =index(A151:R151,,match($A$3,$A$1:$R$1,0))   <- as written in B151  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=19290.70076
    C  =sum(ifna(D151:Z151,0))   <- as written in C151  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=19290.70076
    D:E  =D53+D146   <- as written in D151  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=11757.18, E=688.5647535
    F:R  =F$53+F146   <- as written in F151  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=356.1359744, G=1646.336153, H=2801.541789, I=986.8203409, J=1054.113832, K=0.001963922722, L=0.002841319624, M=0.001963922722, N=0.0001598099504, O=0.0002513444037, P=0.0001819338565, Q=0.0002245664296, R=0.0003270777638
[152] A="3) Distributions would go unfunded"
    B  =index(A152:R152,,match($A$3,$A$1:$R$1,0))   <- as written in B152  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=37304.43429
    C  =sum(ifna(D152:Z152,0))   <- as written in C152  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=37304.43429
    D:E  =D53+D147   <- as written in D152  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=23132.57819, E=1475.852357
    F:R  =F$53+F147   <- as written in F152  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=880.018139, G=1654.678384, H=7422.860035, I=1683.511968, J=1054.915711, K=0.004292814232, L=0.00977438343, M=0.004292814232, N=0.000159916359, O=0.0002513444037, P=0.0001819338565, Q=0.0002251207935, R=0.0003270777638
[153] A="Overall"
    B  =index(A153:R153,,match($A$3,$A$1:$R$1,0))   <- as written in B153  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=20833.32614
    C  =SUM(iferror(D153:Z153,0))   <- as written in C153  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=20833.32614
    D:R  =SUMPRODUCT(D150:D152,D85:D87)   <- as written in D153  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=12849.3724, E=786.6227935, F=437.5719826, G=1336.335006, H=3540.699259, I=1014.892385, J=867.8166554, K=0.003441406748, L=0.007826662107, M=0.003441406748, N=0.0001350884502, O=0.000208230886, P=0.0001527024482, Q=0.0001872519978, R=0.0002688175741
[155] A="Total additional expected value from leverage / funging — DtW"
    B  =index(A155:R155,,match($A$3,$A$1:$R$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt 0%
        values: B=2.776649814
    C:J,L:R  =C153/C53-1   <- as written in C155  (pattern 2 of 3 in this row)  fmt 0%
        values: C=2.776649814, D=4.615762772, E=4.356239257, F=2.858066591, G=0.2460787434, H=3.317424499, I=1.839039213, J=0.2087006984, L=11.17562708, M=4.99799859, N=0.1612779756, O=0.2201547596, P=0.1452946348, Q=0.1967524323, R=0.1991117159
    K  =if(K37<>0,K153/K53-1,"Relative worm burden is 0")   <- as written in K155  (pattern 3 of 3 in this row)  fmt 0%
        values: K=4.99799859
[157] A="Results after leverage / funging adjustment"
[159] A="Total units of value generated with hypothetical donation ($100,000), after accounting for leverage/funging"
    B  =index(A159:R159,,match($A$3,$A$1:$R$1,0))   <- as written in B159  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=20833.32614
    C  =sum(iferror(D159:Z159,0))   <- as written in C159  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=20833.32614
    D:R  =if(D37<>0,D53*(1+D155),"Relative worm burden is 0")   <- as written in D159  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=12849.3724, E=786.6227935, F=437.5719826, G=1336.335006, H=3540.699259, I=1014.892385, J=867.8166554, K=0.003441406748, L=0.007826662107, M=0.003441406748, N=0.0001350884502, O=0.000208230886, P=0.0001527024482, Q=0.0001872519978, R=0.0002688175741
[160] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging"
    B  =index(A160:R160,,match($A$3,$A$1:$R$1,0))   <- as written in B160  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=20833.32614
    C  =C159   <- as written in C160  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=20833.32614
    D:J,L:R  =D159*$C34/D34   <- as written in D160  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=57850.08404, E=9337.683737, F=6043.032597, G=7593.49971, H=46810.57642, I=28334.58638, J=2599.866267, L=78266.62107, M=34414.06748, N=1350.884502, O=2082.30886, P=1527.024482, Q=1872.519978, R=2688.175741
    K  =if(K37<>0,K159*$C34/K34,0)   <- as written in K160  (pattern 4 of 4 in this row)  fmt #,##0
        values: K=34414.06748
[161] A="Cost per outcome as good as: averting the death of an individual under 5 — AMF" [note]
    B  =index(A161:R161,,match($A$3,$A$1:$R$1,0))   <- as written in B161  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=480.0001657
    C  =if(C34<>0,C34/C159*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0")   <- as written in C161  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=480.0001657
    D:J,L:R  =if(D34<>0,D34/D160*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0")   <- as written in D161  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=38.39493419, E=90.2169635, F=119.8228466, G=231.756212, H=16.15850073, I=12.64113995, J=1283.884521, L=1.277683879e-05, M=2.905788455e-05, N=0.0007402557348, O=0.0004802361548, P=0.000654868348, Q=0.0005340396961, R=0.0003719994883
    K  =if(K37<>0,if(K34<>0,K34/K160*index('Moral weights'!$A$1:$ZG$33,match("Value assigned to averting the death of an individual under 5 — AMF",'Moral weights'!$A$1:$A$33,0),match($B1,'Moral weights'!$A$1:$ZG1,0)),"Donation size is 0"),"Relative worm burden is 0")   <- as written in K161  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: K=2.905788455e-05
[163] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging" [note]
    B  =index(A163:R163,,match($A$3,$A$1:$R$1,0))   <- as written in B163  (pattern 1 of 17 in this row)  fmt #,##0.0
        values: B=60.55766073
    C  =C160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in C163  (pattern 2 of 17 in this row)  fmt #,##0.0
        values: C=60.55766073
    D  =D160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in D163  (pattern 3 of 17 in this row)  fmt #,##0.0
        values: D=168.1568146
    E  =E160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in E163  (pattern 4 of 17 in this row)  fmt #,##0.0
        values: E=27.14248699
    F  =F160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in F163  (pattern 5 of 17 in this row)  fmt #,##0.0
        values: F=17.56569811
    G  =G160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in G163  (pattern 6 of 17 in this row)  fmt #,##0.0
        values: G=22.07254742
    H  =H160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in H163  (pattern 7 of 17 in this row)  fmt #,##0.0
        values: H=136.0675192
    I  =I160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in I163  (pattern 8 of 17 in this row)  fmt #,##0.0
        values: I=82.36208932
    J  =J160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in J163  (pattern 9 of 17 in this row)  fmt #,##0.0
        values: J=7.557209936
    K  =K160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in K163  (pattern 10 of 17 in this row)  fmt #,##0.0
        values: K=100.0337348
    L  =L160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in L163  (pattern 11 of 17 in this row)  fmt #,##0.0
        values: L=227.5029658
    M  =M160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in M163  (pattern 12 of 17 in this row)  fmt #,##0.0
        values: M=100.0337348
    N  =N160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in N163  (pattern 13 of 17 in this row)  fmt #,##0.0
        values: N=3.926708813
    O  =O160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in O163  (pattern 14 of 17 in this row)  fmt #,##0.0
        values: O=6.052790256
    P  =P160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in P163  (pattern 15 of 17 in this row)  fmt #,##0.0
        values: P=4.438706997
    Q  =Q160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in Q163  (pattern 16 of 17 in this row)  fmt #,##0.0
        values: Q=5.442982496
    R  =R160/index(Cash!B:B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!A:A,0))   <- as written in R163  (pattern 17 of 17 in this row)  fmt #,##0.0
        values: R=7.813905153
[165] A="Downside adjusments — Deworm the World" [note]
[167] A="Risk of wastage"
[168] A="Double treatment"
    B  =index(A168:R168,,match($A$3,$A$1:$R$1,0))   <- as written in B168  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C168   <- as written in D168  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[169] A="Ineffective goods"
    B  =index(A169:R169,,match($A$3,$A$1:$R$1,0))   <- as written in B169  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:R  =$C169   <- as written in D169  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02
[170] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(A170:R170,,match($A$3,$A$1:$R$1,0))   <- as written in B170  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C170   <- as written in D170  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[171] A="Total adjustment for risk of wastage"
    B  =index(A171:R171,,match($A$3,$A$1:$R$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =sum(C168:C170)   <- as written in C171  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:R  =SUM(D168:D170)   <- as written in D171  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02
[173] A="Quality of monitoring and evaluation"
[174] A="Misappropriation without monitoring results"
    B  =index(A174:R174,,match($A$3,$A$1:$R$1,0))   <- as written in B174  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01
    C  entered values: C=0.01  fmt 0%
    D:R  =$C174   <- as written in D174  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[175] A="False monitoring results"
    B  =index(A175:R175,,match($A$3,$A$1:$R$1,0))   <- as written in B175  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C175   <- as written in D175  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[176] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(A176:R176,,match($A$3,$A$1:$R$1,0))   <- as written in B176  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01
    C:R  =sum(C173:C175)   <- as written in C176  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[178] A="Confidence in funds being used for intended purpose"
[179] A="Change of priorities"
    B  =index(A179:R179,,match($A$3,$A$1:$R$1,0))   <- as written in B179  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C179   <- as written in D179  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[180] A="Non-funding bottlenecks"
    B  =index(A180:R180,,match($A$3,$A$1:$R$1,0))   <- as written in B180  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C180   <- as written in D180  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[181] A="Within-org fungibility"
    B  =index(A181:R181,,match($A$3,$A$1:$R$1,0))   <- as written in B181  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:R  =$C181   <- as written in D181  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05
[182] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(A182:R182,,match($A$3,$A$1:$R$1,0))   <- as written in B182  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:R  =sum(C179:C181)   <- as written in C182  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05
[184] A="Total downside adjustment factor"
    B  =index(A184:R184,,match($A$3,$A$1:$R$1,0))   <- as written in B184  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:R  =1-sum(C171,C176,C182)   <- as written in C184  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.92, D=0.92, E=0.92, F=0.92, G=0.92, H=0.92, I=0.92, J=0.92, K=0.92, L=0.92, M=0.92, N=0.92, O=0.92, P=0.92, Q=0.92, R=0.92
[186] A="Inclusion/exclusion — Deworming"
[187] A="Included effects"
[188]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A188; the stored result is all the export keeps
        values: A=Developmental effects
[190] A="Adjustments for excluded effects"
[191]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A191; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(A191:R191,,match($A$3,$A$1:$R$1,0))   <- as written in B191  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A191),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A191)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C191  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:R  =$C191   <- as written in D191  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008, Q=0.008, R=0.008
[192] A="HIV reduction"
    B  =index(A192:R192,,match($A$3,$A$1:$R$1,0))   <- as written in B192  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A192),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A192)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C192  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:R  =$C192   <- as written in D192  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06
[193] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(A193:R193,,match($A$3,$A$1:$R$1,0))   <- as written in B193  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A193),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A193)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C193  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:R  =$C193   <- as written in D193  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025
[194] A="Averted mortality"
    B  =index(A194:R194,,match($A$3,$A$1:$R$1,0))   <- as written in B194  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A194),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A194)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C194  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:R  =$C194   <- as written in D194  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035, R=0.035
[195] A="Short-term anemia effects"
    B  =index(A195:R195,,match($A$3,$A$1:$R$1,0))   <- as written in B195  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A195),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A195)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C195  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:R  =$C195   <- as written in D195  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09, R=0.09
[196] A="Investment of income increases"
    B  =index(A196:R196,,match($A$3,$A$1:$R$1,0))   <- as written in B196  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A196),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A196)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C196  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:R  =$C196   <- as written in D196  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1
[197] A="Non-income long-run benefits of deworming"
    B  =index(A197:R197,,match($A$3,$A$1:$R$1,0))   <- as written in B197  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A197),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A197)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C197  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:R  =$C197   <- as written in D197  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04
[198] A="Other NTD prevention (relevant to Sightsavers and END Fund)"
    B  =index(A198:R198,,match($A$3,$A$1:$R$1,0))   <- as written in B198  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A198),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A198)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C198  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14
    D:R  =$C198   <- as written in D198  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14, R=0.14
[199] A="Drug resistance"
    B  =index(A199:R199,,match($A$3,$A$1:$R$1,0))   <- as written in B199  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A199),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A199)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C199  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:R  =$C199   <- as written in D199  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04
[200] A="Unprogrammed deworming"
    B  =index(A200:R200,,match($A$3,$A$1:$R$1,0))   <- as written in B200  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A200),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A200)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C200  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:R  =$C200   <- as written in D200  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14, Q=-0.14, R=-0.14
[201] A="Marginal funding goes to lower priority areas"
    B  =index(A201:R201,,match($A$3,$A$1:$R$1,0))   <- as written in B201  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A201),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A201)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C201  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:R  =$C201   <- as written in D201  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025
[202] A="General equilibrium effects"
    B  =index(A202:R202,,match($A$3,$A$1:$R$1,0))   <- as written in B202  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A202),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A202)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C202  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:R  =$C202   <- as written in D202  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03, Q=-0.03, R=-0.03
[203]
    C  =iferror(if(isblank(A203),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A203)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C203  (pattern 1 of 2 in this row)  fmt 0%
        values: C=
    D:R  =$C203   <- as written in D203  (pattern 2 of 2 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=
[204] A="Total adjustment factor for excluded effects"
    B  =index(A204:R204,,match($A$3,$A$1:$R$1,0))   <- as written in B204  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:R  =1+sum(C190:C203)   <- as written in C204  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213, O=1.213, P=1.213, Q=1.213, R=1.213
[205] A="Checksum"
    B  =index(A205:R205,,match($A$3,$A$1:$R$1,0))   <- as written in B205  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:R  =if(C204=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C205  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK, M=OK, N=OK, O=OK, P=OK, Q=OK, R=OK
[207] A="Cost-effectiveness after all adjustments"
[208] A="Total units of value generated with hypothetical donation ($100,000) if entire donation went to each country, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(A208:R208,,match($A$3,$A$1:$R$1,0))   <- as written in B208  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=23249.15864
    C:R  =C160*C184*C204   <- as written in C208  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=23249.15864, D=64558.37978, E=10420.48154, F=6743.782657, G=8474.041936, H=52238.73086, I=31620.26501, J=2901.346759, K=38404.72275, L=87342.41845, M=38404.72275, N=1507.533069, O=2323.773395, P=1704.098241, Q=2089.657395, R=2999.8966
[210] A="Cost-effectiveness in multiples of cash, after accounting for leverage/funging, downside adjustments, and adjustments for excluded effects"
    B  =index(A210:R,,match($A$3,$A$1:$R$1,0))   <- as written in B210  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=67.57992706
    C:R  =C208/index(Cash!$B:$B,match("Total units of value generated with hypothetical donation ($100,000)",Cash!$A:$A,0))   <- as written in C210  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=67.57992706, D=187.6562789, E=30.28992978, F=19.60261647, G=24.63208002, H=151.8459087, I=91.91279719, J=8.433544, K=111.6336467, L=253.8842097, M=111.6336467, N=4.382049967, O=6.754671814, P=4.95341946, Q=6.074150747, R=8.720005594
```
