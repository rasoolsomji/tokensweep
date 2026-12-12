# Deworm the World

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Deworm the World" | C="Overall" | D="Bihar" [note] | E="Rajasthan" [note] | F="Madhya Pradesh" [note] | G="Kenya" | H="Uttar Pradesh" [note] | I="Chhattisgarh" [note] | J="Pakistan" | K="Haryana" [note] | L="Karnataka" [note] | M="Uttarakhand" [note] | N="Lagos" [note] | O="Oyo" [note] | P="Ogun" [note] | Q="Cross River" [note] | R="Rivers" [note]
    B  ="Active"   <- as written in B1
        values: B=Active
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C10   <- as written in A3  fmt 0.0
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
    B  =index(A12:R12,,match($A$3,$A$1:$R$1,0))   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.65
    C  entered values: C=0.65  fmt 0%
    D:R  =$C12   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.65, E=0.65, F=0.65, G=0.65, H=0.65, I=0.65, J=0.65, K=0.65, L=0.65, M=0.65, N=0.65, O=0.65, P=0.65, Q=0.65, R=0.65
[13] A="Adjustment for years of treatment in Miguel and Kremer vs. years of treatment in charities' programs"
    B  =index(A13:R13,,match($A$3,$A$1:$R$1,0))   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C  entered values: C=0.9  fmt 0%
    D:R  =$C13   <- as written in D13  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.9, E=0.9, F=0.9, G=0.9, H=0.9, I=0.9, J=0.9, K=0.9, L=0.9, M=0.9, N=0.9, O=0.9, P=0.9, Q=0.9, R=0.9
