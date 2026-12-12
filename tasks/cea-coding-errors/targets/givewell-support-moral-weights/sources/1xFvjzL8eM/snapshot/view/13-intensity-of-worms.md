# Intensity of worms

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Intensity of Worms Sheet"
[2] A="Baseline prevalence compared to Miguel & Kremer study"
[4] A="Summary" | B="Ratio of average rate of all infections" [note] | H="Average of ratio of infection rates" [note]
[5] B="Any prev" | C="H/S prev" | D="Any intens" | E="H/S intens" | F="Super average:" | H="Any prev" | I="H/S prev" | J="Any intens" | K="H/S intens" | M="Super average:"
[6] A="SCI programs"
    B  =B51   <- as written in B6  (pattern 1 of 10 in this row)  fmt 0.00%
        values: B=0.1226371437
    C  =AVERAGE(D47:E47)/AVERAGE(D17:E17)   <- as written in C6  (pattern 2 of 10 in this row)  fmt 0.00%
        values: C=0.1714115248
    D  =H51   <- as written in D6  (pattern 3 of 10 in this row)  fmt 0.00%
        values: D=0.1003304715
    E  =AVERAGE(J49:K49)/AVERAGE(J19:K19)   <- as written in E6  (pattern 4 of 10 in this row)  fmt 0.00%
        values: E=0.0895747921
    F  =AVERAGE(B6:E6)   <- as written in F6  (pattern 5 of 10 in this row)  fmt 0.00%
        values: F=0.120988483
    H  =AVERAGE(B48:E48)   <- as written in H6  (pattern 6 of 10 in this row)  fmt 0.00%
        values: H=0.1761909908
    I  =AVERAGE(D48:E48)   <- as written in I6  (pattern 7 of 10 in this row)  fmt 0.00%
        values: I=0.2794912893
    J  =AVERAGE(H48:K48)   <- as written in J6  (pattern 8 of 10 in this row)  fmt 0.00%
        values: J=0.1094109232
    K  =AVERAGE(J48:K48)   <- as written in K6  (pattern 9 of 10 in this row)  fmt 0.00%
        values: K=0.1066059824
    M  =AVERAGE(H6:K6)   <- as written in M6  (pattern 10 of 10 in this row)  fmt 0.00%
        values: M=0.1679247964
    G,L  EMPTY (no value, no formula)
[7] A="Deworm the World programs"
    B  =B70   <- as written in B7  (pattern 1 of 10 in this row)  fmt 0.00%
        values: B=0.3247218314
    C  =AVERAGE(D66:E66)/AVERAGE(D17:E17)   <- as written in C7  (pattern 2 of 10 in this row)  fmt 0.00%
        values: C=0.249968121
    D  =H70   <- as written in D7  (pattern 3 of 10 in this row)  fmt 0.00%
        values: D=0.2617548335
    E  =AVERAGE(J68:K68)/AVERAGE(J19:K19)   <- as written in E7  (pattern 4 of 10 in this row)  fmt 0.00%
        values: E=0.1722094613
    F  =AVERAGE(B7:E7)   <- as written in F7  (pattern 5 of 10 in this row)  fmt 0.00%
        values: F=0.2521635618
    H  =AVERAGE(B67:E67)   <- as written in H7  (pattern 6 of 10 in this row)  fmt 0.00%
        values: H=0.3100222759
    I  =AVERAGE(D67:E67)   <- as written in I7  (pattern 7 of 10 in this row)  fmt 0.00%
        values: I=0.166816307
    J  =AVERAGE(H67:K67)   <- as written in J7  (pattern 8 of 10 in this row)  fmt 0.00%
        values: J=0.2409695153
    K  =AVERAGE(J67:K67)   <- as written in K7  (pattern 9 of 10 in this row)  fmt 0.00%
        values: K=0.1445759523
    M  =AVERAGE(H7:K7)   <- as written in M7  (pattern 10 of 10 in this row)  fmt 0.00%
        values: M=0.2155960126
    G,L  EMPTY (no value, no formula)
