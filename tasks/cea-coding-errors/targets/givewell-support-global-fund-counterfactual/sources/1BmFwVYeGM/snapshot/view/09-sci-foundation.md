# SCI Foundation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - SCI Foundation" | B="Active" | C="Overall" | D="Ethiopia" | E="Malawi" | F="Mozambique" | G="DRC" | H="Madagascar" | I="Tanzania" | J="Cote d'Ivoire" | K="Zambia" | L="Liberia"
[2] A=""Active" column pulls data from:"
[3]
    A  =Results!C12   <- as written in A3  fmt 0.0
        values: A=Overall
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =index(A7:L7,,match($A$3,$A$1:$L$1,0))   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0%
        values: B=1
    C  =sum(D7:L7)   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    D:L  =D8*D23*D25/sum($D$8:$L$8*$D$23:$L$23*$D$25:$L$25)   <- as written in D7  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2193359407, E=0.1891314733, F=0.154376165, G=0.1879950678, H=0.06071489496, I=0.06937808361, J=0.07217029541, K=0.03932822386, L=0.007569855434
[8] A="Percentage of total costs covered by SCI Foundation" [note]
    B  =index(A8:L8,,match($A$3,$A$1:$L$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3262999409
    C  =sumproduct(D8:L8,$D$7:$L$7)/sum($D$7:$L$7)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3262999409
    D:L  entered values: D=0.3262999409, E=0.3262999409, F=0.3262999409, G=0.3262999409, H=0.3262999409, I=0.3262999409, J=0.3262999409, K=0.3262999409, L=0.3262999409  fmt 0%
[9] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B  =index(A9:L9,,match($A$3,$A$1:$L$1,0))   <- as written in B9  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[10] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B  =index(A10:L10,,match($A$3,$A$1:$L$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3
    C  =sumproduct(D10:L10,$D$7:$L$7)/sum($D$7:$L$7)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3
    D:L  entered values: D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3  fmt 0%
[11] A="Percentage of total costs covered by drug donations" [note]
    B  =index(A11:L11,,match($A$3,$A$1:$L$1,0))   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.3737000591
    C  =sumproduct(D11:L11,$D$7:$L$7)/sum($D$7:$L$7)   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3737000591
    D:L  entered values: D=0.3737000591, E=0.3737000591, F=0.3737000591, G=0.3737000591, H=0.3737000591, I=0.3737000591, J=0.3737000591, K=0.3737000591, L=0.3737000591  fmt 0%
[13] A="Number of children dewormed per year with hypothetical donation (SCI Foundation)"
[15] A="Donation to SCI Foundation (arbitrary size)" [note]
    B  =index(A15:L15,,match($A$3,$A$1:$L$1,0))   <- as written in B15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C  entered values: C=100000  fmt "$"#,##0
    D:L  =$C$15*D7   <- as written in D15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[16] A="Total amount spent on the program by all contributors" [note]
    B  =index(A16:L16,,match($A$3,$A$1:$L$1,0))   <- as written in B16  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=306466.4975
    C  =sum(D16:L16)   <- as written in C16  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=306466.4975
    D:L  =D15/D8   <- as written in D16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=67219.1175, E=57962.46018, F=47311.12258, G=57614.18996, H=18607.0812, I=21262.05828, J=22117.77765, K=12052.78302, L=2319.907081
[17] A="Proportion of deworming going to children — SCI" [note]
    B  =index(A17:L17,,match($A$3,$A$1:$L$1,0))   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8511219285
    C  =sumproduct(D17:L17,D25:L25)   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8511219285
    D:L  entered values: D=0.7284988187, E=0.6535351615, F=1, G=0.9373111284, H=1, I=0.9081686885, J=1, K=0.9130891972, L=0.7058896864  fmt 0%
[18] A="Worm intensity adjustment — SCI" [note]
    B  =index(A18:L18,,match($A$3,$A$1:$L$1,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.08803557653
    C  =sumproduct(D18:L18,D25:L25)   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.08803557653
    D:L  entered values: D=0.052, E=0.026, F=0.049, G=0.188, H=0.095, I=0.138, J=0.142, K=0.065, L=0.087  fmt 0.0%
[19] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B  =index(A19:L19,,match($A$3,$A$1:$L$1,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.1491343933
    C  ='Deworm the World'!C26   <- as written in C19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=0.1491343933
    D:L  =$C$19   <- as written in D19  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=0.1491343933, E=0.1491343933, F=0.1491343933, G=0.1491343933, H=0.1491343933, I=0.1491343933, J=0.1491343933, K=0.1491343933, L=0.1491343933
[20] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — SCI"
    B  =index(A20:L20,,match($A$3,$A$1:$L$1,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt #,##0.00000
        values: B=0.0111744924
    C  =C19*B17*C18   <- as written in C20  (pattern 2 of 3 in this row)  fmt #,##0.00000
        values: C=0.0111744924
    D:L  =D19*D17*D18   <- as written in D20  (pattern 3 of 3 in this row)  fmt #,##0.00000
        values: D=0.005649499927, E=0.002534078815, F=0.007307585273, G=0.02627964138, H=0.01416776737, I=0.01869060772, J=0.02117708385, K=0.008851245225, L=0.009158701421
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B  =index(A21:L21,,match($A$3,$A$1:$L$1,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.442695041
    C  =index('Moral weights'!$A$1:$ZU$28,match($A21,'Moral weights'!$A$1:$A$28,0),match('Deworm the World'!B$1,'Moral weights'!$A$1:$ZU$1,0))   <- as written in C21  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.442695041
    D:L  =$C$21   <- as written in D21  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041
[22] A="Units of value from each year of deworming — SCI"
    B  =index(A22:L22,,match($A$3,$A$1:$L$1,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0.0000
        values: B=0.01612138477
    C  =(C20*$C$21)   <- as written in C22  (pattern 2 of 3 in this row)  fmt #,##0.0000
        values: C=0.01612138477
    D:L  =(D20*D21)   <- as written in D22  (pattern 3 of 3 in this row)  fmt #,##0.0000
        values: D=0.008150505528, E=0.00365590294, F=0.01054261703, G=0.03791350829, H=0.02043976772, I=0.02696484707, J=0.03055207385, K=0.01276964759, L=0.01321321312
[23] A="Cost per person dewormed (per year) — SCI" [note]
    B  =index(A23:L23,,match($A$3,$A$1:$L$1,0))   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.9886138236
    C  entered values: C=0.9886138236  fmt "$"#,##0.00
    D:L  =$C$23   <- as written in D23  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=0.9886138236, E=0.9886138236, F=0.9886138236, G=0.9886138236, H=0.9886138236, I=0.9886138236, J=0.9886138236, K=0.9886138236, L=0.9886138236
[24] A="Total number of children dewormed (per year) — SCI"
    B  =index(A24:L24,,match($A$3,$A$1:$L$1,0))   <- as written in B24  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=309996.1685
    C  =sum(D24:L24)   <- as written in C24  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=309996.1685
    D:L  =D16/D23   <- as written in D24  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=67993.30122, E=58630.03207, F=47856.01966, G=58277.75071, H=18821.38481, I=21506.9401, J=22372.51506, K=12191.59871, L=2346.626181
[25] A="Percentage of children dewormed (per year) in each country" [note]
    B  =index(A25:L25,,match($A$3,$A$1:$L$1,0))   <- as written in B25  (pattern 1 of 11 in this row)  fmt 0%
        values: B=1
    C  =sum(D25:L25)   <- as written in C25  (pattern 2 of 11 in this row)  fmt 0%
        values: C=1
    D  =15.7635385452849%*100/71.8693821833439   <- as written in D25  (pattern 3 of 11 in this row)  fmt 0%
        values: D=0.2193359407
    E  =13.5927621383359%*100/71.8693821833439   <- as written in E25  (pattern 4 of 11 in this row)  fmt 0%
        values: E=0.1891314733
    F  =11.0949196019869%*100/71.8693821833439   <- as written in F25  (pattern 5 of 11 in this row)  fmt 0%
        values: F=0.154376165
    G  =13.5110893748189%*100/71.8693821833439   <- as written in G25  (pattern 6 of 11 in this row)  fmt 0%
        values: G=0.1879950678
    H  =4.36354198999784%*100/71.8693821833439   <- as written in H25  (pattern 7 of 11 in this row)  fmt 0%
        values: H=0.06071489496
    I  =4.98616000605503%*100/71.8693821833439   <- as written in I25  (pattern 8 of 11 in this row)  fmt 0%
        values: I=0.06937808361
    J  =5.18683454276367%*100/71.8693821833439   <- as written in J25  (pattern 9 of 11 in this row)  fmt 0%
        values: J=0.07217029541
    K  =2.82649515085857%*100/71.8693821833439   <- as written in K25  (pattern 10 of 11 in this row)  fmt 0%
        values: K=0.03932822386
    L  =0.54404083324221%*100/71.8693821833439   <- as written in L25  (pattern 11 of 11 in this row)  fmt 0%
        values: L=0.007569855434
[28] A="Intuition check"
[30] A="Aggregate adjustment to Miguel and Kremer development effect — SCI"
    B  =index(A30:L30,,match($A$3,$A$1:$L$1,0))   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0.00%
        values: B=0.006695105595
    C  =product('Deworm the World'!C11:C13,C18)   <- as written in C30  (pattern 2 of 3 in this row)  fmt 0.00%
        values: C=0.006695105595
    D:L  =product('Deworm the World'!$C$11:$C$13,D18)   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.00%
        values: D=0.0039546, E=0.0019773, F=0.00372645, G=0.0142974, H=0.00722475, I=0.0104949, J=0.0107991, K=0.00494325, L=0.00661635
[32] A="Initial results"
[34]
    A,C:L  =A20   <- as written in A34  (pattern 1 of 2 in this row)  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, C=0.0111744924, D=0.005649499927, E=0.002534078815, F=0.007307585273, G=0.02627964138, H=0.01416776737, I=0.01869060772, J=0.02117708385, K=0.008851245225, L=0.009158701421
    B  =index(A34:L34,,match($A$3,$A$1:$L$1,0))   <- as written in B34  (pattern 2 of 2 in this row)  fmt #,##0.00000
        values: B=0.0111744924
[35]
    A,C:L  =A21   <- as written in A35  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041
    B  =index(A35:L35,,match($A$3,$A$1:$L$1,0))   <- as written in B35  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=1.442695041
[36]
    A,C:L  =A24   <- as written in A36  (pattern 1 of 2 in this row)
        values: A=Total number of children dewormed (per y…, C=309996.1685, D=67993.30122, E=58630.03207, F=47856.01966, G=58277.75071, H=18821.38481, I=21506.9401, J=22372.51506, K=12191.59871, L=2346.626181
    B  =index(A36:L36,,match($A$3,$A$1:$L$1,0))   <- as written in B36  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=309996.1685
[37] A="Total units of value generated, before accounting for leverage and funging"
    B  =index(A37:L37,,match($A$3,$A$1:$L$1,0))   <- as written in B37  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5317.418865
    C  =sum(D37:L37)   <- as written in C37  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5317.418865
    D:L  =product(D34:D36)   <- as written in D37  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=554.1797774, E=214.3457066, F=504.527688, G=2209.513985, H=384.7047336, I=579.9313507, J=683.5267323, K=155.6824191, L=31.00647184
[38] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(A38:L38,,match($A$3,$A$1:$L$1,0))   <- as written in B38  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01735073461
    C:L  =C37/C16   <- as written in C38  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01735073461, D=0.008244377464, E=0.003698009124, F=0.01066403967, G=0.0383501701, H=0.02067517895, I=0.0272754097, J=0.0309039517, K=0.01291671964, L=0.01336539385
[40] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B  =index(A40:L40,,match($A$3,$A$1:$L$1,0))   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.04345726
    C:L  =C38/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=5.04345726, D=2.396449851, E=1.074925724, F=3.099789692, G=11.14750748, H=6.009796342, I=7.928330768, J=8.983064006, K=3.754591659, L=3.885010876
[42] A="Downside adjustments — SCI" [note]
[44] A="Risk of wastage"
[45] A="Double treatment" [note]
    B  =index(C45:Z45,,match($A$3,$C$1:$Z$1,0))   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C45   <- as written in D45  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[46] A="Ineffective goods" [note]
    B  =index(C46:Z46,,match($A$3,$C$1:$Z$1,0))   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C46   <- as written in D46  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[47] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately"
    B  =index(C47:Z47,,match($A$3,$C$1:$Z$1,0))   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C47   <- as written in D47  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[48] A="Total adjustment for risk of wastage"
    B  =index(C48:Z48,,match($A$3,$C$1:$Z$1,0))   <- as written in B48  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =SUM(C45:C47)   <- as written in C48  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[50] A="Quality of monitoring and evaluation"
    B  =index(C50:Z50,,match($A$3,$C$1:$Z$1,0))   <- as written in B50  fmt 0%
        values: B=
[51] A="Misappropriation without monitoring results" [note]
    B  =index(C51:Z51,,match($A$3,$C$1:$Z$1,0))   <- as written in B51  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1
    C  entered values: C=0.1  fmt 0%
    D:L  =$C51   <- as written in D51  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[52] A="False monitoring results" [note]
    B  =index(C52:Z52,,match($A$3,$C$1:$Z$1,0))   <- as written in B52  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.05
    C  entered values: C=0.05  fmt 0%
    D:L  =$C52   <- as written in D52  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05
[53] A="Total adjustment for quality of monitoring and evaluation"
    B  =index(C53:Z53,,match($A$3,$C$1:$Z$1,0))   <- as written in B53  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:L  =sum(C50:C52)   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15
[55] A="Confidence in funds being used for intended purpose"
[56] A="Change of priorities" [note]
    B  =index(C56:Z56,,match($A$3,$C$1:$Z$1,0))   <- as written in B56  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C56   <- as written in D56  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[57] A="Non-funding bottlenecks" [note]
    B  =index(C57:Z57,,match($A$3,$C$1:$Z$1,0))   <- as written in B57  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C57   <- as written in D57  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[58] A="Within-org fungibility" [note]
    B  =index(C58:Z58,,match($A$3,$C$1:$Z$1,0))   <- as written in B58  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C  entered values: C=0  fmt 0%
    D:L  =$C58   <- as written in D58  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[59] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =index(C59:Z59,,match($A$3,$C$1:$Z$1,0))   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =sum(C56:C58)   <- as written in C59  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[61] A="Total downside adjustment factor"
    B  =index(C61:Z61,,match($A$3,$C$1:$Z$1,0))   <- as written in B61  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.85
    C:L  =1-sum(C48,C53,C59)   <- as written in C61  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85
[63] A="Results after downside adjustments"
[65] A="Total units of value generated"
    B  =index(A65:L65,,match($A$3,$A$1:$L$1,0))   <- as written in B65  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4519.806035
    C  =sum(D65:L65)   <- as written in C65  (pattern 2 of 3 in this row)  fmt 0
        values: C=4519.806035
    D:L  =D37*D61   <- as written in D65  (pattern 3 of 3 in this row)  fmt 0
        values: D=471.0528108, E=182.1938506, F=428.8485348, G=1878.086887, H=326.9990236, I=492.9416481, J=580.9977224, K=132.3300562, L=26.35550107
[66] A="Units of value per dollar spent"
    B  =index(A66:L66,,match($A$3,$A$1:$L$1,0))   <- as written in B66  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01474812442
    C:L  =C65/C16   <- as written in C66  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01474812442, D=0.007007720844, E=0.003143307756, F=0.00906443372, G=0.03259764458, H=0.01757390211, I=0.02318409824, J=0.02626835894, K=0.01097921169, L=0.01136058478
[67] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B  =index(A67:L67,,match($A$3,$A$1:$L$1,0))   <- as written in B67  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.286938671
    C:L  =C66/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C67  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=4.286938671, D=2.036982374, E=0.9136868656, F=2.634821238, G=9.475381355, H=5.108326891, I=6.739081153, J=7.635604405, K=3.19140291, L=3.302259245
[69] A="Inclusion/exclusion — Deworming"
[70] A="Included effects"
[71]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Included")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps
        values: A=Developmental effects
[73] A="Adjustments for excluded effects"
[74]
    A  =filter(InclusionExclusion!B:B,InclusionExclusion!A:A="Deworming",InclusionExclusion!C:C="Excluded")   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Direct health effects
    B  =index(C74:Y74,,match($A$3,$C$1:$Y$1,0))   <- as written in B74  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.008
    C  =iferror(if(isblank(A74),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A74)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C74  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.008
    D:L  =$C74   <- as written in D74  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=HIV reduction
    B  =index(C75:Y75,,match($A$3,$C$1:$Y$1,0))   <- as written in B75  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.06
    C  =iferror(if(isblank(A75),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A75)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C75  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.06
    D:L  =$C75   <- as written in D75  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06
[76]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A76; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Possible increases in diseases of afflue…
    B  =index(C76:Y76,,match($A$3,$C$1:$Y$1,0))   <- as written in B76  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A76),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A76)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C76  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:L  =$C76   <- as written in D76  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025
[77]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A77; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Averted mortality
    B  =index(C77:Y77,,match($A$3,$C$1:$Y$1,0))   <- as written in B77  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.035
    C  =iferror(if(isblank(A77),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A77)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C77  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.035
    D:L  =$C77   <- as written in D77  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035
[78]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Short-term anemia effects
    B  =index(C78:Y78,,match($A$3,$C$1:$Y$1,0))   <- as written in B78  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.09
    C  =iferror(if(isblank(A78),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A78)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C78  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.09
    D:L  =$C78   <- as written in D78  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Investment of income increases
    B  =index(C79:Y79,,match($A$3,$C$1:$Y$1,0))   <- as written in B79  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.1
    C  =iferror(if(isblank(A79),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A79)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C79  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.1
    D:L  =$C79   <- as written in D79  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B  =index(C80:Y80,,match($A$3,$C$1:$Y$1,0))   <- as written in B80  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.04
    C  =iferror(if(isblank(A80),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A80)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C80  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.04
    D:L  =$C80   <- as written in D80  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04
[81]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A81; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Other NTD prevention (relevant to Sights…
    B  =index(C81:Y81,,match($A$3,$C$1:$Y$1,0))   <- as written in B81  (pattern 2 of 4 in this row)  fmt 0%
        values: B=0.14
    C  =iferror(if(isblank(A81),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A81)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C81  (pattern 3 of 4 in this row)  fmt 0%
        values: C=0.14
    D:L  =$C81   <- as written in D81  (pattern 4 of 4 in this row)  fmt 0%
        values: D=0.14, E=0.14, F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14
[82]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A82; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Drug resistance
    B  =index(C82:Y82,,match($A$3,$C$1:$Y$1,0))   <- as written in B82  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.04
    C  =iferror(if(isblank(A82),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A82)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C82  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.04
    D:L  =$C82   <- as written in D82  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04
[83]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A83; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Unprogrammed deworming
    B  =index(C83:Y83,,match($A$3,$C$1:$Y$1,0))   <- as written in B83  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.14
    C  =iferror(if(isblank(A83),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A83)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C83  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.14
    D:L  =$C83   <- as written in D83  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14
[84]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A84; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=Marginal funding goes to lower priority …
    B  =index(C84:Y84,,match($A$3,$C$1:$Y$1,0))   <- as written in B84  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.025
    C  =iferror(if(isblank(A84),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A84)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C84  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.025
    D:L  =$C84   <- as written in D84  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025
[85]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A85; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: A=General equilibrium effects
    B  =index(C85:Y85,,match($A$3,$C$1:$Y$1,0))   <- as written in B85  (pattern 2 of 4 in this row)  fmt 0%
        values: B=-0.03
    C  =iferror(if(isblank(A85),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A85)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C85  (pattern 3 of 4 in this row)  fmt 0%
        values: C=-0.03
    D:L  =$C85   <- as written in D85  (pattern 4 of 4 in this row)  fmt 0%
        values: D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03
[86]
    B  =index(C86:Y86,,match($A$3,$C$1:$Y$1,0))   <- as written in B86  (pattern 1 of 3 in this row)  fmt 0%
        values: B=
    C  =iferror(if(isblank(A86),"",index(InclusionExclusion!$L:L,match(1,(InclusionExclusion!B:B=A86)*(InclusionExclusion!A:A="Deworming"),0))),"Not specified")   <- as written in C86  (pattern 2 of 3 in this row)  fmt 0%
        values: C=
    D:L  =$C86   <- as written in D86  (pattern 3 of 3 in this row)  fmt 0%
        values: D=, E=, F=, G=, H=, I=, J=, K=, L=
[87] A="Total adjustment factor for excluded effects"
    B  =index(C87:Y87,,match($A$3,$C$1:$Y$1,0))   <- as written in B87  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.213
    C:L  =1+sum(C73:C86)   <- as written in C87  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.213, D=1.213, E=1.213, F=1.213, G=1.213, H=1.213, I=1.213, J=1.213, K=1.213, L=1.213
[88] A="Checksum"
    B  =index(C88:Y88,,match($A$3,$C$1:$Y$1,0))   <- as written in B88  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=OK
    C:L  =if(C87=index(InclusionExclusion!$L:$L,match("Deworming adjustment factor",InclusionExclusion!$J:$J,0)),"OK","Error")   <- as written in C88  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=OK, D=OK, E=OK, F=OK, G=OK, H=OK, I=OK, J=OK, K=OK, L=OK
[90] A="Results after adjustments for excluded effects"
[91] A="Total units of value generated, before accounting for leverage and funging"
    B  =index(A91:L91,,match($A$3,$A$1:$L$1,0))   <- as written in B91  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=5482.52472
    C  =sum(D91:L91)   <- as written in C91  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=5482.52472
    D:L  =D65*D87   <- as written in D91  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=571.3870595, E=221.0011408, F=520.1932727, G=2278.119394, H=396.6498156, I=597.9382191, J=704.7502373, K=160.5163582, L=31.96922279
[92] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B  =index(A92:L92,,match($A$3,$A$1:$L$1,0))   <- as written in B92  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01788947492
    C:L  =C91/C16   <- as written in C92  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01788947492, D=0.008500365384, E=0.003812832308, F=0.0109951581, G=0.03954094288, H=0.02131714326, I=0.02812231117, J=0.0318635194, K=0.01331778379, L=0.01378038933
[94] A="Cost-effectiveness in multiples of cash, after adjustments for excluded effects"
    B  =index(C94:AA94,,match($A$3,$C$1:$AA$1,0))   <- as written in B94  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=5.200056608
    C:L  =C92/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C94  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=5.200056608, D=2.470859619, E=1.108302168, F=3.196038162, G=11.49363758, H=6.196400519, I=8.174505439, J=9.261988144, K=3.87117173, L=4.005640464
[96] A="Leverage/Funging adjustment" [note]
[98] A="Cost per treatment breakdown:" [note]
[99] A="Philanthropic actors"
    B  =index(A99:L99,,match($A$3,$A$1:$L$1,0))   <- as written in B99  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.3225846322
    C  =sumproduct(D99:T99,D7:T7)   <- as written in C99  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.3225846322
    D:L  =D8*D$23   <- as written in D99  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.3225846322, E=0.3225846322, F=0.3225846322, G=0.3225846322, H=0.3225846322, I=0.3225846322, J=0.3225846322, K=0.3225846322, L=0.3225846322
[100] A="Government financial costs"
    B  =index(A100:L100,,match($A$3,$A$1:$L$1,0))   <- as written in B100  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0
    C  =sumproduct(D100:T100,D7:T7)   <- as written in C100  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0
    D:L  =D9*D$23   <- as written in D100  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[101] A="Government in-kind costs"
    B  =index(A101:L101,,match($A$3,$A$1:$L$1,0))   <- as written in B101  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.2965841471
    C  =sumproduct(D101:T101,D7:T7)   <- as written in C101  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.2965841471
    D:L  =D10*D$23   <- as written in D101  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.2965841471, E=0.2965841471, F=0.2965841471, G=0.2965841471, H=0.2965841471, I=0.2965841471, J=0.2965841471, K=0.2965841471, L=0.2965841471
[102] A="Donated drug costs"
    B  =index(A102:L102,,match($A$3,$A$1:$L$1,0))   <- as written in B102  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.3694450443
    C  =sumproduct(D102:T102,D7:T7)   <- as written in C102  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.3694450443
    D:L  =D11*D$23   <- as written in D102  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.3694450443, E=0.3694450443, F=0.3694450443, G=0.3694450443, H=0.3694450443, I=0.3694450443, J=0.3694450443, K=0.3694450443, L=0.3694450443
[103] A="Total costs"
    B  =index(A103:L103,,match($A$3,$A$1:$L$1,0))   <- as written in B103  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.9886138236
    C:L  =sum(C99:C102)   <- as written in C103  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.9886138236, D=0.9886138236, E=0.9886138236, F=0.9886138236, G=0.9886138236, H=0.9886138236, I=0.9886138236, J=0.9886138236, K=0.9886138236, L=0.9886138236
[104] A="CHECKSUM"
    B  =index(A104:L104,,match($A$3,$A$1:$L$1,0))   <- as written in B104  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0
    C:L  =(C103-C23)/C103   <- as written in C104  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[106] A="Total expenditure attributable to different actors:"
[107] A="Philanthropic actors"
    B  =index(A107:L107,,match($A$3,$A$1:$L$1,0))   <- as written in B107  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:L  =C15   <- as written in C107  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[108] A="Government financial costs"
    B  =index(A108:L108,,match($A$3,$A$1:$L$1,0))   <- as written in B108  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sum(D108:L108)   <- as written in C108  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:L  =D9*D$16   <- as written in D108  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[109] A="Government in-kind costs"
    B  =index(A109:L109,,match($A$3,$A$1:$L$1,0))   <- as written in B109  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=91939.94924
    C  =sum(D109:L109)   <- as written in C109  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=91939.94924
    D:L  =D10*D$16   <- as written in D109  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=20165.73525, E=17388.73806, F=14193.33677, G=17284.25699, H=5582.12436, I=6378.617485, J=6635.333296, K=3615.834905, L=695.9721243
[110] A="Donated drug costs"
    B  =index(A110:L110,,match($A$3,$A$1:$L$1,0))   <- as written in B110  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=114526.5482
    C  =sum(D110:L110)   <- as written in C110  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=114526.5482
    D:L  =D11*D$16   <- as written in D110  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=25119.78818, E=21660.5748, F=17680.1693, G=21530.42619, H=6953.467345, I=7945.632438, J=8265.414816, K=4504.125726, L=866.9494133
[111] A="Total expenditure"
    B  =index(A111:L111,,match($A$3,$A$1:$L$1,0))   <- as written in B111  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=306466.4975
    C:L  =sum(C107:C110)   <- as written in C111  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=306466.4975, D=67219.1175, E=57962.46018, F=47311.12258, G=57614.18996, H=18607.0812, I=21262.05828, J=22117.77765, K=12052.78302, L=2319.907081
[113] A="Upstream / downstream expenditure"
[114] A="Expenditure causally upstream of our donation" [note]
    B  =index(A114:L114,,match($A$3,$A$1:$L$1,0))   <- as written in B114  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:L  =C107+C108   <- as written in C114  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=100000, D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[115] A="Expenditure causally downstream of our donation" [note]
    B  =index(A115:L115,,match($A$3,$A$1:$L$1,0))   <- as written in B115  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=206466.4975
    C:L  =C109+C110   <- as written in C115  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=206466.4975, D=45285.52343, E=39049.31285, F=31873.50608, G=38814.68318, H=12535.59171, I=14324.24992, J=14900.74811, K=8119.96063, L=1562.921538
[117] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[118] A="Domestic government financial costs"
    B  =index(A118:L118,,match($A$3,$A$1:$L$1,0))   <- as written in B118  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:L  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C118  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507, I=0.003577681507, J=0.003577681507, K=0.003577681507, L=0.003577681507
[119] A="Domestic government in-kind costs"
    B  =index(A119:L119,,match($A$3,$A$1:$L$1,0))   <- as written in B119  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.003577681507
    C:L  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$32   <- as written in C119  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.003577681507, D=0.003577681507, E=0.003577681507, F=0.003577681507, G=0.003577681507, H=0.003577681507, I=0.003577681507, J=0.003577681507, K=0.003577681507, L=0.003577681507
[120] A="Donated drug costs"
    B  =index(A120:L120,,match($A$3,$A$1:$L$1,0))   <- as written in B120  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.00524276989
    C:L  ='Moral weights'!$B$6/'Counterfactual non-philanthropi'!$D$34   <- as written in C120  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.00524276989, D=0.00524276989, E=0.00524276989, F=0.00524276989, G=0.00524276989, H=0.00524276989, I=0.00524276989, J=0.00524276989, K=0.00524276989, L=0.00524276989
[122] A="Probability of scenarios in absence of philanthropic spending"
[123] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B  =index(A123:L123,,match($A$3,$A$1:$L$1,0))   <- as written in B123  fmt 0%
        values: B=0.2
    C:L  entered values: C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2  fmt 0%
[124] A="Scenario 3: Government financial costs would stay the same" [note]
    B  =index(A124:L124,,match($A$3,$A$1:$L$1,0))   <- as written in B124  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[125] A="Scenario 4: Distributions would go unfunded" [note]
    B  =index(A125:L125,,match($A$3,$A$1:$L$1,0))   <- as written in B125  fmt 0%
        values: B=0.8
    C:L  entered values: C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8  fmt 0%
[127] A="What fraction of the program would still happen?"
[128] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A128:L128,,match($A$3,$A$1:$L$1,0))   <- as written in B128  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:L  =1   <- as written in C128  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1
[129] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A129:L129,,match($A$3,$A$1:$L$1,0))   <- as written in B129  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:L  =C108/C114   <- as written in C129  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[130] A="Scenario 4: Distributions would go unfunded"
    B  =index(A130:L130,,match($A$3,$A$1:$L$1,0))   <- as written in B130  fmt 0%
        values: B=0
    C:L  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt 0%
[132] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[133] A="Scenario 1: Government costs would replace philanthropic costs"
[134] A="Government financial"
    B  =index(A134:L134,,match($A$3,$A$1:$L$1,0))   <- as written in B134  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=100000
    C  =sumif(D134:T134,"<>#DIV/0!")   <- as written in C134  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D:L  =D107   <- as written in D134  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=21933.59407, E=18913.14733, F=15437.6165, G=18799.50678, H=6071.489496, I=6937.808361, J=7217.029541, K=3932.822386, L=756.9855434
[135] A="Government in-kind"
    B  =index(A135:L135,,match($A$3,$A$1:$L$1,0))   <- as written in B135  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D135:T135,"<>#DIV/0!")   <- as written in C135  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[136] A="Donated drugs"
    B  =index(A136:L136,,match($A$3,$A$1:$L$1,0))   <- as written in B136  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D136:T136,"<>#DIV/0!")   <- as written in C136  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[138] A="Scenario 3: Government financial costs would stay the same"
[139] A="Government financial"
    B  =index(A139:L139,,match($A$3,$A$1:$L$1,0))   <- as written in B139  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D139:T139,"<>#DIV/0!")   <- as written in C139  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0
    D:L  entered values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0  fmt "$"#,##0
[140] A="Government in-kind" [note]
    B  =index(A140:L140,,match($A$3,$A$1:$L$1,0))   <- as written in B140  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-91939.94924
    C  =sumif(D140:T140,"<>#DIV/0!")   <- as written in C140  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-91939.94924
    D:L  =(D109-D129*D109)*-1   <- as written in D140  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-20165.73525, E=-17388.73806, F=-14193.33677, G=-17284.25699, H=-5582.12436, I=-6378.617485, J=-6635.333296, K=-3615.834905, L=-695.9721243
[141] A="Donated drugs" [note]
    B  =index(A141:L141,,match($A$3,$A$1:$L$1,0))   <- as written in B141  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-114526.5482
    C  =sumif(D141:T141,"<>#DIV/0!")   <- as written in C141  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-114526.5482
    D:L  =(D110-D110*D129)*-1   <- as written in D141  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-25119.78818, E=-21660.5748, F=-17680.1693, G=-21530.42619, H=-6953.467345, I=-7945.632438, J=-8265.414816, K=-4504.125726, L=-866.9494133
[143] A="Scenario 4: Distributions would go unfunded"
[144] A="Government financial"
    B  =index(A144:L144,,match($A$3,$A$1:$L$1,0))   <- as written in B144  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=0
    C  =sumif(D144:T144,"<>#DIV/0!")   <- as written in C144  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=0
    D:L  =-D108   <- as written in D144  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[145] A="Government in-kind" [note]
    B  =index(A145:L145,,match($A$3,$A$1:$L$1,0))   <- as written in B145  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-91939.94924
    C  =sumif(D145:T145,"<>#DIV/0!")   <- as written in C145  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-91939.94924
    D:L  =-D109   <- as written in D145  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-20165.73525, E=-17388.73806, F=-14193.33677, G=-17284.25699, H=-5582.12436, I=-6378.617485, J=-6635.333296, K=-3615.834905, L=-695.9721243
[146] A="Donated drugs" [note]
    B  =index(A146:L146,,match($A$3,$A$1:$L$1,0))   <- as written in B146  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=-114526.5482
    C  =sumif(D146:T146,"<>#DIV/0!")   <- as written in C146  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=-114526.5482
    D:L  =-D110   <- as written in D146  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=-25119.78818, E=-21660.5748, F=-17680.1693, G=-21530.42619, H=-6953.467345, I=-7945.632438, J=-8265.414816, K=-4504.125726, L=-866.9494133
[148] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[149] A="Scenario 1: Government costs would replace philanthropic costs"
[150] A="Government financial"
    B  =index(A150:L150,,match($A$3,$A$1:$L$1,0))   <- as written in B150  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1788.947492
    C  =sumif(D150:T150,"<>#DIV/0!")   <- as written in C150  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1788.947492
    D:L  =D134*D$92   <- as written in D150  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=186.4435637, E=72.11265919, F=169.7390341, G=743.3502236, H=129.4268114, I=195.1072056, J=229.9599608, K=52.3764782, L=10.43155551
[151] A="Government in-kind"
    B  =index(A151:L151,,match($A$3,$A$1:$L$1,0))   <- as written in B151  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D151:T151,"<>#DIV/0!")   <- as written in C151  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D135*D$92   <- as written in D151  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[152] A="Donated drugs"
    B  =index(A152:L152,,match($A$3,$A$1:$L$1,0))   <- as written in B152  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D152:T152,"<>#DIV/0!")   <- as written in C152  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D136*D$92   <- as written in D152  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[154] A="Scenario 3: Government financial costs would stay the same"
[155] A="Government financial"
    B  =index(A155:L155,,match($A$3,$A$1:$L$1,0))   <- as written in B155  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D155:T155,"<>#DIV/0!")   <- as written in C155  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D139*D$92   <- as written in D155  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[156] A="Government in-kind"
    B  =index(A156:L156,,match($A$3,$A$1:$L$1,0))   <- as written in B156  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1644.757416
    C  =sumif(D156:T156,"<>#DIV/0!")   <- as written in C156  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1644.757416
    D:L  =D140*D$92   <- as written in D156  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-171.4161179, E=-66.30034225, F=-156.0579818, G=-683.4358182, H=-118.9949447, I=-179.3814657, J=-211.4250712, K=-48.15490747, L=-9.590766838
[157] A="Donated drugs"
    B  =index(A157:L157,,match($A$3,$A$1:$L$1,0))   <- as written in B157  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2048.819812
    C  =sumif(D157:T157,"<>#DIV/0!")   <- as written in C157  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2048.819812
    D:L  =D141*D$92   <- as written in D157  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-213.5273779, E=-82.58813939, F=-194.3962568, G=-851.3333523, H=-148.2280595, I=-223.4495478, J=-263.3652053, K=-59.98497256, L=-11.94690045
[159] A="Scenario 4: Distributions would go unfunded"
[160] A="Government financial"
    B  =index(A160:L160,,match($A$3,$A$1:$L$1,0))   <- as written in B160  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D160:T160,"<>#DIV/0!")   <- as written in C160  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =D144*D$92   <- as written in D160  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[161] A="Government in-kind"
    B  =index(A161:L161,,match($A$3,$A$1:$L$1,0))   <- as written in B161  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-1644.757416
    C  =sumif(D161:T161,"<>#DIV/0!")   <- as written in C161  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-1644.757416
    D:L  =D145*D$92   <- as written in D161  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-171.4161179, E=-66.30034225, F=-156.0579818, G=-683.4358182, H=-118.9949447, I=-179.3814657, J=-211.4250712, K=-48.15490747, L=-9.590766838
[162] A="Donated drugs"
    B  =index(A162:L162,,match($A$3,$A$1:$L$1,0))   <- as written in B162  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2048.819812
    C  =sumif(D162:T162,"<>#DIV/0!")   <- as written in C162  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2048.819812
    D:L  =D146*D$92   <- as written in D162  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-213.5273779, E=-82.58813939, F=-194.3962568, G=-851.3333523, H=-148.2280595, I=-223.4495478, J=-263.3652053, K=-59.98497256, L=-11.94690045
[165] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[166] A="Scenario 1: Government costs would replace philanthropic costs"
[167] A="Government financial"
    B  =index(A167:L167,,match($A$3,$A$1:$L$1,0))   <- as written in B167  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-357.7681507
    C  =sumif(D167:T167,"<>#DIV/0!")   <- as written in C167  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-357.7681507
    D:L  =-D134*D118   <- as written in D167  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-78.47141387, E=-67.66521744, F=-55.23087506, G=-67.25864774, H=-21.72185569, I=-24.82126867, J=-25.82023312, K=-14.07038592, L=-2.70825318
[168] A="Government in-kind"
    B  =index(A168:L168,,match($A$3,$A$1:$L$1,0))   <- as written in B168  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D168:T168,"<>#DIV/0!")   <- as written in C168  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D135*D119   <- as written in D168  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[169] A="Donated drugs"
    B  =index(A169:L169,,match($A$3,$A$1:$L$1,0))   <- as written in B169  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D169:T169,"<>#DIV/0!")   <- as written in C169  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D136*D120   <- as written in D169  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[171] A="Scenario 3: Government financial costs would stay the same"
[172] A="Government financial"
    B  =index(A172:L172,,match($A$3,$A$1:$L$1,0))   <- as written in B172  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D172:T172,"<>#DIV/0!")   <- as written in C172  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D139*D118   <- as written in D172  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[173] A="Government in-kind"
    B  =index(A173:L173,,match($A$3,$A$1:$L$1,0))   <- as written in B173  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=328.9318561
    C  =sumif(D173:T173,"<>#DIV/0!")   <- as written in C173  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=328.9318561
    D:L  =-D140*D119   <- as written in D173  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=72.14657807, E=62.21136657, F=50.77923849, G=61.83756659, H=19.97106309, I=22.82066182, J=23.73910922, K=12.93630567, L=2.489966598
[174] A="Donated drugs"
    B  =index(A174:L174,,match($A$3,$A$1:$L$1,0))   <- as written in B174  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=600.4363386
    C  =sumif(D174:T174,"<>#DIV/0!")   <- as written in C174  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=600.4363386
    D:L  =-D141*D120   <- as written in D174  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=131.6972691, E=113.5614094, F=92.69305928, G=112.8790702, H=36.45542923, I=41.6571225, J=43.33366793, K=23.61409474, L=4.545216281
[176] A="Scenario 4: Distributions would go unfunded"
[177] A="Government financial"
    B  =index(A177:L177,,match($A$3,$A$1:$L$1,0))   <- as written in B177  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=0
    C  =sumif(D177:T177,"<>#DIV/0!")   <- as written in C177  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=0
    D:L  =-D144*D118   <- as written in D177  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0
[178] A="Government in-kind"
    B  =index(A178:L178,,match($A$3,$A$1:$L$1,0))   <- as written in B178  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=328.9318561
    C  =sumif(D178:T178,"<>#DIV/0!")   <- as written in C178  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=328.9318561
    D:L  =-D145*D119   <- as written in D178  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=72.14657807, E=62.21136657, F=50.77923849, G=61.83756659, H=19.97106309, I=22.82066182, J=23.73910922, K=12.93630567, L=2.489966598
[179] A="Donated drugs"
    B  =index(A179:L179,,match($A$3,$A$1:$L$1,0))   <- as written in B179  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=600.4363386
    C  =sumif(D179:T179,"<>#DIV/0!")   <- as written in C179  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=600.4363386
    D:L  =-D146*D120   <- as written in D179  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=131.6972691, E=113.5614094, F=92.69305928, G=112.8790702, H=36.45542923, I=41.6571225, J=43.33366793, K=23.61409474, L=4.545216281
[182] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[183] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A183:L183,,match($A$3,$A$1:$L$1,0))   <- as written in B183  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1431.179341
    C  =sumif(D183:T183,"<>#DIV/0!")   <- as written in C183  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=1431.179341
    D:L  =SUM(D150:D152,D167:D169)   <- as written in D183  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=107.9721499, E=4.447441741, F=114.5081591, G=676.0915759, H=107.7049557, I=170.2859369, J=204.1397276, K=38.30609228, L=7.723302328
[184] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A184:L184,,match($A$3,$A$1:$L$1,0))   <- as written in B184  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2764.209033
    C  =sumif(D184:T184,"<>#DIV/0!")   <- as written in C184  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2764.209033
    D:L  =SUM(D155:D157,D172:D174)   <- as written in D184  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-181.0996486, E=26.88429429, F=-206.9819408, G=-1360.052534, H=-210.7965119, I=-338.3532293, J=-407.7174994, K=-71.58947962, L=-14.50248441
[185] A="Scenario 4: Distributions would go unfunded"
    B  =index(A185:L185,,match($A$3,$A$1:$L$1,0))   <- as written in B185  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=-2764.209033
    C  =sumif(D185:T185,"<>#DIV/0!")   <- as written in C185  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=-2764.209033
    D:L  =SUM(D160:D162,D177:D179)   <- as written in D185  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=-181.0996486, E=26.88429429, F=-206.9819408, G=-1360.052534, H=-210.7965119, I=-338.3532293, J=-407.7174994, K=-71.58947962, L=-14.50248441
[187] A="Net units of value created by philanthropic spending"
[188] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =index(A188:L188,,match($A$3,$A$1:$L$1,0))   <- as written in B188  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=357.7681507
    C  =sumif(D188:T188,"<>#DIV/0!")   <- as written in C188  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=357.7681507
    D:L  =D$8*D$91-D183   <- as written in D188  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=78.47141387, E=67.66521744, F=55.23087506, G=67.25864774, H=21.72185569, I=24.82126867, J=25.82023312, K=14.07038592, L=2.70825318
[189] A="Scenario 3: Government financial costs would stay the same"
    B  =index(A189:L189,,match($A$3,$A$1:$L$1,0))   <- as written in B189  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4553.156525
    C  =sumif(D189:T189,"<>#DIV/0!")   <- as written in C189  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4553.156525
    D:L  =D$8*D$91-D184   <- as written in D189  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=367.5432123, E=45.2283649, F=376.7209749, G=2103.402757, H=340.2233233, I=533.4604348, J=637.6774601, K=123.9659578, L=24.93403991
[190] A="Scenario 4: Distributions would go unfunded"
    B  =index(A190:L190,,match($A$3,$A$1:$L$1,0))   <- as written in B190  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=4553.156525
    C  =sumif(D190:T190,"<>#DIV/0!")   <- as written in C190  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=4553.156525
    D:L  =D$8*D$91-D185   <- as written in D190  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=367.5432123, E=45.2283649, F=376.7209749, G=2103.402757, H=340.2233233, I=533.4604348, J=637.6774601, K=123.9659578, L=24.93403991
[191] A="Overall"
    B  =index(A191:L191,,match($A$3,$A$1:$L$1,0))   <- as written in B191  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=3714.078851
    C  =sum(D191:L191)   <- as written in C191  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=3714.078851
    D:L  =SUMPRODUCT(D188:D190,D123:D125)   <- as written in D191  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=309.7288526, E=49.71573541, F=312.422955, G=1696.173935, H=276.5230298, I=431.7326016, J=515.3060147, K=101.9868434, L=20.48888257
[194] A="Results after leverage / funging"
[196] A="Total units of value generated, after accounting for leverage and funging"
    B  =index(A196:L196,,match($A$3,$A$1:$L$1,0))   <- as written in B196  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3714.078851
    C:L  =C191   <- as written in C196  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=3714.078851, D=309.7288526, E=49.71573541, F=312.422955, G=1696.173935, H=276.5230298, I=431.7326016, J=515.3060147, K=101.9868434, L=20.48888257
[197] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B  =index(A197:L197,,match($A$3,$A$1:$L$1,0))   <- as written in B197  (pattern 1 of 2 in this row)  fmt 0.000
        values: B=0.03714078851
    C:L  =C196/C107   <- as written in C197  (pattern 2 of 2 in this row)  fmt 0.000
        values: C=0.03714078851, D=0.01412120839, E=0.002628633645, F=0.02023777148, G=0.0902243849, H=0.04554451259, I=0.06222896038, J=0.07140140024, K=0.02593222715, L=0.02706641196
[198] A="Cost per outcome as good as: averting the death of an individual under 5" [note]
    B  =index(A198:L198,,match($A$3,$A$1:$L$1,0))   <- as written in B198  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2692.457646
    C:L  =index('Moral weights'!$A$1:$ZU$28,match("Value assigned to averting the death of an individual under 5",'Moral weights'!$A$1:$A$28,0),match($B1,'Moral weights'!$A$1:$ZU1,0))/C197   <- as written in C198  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2692.457646, D=7081.546934, E=38042.57782, F=4941.255517, G=1108.347817, H=2195.654192, I=1606.968836, J=1400.532758, K=3856.205617, L=3694.616048
[200] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B  =index(C200:L200,,match($A$3,$C$1:$L$1,0))   <- as written in B200  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=10.79596822
    C:L  =C197/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in C200  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: C=10.79596822, D=4.104708682, E=0.7640830051, F=5.882652107, G=26.22614196, H=13.23873645, I=18.08851954, J=20.75473566, K=7.537898667, L=7.86757996
[201] A="% change in cost-effectiveness from leverage and funging"
    B  =index(C201:L,,match($A$3,$C$1:$L$1,0))   <- as written in B201  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1.076125133
    C:L  =(C200-C94)/C94   <- as written in C201  (pattern 2 of 2 in this row)  fmt 0%
        values: C=1.076125133, D=0.6612472236, E=-0.3105824141, F=0.8406075925, G=1.281796496, H=1.136520454, I=1.212796808, J=1.240851029, K=0.9471878779, L=0.9641253457
```