[14] A="Additional years of treatment assigned to the treatment group from Miguel and Kremer" [note]
    B  =index(A14:R14,,match($A$3,$A$1:$R$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.41
    C  entered values: C=2.41  fmt #,##0.00
    D:R  =$C14   <- as written in D14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: D=2.41, E=2.41, F=2.41, G=2.41, H=2.41, I=2.41, J=2.41, K=2.41, L=2.41, M=2.41, N=2.41, O=2.41, P=2.41, Q=2.41, R=2.41
[15] A="Estimated annual treatment effect on the treated after adjustments"
    B  =index(A15:R15,,match($A$3,$A$1:$R$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.004952279619
    C:M  =C10*C11/C14*C12*C13   <- as written in C15  (pattern 2 of 3 in this row)  fmt #,##0.00000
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
    D:R  =$C$22   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0.000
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
    D:R  =D48*D31*D46/sum($D$31:$R$31*$D$46:$R$46*$D$48:$R$48)   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.0583765411, E=0.0185722485, F=0.02025160054, G=0.2953167548, H=0.02227177722, I=0.02029811063, J=0.5649129672, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[31] A="Percentage of total costs covered by Deworm the World" [note]
    B  =index(A31:R31,,match($A$3,$A$1:$R$1,0))   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5438564769
    C  =sumproduct(D31:R31,$D$30:$R$30)/sum($D$30:$R$30)   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.5438564769
    D:R  entered values: D=0.09562338359, E=0.08021226682, F=0.1017579742, G=0.6105460036, H=0.107130589, I=0.2061845733, J=0.6157554179, K=0.1257429372, L=0.06095856151, M=0.1257429372, N=0.6157554179, O=0.6136221664, P=0.6589933502, Q=0.58835889, R=0.6161849219  fmt 0%
[32] A="Percentage of total costs covered by other philanthropic actors" [note]
    B  =index(A32:R32,,match($A$3,$A$1:$R$1,0))   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01588687208
    C  =sumproduct(D32:R32,$D$30:$R$30)/sum($D$30:$R$30)   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01588687208
    D:R  entered values: D=0, E=0, F=0.0001105962088, G=0.02150123117, H=0, I=0, J=0.01687863276, K=0.0003824382482, L=0.001328478407, M=0.0003824382482, N=0.01687863276, O=0, P=0, Q=0.03753999725, R=0.02443276695  fmt 0%
[33] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B  =index(A33:R33,,match($A$3,$A$1:$R$1,0))   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01874952523
    C  =sumproduct(D33:R33,$D$30:$R$30)/sum($D$30:$R$30)   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01874952523
    D:R  entered values: D=0.09314785711, E=0.09591077563, F=0.1616058252, G=0.003330029243, H=0.1784422439, I=0.1474807167, J=0.0005427400783, K=0.1523392576, L=0.1539238755, M=0.1523392576, N=0.0005427400783, O=0, P=0, Q=0.001837896315, R=0  fmt 0%
[34] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B  =index(A34:R34,,match($A$3,$A$1:$R$1,0))   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3589263651
    C  =sumproduct(D34:R34,$D$30:$R$30)/sum($D$30:$R$30)   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3589263651
    D:R  entered values: D=0.7484224312, E=0.7940447952, F=0.7134294431, G=0.3, H=0.6829683015, I=0.6286758765, J=0.3, K=0.6863309932, L=0.7689342604, M=0.6863309932, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3  fmt 0%
[35] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A35:R35,,match($A$3,$A$1:$R$1,0))   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.06258071283
    C  =sumproduct(D35:R35,$D$30:$R$30)/sum($D$30:$R$30)   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.06258071283
    D:R  entered values: D=0.06280632808, E=0.02983216232, F=0.02309616123, G=0.06462273601, H=0.03145886554, I=0.01765883355, J=0.06682312458, K=0.03520437365, L=0.01485482417, M=0.03520437365, N=0.06682312458, O=0.0863777502, P=0.04100655053, Q=0.07226307988, R=0.05938230197  fmt 0%
[37] A="Number of children dewormed per year"
[39] A="Donation to Deworm the World (arbitrary size)" [note]
    B  =index(A39:R39,,match($A$3,$A$1:$R$1,0))   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:R  =if($C$39*D30<>0,$C$39*D30,0.01)   <- as written in D39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=5837.65411, E=1857.22485, F=2025.160054, G=29531.67548, H=2227.177722, I=2029.811063, J=56491.29672, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[40] A="Total spending by all contributors" [note]
    B  =index(A40:R40,,match($A$3,$A$1:$R$1,0))   <- as written in B40  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=274850.7767
    C  =sum(D40:R40)   <- as written in C40  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=274850.7767
    D:R  =D39/D31   <- as written in D40  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=61048.39518, E=23153.87563, F=19901.7332, G=48369.288, H=20789.37251, I=9844.631102, J=91743.07699, K=0.07952732949, L=0.1640458658, M=0.07952732949, N=0.01624021439, O=0.01629667334, P=0.01517465995, Q=0.01699642883, R=0.01622889435
[41] A="Proportion of deworming going to children — DtW" [note]
    B  =index(A41:R41,,match($A$3,$A$1:$R$1,0))   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:R  =$C$41   <- as written in D41  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[42] A="Worm intensity adjustment — DtW" [note]
    B  =index(A42:R42,,match($A$3,$A$1:$R$1,0))   <- as written in B42  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1272735484
    C  =sumproduct(ifna(D42:R42,0),D48:R48)   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1272735484
    D:M  entered values: D=0.163, E=0.026, F=0.026, G=0.188, H=0.188, I=0.188, J=0.098, K=0.099, L=0.099, M=0.099  fmt 0.0%
    N:R  entered values: N=0.053, O=0.082, P=0.126, Q=0.084, R=0.072
[43] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — DtW"
    B  =index(A43:R43,,match($A$3,$A$1:$R$1,0))   <- as written in B43  (pattern 1 of 3 in this row)  fmt 0.00000
        values: B=0.01898086342
    C  =$C$26*$C$41*C42   <- as written in C43  (pattern 2 of 3 in this row)  fmt 0.00000
        values: C=0.01898086342
    D:R  =D26*D41*D42   <- as written in D43  (pattern 3 of 3 in this row)  fmt 0.00000
        values: D=0.02430890611, E=0.003877494226, F=0.003877494226, G=0.02803726594, H=0.02803726594, I=0.02803726594, J=0.01461517055, K=0.01476430494, L=0.01476430494, M=0.01476430494, N=0.007904122846, O=0.01222902025, P=0.01879093356, Q=0.01252728904, R=0.01073767632
[44] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A44:R44,,match($A$3,$A$1:$R$1,0))   <- as written in B44  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZU$28,match($A44,'Moral weights'!$A$1:$A$28,0),match(B$1,'Moral weights'!$A$1:$ZU1,0))   <- as written in C44  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:R  =$C$44   <- as written in D44  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041
[45] A="Units of value from each year of deworming — DtW"
    B  =index(A45:R45,,match($A$3,$A$1:$R$1,0))   <- as written in B45  (pattern 1 of 3 in this row)  fmt 0.0000
        values: B=0.02738359753
    C  =(C43*$C$44)   <- as written in C45  (pattern 2 of 3 in this row)  fmt 0.0000
        values: C=0.02738359753
    D:R  =(D43*D44)   <- as written in D45  (pattern 3 of 3 in this row)  fmt 0.0000
        values: D=0.0350703383, E=0.005594041691, F=0.005594041691, G=0.04044922454, H=0.04044922454, I=0.04044922454, J=0.02108523407, K=0.02130038952, L=0.02130038952, M=0.02130038952, N=0.01140323883, O=0.01764274687, P=0.02710958666, Q=0.01807305777, R=0.01549119238
[46] A="Cost per person dewormed (per year) — DtW" [note]
    B  =index(A46:R46,,match($A$3,$A$1:$R$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4964078773
    C  =C40/C47   <- as written in C46  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4964078773
    D:R  entered values: D=0.3404432396, E=0.3208828502, F=0.357141634, G=0.6637640193, H=0.3730705459, I=0.4052889042, J=0.9802710804, K=0.3712426796, L=0.3313616913, M=0.3712426796, N=0.9802710804, O=1.033798683, P=2.033265643, Q=1.155073169, R=0.6910139835  fmt "$"#,##0.00
[47] A="Total number of children dewormed (per year) — DtW"
    B  =index(A47:R47,,match($A$3,$A$1:$R$1,0))   <- as written in B47  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=553679.3214
    C  =sum(D47:R47)   <- as written in C47  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=553679.3214
    D:R  =D40/D46   <- as written in D47  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=179320.3333, E=72156.7875, F=55725.04381, G=72871.21114, H=55725.04381, I=24290.40371, J=93589.49665, K=0.2142192529, L=0.4950658754, M=0.2142192529, N=0.01656706468, O=0.01576387512, P=0.007463195971, Q=0.01471459063, R=0.02348562365
[48] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A48:R48,,match($A$3,$A$1:$R$1,0))   <- as written in B48  (pattern 1 of 8 in this row)  fmt 0%
        values: B=1
    C  =sum(D48:ZZ48)   <- as written in C48  (pattern 2 of 8 in this row)  fmt 0%
        values: C=1
    D  =0.251/0.775   <- as written in D48  (pattern 3 of 8 in this row)  fmt 0.0%
        values: D=0.3238709677
    E  =0.101/0.775   <- as written in E48  (pattern 4 of 8 in this row)  fmt 0.0%
        values: E=0.1303225806
    F,H  =0.078/0.775   <- as written in F48  (pattern 5 of 8 in this row)  fmt 0.0%
        values: F=0.1006451613, H=0.1006451613
    G  =0.102/0.775   <- as written in G48  (pattern 6 of 8 in this row)  fmt 0.0%
        values: G=0.1316129032
    I  =0.034/0.775   <- as written in I48  (pattern 7 of 8 in this row)  fmt 0.0%
        values: I=0.04387096774
    J  =0.131/0.775   <- as written in J48  (pattern 8 of 8 in this row)  fmt 0.0%
        values: J=0.1690322581
    K:R  entered values: K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt 0.0%
[50] A="Intuition check"
[52] A="Aggregate adjustment to Miguel and Kremer development effect — DtW"
    B  =index(A52:R52,,match($A$3,$A$1:$R$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.009679153355
    C:R  =product(C11:C13,C42)   <- as written in C52  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.009679153355, D=0.01239615, E=0.0019773, F=0.0019773, G=0.0142974, H=0.0142974, I=0.0142974, J=0.0074529, K=0.00752895, L=0.00752895, M=0.00752895, N=0.00403065, O=0.0062361, P=0.0095823, Q=0.0063882, R=0.0054756
[54] A="Initial results"
[56]
    A,C:R  =A43   <- as written in A56  (pattern 1 of 2 in this row)  fmt 0.000
        values: A=Present value of lifetime benefits from …, C=0.01898086342, D=0.02430890611, E=0.003877494226, F=0.003877494226, G=0.02803726594, H=0.02803726594, I=0.02803726594, J=0.01461517055, K=0.01476430494, L=0.01476430494, M=0.01476430494, N=0.007904122846, O=0.01222902025, P=0.01879093356, Q=0.01252728904, R=0.01073767632
    B  =index(A56:R56,,match($A$3,$A$1:$R$1,0))   <- as written in B56  (pattern 2 of 2 in this row)  fmt 0.00000
        values: B=0.01898086342
[57]
    A,C:R  =A44   <- as written in A57  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041
    B  =index(A57:R57,,match($A$3,$A$1:$R$1,0))   <- as written in B57  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[58]
    A,C:R  =A47   <- as written in A58  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: A=Total number of children dewormed (per y…, C=553679.3214, D=179320.3333, E=72156.7875, F=55725.04381, G=72871.21114, H=55725.04381, I=24290.40371, J=93589.49665, K=0.2142192529, L=0.4950658754, M=0.2142192529, N=0.01656706468, O=0.01576387512, P=0.007463195971, Q=0.01471459063, R=0.02348562365
    B  =index(A58:R58,,match($A$3,$A$1:$R$1,0))   <- as written in B58  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=553679.3214
[59] A="Total units of value generated"
    B  =index(A59:R59,,match($A$3,$A$1:$R$1,0))   <- as written in B59  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=15161.72525
    C  =sum(ifna(D59:ZZ59,0))   <- as written in C59  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=15161.72525
    D:R  =product(D56:D58)   <- as written in D59  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6288.824752, E=403.6480776, F=311.7282183, G=2947.583981, H=2254.034809, I=982.5279938, J=1973.356443, K=0.004562953529, L=0.01054509598, M=0.004562953529, N=0.0001889181953, O=0.0002781180585, P=0.0002023241579, Q=0.0002659376466, R=0.000363820314
[60] A="Units of value generated per dollar spent"
    B  =index(A60:R60,,match($A$3,$A$1:$R$1,0))   <- as written in B60  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05516347973
    C:R  =C59/C40   <- as written in C60  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05516347973, D=0.1030137604, E=0.01743328348, F=0.01566337038, G=0.06093916416, H=0.1084224552, I=0.09980343435, J=0.02150959514, K=0.05737591793, L=0.0642813882, M=0.05737591793, N=0.01163274023, O=0.01706594056, P=0.01333302747, Q=0.01564667786, R=0.02241805918
[62] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C62:AA62,,match($A$3,$C$1:$AA$1,0))   <- as written in B62  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=16.03474772
    C:R  =C60/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C62  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=16.03474772, D=29.94371761, E=5.067452308, F=4.552979504, G=17.71360561, H=31.51590011, I=29.01055009, J=6.25234183, K=16.67785234, L=18.68511284, M=16.67785234, N=3.381368541, O=4.960674216, P=3.875602716, Q=4.548127373, R=6.516411314
[64] A="Downside adjustments — Deworm the World" [note]
[66] A="Risk of wastage"
[67] A="Double treatment" [note]
    B  =index(A67:R67,,match($A$3,$A$1:$R$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C67   <- as written in D67  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[68] A="Ineffective goods" [note]
    B  =index(A68:R68,,match($A$3,$A$1:$R$1,0))   <- as written in B68  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:R  =$C68   <- as written in D68  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02
[69] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(A69:R69,,match($A$3,$A$1:$R$1,0))   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C69   <- as written in D69  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[70] A="Total adjustment for risk of wastage"
    B  =index(A70:R70,,match($A$3,$A$1:$R$1,0))   <- as written in B70  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.02
    C  =sum(C67:C69)   <- as written in C70  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.02
    D:R  =SUM(D67:D69)   <- as written in D70  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02, O=0.02, P=0.02, Q=0.02, R=0.02
[72] A="Quality of monitoring and evaluation"
[73] A="Misappropriation without monitoring results" [note]
    B  =index(A73:R73,,match($A$3,$A$1:$R$1,0))   <- as written in B73  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01
    C  entered values: C=0.01  fmt 0%
    D:R  =$C73   <- as written in D73  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[74] A="False monitoring results" [note]
    B  =index(A74:R74,,match($A$3,$A$1:$R$1,0))   <- as written in B74  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C74   <- as written in D74  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[75] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(A75:R75,,match($A$3,$A$1:$R$1,0))   <- as written in B75  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.01
    C:R  =sum(C72:C74)   <- as written in C75  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.01, D=0.01, E=0.01, F=0.01, G=0.01, H=0.01, I=0.01, J=0.01, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[77] A="Confidence in funds being used for intended purpose"
[78] A="Change of priorities" [note]
    B  =index(A78:R78,,match($A$3,$A$1:$R$1,0))   <- as written in B78  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C78   <- as written in D78  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[79] A="Non-funding bottlenecks" [note]
    B  =index(A79:R79,,match($A$3,$A$1:$R$1,0))   <- as written in B79  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:R  =$C79   <- as written in D79  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[80] A="Within-org fungibility" [note]
    B  =index(A80:R80,,match($A$3,$A$1:$R$1,0))   <- as written in B80  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:R  =$C80   <- as written in D80  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05
[81] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(A81:R81,,match($A$3,$A$1:$R$1,0))   <- as written in B81  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C:R  =sum(C78:C80)   <- as written in C81  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05, R=0.05
[83] A="Total downside adjustment factor"
    B  =index(A83:R83,,match($A$3,$A$1:$R$1,0))   <- as written in B83  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:R  =1-sum(C70,C75,C81)   <- as written in C83  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.92, D=0.92, E=0.92, F=0.92, G=0.92, H=0.92, I=0.92, J=0.92, K=0.92, L=0.92, M=0.92, N=0.92, O=0.92, P=0.92, Q=0.92, R=0.92
[85] A="Results after downside adjustments"
[87] A="Total units of value generated"
    B  =index(C87:AA87,,match($A$3,$C$1:$AA$1,0))   <- as written in B87  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=13948.78723
    C  =sum(D87:R87)   <- as written in C87  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=13948.78723
    D:R  =D59*D83   <- as written in D87  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=5785.718771, E=371.3562314, F=286.7899609, G=2711.777263, H=2073.712025, I=903.9257543, J=1815.487928, K=0.004197917247, L=0.009701488304, M=0.004197917247, N=0.0001738047397, O=0.0002558686138, P=0.0001861382253, Q=0.0002446626349, R=0.0003347146889
[88] A="Units of value per dollar spent"
    B  =index(C88:AA88,,match($A$3,$C$1:$AA$1,0))   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.05075040135
    C:R  =C87/C40   <- as written in C88  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.05075040135, D=0.09477265953, E=0.0160386208, F=0.01441030075, G=0.05606403103, H=0.09974865877, I=0.0918191596, J=0.01978882753, K=0.05278584449, L=0.05913887715, M=0.05278584449, N=0.01070212101, O=0.01570066531, P=0.01226638527, Q=0.01439494363, R=0.02062461444
[89] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C89:AA89,,match($A$3,$C$1:$AA$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=14.75196791
    C:R  =C88/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C89  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=14.75196791, D=27.54822021, E=4.662056123, F=4.188741144, G=16.29651716, H=28.9946281, I=26.68970608, J=5.752154483, K=15.34362415, L=17.19030381, M=15.34362415, N=3.110859057, O=4.563820279, P=3.565554498, Q=4.184277184, R=5.995098409
[91] A="Inclusion/exclusion — Deworming"
[92] A="Included effects"
[93]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A93; the stored result is all the export keeps
        values: A=Developmental effects
[95] A="Adjustments for excluded effects"
[96]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A96; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(A96:R96,,match($A$3,$A$1:$R$1,0))   <- as written in B96  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A96),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A96)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C96  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:R  =$C96   <- as written in D96  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008, Q=0.008, R=0.008
[97]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A97; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=HIV reduction
    B  =index(A97:R97,,match($A$3,$A$1:$R$1,0))   <- as written in B97  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A97),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A97)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C97  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:R  =$C97   <- as written in D97  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06, R=0.06
[98]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A98; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Possible increases in diseases of afflue…
    B  =index(A98:R98,,match($A$3,$A$1:$R$1,0))   <- as written in B98  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A98),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A98)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C98  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:R  =$C98   <- as written in D98  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025
[99]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A99; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Averted mortality
    B  =index(A99:R99,,match($A$3,$A$1:$R$1,0))   <- as written in B99  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A99),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A99)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C99  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.035
    D:R  =$C99   <- as written in D99  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035, R=0.035
