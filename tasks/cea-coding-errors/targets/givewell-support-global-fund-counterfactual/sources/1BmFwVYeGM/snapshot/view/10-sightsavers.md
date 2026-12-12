# Sightsavers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Sightsavers" | B="Active" | C="Overall" | D="Guinea" | E="DRC" | F="Guinea Bissau" | G="Cameroon" | H="Bauchi State" [note] | I="Benue State" [note] | J="Kebbi State" [note] | K="Kogi State" [note] | L="Kwara State" [note] | M="Sokoto State" [note] | N="Yobe State" [note]
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C13   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:ZX7,,match($A$3,$A$1:$ZX$1,0))   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:N7)   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:N  =D8*D22*D24/sum($D$8:$N$8*$D$22:$N$22*$D$24:$N$24)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.3250431992, E=0.02059596631, F=0.1582011537, G=0.0316873738, H=0.05600186079, I=0.225474406, J=0.0458321591, K=0.0295021969, L=0.02959241769, M=0.04971165288, N=0.02835761364
[8] A="Percentage of total costs covered by Sightsavers" [note]
    B  =index(A8:ZX8,,match($A$3,$A$1:$ZX$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4824537762
    C  =sumproduct(D8:N8,$D$7:$N$7)/sum($D$7:$N$7)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4824537762
    D:N  entered values: D=0.5930461446, E=0.3500630369, F=0.6166843342, G=0.2892241945, H=0.3514576345, I=0.458344982, J=0.2736860768, K=0.2736860768, L=0.2736860768, M=0.2736860768, N=0.3668720879  fmt 0%
[9] A="Percentage of total costs covered by domestic governments" [note]
    B  =index(A9:ZX9,,match($A$3,$A$1:$ZX$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =sumproduct(D9:N9,$D$7:$N$7)/sum($D$7:$N$7)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:N  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3  fmt 0%
[10] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A10:ZX10,,match($A$3,$A$1:$ZX$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2175462238
    C  =sumproduct(D10:N10,$D$7:$N$7)/sum($D$7:$N$7)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2175462238
    D:N  entered values: D=0.1069538554, E=0.3499369631, F=0.08331566579, G=0.4107758055, H=0.3485423655, I=0.241655018, J=0.4263139232, K=0.4263139232, L=0.4263139232, M=0.4263139232, N=0.3331279121  fmt 0%
[12] A="Number of children dewormed per year with hypothetical donation (Sightsavers)"
[14] A="Donation to Sightsavers (arbitrary size)" [note]
    B  =index(A14:ZX14,,match($A$3,$A$1:$ZX$1,0))   <- as written in B14  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:N  =if(D7*$C$14<>0,D7*$C$14,1)   <- as written in D14  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=32504.31992, E=2059.596631, F=15820.11537, G=3168.73738, H=5600.186079, I=22547.4406, J=4583.21591, K=2950.21969, L=2959.241769, M=4971.165288, N=2835.761364
[15] A="Total amount spent on the program by all contributors" [note]
    B  =index(A15:ZX15,,match($A$3,$A$1:$ZX$1,0))   <- as written in B15  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=226661.1066
    C  =sum(D15:N15)   <- as written in C15  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=226661.1066
    D:N  =D14/D8   <- as written in D15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=54809.09069, E=5883.502152, F=25653.50616, G=10955.98999, H=15934.17109, I=49193.1656, J=16746.25163, K=10779.57536, L=10812.54042, M=18163.74931, N=7729.564219
[16] A="Proportion of deworming going to children — Sightsavers" [note]
    B  =index(A16:ZX16,,match($A$3,$A$1:$ZX$1,0))   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  entered values: C=1  fmt 0%
    D:N  =$C$16   <- as written in D16  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[17] A="Worm intensity adjustment — Sightsavers" [note]
    B  =index(A17:ZX17,,match($A$3,$A$1:$ZX$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.0804760296
    C  =sumproduct(D17:N17,D24:N24)   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.0804760296
    D:N  entered values: D=0.106, E=0.188, F=0.026, G=0.1233, H=0.055, I=0.07, J=0.072, K=0.06, L=0.098, M=0.066, N=0.056  fmt 0.0%
[18] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A18:ZX18,,match($A$3,$A$1:$ZX$1,0))   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C  ='Deworm the World'!C26   <- as written in C18  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1491343933
    D:N  =$C$18   <- as written in D18  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933, I=0.1491343933, J=0.1491343933, K=0.1491343933, L=0.1491343933, M=0.1491343933, N=0.1491343933
[19] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption)"
    B  =index(A19:ZX19,,match($A$3,$A$1:$ZX$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.01200174385
    C  =C17*B16*C18   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0.00000
        values: C=0.01200174385
    D:N  =D17*D16*D18   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0.00000
        values: D=0.01580824569, E=0.02803726594, F=0.003877494226, G=0.0183882707, H=0.008202391632, I=0.01043940753, J=0.01073767632, K=0.008948063599, L=0.01461517055, M=0.009842869959, N=0.008351526026
[20] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A20:ZX20,,match($A$3,$A$1:$ZX$1,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZU$28,match($A20,'Moral weights'!$A$1:$A$28,0),match('Deworm the World'!B$1,'Moral weights'!$A$1:$ZU$1,0))   <- as written in C20  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:N  =$C$20   <- as written in D20  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
[21] A="Units of value from each year of deworming — Sightsavers"
    B  =index(A21:ZX21,,match($A$3,$A$1:$ZX$1,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.01731485634
    C  =(C19*$C$20)   <- as written in C21  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.01731485634
    D:N  =(D19*D20)   <- as written in D21  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.02280647766, E=0.04044922454, F=0.005594041691, G=0.02652866694, H=0.01183354973, I=0.01506088148, J=0.01549119238, K=0.01290932698, L=0.02108523407, M=0.01420025968, N=0.01204870518
[22] A="Cost per person dewormed (per year) - Sightsavers" [note]
    B  =index(A22:ZX22,,match($A$3,$A$1:$ZX$1,0))   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.056479557
    C  =average.weighted(D22:N22,D23:N23)   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.056479557
    D:N  entered values: D=2.815863594, E=0.5920751032, F=3.189992708, G=0.6208762012, H=0.7336792425, I=1.207277757, J=0.6435710695, K=0.6435710695, L=0.6435710695, M=0.6435710695, N=0.8406847501  fmt "$"#,##0.00
[23] A="Total number of children dewormed (per year)"
    B  =index(A23:ZX23,,match($A$3,$A$1:$ZX$1,0))   <- as written in B23  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=214543.7697
    C  =sum(D23:N23)   <- as written in C23  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=214543.7697
    D:N  =D15/D22   <- as written in D23  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=19464.39835, E=9937.087576, F=8041.869843, G=17646.01376, H=21718.17079, I=40747.18127, J=26020.82726, K=16749.627, L=16800.8491, M=28223.3776, N=9194.367113
[24] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A24:ZX24,,match($A$3,$A$1:$ZX$1,0))   <- as written in B24  (pattern 1 of 13 in this row)  fmt 0%
        values: B=1
    C  =sum(D24:N24)   <- as written in C24  (pattern 2 of 13 in this row)  fmt 0%
        values: C=1
    D  =0.076/0.8377   <- as written in D24  (pattern 3 of 13 in this row)  fmt 0%
        values: D=0.09072460308
    E  =0.0388/0.8377   <- as written in E24  (pattern 4 of 13 in this row)  fmt 0%
        values: E=0.04631729736
    F  =0.0314/0.8377   <- as written in F24  (pattern 5 of 13 in this row)  fmt 0%
        values: F=0.03748358601
    G  =0.0689/0.8377   <- as written in G24  (pattern 6 of 13 in this row)  fmt 0%
        values: G=0.08224901516
    H  =0.0848/0.8377   <- as written in H24  (pattern 7 of 13 in this row)  fmt 0%
        values: H=0.1012295571
    I  =0.1591/0.8377   <- as written in I24  (pattern 8 of 13 in this row)  fmt 0%
        values: I=0.1899247941
    J  =0.1016/0.8377   <- as written in J24  (pattern 9 of 13 in this row)  fmt 0%
        values: J=0.1212844694
    K  =0.0654/0.8377   <- as written in K24  (pattern 10 of 13 in this row)  fmt 0%
        values: K=0.07807090844
    L  =0.0656/0.8377   <- as written in L24  (pattern 11 of 13 in this row)  fmt 0%
        values: L=0.0783096574
    M  =0.1102/0.8377   <- as written in M24  (pattern 12 of 13 in this row)  fmt 0%
        values: M=0.1315506745
    N  =0.0359/0.8377   <- as written in N24  (pattern 13 of 13 in this row)  fmt 0%
        values: N=0.04285543751
[26] A="Intuition check"
[28] A="Aggregate adjustment to Miguel and Kremer development effect — Sightsavers"
    B  =index(A28:ZX28,,match($A$3,$A$1:$ZX$1,0))   <- as written in B28  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.006120202051
    C  =product('Deworm the World'!C11:C13,C17)   <- as written in C28  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.006120202051
    D:N  =product('Deworm the World'!$C$11:$C$13,D17)   <- as written in D28  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.0080613, E=0.0142974, F=0.0019773, G=0.009376965, H=0.00418275, I=0.0053235, J=0.0054756, K=0.004563, L=0.0074529, M=0.0050193, N=0.0042588
[30] A="Initial results"
[32]
    A,C:N  =A19   <- as written in A32  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, C=0.01200174385, D=0.01580824569, E=0.02803726594, F=0.003877494226, G=0.0183882707, H=0.008202391632, I=0.01043940753, J=0.01073767632, K=0.008948063599, L=0.01461517055, M=0.009842869959, N=0.008351526026
    B  =index(A32:ZX32,,match($A$3,$A$1:$ZX$1,0))   <- as written in B32  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.01200174385
[33]
    A,C:N  =A20   <- as written in A33  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041
    B  =index(A33:ZX33,,match($A$3,$A$1:$ZX$1,0))   <- as written in B33  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[34]
    A,C:N  =A23   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=Total number of children dewormed (per y…, C=214543.7697, D=19464.39835, E=9937.087576, F=8041.869843, G=17646.01376, H=21718.17079, I=40747.18127, J=26020.82726, K=16749.627, L=16800.8491, M=28223.3776, N=9194.367113
    B  =index(A34:ZX34,,match($A$3,$A$1:$ZX$1,0))   <- as written in B34  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=214543.7697
[35] A="Total units of value generated"
    B  =index(A35:ZX35,,match($A$3,$A$1:$ZX$1,0))   <- as written in B35  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3714.79455
    C  =sum(D35:N35)   <- as written in C35  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3714.79455
    D:N  =product(D32:D34)   <- as written in D35  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=443.9143661, E=401.9474866, F=44.98655518, G=468.125222, H=257.0030541, I=613.6884677, J=403.0936409, K=216.2264117, L=354.2498358, M=400.7792909, N=110.7802187
[36] A="Units of value generated per dollar spent"
    B  =index(A36:ZX36,,match($A$3,$A$1:$ZX$1,0))   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.0163892015
    C:N  =C35/C15   <- as written in C36  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.0163892015, D=0.008099283541, E=0.06831772577, F=0.001753622093, G=0.04272778839, H=0.01612905074, I=0.01247507576, J=0.02407067861, K=0.02005889884, L=0.03276286811, M=0.02206478872, N=0.01433201349
[38] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(C38:Y38,,match($A$3,$C$1:$Y$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.763961825
    C:N  =C36/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C38  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=4.763961825, D=2.354274404, E=19.85838282, F=0.5097373845, G=12.41997987, H=4.688342016, I=3.626215997, J=6.99678956, K=5.830657967, L=9.523408013, M=6.413723764, N=4.165984848
[40] A="Downside adjustments — Sightsavers" [note]
[42] A="Risk of wastage"
[43] A="Double treatment" [note]
    B  =index(C43:X43,,match($A$3,$C$1:$X$1,0))   <- as written in B43  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C43   <- as written in D43  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[44] A="Ineffective goods" [note]
    B  =index(C44:X44,,match($A$3,$C$1:$X$1,0))   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C44   <- as written in D44  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[45] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C45:X45,,match($A$3,$C$1:$X$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C45   <- as written in D45  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[46] A="Total adjustment for risk of wastage"
    B  =index(C46:X46,,match($A$3,$C$1:$X$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:N  =SUM(C43:C45)   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[48] A="Quality of monitoring and evaluation"
    B  =index(C48:X48,,match($A$3,$C$1:$X$1,0))   <- as written in B48  fmt 0%
        values: B=
[49] A="Misappropriation without monitoring results" [note]
    B  =index(C49:X49,,match($A$3,$C$1:$X$1,0))   <- as written in B49  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:N  =$C49   <- as written in D49  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1
[50] A="False monitoring results" [note]
    B  =index(C50:X50,,match($A$3,$C$1:$X$1,0))   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:N  =$C50   <- as written in D50  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[51] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C51:X51,,match($A$3,$C$1:$X$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:N  =sum(C48:C50)   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15
[53] A="Confidence in funds being used for intended purpose"
[54] A="Change of priorities" [note]
    B  =index(C54:X54,,match($A$3,$C$1:$X$1,0))   <- as written in B54  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C  entered values: C=0.02  fmt 0%
    D:N  =$C54   <- as written in D54  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.02, E=0.02, F=0.02, G=0.02, H=0.02, I=0.02, J=0.02, K=0.02, L=0.02, M=0.02, N=0.02
[55] A="Non-funding bottlenecks" [note]
    B  =index(C55:X55,,match($A$3,$C$1:$X$1,0))   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:N  =$C55   <- as written in D55  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[56] A="Within-org fungibility" [note]
    B  =index(C56:X56,,match($A$3,$C$1:$X$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:N  =$C56   <- as written in D56  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05
[57] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C57:X57,,match($A$3,$C$1:$X$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.07
    C:N  =sum(C54:C56)   <- as written in C57  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.07, D=0.07, E=0.07, F=0.07, G=0.07, H=0.07, I=0.07, J=0.07, K=0.07, L=0.07, M=0.07, N=0.07
[59] A="Total downside adjustment factor"
    B  =index(C59:X59,,match($A$3,$C$1:$X$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.78
    C:N  =1-sum(C46,C51,C57)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.78, D=0.78, E=0.78, F=0.78, G=0.78, H=0.78, I=0.78, J=0.78, K=0.78, L=0.78, M=0.78, N=0.78
[61] A="Results after downside adjustments"
[62] A="Total units of value generated"
    B  =index(C62:X62,,match($A$3,$C$1:$X$1,0))   <- as written in B62  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2897.539749
    C  =sum(D62:N62)   <- as written in C62  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2897.539749
    D:N  =D35*D59   <- as written in D62  (pattern 3 of 3 in this row)  fmt 0
        values: D=346.2532056, E=313.5190396, F=35.08951304, G=365.1376732, H=200.4623822, I=478.6770048, J=314.4130399, K=168.6566011, L=276.3148719, M=312.6078469, N=86.40857057
[63] A="Units of value per dollar spent"
    B  =index(C63:X63,,match($A$3,$C$1:$X$1,0))   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01278357717
    C:N  =C62/C15   <- as written in C63  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01278357717, D=0.006317441162, E=0.0532878261, F=0.001367825233, G=0.03332767495, H=0.01258065958, I=0.009730559092, J=0.01877512931, K=0.0156459411, L=0.02555503712, M=0.01721053521, N=0.01117897052
[64] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(C64:X64,,match($A$3,$C$1:$X$1,0))   <- as written in B64  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=3.715890223
    C:N  =C63/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C64  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=3.715890223, D=1.836334035, E=15.4895386, F=0.3975951599, G=9.687584298, H=3.656906772, I=2.828448478, J=5.457495857, K=4.547913214, L=7.42825825, M=5.002704536, N=3.249468182
[66] A="Inclusion/exclusion — Deworming"
[67] A="Included effects"
[68]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A68; the stored result is all the export keeps
        values: A=Developmental effects
[70] A="Adjustments for excluded effects"
[71]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C71:W71,,match($A$3,$C$1:$W$1,0))   <- as written in B71  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A71),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A71)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C71  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:N  =$C71   <- as written in D71  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008
[72]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A72; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=HIV reduction
    B  =index(C72:W72,,match($A$3,$C$1:$W$1,0))   <- as written in B72  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A72),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A72)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C72  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:N  =$C72   <- as written in D72  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06
[73]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A73; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Possible increases in diseases of afflue…
    B  =index(C73:W73,,match($A$3,$C$1:$W$1,0))   <- as written in B73  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A73),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A73)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C73  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:N  =$C73   <- as written in D73  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025
[74]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Averted mortality
    B  =index(C74:W74,,match($A$3,$C$1:$W$1,0))   <- as written in B74  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A74),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A74)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C74  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.035
    D:N  =$C74   <- as written in D74  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(C75:W75,,match($A$3,$C$1:$W$1,0))   <- as written in B75  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A75),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A75)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C75  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:N  =$C75   <- as written in D75  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09
[76]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A76; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(C76:W76,,match($A$3,$C$1:$W$1,0))   <- as written in B76  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A76),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A76)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C76  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.1
    D:N  =$C76   <- as written in D76  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1
[77]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A77; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B  =index(C77:W77,,match($A$3,$C$1:$W$1,0))   <- as written in B77  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A77),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A77)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C77  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.04
    D:N  =$C77   <- as written in D77  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04
[78]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Other NTD prevention (relevant to Sights…
    B  =index(C78:W78,,match($A$3,$C$1:$W$1,0))   <- as written in B78  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A78),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A78)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C78  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.14
    D:N  =$C78   <- as written in D78  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Drug resistance
    B  =index(C79:W79,,match($A$3,$C$1:$W$1,0))   <- as written in B79  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A79),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A79)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C79  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.04
    D:N  =$C79   <- as written in D79  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Unprogrammed deworming
    B  =index(C80:W80,,match($A$3,$C$1:$W$1,0))   <- as written in B80  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A80),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A80)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C80  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.14
    D:N  =$C80   <- as written in D80  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14
