# SCI Foundation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - SCI Foundation" | B="Active" | C="Overall" | D="Ethiopia" | E="DRC" | F="Madagascar" | G="Tanzania" | H="Cote d'Ivoire" | I="Uganda" | J="Liberia" | K="Burundi" | L="Zanzibar-Pemba" | M="Zanzibar-Unguja" | N="Sudan" | O="Niger" | P="Mauritania" | Q="Malawi"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C11   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:J7,,match($A$3,$A$1:$J$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:Q7)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1
    D:Q  entered values: D=0.234098257, E=0.07303208945, F=0.1314946798, G=0.166069208, H=0.05870864955, I=0.1296520503, J=0.01252110897, K=0.03763503353, L=0.00398078804, M=0.01496665991, N=0.09518457198, O=0.013281741, P=0.007996010904, Q=0.02137915168  fmt 0%
[8] A="Percentage of total costs covered by SCI Foundation" [note]
    B  =index(A8:J8,,match($A$3,$A$1:$J$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3881312022
    C  =C15/C16   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3881312022
    D:Q  entered values: D=0.3881312022, E=0.3881312022, F=0.3881312022, G=0.3881312022, H=0.3881312022, I=0.3881312022, J=0.3881312022, K=0.3881312022, L=0.3881312022, M=0.3881312022, N=0.3881312022, O=0.3881312022, P=0.3881312022, Q=0.3881312022  fmt 0%
[9] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B  =index(A9:J9,,match($A$3,$A$1:$J$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  =sumproduct(D9:J9,$D$16:$J$16)/sum($D$16:$J$16)   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt 0%
[10] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B  =index(A10:J10,,match($A$3,$A$1:$J$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =sumproduct(D10:J10,$D$16:$J$16)/sum($D$16:$J$16)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:Q  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3  fmt 0%
[11] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A11:J11,,match($A$3,$A$1:$J$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3118687978
    C  =sumproduct(D11:J11,$D$16:$J$16)/sum($D$16:$J$16)   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3118687978
    D:Q  entered values: D=0.3118687978, E=0.3118687978, F=0.3118687978, G=0.3118687978, H=0.3118687978, I=0.3118687978, J=0.3118687978, K=0.3118687978, L=0.3118687978, M=0.3118687978, N=0.3118687978, O=0.3118687978, P=0.3118687978, Q=0.3118687978  fmt 0%
[13] A="Number of children dewormed per year with hypothetical donation (SCI Foundation)"
[15] A="Donation to SCI Foundation (arbitrary size)" [note]
    B  =index(A15:J15,,match($A$3,$A$1:$J$1,0))   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:Q  =$C$15*D7   <- as written in D15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=23409.8257, E=7303.208945, F=13149.46798, G=16606.9208, H=5870.864955, I=12965.20503, J=1252.110897, K=3763.503353, L=398.078804, M=1496.665991, N=9518.457198, O=1328.1741, P=799.6010904, Q=2137.915168
[16] A="Total amount spent on the program by all contributors" [note]
    B  =index(A16:J16,,match($A$3,$A$1:$J$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=257644.8362
    C  =sum(D16:Q16)   <- as written in C16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=257644.8362
    D:Q  =D15/D8   <- as written in D16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=60314.20707, E=18816.34072, F=33878.92523, G=42786.87388, H=15125.98039, I=33404.18126, J=3225.999069, K=9696.472049, L=1025.629482, M=3856.082642, N=24523.81345, O=3421.971985, P=2060.130919, Q=5508.228034
[17] A="Proportion of deworming going to children — SCI" [note]
    B  =index(A17:J17,,match($A$3,$A$1:$J$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7862707986
    C  =sumproduct(D17:Q17,D25:Q25)   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.7862707986
    D:Q  entered values: D=0.7284988187, E=0.9373111284, F=1, G=0.9081686885, H=1, I=0.4579446667, J=0.7058896864, K=1, L=0.2530825514, M=0.2530825514, N=0.7203359148, O=0.3824293866, P=1, Q=0.6535351615  fmt 0%
[18] A="Worm burden adjustment — SCI" [note]
    B  =index(A18:J18,,match($A$3,$A$1:$J$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.07209054889
    C  =sumproduct(D18:Q18,D25:Q25)   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.07209054889
    D:Q  entered values: D=0.03967802391, E=0.1777196918, F=0.178456373, G=0.04854878628, H=0.06447687707, I=0.009041740638, J=0.1150409064, K=0.08810811555, L=0.02268251081, M=0.004200464966, N=0.05121998024, O=0.04288776946, P=0.178456373, Q=0.07274056035  fmt 0.0%
[19] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A19:J19,,match($A$3,$A$1:$J$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.2291896943
    C  ='Deworm the World'!C25   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.2291896943
    D:Q  =$C$19   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943, J=0.2291896943, K=0.2291896943, L=0.2291896943, M=0.2291896943, N=0.2291896943, O=0.2291896943, P=0.2291896943, Q=0.2291896943
[20] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — SCI"
    B  =index(A20:J20,,match($A$3,$A$1:$J$1,0))   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: B=0.01299108918
    C:Q  =C19*C17*C18   <- as written in C20  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: C=0.01299108918, D=0.006624818309, E=0.03817810868, F=0.04090036157, G=0.01010508537, H=0.01477743574, I=0.000948986722, J=0.01861162171, K=0.02019347206, L=0.001315674374, M=0.0002436434026, N=0.008456089296, O=0.003759064709, P=0.04090036157, Q=0.01089533746
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A21:J21,,match($A$3,$A$1:$J$1,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights and discount rate'!$A$1:$ZU$35,match($A21,'Moral weights and discount rate'!$A$1:$A$35,0),match('Deworm the World'!B$1,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in C21  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:Q  =$C$21   <- as written in D21  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041
[22] A="Units of value from each year of deworming — SCI"
    B  =index(A22:J22,,match($A$3,$A$1:$J$1,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.01874217994
    C  =(C20*$C$21)   <- as written in C22  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.01874217994
    D:Q  =(D20*D21)   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.009557592521, E=0.05507936807, F=0.0590067488, G=0.01457855654, H=0.02131933326, I=0.001369098438, J=0.02685089435, K=0.02913302201, L=0.001898116895, M=0.0003515031287, N=0.01219955809, O=0.005423184014, P=0.0590067488, Q=0.01571864932
[23] A="Cost per person dewormed (per year) — SCI" [note]
    B  =index(A23:J23,,match($A$3,$A$1:$J$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.028966226
    C  entered values: C=1.028966226  fmt "$"#,##0.00
    D:Q  =$C$23   <- as written in D23  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=1.028966226, E=1.028966226, F=1.028966226, G=1.028966226, H=1.028966226, I=1.028966226, J=1.028966226, K=1.028966226, L=1.028966226, M=1.028966226, N=1.028966226, O=1.028966226, P=1.028966226, Q=1.028966226
[24] A="Total number of children dewormed (per year) — SCI"
    B  =index(A24:J24,,match($A$3,$A$1:$J$1,0))   <- as written in B24  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=250391.927
    C  =sum(D24:Q24)   <- as written in C24  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=250391.927
    D:Q  =D16/D23   <- as written in D24  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=58616.31366, E=18286.64561, F=32925.20625, G=41582.38899, H=14700.17189, I=32463.8267, J=3135.184602, K=9423.508567, L=996.757188, M=3747.530816, N=23833.44839, O=3325.640724, P=2002.136578, Q=5353.166987
[25] A="Percentage of children dewormed (per year) in each country"
    B  =index(A25:J25,,match($A$3,$A$1:$J$1,0))   <- as written in B25  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D25:Q25)   <- as written in C25  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:Q  =D24/$C$24   <- as written in D25  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.234098257, E=0.07303208945, F=0.1314946798, G=0.166069208, H=0.05870864955, I=0.1296520503, J=0.01252110897, K=0.03763503353, L=0.00398078804, M=0.01496665991, N=0.09518457198, O=0.013281741, P=0.007996010904, Q=0.02137915168
[28] A="Intuition check"
[30] A="Aggregate adjustment to Miguel and Kremer development effect — SCI"
    B  =index(A30:J30,,match($A$3,$A$1:$J$1,0))   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.00843459422
    C:Q  =product('Deworm the World'!C11:C12,C18)   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.00843459422, D=0.004642328797, E=0.02079320394, F=0.02087939564, G=0.005680207995, H=0.007543794618, I=0.001057883655, J=0.1150409064, K=0.08810811555, L=0.02268251081, M=0.004200464966, N=0.05121998024, O=0.04288776946, P=0.178456373, Q=0.07274056035
[32] A="Initial results"
[34]
    A,C:Q  =A20   <- as written in A34  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, C=0.01299108918, D=0.006624818309, E=0.03817810868, F=0.04090036157, G=0.01010508537, H=0.01477743574, I=0.000948986722, J=0.01861162171, K=0.02019347206, L=0.001315674374, M=0.0002436434026, N=0.008456089296, O=0.003759064709, P=0.04090036157, Q=0.01089533746
    B  =index(A34:J34,,match($A$3,$A$1:$J$1,0))   <- as written in B34  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.01299108918
[35]
    A,C:Q  =A21   <- as written in A35  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041
    B  =index(A35:J35,,match($A$3,$A$1:$J$1,0))   <- as written in B35  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[36]
    A,C:Q  =A24   <- as written in A36  (pattern 1 of 2 in this row)
        values: A=Total number of children dewormed (per y…, C=250391.927, D=58616.31366, E=18286.64561, F=32925.20625, G=41582.38899, H=14700.17189, I=32463.8267, J=3135.184602, K=9423.508567, L=996.757188, M=3747.530816, N=23833.44839, O=3325.640724, P=2002.136578, Q=5353.166987
    B  =index(A36:J36,,match($A$3,$A$1:$J$1,0))   <- as written in B36  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=250391.927
[37] A="Total units of value generated, before accounting for leverage and funging"
    B  =index(A37:J37,,match($A$3,$A$1:$J$1,0))   <- as written in B37  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5347.316595
    C  =sum(D37:Q37)   <- as written in C37  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5347.316595
    D:Q  =product(D34:D36)   <- as written in D37  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=560.230841, E=1007.216884, F=1942.809375, G=606.2112091, H=313.3978635, I=44.44617442, J=84.1825105, K=274.5352824, L=1.891961659, M=1.317268807, N=290.7575382, O=18.03556161, P=118.1395701, Q=84.14455461
[38] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(A38:J38,,match($A$3,$A$1:$J$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02075460418
    C:Q  =C37/C16   <- as written in C38  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.02075460418, D=0.009288538609, E=0.05352883958, F=0.05734566139, G=0.01416815846, H=0.0207191769, I=0.001330557216, J=0.02609502009, K=0.02831290402, L=0.001844683379, M=0.0003416080331, N=0.01185613073, O=0.005270517025, P=0.05734566139, Q=0.01527615671
[40] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(A40:J40,,match($A$3,$A$1:$J$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=6.033592255
    C:Q  =C38/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=6.033592255, D=2.70028058, E=15.56142382, F=16.671016, G=4.118839868, H=6.023293153, I=0.3868076521, J=7.586110037, K=8.230873348, L=0.5362697958, M=0.09930922145, N=3.446707916, O=1.532197407, P=16.671016, Q=4.440947174
[42] A="Downside adjustments — SCI" [note]
[44] A="Risk of wastage"
[45] A="Double treatment" [note]
    B  =index(C45:AE45,,match($A$3,$C$1:$AE$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C45   <- as written in D45  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[46] A="Ineffective goods" [note]
    B  =index(C46:AE46,,match($A$3,$C$1:$AE$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C46   <- as written in D46  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[47] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C47:AE47,,match($A$3,$C$1:$AE$1,0))   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C47   <- as written in D47  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[48] A="Total adjustment for risk of wastage"
    B  =index(C48:AE48,,match($A$3,$C$1:$AE$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:Q  =SUM(C45:C47)   <- as written in C48  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[50] A="Quality of monitoring and evaluation"
    B  =index(C50:AE50,,match($A$3,$C$1:$AE$1,0))   <- as written in B50  fmt 0%
        values: B=
[51] A="Misappropriation without monitoring results" [note]
    B  =index(C51:AE51,,match($A$3,$C$1:$AE$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:Q  =$C51   <- as written in D51  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1
[52] A="False monitoring results" [note]
    B  =index(C52:AE52,,match($A$3,$C$1:$AE$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:Q  =$C52   <- as written in D52  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05, Q=0.05
[53] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C53:AE53,,match($A$3,$C$1:$AE$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:Q  =sum(C50:C52)   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15, Q=0.15
[55] A="Confidence in funds being used for intended purpose"
[56] A="Change of priorities" [note]
    B  =index(C56:AE56,,match($A$3,$C$1:$AE$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C56   <- as written in D56  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[57] A="Non-funding bottlenecks" [note]
    B  =index(C57:AE57,,match($A$3,$C$1:$AE$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C57   <- as written in D57  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[58] A="Within-org fungibility" [note]
    B  =index(C58:AE58,,match($A$3,$C$1:$AE$1,0))   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:Q  =$C58   <- as written in D58  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[59] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C59:AE59,,match($A$3,$C$1:$AE$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:Q  =sum(C56:C58)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[61] A="Total downside adjustment factor"
    B  =index(C61:AE61,,match($A$3,$C$1:$AE$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C:Q  =1-sum(C48,C53,C59)   <- as written in C61  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85, Q=0.85
[63] A="Results after downside adjustments"
[65] A="Total units of value generated"
    B  =index(A65:J65,,match($A$3,$A$1:$J$1,0))   <- as written in B65  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4545.219106
    C  =sum(D65:Q65)   <- as written in C65  (pattern 2 of 3 in this row)  fmt 0
        values: C=4545.219106
    D:Q  =D37*D61   <- as written in D65  (pattern 3 of 3 in this row)  fmt 0
        values: D=476.1962149, E=856.1343515, F=1651.387968, G=515.2795277, H=266.388184, I=37.77924826, J=71.55513392, K=233.3549901, L=1.60816741, M=1.119678486, N=247.1439075, O=15.33022737, P=100.4186346, Q=71.52287142
[66] A="Units of value per dollar spent"
    B  =index(A66:J66,,match($A$3,$A$1:$J$1,0))   <- as written in B66  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01764141356
    C:Q  =C65/C16   <- as written in C66  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01764141356, D=0.007895257818, E=0.04549951365, F=0.04874381218, G=0.01204293469, H=0.01761130036, I=0.001130973634, J=0.02218076707, K=0.02406596842, L=0.001567980872, M=0.0002903668281, N=0.01007771112, O=0.004479939471, P=0.04874381218, Q=0.0129847332
[67] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(A67:J67,,match($A$3,$A$1:$J$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.128553417
    C:Q  =C66/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C67  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=5.128553417, D=2.295238493, E=13.22721025, F=14.1703636, G=3.501013888, H=5.11979918, I=0.3287865043, J=6.448193531, K=6.996242346, L=0.4558293264, M=0.08441283823, N=2.929701728, O=1.302367796, P=14.1703636, Q=3.774805098
[69] A="Inclusion/exclusion — Deworming"
[70] A="Included effects"
[71]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps
        values: A=Developmental effects
[73] A="Adjustments for excluded effects"
[74]
    A  =filter(InclusionExclusion!C:C,InclusionExclusion!A:A="Deworming",InclusionExclusion!D:D="Excluded",InclusionExclusion!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C74:AD74,,match($A$3,$C$1:$AD$1,0))   <- as written in B74  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A74),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A74)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C74  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:Q  =$C74   <- as written in D74  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008, Q=0.008
[75] A="HIV reduction"
    B  =index(C75:AD75,,match($A$3,$C$1:$AD$1,0))   <- as written in B75  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A75),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A75)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C75  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.06
    D:Q  =$C75   <- as written in D75  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06, Q=0.06
[76] A="Possible increases in diseases of affluence (harms of deworming)"
    B  =index(C76:AD76,,match($A$3,$C$1:$AD$1,0))   <- as written in B76  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A76),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A76)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C76  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:Q  =$C76   <- as written in D76  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025
[77] A="Averted mortality"
    B  =index(C77:AD77,,match($A$3,$C$1:$AD$1,0))   <- as written in B77  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A77),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A77)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C77  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.035
    D:Q  =$C77   <- as written in D77  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035, Q=0.035
[78] A="Short-term anemia effects"
    B  =index(C78:AD78,,match($A$3,$C$1:$AD$1,0))   <- as written in B78  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A78),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A78)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C78  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.09
    D:Q  =$C78   <- as written in D78  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09, Q=0.09
[79] A="Investment of income increases"
    B  =index(C79:AD79,,match($A$3,$C$1:$AD$1,0))   <- as written in B79  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A79),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A79)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C79  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.1
    D:Q  =$C79   <- as written in D79  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1
[80] A="Non-income long-run benefits of deworming"
    B  =index(C80:AD80,,match($A$3,$C$1:$AD$1,0))   <- as written in B80  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A80),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A80)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C80  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.04
    D:Q  =$C80   <- as written in D80  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04
[81] A="Drug resistance"
    B  =index(C81:AD81,,match($A$3,$C$1:$AD$1,0))   <- as written in B81  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A81),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A81)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C81  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.04
    D:Q  =$C81   <- as written in D81  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04, Q=-0.04
[82] A="Unprogrammed deworming"
    B  =index(C82:AD82,,match($A$3,$C$1:$AD$1,0))   <- as written in B82  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A82),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A82)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C82  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.14
    D:Q  =$C82   <- as written in D82  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14, Q=-0.14
[83] A="Marginal funding goes to lower priority areas"
    B  =index(C83:AD83,,match($A$3,$C$1:$AD$1,0))   <- as written in B83  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A83),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A83)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C83  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.025
    D:Q  =$C83   <- as written in D83  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025, Q=-0.025
[84] A="General equilibrium effects"
    B  =index(C84:AD84,,match($A$3,$C$1:$AD$1,0))   <- as written in B84  (pattern 1 of 3 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A84),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A84)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C84  (pattern 2 of 3 in this row)  fmt 0%
        values: C=-0.03
    D:Q  =$C84   <- as written in D84  (pattern 3 of 3 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03, Q=-0.03
[85]
    B  =index(C85:AD85,,match($A$3,$C$1:$AD$1,0))   <- as written in B85  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A85),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A85)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C85  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:Q  =$C85   <- as written in D85  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=
[86]
    B  =index(C86:AD86,,match($A$3,$C$1:$AD$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A86),"",index(InclusionExclusion!$M:M,match(1,(InclusionExclusion!C:C=A86)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C86  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:Q  =$C86   <- as written in D86  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=
[87] A="Total adjustment factor for excluded effects"
    B  =index(C87:AD87,,match($A$3,$C$1:$AD$1,0))   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.073
    C:Q  =1+sum(C73:C86)   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073, I=1.073, J=1.073, K=1.073, L=1.073, M=1.073, N=1.073, O=1.073, P=1.073, Q=1.073
[89] A="Results after adjustments for excluded effects"
[90] A="Total units of value generated, before accounting for leverage and funging"
    B  =index(A90:J90,,match($A$3,$A$1:$J$1,0))   <- as written in B90  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4877.0201
    C  =sum(D90:Q90)   <- as written in C90  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4877.0201
    D:Q  =D65*D87   <- as written in D90  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=510.9585386, E=918.6321592, F=1771.93929, G=552.8949332, H=285.8345214, I=40.53713338, J=76.7786587, K=250.3899044, L=1.725563631, M=1.201415015, N=265.1854127, O=16.44933396, P=107.7491949, Q=76.74404103
[91] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(A91:J91,,match($A$3,$A$1:$J$1,0))   <- as written in B91  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01892923675
    C:Q  =C90/C16   <- as written in C91  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01892923675, D=0.008471611639, E=0.04882097814, F=0.05230211047, G=0.01292206892, H=0.01889692529, I=0.001213534709, J=0.02379996307, K=0.02582278411, L=0.001682443476, M=0.0003115636066, N=0.01081338403, O=0.004806975053, P=0.05230211047, Q=0.01393261872
[93] A="Cost-effectiveness in multiples of cash, after adjustments for excluded effects"
    B  =index(C93:AF93,,match($A$3,$C$1:$AF$1,0))   <- as written in B93  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.502937816
    C:Q  =C91/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C93  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=5.502937816, D=2.462790903, E=14.1927966, F=15.20480014, G=3.756587902, H=5.49354452, I=0.3527879191, J=6.918911659, K=7.506968037, L=0.4891048673, M=0.09057497542, N=3.143569955, O=1.397440645, P=15.20480014, Q=4.05036587
[95] A="Leverage/Funging adjustment" [note]
[97] A="Cost per person dewormed per year breakdown:"
[98] A="Philanthropic actors"
    B  =index(A98:J98,,match($A$3,$A$1:$J$1,0))   <- as written in B98  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3993738984
    C:Q  =C8*C$23   <- as written in C98  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.3993738984, D=0.3993738984, E=0.3993738984, F=0.3993738984, G=0.3993738984, H=0.3993738984, I=0.3993738984, J=0.3993738984, K=0.3993738984, L=0.3993738984, M=0.3993738984, N=0.3993738984, O=0.3993738984, P=0.3993738984, Q=0.3993738984
[99] A="Government financial costs"
    B  =index(A99:J99,,match($A$3,$A$1:$J$1,0))   <- as written in B99  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0
    C:Q  =C9*C$23   <- as written in C99  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[100] A="Government in-kind costs"
    B  =index(A100:J100,,match($A$3,$A$1:$J$1,0))   <- as written in B100  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3086898679
    C:Q  =C10*C$23   <- as written in C100  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.3086898679, D=0.3086898679, E=0.3086898679, F=0.3086898679, G=0.3086898679, H=0.3086898679, I=0.3086898679, J=0.3086898679, K=0.3086898679, L=0.3086898679, M=0.3086898679, N=0.3086898679, O=0.3086898679, P=0.3086898679, Q=0.3086898679
[101] A="Donated drug costs"
    B  =index(A101:J101,,match($A$3,$A$1:$J$1,0))   <- as written in B101  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.32090246
    C:Q  =C11*C$23   <- as written in C101  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.32090246, D=0.32090246, E=0.32090246, F=0.32090246, G=0.32090246, H=0.32090246, I=0.32090246, J=0.32090246, K=0.32090246, L=0.32090246, M=0.32090246, N=0.32090246, O=0.32090246, P=0.32090246, Q=0.32090246
[102] A="Total costs"
    B  =index(A102:J102,,match($A$3,$A$1:$J$1,0))   <- as written in B102  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.028966226
    C:Q  =sum(C98:C101)   <- as written in C102  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=1.028966226, D=1.028966226, E=1.028966226, F=1.028966226, G=1.028966226, H=1.028966226, I=1.028966226, J=1.028966226, K=1.028966226, L=1.028966226, M=1.028966226, N=1.028966226, O=1.028966226, P=1.028966226, Q=1.028966226
[103] A="CHECKSUM"
    B  =index(A103:J103,,match($A$3,$A$1:$J$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0
    C:Q  =(C102-C23)/C102   <- as written in C103  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[105] A="Total expenditure attributable to different actors:"
[106] A="Philanthropic actors"
    B  =index(A106:J106,,match($A$3,$A$1:$J$1,0))   <- as written in B106  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:Q  =C15   <- as written in C106  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=23409.8257, E=7303.208945, F=13149.46798, G=16606.9208, H=5870.864955, I=12965.20503, J=1252.110897, K=3763.503353, L=398.078804, M=1496.665991, N=9518.457198, O=1328.1741, P=799.6010904, Q=2137.915168
[107] A="Government financial costs"
    B  =index(A107:J107,,match($A$3,$A$1:$J$1,0))   <- as written in B107  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D107:Q107)   <- as written in C107  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  =D9*D$16   <- as written in D107  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[108] A="Government in-kind costs"
    B  =index(A108:J108,,match($A$3,$A$1:$J$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=77293.45085
    C  =sum(D108:Q108)   <- as written in C108  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=77293.45085
    D:Q  =D10*D$16   <- as written in D108  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=18094.26212, E=5644.902217, F=10163.67757, G=12836.06216, H=4537.794118, I=10021.25438, J=967.7997206, K=2908.941615, L=307.6888447, M=1156.824793, N=7357.144036, O=1026.591596, P=618.0392758, Q=1652.46841
[109] A="Donated drug costs"
    B  =index(A109:J109,,match($A$3,$A$1:$J$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=80351.38533
    C  =sum(D109:Q109)   <- as written in C109  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=80351.38533
    D:Q  =D11*D$16   <- as written in D109  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=18810.11925, E=5868.229561, F=10565.77968, G=13343.89092, H=4717.321322, I=10417.72185, J=1006.088451, K=3024.027081, L=319.8618337, M=1202.591858, N=7648.21222, O=1067.206289, P=642.4905532, Q=1717.844455
[110] A="Total expenditure"
    B  =index(A110:J110,,match($A$3,$A$1:$J$1,0))   <- as written in B110  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=257644.8362
    C:Q  =sum(C106:C109)   <- as written in C110  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=257644.8362, D=60314.20707, E=18816.34072, F=33878.92523, G=42786.87388, H=15125.98039, I=33404.18126, J=3225.999069, K=9696.472049, L=1025.629482, M=3856.082642, N=24523.81345, O=3421.971985, P=2060.130919, Q=5508.228034
[112] A="Upstream / downstream expenditure"
[113] A="Expenditure causally upstream of our donation" [note]
    B  =index(A113:J113,,match($A$3,$A$1:$J$1,0))   <- as written in B113  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:Q  =C106+C107   <- as written in C113  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=23409.8257, E=7303.208945, F=13149.46798, G=16606.9208, H=5870.864955, I=12965.20503, J=1252.110897, K=3763.503353, L=398.078804, M=1496.665991, N=9518.457198, O=1328.1741, P=799.6010904, Q=2137.915168
[114] A="Expenditure causally downstream of our donation" [note]
    B  =index(A114:J114,,match($A$3,$A$1:$J$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=157644.8362
    C:Q  =C108+C109   <- as written in C114  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=157644.8362, D=36904.38137, E=11513.13178, F=20729.45725, G=26179.95308, H=9255.11544, I=20438.97623, J=1973.888172, K=5932.968696, L=627.5506784, M=2359.41665, N=15005.35626, O=2093.797885, P=1260.529829, Q=3370.312865
[116] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[117] A="Domestic government financial costs"
    B  =index(A117:J117,,match($A$3,$A$1:$J$1,0))   <- as written in B117  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:Q  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C117  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606, P=0.00360953606, Q=0.00360953606
[118] A="Domestic government in-kind costs"
    B  =index(A118:J118,,match($A$3,$A$1:$J$1,0))   <- as written in B118  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00360953606
    C:Q  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in C118  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606, P=0.00360953606, Q=0.00360953606
[119] A="Donated drug costs"
    B  =index(A119:J119,,match($A$3,$A$1:$J$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.005443126011
    C:Q  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in C119  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011, H=0.005443126011, I=0.005443126011, J=0.005443126011, K=0.005443126011, L=0.005443126011, M=0.005443126011, N=0.005443126011, O=0.005443126011, P=0.005443126011, Q=0.005443126011
[121] A="Probability of scenarios in absence of philanthropic spending"
[122] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A122:J122,,match($A$3,$A$1:$J$1,0))   <- as written in B122  fmt 0%
        values: B=0.2
    C:Q  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2, Q=0.2  fmt 0%
[123] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A123:J123,,match($A$3,$A$1:$J$1,0))   <- as written in B123  fmt 0%
        values: B=0
    C:Q  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt 0%
[124] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A124:J124,,match($A$3,$A$1:$J$1,0))   <- as written in B124  fmt 0%
        values: B=0.8
    C:Q  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8, Q=0.8  fmt 0%
[126] A="What fraction of the program would still happen?"
[127] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A127:J127,,match($A$3,$A$1:$J$1,0))   <- as written in B127  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:Q  =1   <- as written in C127  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1
[128] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A128:J128,,match($A$3,$A$1:$J$1,0))   <- as written in B128  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:Q  =C107/C113   <- as written in C128  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[129] A="Scenario 4: Distributions would go unfunded"
    B  =index(A129:J129,,match($A$3,$A$1:$J$1,0))   <- as written in B129  fmt 0%
        values: B=0
    C:Q  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt 0%
[131] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[132] A="Scenario 1: Government costs would replace philanthropic costs"
[133] A="Government financial"
    B  =index(A133:J133,,match($A$3,$A$1:$J$1,0))   <- as written in B133  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sumif(D133:Y133,"<>#DIV/0!")   <- as written in C133  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:Q  =D106   <- as written in D133  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=23409.8257, E=7303.208945, F=13149.46798, G=16606.9208, H=5870.864955, I=12965.20503, J=1252.110897, K=3763.503353, L=398.078804, M=1496.665991, N=9518.457198, O=1328.1741, P=799.6010904, Q=2137.915168
[134] A="Government in-kind"
    B  =index(A134:J134,,match($A$3,$A$1:$J$1,0))   <- as written in B134  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D134:Y134,"<>#DIV/0!")   <- as written in C134  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0
[135] A="Donated drugs"
    B  =index(A135:J135,,match($A$3,$A$1:$J$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D135:Y135,"<>#DIV/0!")   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0
[137] A="Scenario 3: Government financial costs would stay the same"
[138] A="Government financial"
    B  =index(A138:J138,,match($A$3,$A$1:$J$1,0))   <- as written in B138  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D138:Y138,"<>#DIV/0!")   <- as written in C138  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0  fmt "$"#,##0
[139] A="Government in-kind" [note]
    B  =index(A139:J139,,match($A$3,$A$1:$J$1,0))   <- as written in B139  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-77293.45085
    C  =sumif(D139:Y139,"<>#DIV/0!")   <- as written in C139  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-77293.45085
    D:Q  =(D108-D128*D108)*-1   <- as written in D139  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-18094.26212, E=-5644.902217, F=-10163.67757, G=-12836.06216, H=-4537.794118, I=-10021.25438, J=-967.7997206, K=-2908.941615, L=-307.6888447, M=-1156.824793, N=-7357.144036, O=-1026.591596, P=-618.0392758, Q=-1652.46841
[140] A="Donated drugs" [note]
    B  =index(A140:J140,,match($A$3,$A$1:$J$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-80351.38533
    C  =sumif(D140:Y140,"<>#DIV/0!")   <- as written in C140  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-80351.38533
    D:Q  =(D109-D109*D128)*-1   <- as written in D140  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-18810.11925, E=-5868.229561, F=-10565.77968, G=-13343.89092, H=-4717.321322, I=-10417.72185, J=-1006.088451, K=-3024.027081, L=-319.8618337, M=-1202.591858, N=-7648.21222, O=-1067.206289, P=-642.4905532, Q=-1717.844455
[142] A="Scenario 4: Distributions would go unfunded"
[143] A="Government financial"
    B  =index(A143:J143,,match($A$3,$A$1:$J$1,0))   <- as written in B143  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D143:Y143,"<>#DIV/0!")   <- as written in C143  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:Q  =-D107   <- as written in D143  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[144] A="Government in-kind" [note]
    B  =index(A144:J144,,match($A$3,$A$1:$J$1,0))   <- as written in B144  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-77293.45085
    C  =sumif(D144:Y144,"<>#DIV/0!")   <- as written in C144  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-77293.45085
    D:Q  =-D108   <- as written in D144  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-18094.26212, E=-5644.902217, F=-10163.67757, G=-12836.06216, H=-4537.794118, I=-10021.25438, J=-967.7997206, K=-2908.941615, L=-307.6888447, M=-1156.824793, N=-7357.144036, O=-1026.591596, P=-618.0392758, Q=-1652.46841
[145] A="Donated drugs" [note]
    B  =index(A145:J145,,match($A$3,$A$1:$J$1,0))   <- as written in B145  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-80351.38533
    C  =sumif(D145:Y145,"<>#DIV/0!")   <- as written in C145  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-80351.38533
    D:Q  =-D109   <- as written in D145  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-18810.11925, E=-5868.229561, F=-10565.77968, G=-13343.89092, H=-4717.321322, I=-10417.72185, J=-1006.088451, K=-3024.027081, L=-319.8618337, M=-1202.591858, N=-7648.21222, O=-1067.206289, P=-642.4905532, Q=-1717.844455
[147] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[148] A="Scenario 1: Government costs would replace philanthropic costs"
[149] A="Government financial"
    B  =index(A149:J149,,match($A$3,$A$1:$J$1,0))   <- as written in B149  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1892.923675
    C  =sumif(D149:Y149,"<>#DIV/0!")   <- as written in C149  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1892.923675
    D:Q  =D133*D$91   <- as written in D149  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=198.3189518, E=356.5498043, F=687.7449268, G=214.5957751, H=110.9412964, I=15.73372631, J=29.8001931, K=97.18413459, L=0.6697450865, M=0.4663066541, N=102.926733, O=6.384499767, P=41.82082456, Q=29.7867569
[150] A="Government in-kind"
    B  =index(A150:J150,,match($A$3,$A$1:$J$1,0))   <- as written in B150  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D150:Y150,"<>#DIV/0!")   <- as written in C150  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D134*D$91   <- as written in D150  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[151] A="Donated drugs"
    B  =index(A151:J151,,match($A$3,$A$1:$J$1,0))   <- as written in B151  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D151:Y151,"<>#DIV/0!")   <- as written in C151  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D135*D$91   <- as written in D151  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[153] A="Scenario 3: Government financial costs would stay the same"
[154] A="Government financial"
    B  =index(A154:J154,,match($A$3,$A$1:$J$1,0))   <- as written in B154  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D154:Y154,"<>#DIV/0!")   <- as written in C154  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D138*D$91   <- as written in D154  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[155] A="Government in-kind"
    B  =index(A155:J155,,match($A$3,$A$1:$J$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1463.10603
    C  =sumif(D155:Y155,"<>#DIV/0!")   <- as written in C155  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1463.10603
    D:Q  =D139*D$91   <- as written in D155  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-153.2875616, E=-275.5896477, F=-531.581787, G=-165.86848, H=-85.75035643, I=-12.16114001, J=-23.03359761, K=-75.11697131, L=-0.5176690893, M=-0.3604245046, N=-79.55562382, O=-4.934800189, P=-32.32475848, Q=-23.02321231
[156] A="Donated drugs"
    B  =index(A156:J156,,match($A$3,$A$1:$J$1,0))   <- as written in B156  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1520.990396
    C  =sumif(D156:Y156,"<>#DIV/0!")   <- as written in C156  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1520.990396
    D:Q  =D140*D$91   <- as written in D156  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-159.3520252, E=-286.4927071, F=-552.6125762, G=-172.4306782, H=-89.14286858, I=-12.64226705, J=-23.94486799, K=-78.08879846, L=-0.5381494552, M=-0.3746838565, N=-82.70305587, O=-5.130034009, P=-33.60361189, Q=-23.93407182
[158] A="Scenario 4: Distributions would go unfunded"
[159] A="Government financial"
    B  =index(A159:J159,,match($A$3,$A$1:$J$1,0))   <- as written in B159  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D159:Y159,"<>#DIV/0!")   <- as written in C159  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =D143*D$91   <- as written in D159  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[160] A="Government in-kind"
    B  =index(A160:J160,,match($A$3,$A$1:$J$1,0))   <- as written in B160  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1463.10603
    C  =sumif(D160:Y160,"<>#DIV/0!")   <- as written in C160  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1463.10603
    D:Q  =D144*D$91   <- as written in D160  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-153.2875616, E=-275.5896477, F=-531.581787, G=-165.86848, H=-85.75035643, I=-12.16114001, J=-23.03359761, K=-75.11697131, L=-0.5176690893, M=-0.3604245046, N=-79.55562382, O=-4.934800189, P=-32.32475848, Q=-23.02321231
[161] A="Donated drugs"
    B  =index(A161:J161,,match($A$3,$A$1:$J$1,0))   <- as written in B161  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1520.990396
    C  =sumif(D161:Y161,"<>#DIV/0!")   <- as written in C161  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1520.990396
    D:Q  =D145*D$91   <- as written in D161  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-159.3520252, E=-286.4927071, F=-552.6125762, G=-172.4306782, H=-89.14286858, I=-12.64226705, J=-23.94486799, K=-78.08879846, L=-0.5381494552, M=-0.3746838565, N=-82.70305587, O=-5.130034009, P=-33.60361189, Q=-23.93407182
[164] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[165] A="Scenario 1: Government costs would replace philanthropic costs"
[166] A="Government financial"
    B  =index(A166:J166,,match($A$3,$A$1:$J$1,0))   <- as written in B166  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-360.953606
    C  =sumif(D166:Y166,"<>#DIV/0!")   <- as written in C166  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-360.953606
    D:Q  =-D133*D117   <- as written in D166  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-84.49861002, E=-26.36119605, F=-47.46347884, G=-59.94327946, H=-21.19109876, I=-46.79837508, J=-4.519539433, K=-13.58450107, L=-1.436879798, M=-5.402269866, N=-34.3572145, O=-4.79409231, P=-2.88618897, Q=-7.716881895
[167] A="Government in-kind"
    B  =index(A167:J167,,match($A$3,$A$1:$J$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D167:Y167,"<>#DIV/0!")   <- as written in C167  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D134*D118   <- as written in D167  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[168] A="Donated drugs"
    B  =index(A168:J168,,match($A$3,$A$1:$J$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D168:Y168,"<>#DIV/0!")   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D135*D119   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[170] A="Scenario 3: Government financial costs would stay the same"
[171] A="Government financial"
    B  =index(A171:J171,,match($A$3,$A$1:$J$1,0))   <- as written in B171  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D171:Y171,"<>#DIV/0!")   <- as written in C171  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D138*D117   <- as written in D171  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[172] A="Government in-kind"
    B  =index(A172:J172,,match($A$3,$A$1:$J$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=278.9934981
    C  =sumif(D172:Y172,"<>#DIV/0!")   <- as written in C172  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=278.9934981
    D:Q  =-D139*D118   <- as written in D172  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=65.31189161, E=20.37547811, F=36.68616069, G=46.33222925, H=16.37933151, I=36.17207904, J=3.493307991, K=10.49992966, L=1.11061398, M=4.175600804, N=26.5558767, O=3.705519384, P=2.230835053, Q=5.964644315
[173] A="Donated drugs"
    B  =index(A173:J173,,match($A$3,$A$1:$J$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=437.3627155
    C  =sumif(D173:Y173,"<>#DIV/0!")   <- as written in C173  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=437.3627155
    D:Q  =-D140*D119   <- as written in D173  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=102.3858494, E=31.94151296, F=57.51087022, G=72.63247976, H=25.67697439, I=56.70497279, J=5.476266219, K=16.46016046, L=1.741048267, M=6.545859022, N=41.63018288, O=5.808938313, P=3.497157042, Q=9.350443837
[175] A="Scenario 4: Distributions would go unfunded"
[176] A="Government financial"
    B  =index(A176:J176,,match($A$3,$A$1:$J$1,0))   <- as written in B176  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D176:Y176,"<>#DIV/0!")   <- as written in C176  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:Q  =-D143*D117   <- as written in D176  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0
[177] A="Government in-kind"
    B  =index(A177:J177,,match($A$3,$A$1:$J$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=278.9934981
    C  =sumif(D177:Y177,"<>#DIV/0!")   <- as written in C177  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=278.9934981
    D:Q  =-D144*D118   <- as written in D177  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=65.31189161, E=20.37547811, F=36.68616069, G=46.33222925, H=16.37933151, I=36.17207904, J=3.493307991, K=10.49992966, L=1.11061398, M=4.175600804, N=26.5558767, O=3.705519384, P=2.230835053, Q=5.964644315
[178] A="Donated drugs"
    B  =index(A178:J178,,match($A$3,$A$1:$J$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=437.3627155
    C  =sumif(D178:Y178,"<>#DIV/0!")   <- as written in C178  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=437.3627155
    D:Q  =-D145*D119   <- as written in D178  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=102.3858494, E=31.94151296, F=57.51087022, G=72.63247976, H=25.67697439, I=56.70497279, J=5.476266219, K=16.46016046, L=1.741048267, M=6.545859022, N=41.63018288, O=5.808938313, P=3.497157042, Q=9.350443837
[181] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[182] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A182:J182,,match($A$3,$A$1:$J$1,0))   <- as written in B182  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1531.970068
    C  =sumif(D182:Y182,"<>#DIV/0!")   <- as written in C182  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1531.970068
    D:Q  =SUM(D149:D151,D166:D168)   <- as written in D182  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=113.8203418, E=330.1886082, F=640.281448, G=154.6524957, H=89.75019767, I=-31.06464877, J=25.28065367, K=83.59963352, L=-0.7671347113, M=-4.935963212, N=68.56951855, O=1.590407456, P=38.93463559, Q=22.06987501
[183] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A183:J183,,match($A$3,$A$1:$J$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2267.740212
    C  =sumif(D183:Y183,"<>#DIV/0!")   <- as written in C183  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2267.740212
    D:Q  =SUM(D154:D156,D171:D173)   <- as written in D183  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-144.9418457, E=-509.7653638, F=-989.9973324, G=-219.3344491, H=-132.8369191, I=68.07364476, J=-38.00889139, K=-126.2456796, L=1.795843703, M=9.986351466, N=-94.07262012, O=-0.5503765014, P=-60.20037828, Q=-31.64219597
[184] A="Scenario 4: Distributions would go unfunded"
    B  =index(A184:J184,,match($A$3,$A$1:$J$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2267.740212
    C  =sumif(D184:Y184,"<>#DIV/0!")   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2267.740212
    D:Q  =SUM(D159:D161,D176:D178)   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-144.9418457, E=-509.7653638, F=-989.9973324, G=-219.3344491, H=-132.8369191, I=68.07364476, J=-38.00889139, K=-126.2456796, L=1.795843703, M=9.986351466, N=-94.07262012, O=-0.5503765014, P=-60.20037828, Q=-31.64219597
[186] A="Net units of value created by philanthropic spending"
[187] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A187:J187,,match($A$3,$A$1:$J$1,0))   <- as written in B187  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=360.953606
    C  =sumif(D187:Y187,"<>#DIV/0!")   <- as written in C187  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=360.953606
    D:Q  =D$8*D$90-D182   <- as written in D187  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=84.49861002, E=26.36119605, F=47.46347884, G=59.94327946, H=21.19109876, I=46.79837508, J=4.519539433, K=13.58450107, L=1.436879798, M=5.402269866, N=34.3572145, O=4.79409231, P=2.88618897, Q=7.716881895
[188] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A188:J188,,match($A$3,$A$1:$J$1,0))   <- as written in B188  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4160.663887
    C  =sumif(D188:Y188,"<>#DIV/0!")   <- as written in C188  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4160.663887
    D:Q  =D$8*D$90-D183   <- as written in D188  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=343.2607976, E=866.3151681, F=1677.742259, G=433.9302242, H=243.7782155, I=-52.33991845, J=67.80908449, K=223.4298142, L=-1.126098616, M=-9.520044812, N=196.9993532, O=6.934876268, P=102.0212028, Q=61.42895288
[189] A="Scenario 4: Distributions would go unfunded"
    B  =index(A189:J189,,match($A$3,$A$1:$J$1,0))   <- as written in B189  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4160.663887
    C  =sumif(D189:Y189,"<>#DIV/0!")   <- as written in C189  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4160.663887
    D:Q  =D$8*D$90-D184   <- as written in D189  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=343.2607976, E=866.3151681, F=1677.742259, G=433.9302242, H=243.7782155, I=-52.33991845, J=67.80908449, K=223.4298142, L=-1.126098616, M=-9.520044812, N=196.9993532, O=6.934876268, P=102.0212028, Q=61.42895288
[190] A="Overall"
    B  =index(A190:J190,,match($A$3,$A$1:$J$1,0))   <- as written in B190  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3400.721831
    C  =sum(D190:Q190)   <- as written in C190  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3400.721831
    D:Q  =SUMPRODUCT(D187:D189,D122:D124)   <- as written in D190  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=291.5083601, E=698.3243737, F=1351.686503, G=359.1328353, H=199.2607922, I=-32.51225974, J=55.15117548, K=181.4607516, L=-0.6135029336, M=-6.535581876, N=164.4709254, O=6.506719476, P=82.19420007, Q=50.68653868
[193] A="Results after leverage / funging"
[195] A="Total units of value generated, after accounting for leverage and funging"
    B  =index(A195:J195,,match($A$3,$A$1:$J$1,0))   <- as written in B195  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3400.721831
    C:Q  =C190   <- as written in C195  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3400.721831, D=291.5083601, E=698.3243737, F=1351.686503, G=359.1328353, H=199.2607922, I=-32.51225974, J=55.15117548, K=181.4607516, L=-0.6135029336, M=-6.535581876, N=164.4709254, O=6.506719476, P=82.19420007, Q=50.68653868
[196] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A196:J196,,match($A$3,$A$1:$J$1,0))   <- as written in B196  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.03400721831
    C:Q  =C195/C106   <- as written in C196  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.03400721831, D=0.01245239345, E=0.09561884083, F=0.102794007, G=0.02162549215, H=0.03394061927, I=-0.002507654887, J=0.0440465582, K=0.04821591336, L=-0.001541159508, M=-0.004366760462, N=0.01727915796, O=0.004898995903, P=0.102794007, Q=0.02370839565
[198] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(C198:J198,,match($A$3,$C$1:$J$1,0))   <- as written in B198  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=9.88627329
    C:Q  =C196/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C198  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=9.88627329, D=3.620048062, E=27.79745122, F=29.88335113, G=6.286768989, H=9.866912215, I=-0.7290029224, J=12.80482008, K=14.01689759, L=-0.4480320602, M=-1.26946541, N=5.023241721, O=1.42419212, P=29.88335113, Q=6.892292
[199] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C199:J199,,match($A$3,$C$1:$J$1,0))   <- as written in B199  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7965446131
    C:Q  =iferror((C198-C93)/C93,"N/A")   <- as written in C199  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.7965446131, D=0.4698966356, E=0.9585605301, F=0.965389275, G=0.6735317137, H=0.7960921551, I=-3.066405574, J=0.8506985941, K=0.8671849306, L=-1.916024538, M=-15.01563074, N=0.5979417646, O=0.01914319278, P=0.965389275, Q=0.7016467702
```