[10] B="Prevalence relative to M&K"
[11] B="Any STH" | C="Any Schisto" | D="Midpoint"
[12] A="Sightsavers programs"
    B:C  =B89   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2266575883, C=1.005172907
    D  =(B12+C12)/2   <- as written in D12  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.6159152475
[15] B="Total prevalence (at any level of infection)" | H="Intensity (eggs per gram)"
[16] A="Miguel & Kremer study" | B="roundworm" | C="whipworm" | D="hookworm" | E="schisto" | F="any infection" | G="any STH" | H="roundworm" | I="whipworm" | J="hookworm" | K="schisto"
[17] A="1998, Group 1 Schools"
    B:G  entered values: B=0.42, C=0.55, D=0.77, E=0.22, F=0.92, G=0.8949  fmt 0%
    H:K  entered values: H=2337, I=161, J=426, K=91
[18] A="1998, Group 1 Schools, <5 km from Lake Victoria"
    E  entered values: E=0.8  fmt 0%
    K  entered values: K=487
[19] A="Average intensity, normalized to M&K moderate infection threshold"
    H  =H17/5000   <- as written in H19  (pattern 1 of 4 in this row)  fmt 0.00%
        values: H=0.4674
    I  =I17/400   <- as written in I19  (pattern 2 of 4 in this row)  fmt 0.00%
        values: I=0.4025
    J  =J17/750   <- as written in J19  (pattern 3 of 4 in this row)  fmt 0.00%
        values: J=0.568
    K  =K17/250   <- as written in K19  (pattern 4 of 4 in this row)  fmt 0.00%
        values: K=0.364
[20] A="M&K overall average infection rate" [note]
    B  =AVERAGE(B17:E17)   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.49
    H  =AVERAGE(H19:K19)   <- as written in H20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.450475