[81]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A81; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(C81:W81,,match($A$3,$C$1:$W$1,0))   <- as written in B81  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A81),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A81)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C81  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:N  =$C81   <- as written in D81  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025
[82]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A82; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=General equilibrium effects
    B  =index(C82:W82,,match($A$3,$C$1:$W$1,0))   <- as written in B82  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A82),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A82)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C82  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.03
    D:N  =$C82   <- as written in D82  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03
[83]
    B  =index(C83:W83,,match($A$3,$C$1:$W$1,0))   <- as written in B83  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A83),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A83)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C83  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:N  =$C83   <- as written in D83  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=
[84] A="Total adjustment factor for excluded effects"
    B  =index(C84:W84,,match($A$3,$C$1:$W$1,0))   <- as written in B84  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:N  =1+sum(C70:C83)   <- as written in C84  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213, M=1.213, N=1.213
[85] A="Checksum"
    B  =index(C85:W85,,match($A$3,$C$1:$W$1,0))   <- as written in B85  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:N  =if(C84=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C85  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK, M=OK, N=OK
[87] A="Results after adjustments for excluded effects"
[88] A="Total units of value generated"
    B  =index(A88:ZX88,,match($A$3,$A$1:$ZX$1,0))   <- as written in B88  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3514.715715
    C  =sum(D88:N88)   <- as written in C88  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3514.715715
    D:N  =D62*D84   <- as written in D88  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=420.0051384, E=380.298595, F=42.56357931, G=442.9119975, H=243.1608696, I=580.6352068, J=381.3830174, K=204.5804572, L=335.1699396, M=379.1933183, N=104.8135961
[89] A="Units of value generated per dollar spent"
    B  =index(C89:W89,,match($A$3,$C$1:$W$1,0))   <- as written in B89  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0.01550647911
    C:N  =C88/C15   <- as written in C89  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01550647911, D=0.00766305613, E=0.06463813306, F=0.001659172008, G=0.04042646971, H=0.01526034007, I=0.01180316818, J=0.02277423186, K=0.01897852655, L=0.03099826003, M=0.0208763792, N=0.01356009124
[90] A="Cost-effectiveness in multiples of cash transfers, after adjustments for excluded effects"
    B  =index(C90:W90,,match($A$3,$C$1:$W$1,0))   <- as written in B90  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.507374841
    C:N  =C89/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C90  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=4.507374841, D=2.227473184, E=18.78881032, F=0.4822829289, G=11.75103975, H=4.435827915, I=3.430908004, J=6.619942475, K=5.516618729, L=9.010477257, M=6.068280602, N=3.941604905
[92] A="Leverage/Funging adjustment" [note]
[94] A="Cost per treatment breakdown:" [note]
[95] A="Philanthropic actors"
    B  =index(A95:ZX95,,match($A$3,$A$1:$ZX$1,0))   <- as written in B95  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.4661053554
    C  =sumproduct(D95:R95,D$24:R$24)   <- as written in C95  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.4661053554
    D:N  entered values: D=1.669937048, E=0.2072636087, F=1.967218529, G=0.1795724192, H=0.2578571711, I=0.5533497016, J=0.1761364412, K=0.1761364412, L=0.1761364412, M=0.1761364412, N=0.3084237695  fmt "$"#,##0.00
[96] A="Government financial costs"
    B  =index(A96:ZX96,,match($A$3,$A$1:$ZX$1,0))   <- as written in B96  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C  =sumproduct(D96:R96,D$24:R$24)   <- as written in C96  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0.00
[97] A="Government in-kind costs"
    B  =index(A97:ZX97,,match($A$3,$A$1:$ZX$1,0))   <- as written in B97  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.316943867
    C  =sumproduct(D97:R97,D$24:R$24)   <- as written in C97  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.316943867
    D:N  entered values: D=0.8447590783, E=0.177622531, F=0.9569978125, G=0.1862628604, H=0.2201037727, I=0.362183327, J=0.1930713209, K=0.1930713209, L=0.1930713209, M=0.1930713209, N=0.252205425  fmt "$"#,##0.00
[98] A="Donated drug costs"
    B  =index(A98:ZX98,,match($A$3,$A$1:$ZX$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2734303342
    C  =sumproduct(D98:R98,D$24:R$24)   <- as written in C98  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.2734303342
    D:N  entered values: D=0.3011674676, E=0.2071889635, F=0.2657763664, G=0.2550409217, H=0.2557182987, I=0.291744728, J=0.2743633075, K=0.2743633075, L=0.2743633075, M=0.2743633075, N=0.2800555556  fmt "$"#,##0.00
[99] A="Total costs"
    B  =index(A99:ZX99,,match($A$3,$A$1:$ZX$1,0))   <- as written in B99  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.056479557
    C:N  =sum(C95:C98)   <- as written in C99  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.056479557, D=2.815863594, E=0.5920751032, F=3.189992708, G=0.6208762012, H=0.7336792425, I=1.207277757, J=0.6435710695, K=0.6435710695, L=0.6435710695, M=0.6435710695, N=0.8406847501
[100] A="CHECKSUM"
    B  =index(A100:ZX100,,match($A$3,$A$1:$ZX$1,0))   <- as written in B100  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0
    C:N  =(C99-C22)/C99   <- as written in C100  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[102] A="Total expenditure attributable to different actors:"
[103] A="Philanthropic actors"
    B  =index(A103:ZX103,,match($A$3,$A$1:$ZX$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:N  =C14   <- as written in C103  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=32504.31992, E=2059.596631, F=15820.11537, G=3168.73738, H=5600.186079, I=22547.4406, J=4583.21591, K=2950.21969, L=2959.241769, M=4971.165288, N=2835.761364
[104] A="Government financial costs"
    B  =index(A104:ZX104,,match($A$3,$A$1:$ZX$1,0))   <- as written in B104  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D104:N104)   <- as written in C104  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:N  =(D96/D95)*D103   <- as written in D104  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[105] A="Government in-kind costs"
    B  =index(A105:ZX105,,match($A$3,$A$1:$ZX$1,0))   <- as written in B105  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=67998.33198
    C  =sum(D105:N105)   <- as written in C105  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=67998.33198
    D:N  =(D97/D95)*D103   <- as written in D105  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=16442.72721, E=1765.050646, F=7696.051848, G=3286.796997, H=4780.251327, I=14757.94968, J=5023.875489, K=3233.872608, L=3243.762127, M=5449.124792, N=2318.869266
[106] A="Donated drug costs"
    B  =index(A106:ZX106,,match($A$3,$A$1:$ZX$1,0))   <- as written in B106  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=58662.77463
    C  =sum(D106:N106)   <- as written in C106  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=58662.77463
    D:N  =(D98/D95)*D103   <- as written in D106  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5862.043557, E=2058.854875, F=2137.338946, G=4500.455614, H=5553.733683, I=11887.77532, J=7139.160231, K=4595.483062, L=4609.536527, M=7743.459227, N=2574.93359
[107] A="Total expenditure"
    B  =index(A107:ZX107,,match($A$3,$A$1:$ZX$1,0))   <- as written in B107  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=226661.1066
    C:N  =sum(C103:C106)   <- as written in C107  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=226661.1066, D=54809.09069, E=5883.502152, F=25653.50616, G=10955.98999, H=15934.17109, I=49193.1656, J=16746.25163, K=10779.57536, L=10812.54042, M=18163.74931, N=7729.564219
[109] A="Upstream / downstream expenditure"
[110] A="Expenditure causally upstream of our donation" [note]
    B  =index(A110:ZX110,,match($A$3,$A$1:$ZX$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:N  =C103+C104   <- as written in C110  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=32504.31992, E=2059.596631, F=15820.11537, G=3168.73738, H=5600.186079, I=22547.4406, J=4583.21591, K=2950.21969, L=2959.241769, M=4971.165288, N=2835.761364
[111] A="Expenditure causally downstream of our donation" [note]
    B  =index(A111:ZX111,,match($A$3,$A$1:$ZX$1,0))   <- as written in B111  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=126661.1066
    C:N  =C105+C106   <- as written in C111  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=126661.1066, D=22304.77076, E=3823.905521, F=9833.390793, G=7787.252611, H=10333.98501, I=26645.725, J=12163.03572, K=7829.35567, L=7853.298654, M=13192.58402, N=4893.802856
[113] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[114] A="Domestic government financial costs"
    B  =index(A114:L114,,match($A$3,$A$1:$L$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:N  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C114  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507, I=0.003577681507, J=0.003577681507, K=0.003577681507, L=0.003577681507, M=0.003577681507, N=0.003577681507
[115] A="Domestic government in-kind costs"
    B  =index(A115:L115,,match($A$3,$A$1:$L$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:N  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C115  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507, I=0.003577681507, J=0.003577681507, K=0.003577681507, L=0.003577681507, M=0.003577681507, N=0.003577681507
[116] A="Donated drug costs"
    B  =index(A116:L116,,match($A$3,$A$1:$L$1,0))   <- as written in B116  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00524276989
    C:N  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$34   <- as written in C116  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00524276989, D=0.00524276989, E=0.00524276989, F=0.00524276989, G=0.00524276989, H=0.00524276989, I=0.00524276989, J=0.00524276989, K=0.00524276989, L=0.00524276989, M=0.00524276989, N=0.00524276989
[118] A="Probability of scenarios in absence of philanthropic spending"
[119] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A119:ZX119,,match($A$3,$A$1:$ZX$1,0))   <- as written in B119  fmt 0%
        values: B=0.2
    C:N  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2  fmt 0%
[120] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A120:ZX120,,match($A$3,$A$1:$ZX$1,0))   <- as written in B120  fmt 0%
        values: B=0
    C:N  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[121] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A121:ZX121,,match($A$3,$A$1:$ZX$1,0))   <- as written in B121  fmt 0%
        values: B=0.8
    C:N  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8  fmt 0%
[123] A="What fraction of the program would still happen?"
[124] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A124:ZX124,,match($A$3,$A$1:$ZX$1,0))   <- as written in B124  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=1
    C:N  =1   <- as written in C124  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1
[125] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A125:ZX125,,match($A$3,$A$1:$ZX$1,0))   <- as written in B125  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0
    C:N  =C104/C110   <- as written in C125  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[126] A="Scenario 4: Distributions would go unfunded"
    B  =index(A126:ZX126,,match($A$3,$A$1:$ZX$1,0))   <- as written in B126
        values: B=0
    C:D  entered values: C=0, D=0
    E:N  entered values: E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt 0%
[128] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[129] A="Scenario 1: Government costs would replace philanthropic costs"
[130] A="Government financial"
    B  =index(A130:ZX130,,match($A$3,$A$1:$ZX$1,0))   <- as written in B130  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sumif(D130:R130,"<>#DIV/0!")   <- as written in C130  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:N  =D103   <- as written in D130  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=32504.31992, E=2059.596631, F=15820.11537, G=3168.73738, H=5600.186079, I=22547.4406, J=4583.21591, K=2950.21969, L=2959.241769, M=4971.165288, N=2835.761364
[131] A="Government in-kind"
    B  =index(A131:ZX131,,match($A$3,$A$1:$ZX$1,0))   <- as written in B131  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D131:R131,"<>#DIV/0!")   <- as written in C131  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[132] A="Donated drugs"
    B  =index(A132:ZX132,,match($A$3,$A$1:$ZX$1,0))   <- as written in B132  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D132:R132,"<>#DIV/0!")   <- as written in C132  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[134] A="Scenario 3: Government financial costs would stay the same"
[135] A="Government financial"
    B  =index(A135:ZX135,,match($A$3,$A$1:$ZX$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D135:R135,"<>#DIV/0!")   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:N  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0  fmt "$"#,##0
[136] A="Government in-kind" [note]
    B  =index(A136:ZX136,,match($A$3,$A$1:$ZX$1,0))   <- as written in B136  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-67998.33198
    C  =sumif(D136:R136,"<>#DIV/0!")   <- as written in C136  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-67998.33198
    D:N  =(D105-D125*D105)*-1   <- as written in D136  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-16442.72721, E=-1765.050646, F=-7696.051848, G=-3286.796997, H=-4780.251327, I=-14757.94968, J=-5023.875489, K=-3233.872608, L=-3243.762127, M=-5449.124792, N=-2318.869266
[137] A="Donated drugs" [note]
    B  =index(A137:ZX137,,match($A$3,$A$1:$ZX$1,0))   <- as written in B137  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-58662.77463
    C  =sumif(D137:R137,"<>#DIV/0!")   <- as written in C137  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-58662.77463
    D:N  =(D106-D106*D125)*-1   <- as written in D137  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-5862.043557, E=-2058.854875, F=-2137.338946, G=-4500.455614, H=-5553.733683, I=-11887.77532, J=-7139.160231, K=-4595.483062, L=-4609.536527, M=-7743.459227, N=-2574.93359
[139] A="Scenario 4: Distributions would go unfunded"
[140] A="Government financial"
    B  =index(A140:ZX140,,match($A$3,$A$1:$ZX$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D140:R140,"<>#DIV/0!")   <- as written in C140  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:N  =-D104   <- as written in D140  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[141] A="Government in-kind" [note]
    B  =index(A141:ZX141,,match($A$3,$A$1:$ZX$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-67998.33198
    C  =sumif(D141:R141,"<>#DIV/0!")   <- as written in C141  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-67998.33198
    D:N  =-D105   <- as written in D141  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-16442.72721, E=-1765.050646, F=-7696.051848, G=-3286.796997, H=-4780.251327, I=-14757.94968, J=-5023.875489, K=-3233.872608, L=-3243.762127, M=-5449.124792, N=-2318.869266
[142] A="Donated drugs" [note]
    B  =index(A142:ZX142,,match($A$3,$A$1:$ZX$1,0))   <- as written in B142  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-58662.77463
    C  =sumif(D142:R142,"<>#DIV/0!")   <- as written in C142  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-58662.77463
    D:N  =-D106   <- as written in D142  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-5862.043557, E=-2058.854875, F=-2137.338946, G=-4500.455614, H=-5553.733683, I=-11887.77532, J=-7139.160231, K=-4595.483062, L=-4609.536527, M=-7743.459227, N=-2574.93359
[144] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[145] A="Scenario 1: Government costs would replace philanthropic costs"
[146] A="Government financial"
    B  =index(A146:ZX146,,match($A$3,$A$1:$ZX$1,0))   <- as written in B146  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1355.493426
    C  =sumif(D146:R146,"<>#DIV/0!")   <- as written in C146  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1355.493426
    D:N  =D130*D$36   <- as written in D146  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=263.2617034, E=140.7069579, F=27.74250383, G=135.3931403, H=90.32568545, I=281.2810297, J=110.3211172, K=59.17815832, L=96.95324776, M=109.6877118, N=40.64217012
[147] A="Government in-kind"
    B  =index(A147:ZX147,,match($A$3,$A$1:$ZX$1,0))   <- as written in B147  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D147:R147,"<>#DIV/0!")   <- as written in C147  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D131*D$36   <- as written in D147  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[148] A="Donated drugs"
    B  =index(A148:ZX148,,match($A$3,$A$1:$ZX$1,0))   <- as written in B148  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D148:R148,"<>#DIV/0!")   <- as written in C148  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D132*D$36   <- as written in D148  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[150] A="Scenario 3: Government financial costs would stay the same"
[151] A="Government financial"
    B  =index(A151:ZX151,,match($A$3,$A$1:$ZX$1,0))   <- as written in B151  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D151:R151,"<>#DIV/0!")   <- as written in C151  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D135*D$36   <- as written in D151  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[152] A="Government in-kind"
    B  =index(A152:ZX152,,match($A$3,$A$1:$ZX$1,0))   <- as written in B152  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1114.438365
    C  =sumif(D152:R152,"<>#DIV/0!")   <- as written in C152  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1114.438365
    D:N  =D136*D$36   <- as written in D152  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-133.1743098, E=-120.584246, F=-13.49596655, G=-140.4375666, H=-77.10091622, I=-184.1065403, J=-120.9280923, K=-64.86792351, L=-106.2749507, M=-120.2337873, N=-33.2340656
[153] A="Donated drugs"
    B  =index(A153:ZX153,,match($A$3,$A$1:$ZX$1,0))   <- as written in B153  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1244.862759
    C  =sumif(D153:R153,"<>#DIV/0!")   <- as written in C153  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1244.862759
    D:N  =D137*D$36   <- as written in D153  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-47.4783529, E=-140.6562828, F=-3.748084796, G=-192.2945151, H=-89.5764524, I=-148.3008977, J=-171.8444315, K=-92.18032987, L=-151.0216373, M=-170.8577918, N=-36.90398295
[155] A="Scenario 4: Distributions would go unfunded"
[156] A="Government financial"
    B  =index(A156:ZX156,,match($A$3,$A$1:$ZX$1,0))   <- as written in B156  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D156:R156,"<>#DIV/0!")   <- as written in C156  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =D140*D$36   <- as written in D156  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[157] A="Government in-kind"
    B  =index(A157:ZX157,,match($A$3,$A$1:$ZX$1,0))   <- as written in B157  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1114.438365
    C  =sumif(D157:R157,"<>#DIV/0!")   <- as written in C157  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1114.438365
    D:N  =D141*D$36   <- as written in D157  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-133.1743098, E=-120.584246, F=-13.49596655, G=-140.4375666, H=-77.10091622, I=-184.1065403, J=-120.9280923, K=-64.86792351, L=-106.2749507, M=-120.2337873, N=-33.2340656
[158] A="Donated drugs"
    B  =index(A158:ZX158,,match($A$3,$A$1:$ZX$1,0))   <- as written in B158  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1244.862759
    C  =sumif(D158:R158,"<>#DIV/0!")   <- as written in C158  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1244.862759
    D:N  =D142*D$36   <- as written in D158  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-47.4783529, E=-140.6562828, F=-3.748084796, G=-192.2945151, H=-89.5764524, I=-148.3008977, J=-171.8444315, K=-92.18032987, L=-151.0216373, M=-170.8577918, N=-36.90398295
[161] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[162] A="Scenario 1: Government costs would replace philanthropic costs"
[163] A="Government financial"
    B  =index(A163:ZX163,,match($A$3,$A$1:$ZX$1,0))   <- as written in B163  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-357.7681507
    C  =sumif(D163:R163,"<>#DIV/0!")   <- as written in C163  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-357.7681507
    D:N  =-D130*D114   <- as written in D163  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-116.2901043, E=-7.368580779, F=-56.59933418, G=-11.33673313, H=-20.03568217, I=-80.66756126, J=-16.3972868, K=-10.55494643, L=-10.58722455, M=-17.78524612, N=-10.14545099
[164] A="Government in-kind"
    B  =index(A164:ZX164,,match($A$3,$A$1:$ZX$1,0))   <- as written in B164  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D164:R164,"<>#DIV/0!")   <- as written in C164  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D131*D115   <- as written in D164  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[165] A="Donated drugs"
    B  =index(A165:ZX165,,match($A$3,$A$1:$ZX$1,0))   <- as written in B165  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D165:R165,"<>#DIV/0!")   <- as written in C165  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D132*D116   <- as written in D165  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[167] A="Scenario 3: Government financial costs would stay the same"
[168] A="Government financial"
    B  =index(A168:ZX168,,match($A$3,$A$1:$ZX$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D168:R168,"<>#DIV/0!")   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D135*D114   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[169] A="Government in-kind"
    B  =index(A169:ZX169,,match($A$3,$A$1:$ZX$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=243.2763748
    C  =sumif(D169:R169,"<>#DIV/0!")   <- as written in C169  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=243.2763748
    D:N  =-D136*D115   <- as written in D169  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=58.82684105, E=6.314789054, F=27.53402237, G=11.75911283, H=17.10221677, I=52.79924365, J=17.97382643, K=11.56976623, L=11.60514777, M=19.495233, N=8.296175689
[170] A="Donated drugs"
    B  =index(A170:ZX170,,match($A$3,$A$1:$ZX$1,0))   <- as written in B170  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=307.5554285
    C  =sumif(D170:R170,"<>#DIV/0!")   <- as written in C170  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=307.5554285
    D:N  =-D137*D116   <- as written in D170  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=30.73334546, E=10.79410235, F=11.20557627, G=23.59485318, H=29.11694773, I=62.3248705, J=37.4289743, K=24.09306023, L=24.16673931, M=40.59717488, N=13.49978429
[171]
    B  =index(A171:ZX171,,match($A$3,$A$1:$ZX$1,0))   <- as written in B171  fmt #,##0
        values: B=
[172] A="Scenario 4: Distributions would go unfunded"
[173] A="Government financial"
    B  =index(A173:ZX173,,match($A$3,$A$1:$ZX$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D173:R173,"<>#DIV/0!")   <- as written in C173  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:N  =-D140*D114   <- as written in D173  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0
[174] A="Government in-kind"
    B  =index(A174:ZX174,,match($A$3,$A$1:$ZX$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=243.2763748
    C  =sumif(D174:R174,"<>#DIV/0!")   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=243.2763748
    D:N  =-D141*D115   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=58.82684105, E=6.314789054, F=27.53402237, G=11.75911283, H=17.10221677, I=52.79924365, J=17.97382643, K=11.56976623, L=11.60514777, M=19.495233, N=8.296175689
[175] A="Donated drugs"
    B  =index(A175:ZX175,,match($A$3,$A$1:$ZX$1,0))   <- as written in B175  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=307.5554285
    C  =sumif(D175:R175,"<>#DIV/0!")   <- as written in C175  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=307.5554285
    D:N  =-D142*D116   <- as written in D175  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=30.73334546, E=10.79410235, F=11.20557627, G=23.59485318, H=29.11694773, I=62.3248705, J=37.4289743, K=24.09306023, L=24.16673931, M=40.59717488, N=13.49978429
[178] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[179] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A179:ZX179,,match($A$3,$A$1:$ZX$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=997.7252749
    C  =sumif(D179:R179,"<>#DIV/0!")   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=997.7252749
    D:N  =sum(D146:D148,D163:D165)   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=146.9715991, E=133.3383771, F=-28.85683035, G=124.0564071, H=70.29000328, I=200.6134684, J=93.92383036, K=48.62321189, L=86.36602321, M=91.90246568, N=30.49671913
[180] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A180:ZX180,,match($A$3,$A$1:$ZX$1,0))   <- as written in B180  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1808.469321
    C  =sumif(D180:R180,"<>#DIV/0!")   <- as written in C180  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1808.469321
    D:N  =sum(D151:D153,D168:D170)   <- as written in D180  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-91.09247623, E=-244.1316374, F=21.49554729, G=-297.3781157, H=-120.4582041, I=-217.2833238, J=-237.369723, K=-121.3854269, L=-221.5247009, M=-230.9991712, N=-48.34208857
[181] A="Scenario 4: Distributions would go unfunded"
    B  =index(A181:ZX181,,match($A$3,$A$1:$ZX$1,0))   <- as written in B181  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1808.469321
    C  =sumif(D181:R181,"<>#DIV/0!")   <- as written in C181  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1808.469321
    D:N  =sum(D156:D158,D173:D175)   <- as written in D181  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-91.09247623, E=-244.1316374, F=21.49554729, G=-297.3781157, H=-120.4582041, I=-217.2833238, J=-237.369723, K=-121.3854269, L=-221.5247009, M=-230.9991712, N=-48.34208857
[183] A="Net units of value created by philanthropic spending"
[184] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A184:ZX184,,match($A$3,$A$1:$ZX$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=284.7612748
    C  =sumif(D184:R184,"<>#DIV/0!")   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=284.7612748
    D:N  =D$8*D$88-D179   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=102.1108289, E=-0.2098959704, F=55.10512293, G=4.044458591, H=15.17074075, I=65.51776501, J=10.45539143, K=7.367610819, L=5.365322626, M=11.87746596, N=7.956463706
[185] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A185:ZX185,,match($A$3,$A$1:$ZX$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3090.95587
    C  =sumif(D185:R185,"<>#DIV/0!")   <- as written in C185  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3090.95587
    D:N  =D$8*D$88-D180   <- as written in D185  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=340.1749043, E=377.2601185, F=4.752745279, G=425.4789814, H=205.9189481, I=483.4145572, J=341.7489448, K=177.3762496, L=313.2560467, M=334.7791029, N=86.79527141
[186] A="Scenario 4: Distributions would go unfunded"
    B  =index(A186:ZX186,,match($A$3,$A$1:$ZX$1,0))   <- as written in B186  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3090.95587
    C  =sumif(D186:R186,"<>#DIV/0!")   <- as written in C186  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3090.95587
    D:N  =D$8*D$88-D181   <- as written in D186  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=340.1749043, E=377.2601185, F=4.752745279, G=425.4789814, H=205.9189481, I=483.4145572, J=341.7489448, K=177.3762496, L=313.2560467, M=334.7791029, N=86.79527141
[187] A="Overall"
    B  =index(A187:N187,,match($A$3,$A$1:$N$1,0))   <- as written in B187  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=2529.716951
    C  =SUM(D187:N187)   <- as written in C187  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=2529.716951
    D:N  =SUMPRODUCT(D184:D186,D119:D121)   <- as written in D187  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=292.5620892, E=301.7661156, F=14.82322081, G=341.1920769, H=167.7693067, I=399.8351988, J=275.4902341, K=143.3745219, L=251.6779019, M=270.1987755, N=71.02750987
[189] A="Results after leverage / funging"
[191] A="Total units of value generated, after accounting for leverage/funging"
    B  =index(A191:ZX191,,match($A$3,$A$1:$ZX$1,0))   <- as written in B191  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2529.716951
    C:N  =C187   <- as written in C191  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=2529.716951, D=292.5620892, E=301.7661156, F=14.82322081, G=341.1920769, H=167.7693067, I=399.8351988, J=275.4902341, K=143.3745219, L=251.6779019, M=270.1987755, N=71.02750987
[192] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A192:ZX192,,match($A$3,$A$1:$ZX$1,0))   <- as written in B192  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.02529716951
    C:N  =C191/C103   <- as written in C192  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.02529716951, D=0.009000714056, E=0.1465170951, F=0.0009369856329, G=0.107674457, H=0.02995780931, I=0.01773306363, J=0.06010850013, K=0.04859791369, L=0.08504810408, M=0.05435320691, N=0.02504706876
[193] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =index(A193:ZX193,,match($A$3,$A$1:$ZX$1,0))   <- as written in B193  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3953.011421
    C:N  =index('Moral weights'!$A$1:$ZU$28,match("Value assigned to averting the death of an individual under 5",'Moral weights'!$A$1:$A$28,0),match($B1,'Moral weights'!$A$1:$ZU1,0))/C192   <- as written in C193  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=3953.011421, D=11110.22963, E=682.5142138, F=106725.2223, G=928.7253706, H=3338.02779, I=5639.183511, J=1663.658214, K=2057.701502, L=1175.805164, M=1839.817845, N=3992.48315
[195] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging"
    B  =index(C195:F195,,match($A$3,$C$1:$F$1,0))   <- as written in B195  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=7.353302099
    C:N  =C192/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C195  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=7.353302099, D=2.616299406, E=42.58913088, F=0.2723600527, G=31.29847434, H=8.708042296, I=5.154591463, J=17.47215079, K=14.12628953, L=24.72151685, M=15.79922016, N=7.280603596
[196] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C196:F,,match($A$3,$C$1:$F$1,0))   <- as written in B196  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6313935182
    C:N  =(C195-C90)/C90   <- as written in C196  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.6313935182, D=0.1745593276, E=1.26672845, F=-0.4352691411, G=1.663464255, H=0.9631154463, I=0.5023986237, J=1.639320637, K=1.560678964, L=1.743641224, M=1.603574422, N=0.8471165355
```