[100]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A100; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(A100:R100,,match($A$3,$A$1:$R$1,0))   <- as written in B100  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A100),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A100)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C100  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:R  =$C100   <- as written in D100  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09, R=0.09
[101]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A101; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(A101:R101,,match($A$3,$A$1:$R$1,0))   <- as written in B101  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A101),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A101)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C101  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.1
    D:R  =$C101   <- as written in D101  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1, R=0.1
[102]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A102; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B  =index(A102:R102,,match($A$3,$A$1:$R$1,0))   <- as written in B102  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A102),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A102)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C102  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.04
    D:R  =$C102   <- as written in D102  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04
[103]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A103; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Other NTD prevention (relevant to Sights…
    B  =index(A103:R103,,match($A$3,$A$1:$R$1,0))   <- as written in B103  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A103),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A103)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C103  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.14
    D:R  =$C103   <- as written in D103  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14, R=0.14
[104]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A104; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Drug resistance
    B  =index(A104:R104,,match($A$3,$A$1:$R$1,0))   <- as written in B104  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A104),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A104)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C104  (pattern 3 of 4 in this row)  fmt 0.0%
        values: C=-0.04
    D:R  =$C104   <- as written in D104  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04, R=-0.04
[105]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A105; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Unprogrammed deworming
    B  =index(A105:R105,,match($A$3,$A$1:$R$1,0))   <- as written in B105  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A105),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A105)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C105  (pattern 3 of 4 in this row)  fmt 0.0%
        values: C=-0.14
    D:R  =$C105   <- as written in D105  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14, Q=-0.14, R=-0.14