[22] A="Note: All cases of schistosomiasis are S. mansoni."
[23] B="Total prevalence (at any level of infection)" | H="Intensity (eggs per gram)" | M="Treatments"
[24] A="SCI programs" [note] | B="asc" | C="trich" | D="hookworm" | E="schisto" | H="asc" | I="trich" | J="hookworm" | K="schisto mansoni" | M="SCI Countries" | N="Total Treatments" | O="% of total" | P="FY 2015-2016 Actual Treatments" | Q="Planned treatments for April 2016 to March 2017" | R="Planned treatments for April 2017 - March 2018"
[25] A="Liberia" | M="Liberia"
    B:E  entered values: B=0.128, C=0.0065, D=0.152, E=0.39  fmt 0.0%
    H:K  entered values: H=4.32, I=0.15, J=5.05, K=16.32
    N  =sum(P25:R25)   <- as written in N25  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=1756849
    O  =N25/N$45   <- as written in O25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.01131822108
    P:R  entered values: P=0, Q=916849, R=840000  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[26] A="Malawi" | M="Malawi"
    B:E  entered values: B=0.0009, C=0, D=0.0018, E=0.1051  fmt 0.0%
    H:K  entered values: H=0.085, I=0, J=0.341, K=1.89
    N  =sum(P26:R26)   <- as written in N26  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=17868939
    O  =N26/N$45   <- as written in O26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.1151178058
    P:R  entered values: P=6188939, Q=6000000, R=5680000  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[27] A="Mozambique" | M="Mozambique"
    B:D  entered values: B=0.0595, C=0.0414, D=0.1063  fmt 0.0%
    E  entered values: E=0.0282  fmt 0.00%
    H:K  entered values: H=2.18, I=7.23, J=9.04, K=0.53  fmt #,##0.00
    N  =sum(P27:R27)   <- as written in N27  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=17479942
    O  =N27/N$45   <- as written in O27  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.1126117543
    P:R  entered values: P=4436484, Q=5785858, R=7257600  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[28] A="Tanzania" | M="Tanzania"
    B:E  entered values: B=0, C=0.0012, D=0.1016, E=0.0235  fmt 0.0%
    H:K  entered values: H=0, I=0, J=45.62, K=29.47
    N  =sum(P28:R28)   <- as written in N28  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=8118920
    O  =N28/N$45   <- as written in O28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.05230485459
    P:R  entered values: P=2920958, Q=2470462, R=2727500  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[29] A="Cote d'Ivoire" | M="Cote D'Ivoire"
    B:E  entered values: B=0.024, C=0.008, D=0.128, E=0.157  fmt 0.0%
    H:K  entered values: H=107.5, I=15.49, J=44, K=33.94
    N  =sum(P29:R29)   <- as written in N29  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=6450647
    O  =N29/N$45   <- as written in O29  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.04155727034
    P:R  entered values: P=1409871, Q=2415176, R=2625600  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[30] A="Zambia" | M="Zambia"
    B:E  entered values: B=0.03, C=0.003, D=0.112, E=0.111  fmt 0.0%
    H:K  entered values: H=82.9, I=13.8, J=27.5, K=2.36
    N  =sum(P30:R30)   <- as written in N30  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=4740000
    O  =N30/N$45   <- as written in O30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.03053669832
    P:R  entered values: P=0, Q=2000000, R=2740000  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[31] A="Uganda" | M="Uganda"
    B:E  entered values: B=0.011, C=0.033, D=0.152, E=0.063  fmt 0.0%
    H:K  entered values: H=9.9, I=1.1, J=24.4, K=3
    N  =sum(P31:R31)   <- as written in N31  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=3988044
    O  =N31/N$45   <- as written in O31  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.02569234104
    P:R  entered values: P=890089, Q=1145755, R=1952200  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[32] A="Ethiopia" | M="Ethiopia"
    B:E  entered values: B=0.039, C=0.1, D=0.048, E=0.039  fmt 0.0%
    H:K  entered values: H=184.9, I=8.2, J=10.3, K=9  fmt #,##0.00
    N  =sum(P32:R32)   <- as written in N32  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=28970605
    O  =N32/N$45   <- as written in O32  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.1866385285
    P:R  entered values: P=8179236, Q=13153769, R=7637600  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[33] A="Madagascar" [note] | M="Madagascar"
    B:E  entered values: B=0.03, C=0.009, D=0.009, E=0.051  fmt 0.00%
    H:K  entered values: H=116.4, I=1, J=2.3, K=14.3
    N  =sum(P33:R33)   <- as written in N33  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=8679588
    O  =N33/N$45   <- as written in O33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.05591686926
    P:R  entered values: P=1278388, Q=1500000, R=5901200  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[34] A="DRC" | M="DRC"
    E  entered values: E=0.318  fmt 0.00%
    H:K  entered values: H=1259.3, I=96, J=2.2, K=58.6
    N  =sum(P34:R34)   <- as written in N34  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=16920868
    O  =N34/N$45   <- as written in O34  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.1090100087
    P:R  entered values: P=1487821, Q=3640047, R=11793000  fmt #,##0
    F:G,L  EMPTY (no value, no formula)
[35] M="Zanzibar"
    N  =sum(P35:R35)   <- as written in N35  (pattern 1 of 3 in this row)  fmt #,##0
        values: N=6139429
    O  =N35/N$45   <- as written in O35  (pattern 2 of 3 in this row)  fmt 0.00%
        values: O=0.03955229773
    P,R  entered values: P=1499429, R=2640000  fmt #,##0
    Q  =600000+ 1400000   <- as written in Q35  (pattern 3 of 3 in this row)  fmt #,##0
        values: Q=2000000
[36] A="Source Key" | M="Niger"
    N  =sum(P36:R36)   <- as written in N36  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=5972022
    O  =N36/N$45   <- as written in O36  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.03847380468
    P:R  entered values: P=89442, Q=2175913, R=3706667  fmt #,##0
[37] A="Fiona Fleming, email to GiveWell, November 2, 2016" | M="Zimbabwe" [note]
    N  =sum(P37:R37)   <- as written in N37  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=0
    O  =N37/N$45   <- as written in O37  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0
    P,R  entered values: P=0, R=0  fmt #,##0
    Q  EMPTY (no value, no formula)
[38] A="Unpublished studies shared with GiveWell" | M="Burundi"
    N  =sum(P38:R38)   <- as written in N38  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=1557141
    O  =N38/N$45   <- as written in O38  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.01003163396
    P:R  entered values: P=717141, Q=600000, R=240000  fmt #,##0
[39] A="SCI report to DFID (October 2013), Annex 1 (Pg 26)." | M="Mauritania"
    N  =sum(P39:R39)   <- as written in N39  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=495200
    O  =N39/N$45   <- as written in O39  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.00319024747
    P:R  entered values: P=0, Q=200000, R=295200  fmt #,##0
[40] A="Fiona Fleming, email to GiveWell, November 7, 2016" | M="Chad"
    N  =sum(P40:R40)   <- as written in N40  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=4000000
    O  =N40/N$45   <- as written in O40  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.02576936567
    P:R  entered values: P=0, Q=0, R=4000000  fmt #,##0
[41] A="SCI 2016 report to DFID" | M="Sudan"
    N  =sum(P41:R41)   <- as written in N41  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=14884874
    O  =N41/N$45   <- as written in O41  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.09589344027
    P:R  entered values: P=3084874, Q=5000000, R=6800000  fmt #,##0
[42] M="Nigeria"
    N  =sum(P42:R42)   <- as written in N42  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=7200000
    O  =N42/N$45   <- as written in O42  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.04638485821
    P:R  entered values: P=0, Q=1600000, R=5600000  fmt #,##0
[43] M="Yemen"
    N  =sum(P43:R43)   <- as written in N43  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=760142
    O  =N43/N$45   <- as written in O43  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.00489709429
    P:R  entered values: P=356803, Q=403339, R=0  fmt #,##0
[44] M="Rwanda"
    N  =sum(P44:R44)   <- as written in N44  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=1712224
    O  =N44/N$45   <- as written in O44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: O=0.01103073159
    P:R  entered values: P=212224, Q=1500000, R=0  fmt #,##0
[45] M="Total"
    N  =SUM(N25:N42)   <- as written in N45  (pattern 1 of 3 in this row)  fmt #,##0
        values: N=155223068
    O  =N45/N$45   <- as written in O45  (pattern 2 of 3 in this row)  fmt 0.00%
        values: O=1
    P:R  =SUM(P25:P44)   <- as written in P45  (pattern 3 of 3 in this row)  fmt #,##0
        values: P=32751699, Q=52507168, R=72436567
[46] M="Treatment numbers come from 2015-2016 come from givewell.org/files/DWDA%202009/SCI/GLO_Treatment_numbers_2015-2016_All_countries_for_Givewell_02092016.xlsx. Projected treatment numbers in future years come from givewell.org/files/DWDA%202009/SCI/GLO_SCI_Budget_3_options_Redacted.xlsx"
[47] A="Average infection (weighted by treatments)"
    B:E,H:K  =SUM(IF(ISNUMBER(B$25:B$34),(B$25:B$34*$O$25:$O$34),0))/SUM(IF(ISNUMBER(B$25:B$34),$O$25:$O$34))   <- as written in B47  fmt 0.0%
        values: B=0.03071934677, C=0.03995204539, D=0.06540973914, E=0.1042876704, H=250.9124152, I=18.84771495, J=12.26744486, K=16.78177827
    F:G  EMPTY (no value, no formula)