[106]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A106; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(A106:R106,,match($A$3,$A$1:$R$1,0))   <- as written in B106  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A106),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A106)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C106  (pattern 3 of 4 in this row)  fmt 0.0%
        values: C=-0.025
    D:R  =$C106   <- as written in D106  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025, R=-0.025
[107]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A107; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=General equilibrium effects
    B  =index(A107:R107,,match($A$3,$A$1:$R$1,0))   <- as written in B107  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A107),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A107)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C107  (pattern 3 of 4 in this row)  fmt 0.0%
        values: C=-0.03
    D:R  =$C107   <- as written in D107  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03, Q=-0.03, R=-0.03
[108]
    C  =iferror(if(isblank(A108),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A108)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C108  (pattern 1 of 2 in this row)  fmt 0%
        values: C=
    D:R  =$C108   <- as written in D108  (pattern 2 of 2 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=
[109] A="Total adjustment factor for excluded effects"
    B  =index(A109:R109,,match($A$3,$A$1:$R$1,0))   <- as written in B109  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:R  =1+sum(C95:C108)   <- as written in C109  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213, O=1.213, P=1.213, Q=1.213, R=1.213
[110] A="Checksum"
    B  =index(A110:R110,,match($A$3,$A$1:$R$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:R  =if(C109=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C110  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK, M=OK, N=OK, O=OK, P=OK, Q=OK, R=OK
[112] A="Results after adjustments for excluded effects"
[114] A="Total units of value generated"
    B  =index(C114:AA114,,match($A$3,$C$1:$AA$1,0))   <- as written in B114  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=16919.8789
    C  =sum(D114:R114)   <- as written in C114  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=16919.8789
    D:R  =D87*D109   <- as written in D114  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=7018.07687, E=450.4551086, F=347.8762225, G=3289.38582, H=2515.412686, I=1096.46194, J=2202.186856, K=0.005092073621, L=0.01176790531, M=0.005092073621, N=0.0002108251492, O=0.0003103686286, P=0.0002257856673, Q=0.0002967757761, R=0.0004060089176
[115] A="Units of value per dollar spent"
    B  =index(C115:AA115,,match($A$3,$C$1:$AA$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.06156023683
    C:R  =C114/C40   <- as written in C115  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06156023683, D=0.114959236, E=0.01945484703, F=0.01747969481, G=0.06800566964, H=0.1209951231, I=0.1113766406, J=0.02400384779, K=0.06402922937, L=0.07173545798, M=0.06402922937, N=0.01298167279, O=0.01904490703, P=0.01487912533, Q=0.01746106662, R=0.02501765732
[116] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C116:AA116,,match($A$3,$C$1:$AA$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=17.89413707
    C:R  =C115/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C116  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=17.89413707, D=33.41599111, E=5.655074078, F=5.080943008, G=19.76767532, H=35.17048388, I=32.37461348, J=6.977363388, K=18.6118161, L=20.85183852, M=18.6118161, N=3.773472036, O=5.535913998, P=4.325017606, Q=5.075528224, R=7.27205437
[118] A="Leverage/Funging adjustment" [note]
[120] A="Cost per treatment breakdown:" [note]
[121] A="Deworm the World"
    B  =index(A121:R121,,match($A$3,$A$1:$R$1,0))   <- as written in B121  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.1806102865
    C  =sumproduct(D121:Z121,D$48:Z$48)   <- as written in C121  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.1806102865
    D:R  =D31*D$46   <- as written in D121  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.03255433449, E=0.0257387408, F=0.03634200919, G=0.4052584693, H=0.03996726732, I=0.08356431977, J=0.6036072288, K=0.04668114496, L=0.02019933204, M=0.04668114496, N=0.6036072288, O=0.6343617875, P=1.339908538, Q=0.6795975675, R=0.4257923975
[122] A="Other philanthropic actors"
    B  =index(A122:R122,,match($A$3,$A$1:$R$1,0))   <- as written in B122  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.004679067088
    C  =sumproduct(D122:Z122,D$48:Z$48)   <- as written in C122  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.004679067088
    D:R  =D32*D$46   <- as written in D122  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0, E=0, F=3.949851071e-05, G=0.01427174362, H=0, I=0, J=0.01654563557, K=0.0001419774001, L=0.0004402068518, M=0.0001419774001, N=0.01654563557, O=0, P=0, Q=0.04336144358, R=0.01688338362
[123] A="Government financial costs"
    B  =index(A123:R123,,match($A$3,$A$1:$R$1,0))   <- as written in B123  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.02979334409
    C  =sumproduct(D123:Z123,D$48:Z$48)   <- as written in C123  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.02979334409
    D:R  =D33*D$46   <- as written in D123  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.03171155823, E=0.03077612305, F=0.05771616847, G=0.002210353595, H=0.06657154535, I=0.05977229804, J=0.0005320324029, K=0.05655483421, L=0.05100447573, M=0.05655483421, N=0.0005320324029, O=0, P=0, Q=0.002122904721, R=0
[124] A="Government in-kind costs"
    B  =index(A124:R124,,match($A$3,$A$1:$R$1,0))   <- as written in B124  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.254109569
    C  =sumproduct(D124:Z124,D$48:Z$48)   <- as written in C124  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.254109569
    D:R  =D34*D$46   <- as written in D124  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.254795357, E=0.254795357, F=0.254795357, G=0.1991292058, H=0.254795357, I=0.254795357, J=0.2940813241, K=0.254795357, L=0.254795357, M=0.254795357, N=0.2940813241, O=0.3101396049, P=0.6099796928, Q=0.3465219506, R=0.2073041951
[125] A="Drug donations"
    B  =index(A125:R125,,match($A$3,$A$1:$R$1,0))   <- as written in B125  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.02721576478
    C  =sumproduct(D125:Z125,D$48:Z$48)   <- as written in C125  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.02721576478
    D:R  =D35*D$46   <- as written in D125  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.0213819898, E=0.009572629271, F=0.008248600759, G=0.04289424699, H=0.01173637614, I=0.007156929299, J=0.06550477652, K=0.01306936601, L=0.004922319663, M=0.01306936601, N=0.06550477652, O=0.08929720439, P=0.08337721032, Q=0.08346914466, R=0.04103400104
[126] A="Total costs"
    B  =index(A126:R126,,match($A$3,$A$1:$R$1,0))   <- as written in B126  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4964080315
    C:R  =sum(C121:C125)   <- as written in C126  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4964080315, D=0.3404432396, E=0.3208828502, F=0.357141634, G=0.6637640193, H=0.3730705459, I=0.4052889042, J=0.9802709974, K=0.3712426796, L=0.3313616913, M=0.3712426796, N=0.9802709974, O=1.033798597, P=2.033265441, Q=1.155073011, R=0.6910139772
[127] A="CHECKSUM"
    B  =index(A127:R127,,match($A$3,$A$1:$R$1,0))   <- as written in B127  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=3.105338178e-07
    C:R  =(C126-C46)/C126   <- as written in C127  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=3.105338178e-07, D=0, E=0, F=0, G=0, H=0, I=0, J=-8.462906901e-08, K=0, L=0, M=0, N=-8.462906924e-08, O=-8.337612428e-08, P=-9.928734143e-08, Q=-1.365450645e-07, R=-9.1466867e-09
[129] A="Total expenditure attributable to different actors:"
[130] A="Deworm the World"
    B  =index(A130:R130,,match($A$3,$A$1:$R$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000.08
    C  =sum(D130:R130)   <- as written in C130  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000.08
    D:R  =D31*D$40   <- as written in D130  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5837.65411, E=1857.22485, F=2025.160054, G=29531.67548, H=2227.177722, I=2029.811063, J=56491.29672, K=0.01, L=0.01, M=0.01, N=0.01, O=0.01, P=0.01, Q=0.01, R=0.01
[131] A="Other philanthropic actors"
    B  =index(A131:R131,,match($A$3,$A$1:$R$1,0))   <- as written in B131  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=2590.699592
    C  =sum(D131:R131)   <- as written in C131  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=2590.699592
    D:R  =D32*D$40   <- as written in D131  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=2.20105624, G=1039.999243, H=0, I=0, J=1548.497705, K=3.041429257e-05, L=0.0002179313904, M=3.041429257e-05, N=0.0002741126147, O=0, P=0, Q=0.0006380458915, R=0.0003965167936
[132] A="Government financial costs"
    B  =index(A132:R132,,match($A$3,$A$1:$R$1,0))   <- as written in B132  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=16495.97822
    C  =sum(D132:R132)   <- as written in C132  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=16495.97822
    D:R  =D33*D$40   <- as written in D132  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5686.527191, E=2220.706171, F=3216.236016, G=161.0711435, H=3709.702281, I=1451.89325, J=49.79264479, K=0.01211513433, L=0.02525057543, M=0.01211513433, N=8.81421523e-06, O=0, P=0, Q=3.123767392e-05, R=0
[133] A="Government in-kind costs"
    B  =index(A133:R133,,match($A$3,$A$1:$R$1,0))   <- as written in B133  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=140695.2188
    C  =sum(D133:R133)   <- as written in C133  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=140695.2188
    D:R  =D34*D$40   <- as written in D133  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=45689.98834, E=18385.21443, F=14198.48243, G=14510.7864, H=14198.48243, I=6189.082086, J=27522.9231, K=0.05458207104, L=0.1261404865, M=0.05458207104, N=0.004872064317, O=0.004889002002, P=0.004552397986, Q=0.005098928649, R=0.004868668306
[134] A="Drug donations"
    B  =index(A134:R134,,match($A$3,$A$1:$R$1,0))   <- as written in B134  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=15068.79226
    C  =sum(D134:R134)   <- as written in C134  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=15068.79226
    D:R  =D35*D$40   <- as written in D134  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=3834.225536, E=690.7301761, F=459.6536387, G=3125.755729, H=654.0100746, I=173.844702, J=6130.559063, K=0.002799709823, L=0.002436872493, M=0.002799709823, N=0.001085221869, O=0.001407669979, P=0.0006222604602, Q=0.001228214294, R=0.0009637091052
[135] A="Total expenditure"
    B  =index(A135:R135,,match($A$3,$A$1:$R$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=274850.7689
    C:R  =sum(C130:C134)   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=274850.7689, D=61048.39518, E=23153.87563, F=19901.7332, G=48369.288, H=20789.37251, I=9844.631102, J=91743.06923, K=0.07952732949, L=0.1640458658, M=0.07952732949, N=0.01624021302, O=0.01629667198, P=0.01517465845, Q=0.01699642651, R=0.0162288942
[137] A="Upstream / downstream expenditure"
[138] A="Expenditure causally upstream of our donation" [note]
    B  =index(A138:R138,,match($A$3,$A$1:$R$1,0))   <- as written in B138  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=119086.7578
    C  =sum(D138:R138)   <- as written in C138  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=119086.7578
    D:R  =sum(D130:D131,D132)   <- as written in D138  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=11524.1813, E=4077.931021, F=5243.597127, G=30732.74587, H=5936.880003, I=3481.704313, J=58089.58707, K=0.02214554863, L=0.03546850682, M=0.02214554863, N=0.01028292683, O=0.01, P=0.01, Q=0.01066928357, R=0.01039651679
[139] A="Expenditure causally downstream of our donation" [note]
    B  =index(A139:R139,,match($A$3,$A$1:$R$1,0))   <- as written in B139  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=155764.0111
    C  =sum(D139:R139)   <- as written in C139  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=155764.0111
    D:R  =sum(D134,D133)   <- as written in D139  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=49524.21388, E=19075.94461, F=14658.13607, G=17636.54213, H=14852.49251, I=6362.926788, J=33653.48216, K=0.05738178086, L=0.128577359, M=0.05738178086, N=0.005957286187, O=0.006296671981, P=0.005174658446, Q=0.006327142943, R=0.005832377411
[141] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[142] A="Domestic government financial costs"
    B  =index(A142:R142,,match($A$3,$A$1:$R$1,0))   <- as written in B142  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:R  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C142  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507, I=0.003577681507, J=0.003577681507, K=0.003577681507, L=0.003577681507, M=0.003577681507, N=0.003577681507, O=0.003577681507, P=0.003577681507, Q=0.003577681507, R=0.003577681507
[143] A="Domestic government in-kind costs"
    B  =index(A143:R143,,match($A$3,$A$1:$R$1,0))   <- as written in B143  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:R  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C143  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507, I=0.003577681507, J=0.003577681507, K=0.003577681507, L=0.003577681507, M=0.003577681507, N=0.003577681507, O=0.003577681507, P=0.003577681507, Q=0.003577681507, R=0.003577681507
[144] A="Donated drug costs"
    B  =index(A144:R144,,match($A$3,$A$1:$R$1,0))   <- as written in B144  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00524276989
    C:R  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$34   <- as written in C144  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00524276989, D=0.00524276989, E=0.00524276989, F=0.00524276989, G=0.00524276989, H=0.00524276989, I=0.00524276989, J=0.00524276989, K=0.00524276989, L=0.00524276989, M=0.00524276989, N=0.00524276989, O=0.00524276989, P=0.00524276989, Q=0.00524276989, R=0.00524276989
[146] A="Probability of scenarios in absence of philanthropic spending" [note]
[147] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A147:R147,,match($A$3,$A$1:$R$1,0))   <- as written in B147  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1930114861
    C  =sumproduct(D147:Z147,D$30:Z$30)   <- as written in C147  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1930114861
    D:R  entered values: D=0.15, E=0.15, F=0.15, G=0.2, H=0.15, I=0.15, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2, R=0.2  fmt 0%
[148] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A148:R148,,match($A$3,$A$1:$R$1,0))   <- as written in B148  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0838621668
    C  =sumproduct(D148:Z148,D$30:Z$30)   <- as written in C148  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.0838621668
    D:R  entered values: D=0.6, E=0.6, F=0.6, G=0, H=0.6, I=0.6, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt 0%
[149] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A149:R149,,match($A$3,$A$1:$R$1,0))   <- as written in B149  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7231263471
    C  =sumproduct(D149:Z149,D$30:Z$30)   <- as written in C149  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.7231263471
    D:R  entered values: D=0.25, E=0.25, F=0.25, G=0.8, H=0.25, I=0.25, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8, R=0.8  fmt 0%
[151] A="What fraction of the program would still happen?"
[152] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A152:R152,,match($A$3,$A$1:$R$1,0))   <- as written in B152  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:R  =1   <- as written in C152  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1
[153] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A153:R153,,match($A$3,$A$1:$R$1,0))   <- as written in B153  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1385206762
    C:R  =C132/C138   <- as written in C153  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.1385206762, D=0.4934430519, E=0.5445668795, F=0.6133644402, G=0.005241026759, H=0.624857211, I=0.4170064771, J=0.0008571698871, K=0.5470686023, L=0.7119153777, M=0.5470686023, N=0.0008571698871, O=0, P=0, Q=0.002927813637, R=0
[154] A="Scenario 4: Distributions would go unfunded"
    B  =index(A154:R154,,match($A$3,$A$1:$R$1,0))   <- as written in B154  fmt 0%
        values: B=0
    C:R  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt 0%
[156] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[157] A="Scenario 1: Government costs would replace philanthropic costs"
[158] A="Government financial"
    B  =index(A158:R158,,match($A$3,$A$1:$R$1,0))   <- as written in B158  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=102590.7796
    C  =sumif(D158:Z158,"<>#DIV/0!")   <- as written in C158  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=102590.7796
    D:R  =sum(D130:D131)   <- as written in D158  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5837.65411, E=1857.22485, F=2027.36111, G=30571.67472, H=2227.177722, I=2029.811063, J=58039.79442, K=0.01003041429, L=0.01021793139, M=0.01003041429, N=0.01027411261, O=0.01, P=0.01, Q=0.01063804589, R=0.01039651679
[159] A="Government in-kind"
    B  =index(A159:R159,,match($A$3,$A$1:$R$1,0))   <- as written in B159  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D159:Z159,"<>#DIV/0!")   <- as written in C159  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:R  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt "$"#,##0
[160] A="Donated drugs"
    B  =index(A160:R160,,match($A$3,$A$1:$R$1,0))   <- as written in B160  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D160:Z160,"<>#DIV/0!")   <- as written in C160  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:R  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt "$"#,##0
[162] A="Scenario 3: Government financial costs would stay the same"
[163] A="Government financial"
    B  =index(A163:R163,,match($A$3,$A$1:$R$1,0))   <- as written in B163  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D163:Z163,"<>#DIV/0!")   <- as written in C163  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:R  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0  fmt "$"#,##0
[164] A="Government in-kind" [note]
    B  =index(A164:R164,,match($A$3,$A$1:$R$1,0))   <- as written in B164  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-87876.28421
    C  =sumif(D164:Z164,"<>#DIV/0!")   <- as written in C164  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-87876.28421
    D:R  =(D133-D153*D133)*-1   <- as written in D164  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-23144.58106, E=-8373.235581, F=-5489.638204, G=-14434.73498, H=-5326.4583, I=-3608.194769, J=-27499.33128, K=-0.02472193372, L=-0.03633913441, M=-0.02472193372, N=-0.004867888131, O=-0.004889002002, P=-0.004552397986, Q=-0.005083999936, R=-0.004868668306
[165] A="Donated drugs" [note]
    B  =index(A165:R165,,match($A$3,$A$1:$R$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-12015.93716
    C  =sumif(D165:Z165,"<>#DIV/0!")   <- as written in C165  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-12015.93716
    D:R  =(D134-D153*D134)*-1   <- as written in D165  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-1942.253586, E=-314.5813995, F=-177.7184419, G=-3109.37356, H=-245.3471634, I=-101.3503352, J=-6125.304133, K=-0.001268076483, L=-0.0007020254917, M=-0.001268076483, N=-0.00108429165, O=-0.001407669979, P=-0.0006222604602, Q=-0.001224618312, R=-0.0009637091052
[167] A="Scenario 4: Distributions would go unfunded"
[168] A="Government financial"
    B  =index(A168:R168,,match($A$3,$A$1:$R$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-16495.97822
    C  =sumif(D168:Z168,"<>#DIV/0!")   <- as written in C168  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-16495.97822
    D:R  =-D132   <- as written in D168  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-5686.527191, E=-2220.706171, F=-3216.236016, G=-161.0711435, H=-3709.702281, I=-1451.89325, J=-49.79264479, K=-0.01211513433, L=-0.02525057543, M=-0.01211513433, N=-8.81421523e-06, O=0, P=0, Q=-3.123767392e-05, R=0
[169] A="Government in-kind" [note]
    B  =index(A169:R169,,match($A$3,$A$1:$R$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-140695.2188
    C  =sumif(D169:Z169,"<>#DIV/0!")   <- as written in C169  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-140695.2188
    D:R  =-D133   <- as written in D169  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-45689.98834, E=-18385.21443, F=-14198.48243, G=-14510.7864, H=-14198.48243, I=-6189.082086, J=-27522.9231, K=-0.05458207104, L=-0.1261404865, M=-0.05458207104, N=-0.004872064317, O=-0.004889002002, P=-0.004552397986, Q=-0.005098928649, R=-0.004868668306
[170] A="Donated drugs" [note]
    B  =index(A170:R170,,match($A$3,$A$1:$R$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-15068.79226
    C  =sumif(D170:Z170,"<>#DIV/0!")   <- as written in C170  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-15068.79226
    D:R  =-D134   <- as written in D170  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-3834.225536, E=-690.7301761, F=-459.6536387, G=-3125.755729, H=-654.0100746, I=-173.844702, J=-6130.559063, K=-0.002799709823, L=-0.002436872493, M=-0.002799709823, N=-0.001085221869, O=-0.001407669979, P=-0.0006222604602, Q=-0.001228214294, R=-0.0009637091052
[172] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[173] A="Scenario 1: Government costs would replace philanthropic costs"
[174] A="Government financial"
    B  =index(A174:R174,,match($A$3,$A$1:$R$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4710.441654
    C  =sum(ifna(D174:Z174,0))   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4710.441654
    D:R  =D158*D$115   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=671.0922565, E=36.13202537, F=35.43765348, G=2079.047212, H=269.4776426, I=226.0735373, J=1393.178391, K=0.0006422396974, L=0.0007329879879, M=0.0006422396974, N=0.0001333751681, O=0.0001904490703, P=0.0001487912533, Q=0.000185751628, R=0.0002600964945
[175] A="Government in-kind"
    B  =index(A175:R175,,match($A$3,$A$1:$R$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D175:Z175,0))   <- as written in C175  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:R  =D159*D$115   <- as written in D175  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[176] A="Donated drugs"
    B  =index(A176:R176,,match($A$3,$A$1:$R$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D176:Z176,0))   <- as written in C176  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:R  =D160*D$115   <- as written in D176  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[178] A="Scenario 3: Government financial costs would stay the same"
[179] A="Government financial"
    B  =index(A179:R179,,match($A$3,$A$1:$R$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sum(ifna(D179:Z179,0))   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:R  =D163*D$115   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[180] A="Government in-kind"
    B  =index(A180:R180,,match($A$3,$A$1:$R$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-5607.624451
    C  =sum(ifna(D180:Z180,0))   <- as written in C180  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-5607.624451
    D:R  =D164*D$115   <- as written in D180  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-2660.683356, E=-162.9000174, F=-95.95720042, G=-981.6438183, H=-644.4754775, I=-401.868612, J=-660.0897624, K=-0.001582926365, L=-0.002606804449, M=-0.001582926365, N=-6.319333087e-05, O=-9.311058857e-05, P=-6.773570019e-05, Q=-8.877206158e-05, R=-0.0001218026753
[181] A="Donated drugs"
    B  =index(A181:R181,,match($A$3,$A$1:$R$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-631.9666632
    C  =sum(ifna(D181:Z181,0))   <- as written in C181  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-631.9666632
    D:R  =D165*D$115   <- as written in D181  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-223.2799884, E=-6.120133008, F=-3.106464126, G=-211.4550311, H=-29.68581023, I=-11.28805986, J=-147.0308681, K=-8.119396e-05, L=-5.036012016e-05, M=-8.119396e-05, N=-1.40759194e-05, O=-2.680894387e-05, P=-9.258691375e-06, Q=-2.138314192e-05, R=-2.410974415e-05
[183] A="Scenario 4: Distributions would go unfunded"
[184] A="Government financial"
    B  =index(A184:R184,,match($A$3,$A$1:$R$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1375.856351
    C  =sum(ifna(D184:Z184,0))   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1375.856351
    D:R  =D168*D$115   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-653.7188215, E=-43.20349886, F=-56.218824, G=-10.95375097, H=-448.8558841, I=-161.7069927, J=-1.195215067, K=-0.0007757227151, L=-0.001811361593, M=-0.0007757227151, N=-1.14423258e-07, O=0, P=0, Q=-5.454431053e-07, R=0
[185] A="Government in-kind"
    B  =index(A185:R185,,match($A$3,$A$1:$R$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-9913.107405
    C  =sum(ifna(D185:Z185,0))   <- as written in C185  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-9913.107405
    D:R  =D169*D$115   <- as written in D185  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-5252.486153, E=-357.6815345, F=-248.1851397, G=-986.815746, H=-1717.94713, I=-689.3191712, J=-660.6560569, K=-0.003494847946, L=-0.009048745568, M=-0.003494847946, N=-6.324754476e-05, O=-9.311058857e-05, P=-6.773570019e-05, Q=-8.903273283e-05, R=-0.0001218026753
[186] A="Donated drugs"
    B  =index(A186:R186,,match($A$3,$A$1:$R$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-920.4733091
    C  =sum(ifna(D186:Z186,0))   <- as written in C186  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-920.4733091
    D:R  =D170*D$115   <- as written in D186  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-440.7796383, E=-13.43804992, F=-8.034605323, G=-212.5691115, H=-79.13202947, I=-19.36223889, J=-147.1570066, K=-0.0001792632624, L=-0.0001748101643, M=-0.0001792632624, N=-1.408799521e-05, O=-2.680894387e-05, P=-9.258691375e-06, Q=-2.144593161e-05, R=-2.410974415e-05
[189] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[190] A="Scenario 1: Government costs would replace philanthropic costs"
[191] A="Government financial"
    B  =index(A191:R191,,match($A$3,$A$1:$R$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-367.0371349
    C  =sumif(D191:Z191,"<>#DIV/0!")   <- as written in C191  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-367.0371349
    D:R  =-D158*D142   <- as written in D191  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-20.88526715, E=-6.644559, F=-7.253252352, G=-109.3757153, H=-7.96813255, I=-7.262017503, J=-207.6478992, K=-3.588562772e-05, L=-3.655650417e-05, M=-3.588562772e-05, N=-3.67575027e-05, O=-3.577681507e-05, P=-3.577681507e-05, Q=-3.805954006e-05, R=-3.719542587e-05
[192] A="Government in-kind"
    B  =index(A192:R192,,match($A$3,$A$1:$R$1,0))   <- as written in B192  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D192:Z192,"<>#DIV/0!")   <- as written in C192  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:R  =-D159*D143   <- as written in D192  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[193] A="Donated drugs"
    B  =index(A193:R193,,match($A$3,$A$1:$R$1,0))   <- as written in B193  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D193:Z193,"<>#DIV/0!")   <- as written in C193  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:R  =-D160*D144   <- as written in D193  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[195] A="Scenario 3: Government financial costs would stay the same"
[196] A="Government financial"
    B  =index(A196:R196,,match($A$3,$A$1:$R$1,0))   <- as written in B196  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D196:Z196,"<>#DIV/0!")   <- as written in C196  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:R  =-D163*D142   <- as written in D196  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0
[197] A="Government in-kind"
    B  =index(A197:R197,,match($A$3,$A$1:$R$1,0))   <- as written in B197  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=314.3933569
    C  =sumif(D197:Z197,"<>#DIV/0!")   <- as written in C197  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=314.3933569
    D:R  =-D164*D143   <- as written in D197  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=82.80393963, E=29.95677009, F=19.64017708, G=51.64288439, H=19.05637136, I=12.9089717, J=98.38384896, K=8.84472051e-05, L=0.0001300098491, M=8.84472051e-05, N=1.741575334e-05, O=1.749129205e-05, P=1.628703009e-05, Q=1.818893255e-05, R=1.741854456e-05
[198] A="Donated drugs"
    B  =index(A198:R198,,match($A$3,$A$1:$R$1,0))   <- as written in B198  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=62.99679355
    C  =sumif(D198:Z198,"<>#DIV/0!")   <- as written in C198  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=62.99679355
    D:R  =-D165*D144   <- as written in D198  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=10.18278862, E=1.64927789, F=0.9317368961, G=16.30173008, H=1.286298721, I=0.531356486, J=32.11356008, K=6.648233205e-06, L=3.68055811e-06, M=6.648233205e-06, N=5.684691615e-06, O=7.38008978e-06, P=3.262368405e-06, Q=6.420392011e-06, R=5.05250508e-06
[200] A="Scenario 4: Distributions would go unfunded"
[201] A="Government financial"
    B  =index(A201:R201,,match($A$3,$A$1:$R$1,0))   <- as written in B201  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=59.01735621
    C  =sumif(D201:Z201,"<>#DIV/0!")   <- as written in C201  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=59.01735621
    D:R  =-D168*D142   <- as written in D201  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20.34458317, E=7.944979399, F=11.50666812, G=0.5762612513, H=13.27213325, I=5.194411631, J=0.1781422244, K=4.334409206e-05, L=9.033851675e-05, M=4.334409206e-05, N=3.153445483e-08, O=0, P=0, Q=1.117584483e-07, R=0
[202] A="Government in-kind"
    B  =index(A202:R202,,match($A$3,$A$1:$R$1,0))   <- as written in B202  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=503.3626825
    C  =sumif(D202:Z202,"<>#DIV/0!")   <- as written in C202  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=503.3626825
    D:R  =-D169*D143   <- as written in D202  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=163.4642264, E=65.77644168, F=50.79764803, G=51.91497215, H=50.79764803, I=22.14256453, J=98.46825299, K=0.0001952772662, L=0.0004512904858, M=0.0001952772662, N=1.743069441e-05, O=1.749129205e-05, P=1.628703009e-05, Q=1.824234273e-05, R=1.741854456e-05
[203] A="Donated drugs"
    B  =index(A203:R203,,match($A$3,$A$1:$R$1,0))   <- as written in B203  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=79.00221036
    C  =sumif(D203:Z203,"<>#DIV/0!")   <- as written in C203  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=79.00221036
    D:R  =-D170*D144   <- as written in D203  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20.10196219, E=3.62133937, F=2.409858257, G=16.38761802, H=3.428824327, I=0.9114277692, J=32.14111047, K=1.467823436e-05, L=1.277596173e-05, M=1.467823436e-05, N=5.689568542e-06, O=7.38008978e-06, P=3.262368405e-06, Q=6.439244921e-06, R=5.05250508e-06
[206] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[207] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A207:R207,,match($A$3,$A$1:$R$1,0))   <- as written in B207  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4343.404519
    C  =sum(ifna(D207:Z207,0))   <- as written in C207  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4343.404519
    D:R  =sum(D174:D176,D191:D193)   <- as written in D207  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=650.2069894, E=29.48746637, F=28.18440113, G=1969.671496, H=261.5095101, I=218.8115198, J=1185.530492, K=0.0006063540697, L=0.0006964314837, M=0.0006063540697, N=9.661766543e-05, O=0.0001546722552, P=0.0001130144382, Q=0.000147692088, R=0.0002229010686
[208] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A208:R208,,match($A$3,$A$1:$R$1,0))   <- as written in B208  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-5862.200964
    C  =sum(ifna(D208:Z208,0))   <- as written in C208  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-5862.200964
    D:R  =sum(D179:D181,D196:D198)   <- as written in D208  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-2790.976616, E=-137.4141024, F=-78.49175057, G=-1125.154235, H=-653.8186177, I=-399.7163436, J=-676.6232215, K=-0.001569024887, L=-0.002523474162, M=-0.001569024887, N=-5.416880532e-05, O=-9.504815061e-05, P=-5.744499307e-05, Q=-8.554587894e-05, R=-0.0001234413698
[209] A="Scenario 4: Distributions would go unfunded"
    B  =index(A209:R209,,match($A$3,$A$1:$R$1,0))   <- as written in B209  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-11568.05482
    C  =sum(ifna(D209:Z209,0))   <- as written in C209  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-11568.05482
    D:R  =sum(D184:D186,D201:D203)   <- as written in D209  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-6143.073841, E=-336.9803228, F=-247.7243946, G=-1141.459757, H=-2178.436438, I=-842.1399988, J=-678.2207729, K=-0.004196534331, L=-0.01048051236, M=-0.004196534331, N=-5.429816583e-05, O=-9.504815061e-05, P=-5.744499307e-05, Q=-8.623076145e-05, R=-0.0001234413698
[211] A="Net units of value created by philanthropic spending"
[212] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A212:R212,,match($A$3,$A$1:$R$1,0))   <- as written in B212  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=367.0371349
    C  =sum(ifna(D212:Z212,0))   <- as written in C212  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=367.0371349
    D:R  =sum(D$31:D$32)*D$114-D207   <- as written in D212  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=20.88526715, E=6.644559, F=7.253252352, G=109.3757153, H=7.96813255, I=7.262017503, J=207.6478992, K=3.588562772e-05, L=3.655650417e-05, M=3.588562772e-05, N=3.67575027e-05, O=3.577681507e-05, P=3.577681507e-05, Q=3.805954006e-05, R=3.719542587e-05
[213] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A213:R213,,match($A$3,$A$1:$R$1,0))   <- as written in B213  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10572.64262
    C  =sum(ifna(D213:Z213,0))   <- as written in C213  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10572.64262
    D:R  =sum(D$31:D$32)*D$114-D208   <- as written in D213  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3462.068873, E=173.5461278, F=113.929404, G=3204.201446, H=923.2962604, I=625.7898809, J=2069.801613, K=0.002211264584, L=0.00325646215, M=0.002211264584, N=0.0001875439735, O=0.0002854972209, P=0.0002062362464, Q=0.000271297507, R=0.0003835378643
[214] A="Scenario 4: Distributions would go unfunded"
    B  =index(A214:R214,,match($A$3,$A$1:$R$1,0))   <- as written in B214  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=16278.49647
    C  =sum(ifna(D214:Z214,0))   <- as written in C214  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=16278.49647
    D:R  =sum(D$31:D$32)*D$114-D209   <- as written in D214  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=6814.166098, E=373.1123482, F=283.1620481, G=3220.506969, H=2447.91408, I=1068.213536, J=2071.399164, K=0.004838774028, L=0.01121350035, M=0.004838774028, N=0.000187673334, O=0.0002854972209, P=0.0002062362464, Q=0.0002719823895, R=0.0003835378643
[215] A="Overall"
    B  =index(A215:R215,,match($A$3,$A$1:$R$1,0))   <- as written in B215  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=10230.26981
    C  =SUM(iferror(D215:Z215,0))   <- as written in C215  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=10230.26981
    D:R  =SUMPRODUCT(D212:D214,D147:D149)   <- as written in D215  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3783.915638, E=198.4024476, F=140.2361423, G=2598.280718, H=1167.151496, I=643.6166152, J=1698.648911, K=0.003878196348, L=0.008978111579, M=0.003878196348, N=0.0001574901677, O=0.0002355531397, P=0.0001721443601, Q=0.0002251978196, R=0.0003142693766
[217] A="Results after leverage / funging adjustment"
[219] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(A219:R219,,match($A$3,$A$1:$R$1,0))   <- as written in B219  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10230.26981
    C:R  =C215   <- as written in C219  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=10230.26981, D=3783.915638, E=198.4024476, F=140.2361423, G=2598.280718, H=1167.151496, I=643.6166152, J=1698.648911, K=0.003878196348, L=0.008978111579, M=0.003878196348, N=0.0001574901677, O=0.0002355531397, P=0.0001721443601, Q=0.0002251978196, R=0.0003142693766
[220] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A220:R220,,match($A$3,$A$1:$R$1,0))   <- as written in B220  (pattern 1 of 2 in this row)  fmt #,##0.000
        values: B=0.09971919356
    C:R  =C219/sum(C130:C131)   <- as written in C220  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: C=0.09971919356, D=0.6481911342, E=0.1068273707, F=0.06917176304, G=0.08498980646, H=0.5240495558, I=0.3170820314, J=0.02926696981, K=0.3866436854, L=0.8786623472, M=0.3866436854, N=0.01532883409, O=0.02355531397, P=0.01721443601, Q=0.02116909646, R=0.03022833347
[221] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =index(A221:R221,,match($A$3,$A$1:$R$1,0))   <- as written in B221  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1002.815972
    C:R  =index('Moral weights'!$A$1:$ZU$28,match("Value assigned to averting the death of an individual under 5",'Moral weights'!$A$1:$A$28,0),match($B1,'Moral weights'!$A$1:$ZU1,0))/C220   <- as written in C221  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=1002.815972, D=154.2754825, E=936.0896867, F=1445.676612, G=1176.611692, H=190.8216482, I=315.3758022, J=3416.821101, K=258.6360615, L=113.8093607, M=258.6360615, N=6523.653358, O=4245.326559, P=5809.077912, Q=4723.867181, R=3308.154586
[223] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(A223:R223,,match($A$3,$A$1:$R$1,0))   <- as written in B223  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=28.98606324
    C:R  =C220/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C223  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=28.98606324, D=188.4141712, E=31.05224595, F=20.1066317, G=24.70457108, H=152.3290856, I=92.16841298, J=8.507231232, K=112.388377, L=255.4068225, M=112.388377, N=4.455737542, O=6.84698498, P=5.00383841, Q=6.153366737, R=8.786677414
[224] A="% change in cost-effectiveness from leverage and funging"
    B  =index(A224:R,,match($A$3,$A$1:$R$1,0))   <- as written in B224  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6198637089
    C:R  =(C223-C116)/C116   <- as written in C224  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6198637089, D=4.638443301, E=4.491041412, F=2.957263773, G=0.2497458949, H=3.331162633, I=1.846934776, J=0.2192615977, K=5.038549725, L=11.24864763, M=5.038549725, N=0.180805767, O=0.2368300848, P=0.156952148, Q=0.2123598699, R=0.2082799394
```