[48] A="Ratio by infection compared to M&K"
    B:E,H:K  =B47/B$17   <- as written in B48  fmt 0.0%
        values: B=0.07314130184, C=0.07264008253, D=0.08494771317, E=0.4740348655, H=0.1073651755, I=0.1170665525, J=0.02879681892, K=0.1844151459
    F:G  EMPTY (no value, no formula)
[49] A="Average intensity, normalized to M&K moderate infection threshold"
    H  =H47/5000   <- as written in H49  (pattern 1 of 4 in this row)  fmt 0.00%
        values: H=0.05018248304
    I  =I47/400   <- as written in I49  (pattern 2 of 4 in this row)  fmt 0.00%
        values: I=0.04711928737
    J  =J47/750   <- as written in J49  (pattern 3 of 4 in this row)  fmt 0.00%
        values: J=0.01635659315
    K  =K47/250   <- as written in K49  (pattern 4 of 4 in this row)  fmt 0.00%
        values: K=0.06712711309
[50] A="Average rate of all infections"
    B  =AVERAGE(B47:E47)   <- as written in B50  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.06009220043
    H  =AVERAGE(H49:K49)   <- as written in H50  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.04519636916
[51] A="Ratio of average rate of all infections to M&K"
    B,H  =B50/B20   <- as written in B51  fmt 0.00%
        values: B=0.1226371437, H=0.1003304715
[52] A="Note: Treatments may be delivered less often than 1/year in areas with lower prevalence (potentially making each treatment more effective)"
[55] B="Total prevalence (at any level of infection)" | H="Intensity (eggs per gram)" | M="Treatments"
[56] A="Deworm the World programs" | B="asc" | C="trich" | D="hookworm" | E="schisto" | F="any infection" | H="asc" | I="trich" | J="hookworm" | K="schisto" | M="Program" | N="2011-2016" [note] | O="Proportion"
[57] A="Bihar" | M="Bihar"
    B:F  entered values: B=0.5211, C=0.0517688, D=0.42192, E=0, F=0.6816  fmt 0.0%
    H:K  entered values: H=1476.59, I=6.4297, J=133.004, K=0  fmt 0.00
    N  =16775003+16265432+16225546+18718184+361408+601956+1244973+1775866+34644288   <- as written in N57  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=106612656
    O  =N57/$N$64   <- as written in O57  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.4857449859
    G,L  EMPTY (no value, no formula)
[58] A="Rajasthan" | H:K="NA" | M="Rajasthan"
    B:F  entered values: B=0.202, C=0.002, D=0.01, E=0, F=0.211  fmt 0.0%
    N  =6950363+6691558+7147529+3866056+4151147+4711239+567401+17580936   <- as written in N58  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=51666229
    O  =N58/$N$64   <- as written in O58  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.2353999292
    G,L  EMPTY (no value, no formula)
[59] A="Delhi" | M="Delhi"
    B:F  entered values: B=0.1162, C=0.0561066, D=0.01333, E=0, F=0.1584  fmt 0.0%
    H:K  entered values: H=236.02, I=11.6875, J=1.521, K=0
    N  =1954155+1704361+1828562+756266+159235+678156+1072193   <- as written in N59  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=8152928
    O  =N59/$N$64   <- as written in O59  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.03714609546
    G,L  EMPTY (no value, no formula)
[60] A="Madhya Pradesh" | H:K="NA" | M="Madhya Pradesh"
    B:F  entered values: B=0.002, C=3e-05, D=0.12, E=0, F=0.122  fmt 0.0%
    N  =10073830+13888604   <- as written in N60  (pattern 1 of 2 in this row)  fmt #,##0
        values: N=23962434
    O  =N60/$N$64   <- as written in O60  (pattern 2 of 2 in this row)  fmt 0%
        values: O=0.1091768333
    G,L  EMPTY (no value, no formula)
[61] A="Chhattisgarh" | H:K="NA" | M="Chhattisgarh"
    B:F  entered values: B=0.704, C=0.0005, D=0.105, E=0, F=0.746  fmt 0.0%
    N  entered values: N=2321789  fmt #,##0
    O  =N61/$N$64   <- as written in O61  fmt 0%
        values: O=0.0105784567
    G,L  EMPTY (no value, no formula)
[62] A="Uttar Pradesh" | H:K="NA" | M="Uttar Pradesh"
    B:F  entered values: B=0.696, C=0.046, D=0.227, E=0, F=0.756  fmt 0.0%
    N  entered values: N=8240046  fmt #,##0
    O  =N62/$N$64   <- as written in O62  fmt 0%
        values: O=0.03754301955
    G,L  EMPTY (no value, no formula)
[63] A="Kenya" | F="NA" | M="Kenya"
    B:D  entered values: B=0.18, C=0.066, D=0.156  fmt 0.0%
    E  =0.021+0.16*0.148   <- as written in E63  (pattern 1 of 3 in this row)  fmt 0.0%
        values: E=0.04468
    H  entered values: H=1653  fmt #,##0
    I:K  entered values: I=33, J=64, K=12
    N  =5953198+6405645+6167847   <- as written in N63  (pattern 2 of 3 in this row)  fmt #,##0
        values: N=18526690
    O  =N63/$N$64   <- as written in O63  (pattern 3 of 3 in this row)  fmt 0%
        values: O=0.08441067985
    G,L  EMPTY (no value, no formula)
[64] A="Source: All India prevalence files linked from GiveWell's review of Deworm the World (http://www.givewell.org/international/top-charities/deworm-world-initiative). Bihar from DtWl Bihar 2011 prevalence survey report, Rajasthan from DtWI Rajasthan 2013 prevalence survey report, Delhi from Delhi 2012 prevalence survey report, and Madhya Pradesh from DtWI Madhya Pradesh 2015 program report, Pg 37. Ke…" | M="Totals"
    N:O  =SUM(N57:N63)   <- as written in N64  fmt #,##0
        values: N=219482772, O=1
[65] M="Source: Information for programs in India from http://www.givewell.org/node/2575#Coverage, information for Kenya program from unpublished district reports (Y1 District Report, Y2 District Report, and Y3 District report). Kenyan treatment numbers are collected by government, and we have not yet tried to check what Deworm the World monitors when they attempt to validate coverage; we find it plausibl…"
[66] A="Average infection (weighted by treatments)"
    B:F,H:K  =SUM(IF(ISNUMBER(B$57:B$63),(B$57:B$63*$O$57:$O$63),0))/SUM(IF(ISNUMBER(B$57:B$63),$O$57:$O$63))   <- as written in B66  fmt 0.00%
        values: B=0.3539783253, C=0.03500802431, D=0.2436969707, E=0.003771469176, F=0.4764480368, H=1425.2293, I=10.44438262, J=115.3706663, K=1.667915726
    G  EMPTY (no value, no formula)
[67] A="Ratio by infection compared to M&K"
    B:E,H:K  =B66/B$17   <- as written in B67  fmt 0%
        values: B=0.8428055365, C=0.06365095329, D=0.3164895723, E=0.01714304171, H=0.6098542148, I=0.06487194175, J=0.2708231603, K=0.01832874425
    F:G  EMPTY (no value, no formula)
[68] A="Average intensity, normalized to M&K moderate infection threshold"
    H  =H66/5000   <- as written in H68  (pattern 1 of 4 in this row)  fmt 0.00%
        values: H=0.28504586
    I  =I66/400   <- as written in I68  (pattern 2 of 4 in this row)  fmt 0.00%
        values: I=0.02611095656
    J  =J66/750   <- as written in J68  (pattern 3 of 4 in this row)  fmt 0.00%
        values: J=0.153827555
    K  =K66/250   <- as written in K68  (pattern 4 of 4 in this row)  fmt 0.00%
        values: K=0.006671662905
[69] A="Average rate of all infections"
    B  =AVERAGE(B66:E66)   <- as written in B69  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.1591136974
    H  =AVERAGE(H68:K68)   <- as written in H69  (pattern 2 of 2 in this row)  fmt 0.00
        values: H=0.1179140086
[70] A="Ratio of average rate of all infections to M&K"
    B,H  =B69/B20   <- as written in B70  fmt 0.00%
        values: B=0.3247218314, H=0.2617548335
[75] B="Total prevalence (at any level of infection)" | M="Treatment plans (funding gaps 1 & 2)"
[76] A="Sightsavers programs" | B="Any STH" | C="Any schisto" | M="Percent of Treatments" | N="Total Treatments"
    O:Q  entered values: O=2017, P=2018, Q=2019
[77] A="Nigeria"
    B:C  entered values: B=0.185, C=0.206  fmt 0.0%
    M  =N77/N$83   <- as written in M77  (pattern 1 of 3 in this row)  fmt 0.00%
        values: M=0.7736744812
    N  =sum(O77:Q77)   <- as written in N77  (pattern 2 of 3 in this row)  fmt #,##0
        values: N=13760237
    O  =2966365+1455000   <- as written in O77  (pattern 3 of 3 in this row)  fmt #,##0
        values: O=4421365
    P:Q  entered values: P=4545875, Q=4792997  fmt #,##0
    D:L  EMPTY (no value, no formula)
[78] A="Guinea-Bissau"
    B:C  entered values: B=0.64, C=0.04  fmt 0.0%
    M  =N78/N$83   <- as written in M78  (pattern 1 of 2 in this row)  fmt 0.00%
        values: M=0.05360600316
    N  =sum(O78:Q78)   <- as written in N78  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=953413
    O:Q  entered values: O=278554, P=334409, Q=340450  fmt #,##0
    D:L  EMPTY (no value, no formula)
[79] A="DRC"
    B:C  entered values: B=0.09, C=0.472  fmt 0.0%
    M  =N79/N$83   <- as written in M79  (pattern 1 of 2 in this row)  fmt 0.00%
        values: M=0.085393581
    N  =sum(O79:Q79)   <- as written in N79  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1518773
    O  entered values: O=1518773  fmt #,##0
    D:L  EMPTY (no value, no formula)
[80] A="Guinea" [note]
    B:C  entered values: B=0.288, C=0.776  fmt 0.0%
[81] A="Cote d'Ivoire" [note]
    B:C  entered values: B=0.378, C=0.067  fmt 0.0%
[82]
    M  =N82/N$83   <- as written in M82  (pattern 1 of 2 in this row)  fmt 0.00%
        values: M=0.08732593467
    N  =sum(O82:Q82)   <- as written in N82  (pattern 2 of 2 in this row)  fmt #,##0
        values: N=1553141
    O:P  entered values: O=1199835, P=353306  fmt #,##0
[83] M="Totals"
    N:Q  =sum(N77:N82)   <- as written in N83  fmt #,##0
        values: N=17785564, O=7418527, P=5233590, Q=5133447
[84] A="Source: https://docs.google.com/spreadsheets/d/1kEPN2pi6rJrH5GFFUGtAe6ZVD540rJLSlgKsTSTO9HU/edit#gid=1487385448"
[88] A="Average infection (weighted by treatments)"
    B  =SUM(IF(ISNUMBER(B77:B79),(B77:B79*M77:M79),0))/SUM(IF(ISNUMBER(B77:B79),M77:M79))   <- as written in B88  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2028358758
    C  =SUM(IF(ISNUMBER(C77:C79),(C77:C79*M77:M79),0))/SUM(IF(ISNUMBER(C77:C79),M77:M79))   <- as written in C88  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=0.2211380395
[89] A="Ratio by infection compared to M&K"
    B  =B88/G$17   <- as written in B89  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.2266575883
    C  =C88/E17   <- as written in C89  (pattern 2 of 2 in this row)  fmt 0.0%
        values: C=1.005172907
```
