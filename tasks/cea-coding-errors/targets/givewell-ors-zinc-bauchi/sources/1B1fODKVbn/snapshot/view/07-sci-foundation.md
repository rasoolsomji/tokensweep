# SCI Foundation

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - SCI Foundation" | B="Overall" | C="Ethiopia" | D="DRC" | E="Madagascar" | F="Tanzania" | G="Cote d'Ivoire" | H="Uganda" | I="Liberia" | J="Burundi" | K="Zanzibar-Pemba" | L="Zanzibar-Unguja" | M="Sudan" | N="Niger" | O="Mauritania" | P="Malawi"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =sum(C7:P7)   <- as written in B7  fmt 0%
        values: B=1
    C:P  entered values: C=0.234098257, D=0.07303208945, E=0.1314946798, F=0.166069208, G=0.05870864955, H=0.1296520503, I=0.01252110897, J=0.03763503353, K=0.00398078804, L=0.01496665991, M=0.09518457198, N=0.013281741, O=0.007996010904, P=0.02137915168  fmt 0%
[8] A="Percentage of total costs covered by SCI Foundation" [note]
    B  =B15/B16   <- as written in B8  fmt 0%
        values: B=0.3881312022
    C:P  entered values: C=0.3881312022, D=0.3881312022, E=0.3881312022, F=0.3881312022, G=0.3881312022, H=0.3881312022, I=0.3881312022, J=0.3881312022, K=0.3881312022, L=0.3881312022, M=0.3881312022, N=0.3881312022, O=0.3881312022, P=0.3881312022  fmt 0%
[9] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B  =sumproduct(C9:I9,$C$16:$I$16)/sum($C$16:$I$16)   <- as written in B9  fmt 0%
        values: B=0
    C:P  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[10] A="Percentage of total costs covered by domestic governments (in-kind costs)" [note]
    B  =sumproduct(C10:I10,$C$16:$I$16)/sum($C$16:$I$16)   <- as written in B10  fmt 0%
        values: B=0.3
    C:P  entered values: C=0.3, D=0.3, E=0.3, F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3  fmt 0%
[11] A="Percentage of total costs covered by drug donations" [note]
    B  =sumproduct(C11:I11,$C$16:$I$16)/sum($C$16:$I$16)   <- as written in B11  fmt 0%
        values: B=0.3118687978
    C:P  entered values: C=0.3118687978, D=0.3118687978, E=0.3118687978, F=0.3118687978, G=0.3118687978, H=0.3118687978, I=0.3118687978, J=0.3118687978, K=0.3118687978, L=0.3118687978, M=0.3118687978, N=0.3118687978, O=0.3118687978, P=0.3118687978  fmt 0%
[13] A="Number of children dewormed per year with hypothetical donation (SCI Foundation)"
[15] A="Donation to SCI Foundation (arbitrary size)" [note]
    B  entered values: B=100000  fmt "$"#,##0
    C:P  =100000*C7   <- as written in C15  fmt "$"#,##0
        values: C=23409.8257, D=7303.208945, E=13149.46798, F=16606.9208, G=5870.864955, H=12965.20503, I=1252.110897, J=3763.503353, K=398.078804, L=1496.665991, M=9518.457198, N=1328.1741, O=799.6010904, P=2137.915168
[16] A="Total amount spent on the program by all contributors" [note]
    B  =sum(C16:P16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=257644.8362
    C:P  =C15/C8   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=60314.20707, D=18816.34072, E=33878.92523, F=42786.87388, G=15125.98039, H=33404.18126, I=3225.999069, J=9696.472049, K=1025.629482, L=3856.082642, M=24523.81345, N=3421.971985, O=2060.130919, P=5508.228034
[17] A="Proportion of deworming going to children — SCI" [note]
    B  =sumproduct(C17:P17,C25:P25)   <- as written in B17  fmt 0%
        values: B=0.7862707986
    C:P  entered values: C=0.7284988187, D=0.9373111284, E=1, F=0.9081686885, G=1, H=0.4579446667, I=0.7058896864, J=1, K=0.2530825514, L=0.2530825514, M=0.7203359148, N=0.3824293866, O=1, P=0.6535351615  fmt 0%
[18] A="Worm burden adjustment — SCI" [note]
    B  =sumproduct(C18:P18,C25:P25)   <- as written in B18  fmt 0.0%
        values: B=0.07209054889
    C:P  entered values: C=0.03967802391, D=0.1777196918, E=0.178456373, F=0.04854878628, G=0.06447687707, H=0.009041740638, I=0.1150409064, J=0.08810811555, K=0.02268251081, L=0.004200464966, M=0.05121998024, N=0.04288776946, O=0.178456373, P=0.07274056035  fmt 0.0%
[19] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:P  ='Deworm the World'!$B$25   <- as written in B19  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943, J=0.2291896943, K=0.2291896943, L=0.2291896943, M=0.2291896943, N=0.2291896943, O=0.2291896943, P=0.2291896943
[20] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — SCI"
    B:P  =B19*B17*B18   <- as written in B20  fmt #,##0.00000
        values: B=0.01299108918, C=0.006624818309, D=0.03817810868, E=0.04090036157, F=0.01010508537, G=0.01477743574, H=0.000948986722, I=0.01861162171, J=0.02019347206, K=0.001315674374, L=0.0002436434026, M=0.008456089296, N=0.003759064709, O=0.04090036157, P=0.01089533746
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:P  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A21,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B21  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
[22] A="Units of value from each year of deworming — SCI"
    B  =(B20*$B$21)   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.01874217994
    C:P  =(C20*C21)   <- as written in C22  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: C=0.009557592521, D=0.05507936807, E=0.0590067488, F=0.01457855654, G=0.02131933326, H=0.001369098438, I=0.02685089435, J=0.02913302201, K=0.001898116895, L=0.0003515031287, M=0.01219955809, N=0.005423184014, O=0.0590067488, P=0.01571864932
[23] A="Cost per person dewormed (per year) — SCI" [note]
    B:P  entered values: B=1.028966226, C=1.028966226, D=1.028966226, E=1.028966226, F=1.028966226, G=1.028966226, H=1.028966226, I=1.028966226, J=1.028966226, K=1.028966226, L=1.028966226, M=1.028966226, N=1.028966226, O=1.028966226, P=1.028966226  fmt "$"#,##0.00
[24] A="Total number of children dewormed (per year) — SCI"
    B  =sum(C24:P24)   <- as written in B24  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=250391.927
    C:P  =C16/C23   <- as written in C24  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=58616.31366, D=18286.64561, E=32925.20625, F=41582.38899, G=14700.17189, H=32463.8267, I=3135.184602, J=9423.508567, K=996.757188, L=3747.530816, M=23833.44839, N=3325.640724, O=2002.136578, P=5353.166987
[25] A="Percentage of children dewormed (per year) in each country"
    B  =sum(C25:P25)   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=1
    C:P  =C24/$B$24   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.234098257, D=0.07303208945, E=0.1314946798, F=0.166069208, G=0.05870864955, H=0.1296520503, I=0.01252110897, J=0.03763503353, K=0.00398078804, L=0.01496665991, M=0.09518457198, N=0.013281741, O=0.007996010904, P=0.02137915168
[28] A="Intuition check"
[30] A="Aggregate adjustment to Miguel and Kremer development effect — SCI"
    B:P  =product('Deworm the World'!$B$11:$B$12,B18)   <- as written in B30  fmt 0.00%
        values: B=0.00843459422, C=0.004642328797, D=0.02079320394, E=0.02087939564, F=0.005680207995, G=0.007543794618, H=0.001057883655, I=0.01345978605, J=0.01030864952, K=0.002653853765, L=0.000491454401, M=0.005992737688, N=0.005017869026, O=0.02087939564, P=0.008510645561
[32] A="Initial results"
[34]
    A:P  =A20   <- as written in A34  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, B=0.01299108918, C=0.006624818309, D=0.03817810868, E=0.04090036157, F=0.01010508537, G=0.01477743574, H=0.000948986722, I=0.01861162171, J=0.02019347206, K=0.001315674374, L=0.0002436434026, M=0.008456089296, N=0.003759064709, O=0.04090036157, P=0.01089533746
[35]
    A:P  =A21   <- as written in A35  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
[36]
    A:P  =A24   <- as written in A36
        values: A=Total number of children dewormed (per y…, B=250391.927, C=58616.31366, D=18286.64561, E=32925.20625, F=41582.38899, G=14700.17189, H=32463.8267, I=3135.184602, J=9423.508567, K=996.757188, L=3747.530816, M=23833.44839, N=3325.640724, O=2002.136578, P=5353.166987
[37] A="Total units of value generated, before accounting for leverage and funging"
    B  =sum(C37:P37)   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5347.316595
    C:P  =product(C34:C36)   <- as written in C37  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=560.230841, D=1007.216884, E=1942.809375, F=606.2112091, G=313.3978635, H=44.44617442, I=84.1825105, J=274.5352824, K=1.891961659, L=1.317268807, M=290.7575382, N=18.03556161, O=118.1395701, P=84.14455461
[38] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B37/B16   <- as written in B38  fmt #,##0.00
        values: B=0.02075460418, C=0.009288538609, D=0.05352883958, E=0.05734566139, F=0.01416815846, G=0.0207191769, H=0.001330557216, I=0.02609502009, J=0.02831290402, K=0.001844683379, L=0.0003416080331, M=0.01185613073, N=0.005270517025, O=0.05734566139, P=0.01527615671
[40] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:P  =B38/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B40  fmt 0.0
        values: B=6.033592255, C=2.70028058, D=15.56142382, E=16.671016, F=4.118839868, G=6.023293153, H=0.3868076521, I=7.586110037, J=8.230873348, K=0.5362697958, L=0.09930922145, M=3.446707916, N=1.532197407, O=16.671016, P=4.440947174
[42] A="Downside adjustments — SCI" [note]
[44] A="Risk of wastage"
[45] A="Double treatment" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[46] A="Ineffective goods" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[47] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[48] A="Total adjustment for risk of wastage"
    B:P  =SUM(B45:B47)   <- as written in B48  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[50] A="Quality of monitoring and evaluation"
[51] A="Misappropriation without monitoring results" [note]
    B:P  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1  fmt 0%
[52] A="False monitoring results" [note]
    B:P  entered values: B=0.05, C=0.05, D=0.05, E=0.05, F=0.05, G=0.05, H=0.05, I=0.05, J=0.05, K=0.05, L=0.05, M=0.05, N=0.05, O=0.05, P=0.05  fmt 0%
[53] A="Total adjustment for quality of monitoring and evaluation"
    B:P  =sum(B50:B52)   <- as written in B53  fmt 0%
        values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15, J=0.15, K=0.15, L=0.15, M=0.15, N=0.15, O=0.15, P=0.15
[55] A="Confidence in funds being used for intended purpose"
[56] A="Change of priorities" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[57] A="Non-funding bottlenecks" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[58] A="Within-org fungibility" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[59] A="Total adjustment for confidence in funds being used for intended purpose"
    B:P  =sum(B56:B58)   <- as written in B59  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[61] A="Total downside adjustment factor"
    B:P  =1-sum(B48,B53,B59)   <- as written in B61  fmt 0%
        values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85
[63] A="Results after downside adjustments"
[65] A="Total units of value generated"
    B  =sum(C65:P65)   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0
        values: B=4545.219106
    C:P  =C37*C61   <- as written in C65  (pattern 2 of 2 in this row)  fmt 0
        values: C=476.1962149, D=856.1343515, E=1651.387968, F=515.2795277, G=266.388184, H=37.77924826, I=71.55513392, J=233.3549901, K=1.60816741, L=1.119678486, M=247.1439075, N=15.33022737, O=100.4186346, P=71.52287142
[66] A="Units of value per dollar spent"
    B:P  =B65/B16   <- as written in B66  fmt #,##0.00
        values: B=0.01764141356, C=0.007895257818, D=0.04549951365, E=0.04874381218, F=0.01204293469, G=0.01761130036, H=0.001130973634, I=0.02218076707, J=0.02406596842, K=0.001567980872, L=0.0002903668281, M=0.01007771112, N=0.004479939471, O=0.04874381218, P=0.0129847332
[67] A="Cost-effectiveness in multiples of cash transfers, after downside adjustments"
    B:P  =B66/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B67  fmt 0.0
        values: B=5.128553417, C=2.295238493, D=13.22721025, E=14.1703636, F=3.501013888, G=5.11979918, H=0.3287865043, I=6.448193531, J=6.996242346, K=0.4558293264, L=0.08441283823, M=2.929701728, N=1.302367796, O=14.1703636, P=3.774805098
[69] A="Adjustments for effects excluded from our core model — Deworming"
[70] A="Effects included in our core model (above)"
[71]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Included")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps
        values: A=Developmental effects
[73] A="Adjustments for excluded effects"
[74]
    A  =filter('Adjustments for excluded effect'!C:C,'Adjustments for excluded effect'!A:A="Deworming",'Adjustments for excluded effect'!D:D="Excluded",'Adjustments for excluded effect'!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:P  =iferror(if(isblank($A74),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A74)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008
[75] A="HIV reduction"
    B:P  =iferror(if(isblank($A75),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A75)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06
[76] A="Possible increases in diseases of affluence (harms of deworming)"
    B:P  =iferror(if(isblank($A76),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A76)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025
[77] A="Averted mortality"
    B:P  =iferror(if(isblank($A77),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A77)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035
[78] A="Short-term anemia effects"
    B:P  =iferror(if(isblank($A78),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A78)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09
[79] A="Investment of income increases"
    B:P  =iferror(if(isblank($A79),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A79)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1
[80] A="Non-income long-run benefits of deworming"
    B:P  =iferror(if(isblank($A80),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A80)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04
[81] A="Drug resistance"
    B:P  =iferror(if(isblank($A81),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A81)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04
[82] A="Unprogrammed deworming"
    B:P  =iferror(if(isblank($A82),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A82)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B82  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14
[83] A="Marginal funding goes to lower priority areas"
    B:P  =iferror(if(isblank($A83),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A83)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B83  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025
[84] A="General equilibrium effects"
    B:P  =iferror(if(isblank($A84),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A84)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B84  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03
[85]
    B:P  =iferror(if(isblank($A85),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A85)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B85  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=
[86]
    B:P  =iferror(if(isblank($A86),"",index('Adjustments for excluded effect'!$M:$M,match(1,('Adjustments for excluded effect'!$C:$C=$A86)*('Adjustments for excluded effect'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B86  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=
[87] A="Total adjustment factor for excluded effects"
    B:P  =1+sum(B73:B86)   <- as written in B87  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073, I=1.073, J=1.073, K=1.073, L=1.073, M=1.073, N=1.073, O=1.073, P=1.073
[89] A="Results after adjustments for excluded effects"
[90] A="Total units of value generated, before accounting for leverage and funging"
    B  =sum(C90:P90)   <- as written in B90  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4877.0201
    C:P  =C65*C87   <- as written in C90  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=510.9585386, D=918.6321592, E=1771.93929, F=552.8949332, G=285.8345214, H=40.53713338, I=76.7786587, J=250.3899044, K=1.725563631, L=1.201415015, M=265.1854127, N=16.44933396, O=107.7491949, P=76.74404103
[91] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B90/B16   <- as written in B91  fmt #,##0.00
        values: B=0.01892923675, C=0.008471611639, D=0.04882097814, E=0.05230211047, F=0.01292206892, G=0.01889692529, H=0.001213534709, I=0.02379996307, J=0.02582278411, K=0.001682443476, L=0.0003115636066, M=0.01081338403, N=0.004806975053, O=0.05230211047, P=0.01393261872
[93] A="Cost-effectiveness in multiples of cash, after adjustments for excluded effects"
    B:P  =B91/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B93  fmt #,##0.0
        values: B=5.502937816, C=2.462790903, D=14.1927966, E=15.20480014, F=3.756587902, G=5.49354452, H=0.3527879191, I=6.918911659, J=7.506968037, K=0.4891048673, L=0.09057497542, M=3.143569955, N=1.397440645, O=15.20480014, P=4.05036587
[95] A="Leverage/Funging adjustment" [note]
[97] A="Cost per person dewormed per year breakdown:"
[98] A="Philanthropic actors"
    B:P  =B8*B$23   <- as written in B98  fmt "$"#,##0.00
        values: B=0.3993738984, C=0.3993738984, D=0.3993738984, E=0.3993738984, F=0.3993738984, G=0.3993738984, H=0.3993738984, I=0.3993738984, J=0.3993738984, K=0.3993738984, L=0.3993738984, M=0.3993738984, N=0.3993738984, O=0.3993738984, P=0.3993738984
[99] A="Government financial costs"
    B:P  =B9*B$23   <- as written in B99  fmt "$"#,##0.00
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[100] A="Government in-kind costs"
    B:P  =B10*B$23   <- as written in B100  fmt "$"#,##0.00
        values: B=0.3086898679, C=0.3086898679, D=0.3086898679, E=0.3086898679, F=0.3086898679, G=0.3086898679, H=0.3086898679, I=0.3086898679, J=0.3086898679, K=0.3086898679, L=0.3086898679, M=0.3086898679, N=0.3086898679, O=0.3086898679, P=0.3086898679
[101] A="Donated drug costs"
    B:P  =B11*B$23   <- as written in B101  fmt "$"#,##0.00
        values: B=0.32090246, C=0.32090246, D=0.32090246, E=0.32090246, F=0.32090246, G=0.32090246, H=0.32090246, I=0.32090246, J=0.32090246, K=0.32090246, L=0.32090246, M=0.32090246, N=0.32090246, O=0.32090246, P=0.32090246
[102] A="Total costs"
    B:P  =sum(B98:B101)   <- as written in B102  fmt "$"#,##0.00
        values: B=1.028966226, C=1.028966226, D=1.028966226, E=1.028966226, F=1.028966226, G=1.028966226, H=1.028966226, I=1.028966226, J=1.028966226, K=1.028966226, L=1.028966226, M=1.028966226, N=1.028966226, O=1.028966226, P=1.028966226
[103] A="CHECKSUM"
    B:P  =(B102-B23)/B102   <- as written in B103  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[105] A="Total expenditure attributable to different actors:"
[106] A="Philanthropic actors"
    B:P  =B15   <- as written in B106  fmt "$"#,##0
        values: B=100000, C=23409.8257, D=7303.208945, E=13149.46798, F=16606.9208, G=5870.864955, H=12965.20503, I=1252.110897, J=3763.503353, K=398.078804, L=1496.665991, M=9518.457198, N=1328.1741, O=799.6010904, P=2137.915168
[107] A="Government financial costs"
    B  =sum(C107:P107)   <- as written in B107  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C:P  =C9*C$16   <- as written in C107  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[108] A="Government in-kind costs"
    B  =sum(C108:P108)   <- as written in B108  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=77293.45085
    C:P  =C10*C$16   <- as written in C108  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=18094.26212, D=5644.902217, E=10163.67757, F=12836.06216, G=4537.794118, H=10021.25438, I=967.7997206, J=2908.941615, K=307.6888447, L=1156.824793, M=7357.144036, N=1026.591596, O=618.0392758, P=1652.46841
[109] A="Donated drug costs"
    B  =sum(C109:P109)   <- as written in B109  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=80351.38533
    C:P  =C11*C$16   <- as written in C109  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=18810.11925, D=5868.229561, E=10565.77968, F=13343.89092, G=4717.321322, H=10417.72185, I=1006.088451, J=3024.027081, K=319.8618337, L=1202.591858, M=7648.21222, N=1067.206289, O=642.4905532, P=1717.844455
[110] A="Total expenditure"
    B:P  =sum(B106:B109)   <- as written in B110  fmt "$"#,##0
        values: B=257644.8362, C=60314.20707, D=18816.34072, E=33878.92523, F=42786.87388, G=15125.98039, H=33404.18126, I=3225.999069, J=9696.472049, K=1025.629482, L=3856.082642, M=24523.81345, N=3421.971985, O=2060.130919, P=5508.228034
[112] A="Upstream / downstream expenditure"
[113] A="Expenditure causally upstream of our donation" [note]
    B:P  =B106+B107   <- as written in B113  fmt "$"#,##0
        values: B=100000, C=23409.8257, D=7303.208945, E=13149.46798, F=16606.9208, G=5870.864955, H=12965.20503, I=1252.110897, J=3763.503353, K=398.078804, L=1496.665991, M=9518.457198, N=1328.1741, O=799.6010904, P=2137.915168
[114] A="Expenditure causally downstream of our donation" [note]
    B:P  =B108+B109   <- as written in B114  fmt "$"#,##0
        values: B=157644.8362, C=36904.38137, D=11513.13178, E=20729.45725, F=26179.95308, G=9255.11544, H=20438.97623, I=1973.888172, J=5932.968696, K=627.5506784, L=2359.41665, M=15005.35626, N=2093.797885, O=1260.529829, P=3370.312865
[116] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[117] A="Domestic government financial costs"
    B:P  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B117  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606, P=0.00360953606
[118] A="Domestic government in-kind costs"
    B:P  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$32   <- as written in B118  fmt 0.000
        values: B=0.00360953606, C=0.00360953606, D=0.00360953606, E=0.00360953606, F=0.00360953606, G=0.00360953606, H=0.00360953606, I=0.00360953606, J=0.00360953606, K=0.00360953606, L=0.00360953606, M=0.00360953606, N=0.00360953606, O=0.00360953606, P=0.00360953606
[119] A="Donated drug costs"
    B:P  ='Moral weights and discount rate'!$B$8/'Counterfactual non-philanthropi'!$D$34   <- as written in B119  fmt 0.000
        values: B=0.005443126011, C=0.005443126011, D=0.005443126011, E=0.005443126011, F=0.005443126011, G=0.005443126011, H=0.005443126011, I=0.005443126011, J=0.005443126011, K=0.005443126011, L=0.005443126011, M=0.005443126011, N=0.005443126011, O=0.005443126011, P=0.005443126011
[121] A="Probability of scenarios in absence of philanthropic spending"
[122] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:P  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.2, O=0.2, P=0.2  fmt 0%
[123] A="Scenario 3: Government financial costs would stay the same" [note]
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[124] A="Scenario 4: Distributions would go unfunded" [note]
    B:P  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8, G=0.8, H=0.8, I=0.8, J=0.8, K=0.8, L=0.8, M=0.8, N=0.8, O=0.8, P=0.8  fmt 0%
[126] A="What fraction of the program would still happen?"
[127] A="Scenario 1: Government costs would replace philanthropic costs"
    B:P  =1   <- as written in B127  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1
[128] A="Scenario 3: Government financial costs would stay the same"
    B:P  =B107/B113   <- as written in B128  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[129] A="Scenario 4: Distributions would go unfunded"
    B:P  entered values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt 0%
[131] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[132] A="Scenario 1: Government costs would replace philanthropic costs"
[133] A="Government financial"
    B  =sumif(C133:X133,"<>#DIV/0!")   <- as written in B133  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:P  =C106   <- as written in C133  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=23409.8257, D=7303.208945, E=13149.46798, F=16606.9208, G=5870.864955, H=12965.20503, I=1252.110897, J=3763.503353, K=398.078804, L=1496.665991, M=9518.457198, N=1328.1741, O=799.6010904, P=2137.915168
[134] A="Government in-kind"
    B  =sumif(C134:X134,"<>#DIV/0!")   <- as written in B134  fmt "$"#,##0
        values: B=0
    C:P  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[135] A="Donated drugs"
    B  =sumif(C135:X135,"<>#DIV/0!")   <- as written in B135  fmt "$"#,##0
        values: B=0
    C:P  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[137] A="Scenario 3: Government financial costs would stay the same"
[138] A="Government financial"
    B  =sumif(C138:X138,"<>#DIV/0!")   <- as written in B138  fmt "$"#,##0
        values: B=0
    C:P  entered values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0  fmt "$"#,##0
[139] A="Government in-kind" [note]
    B  =sumif(C139:X139,"<>#DIV/0!")   <- as written in B139  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=-77293.45085
    C:P  =(C108-C128*C108)*-1   <- as written in C139  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=-18094.26212, D=-5644.902217, E=-10163.67757, F=-12836.06216, G=-4537.794118, H=-10021.25438, I=-967.7997206, J=-2908.941615, K=-307.6888447, L=-1156.824793, M=-7357.144036, N=-1026.591596, O=-618.0392758, P=-1652.46841
[140] A="Donated drugs" [note]
    B  =sumif(C140:X140,"<>#DIV/0!")   <- as written in B140  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=-80351.38533
    C:P  =(C109-C109*C128)*-1   <- as written in C140  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=-18810.11925, D=-5868.229561, E=-10565.77968, F=-13343.89092, G=-4717.321322, H=-10417.72185, I=-1006.088451, J=-3024.027081, K=-319.8618337, L=-1202.591858, M=-7648.21222, N=-1067.206289, O=-642.4905532, P=-1717.844455
[142] A="Scenario 4: Distributions would go unfunded"
[143] A="Government financial"
    B  =sumif(C143:X143,"<>#DIV/0!")   <- as written in B143  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=0
    C:P  =-C107   <- as written in C143  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[144] A="Government in-kind" [note]
    B  =sumif(C144:X144,"<>#DIV/0!")   <- as written in B144  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=-77293.45085
    C:P  =-C108   <- as written in C144  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=-18094.26212, D=-5644.902217, E=-10163.67757, F=-12836.06216, G=-4537.794118, H=-10021.25438, I=-967.7997206, J=-2908.941615, K=-307.6888447, L=-1156.824793, M=-7357.144036, N=-1026.591596, O=-618.0392758, P=-1652.46841
[145] A="Donated drugs" [note]
    B  =sumif(C145:X145,"<>#DIV/0!")   <- as written in B145  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=-80351.38533
    C:P  =-C109   <- as written in C145  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=-18810.11925, D=-5868.229561, E=-10565.77968, F=-13343.89092, G=-4717.321322, H=-10417.72185, I=-1006.088451, J=-3024.027081, K=-319.8618337, L=-1202.591858, M=-7648.21222, N=-1067.206289, O=-642.4905532, P=-1717.844455
[147] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[148] A="Scenario 1: Government costs would replace philanthropic costs"
[149] A="Government financial"
    B  =sumif(C149:X149,"<>#DIV/0!")   <- as written in B149  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1892.923675
    C:P  =C133*C$91   <- as written in C149  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=198.3189518, D=356.5498043, E=687.7449268, F=214.5957751, G=110.9412964, H=15.73372631, I=29.8001931, J=97.18413459, K=0.6697450865, L=0.4663066541, M=102.926733, N=6.384499767, O=41.82082456, P=29.7867569
[150] A="Government in-kind"
    B  =sumif(C150:X150,"<>#DIV/0!")   <- as written in B150  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =C134*C$91   <- as written in C150  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[151] A="Donated drugs"
    B  =sumif(C151:X151,"<>#DIV/0!")   <- as written in B151  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =C135*C$91   <- as written in C151  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[153] A="Scenario 3: Government financial costs would stay the same"
[154] A="Government financial"
    B  =sumif(C154:X154,"<>#DIV/0!")   <- as written in B154  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =C138*C$91   <- as written in C154  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[155] A="Government in-kind"
    B  =sumif(C155:X155,"<>#DIV/0!")   <- as written in B155  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1463.10603
    C:P  =C139*C$91   <- as written in C155  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-153.2875616, D=-275.5896477, E=-531.581787, F=-165.86848, G=-85.75035643, H=-12.16114001, I=-23.03359761, J=-75.11697131, K=-0.5176690893, L=-0.3604245046, M=-79.55562382, N=-4.934800189, O=-32.32475848, P=-23.02321231
[156] A="Donated drugs"
    B  =sumif(C156:X156,"<>#DIV/0!")   <- as written in B156  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1520.990396
    C:P  =C140*C$91   <- as written in C156  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-159.3520252, D=-286.4927071, E=-552.6125762, F=-172.4306782, G=-89.14286858, H=-12.64226705, I=-23.94486799, J=-78.08879846, K=-0.5381494552, L=-0.3746838565, M=-82.70305587, N=-5.130034009, O=-33.60361189, P=-23.93407182
[158] A="Scenario 4: Distributions would go unfunded"
[159] A="Government financial"
    B  =sumif(C159:X159,"<>#DIV/0!")   <- as written in B159  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =C143*C$91   <- as written in C159  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[160] A="Government in-kind"
    B  =sumif(C160:X160,"<>#DIV/0!")   <- as written in B160  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1463.10603
    C:P  =C144*C$91   <- as written in C160  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-153.2875616, D=-275.5896477, E=-531.581787, F=-165.86848, G=-85.75035643, H=-12.16114001, I=-23.03359761, J=-75.11697131, K=-0.5176690893, L=-0.3604245046, M=-79.55562382, N=-4.934800189, O=-32.32475848, P=-23.02321231
[161] A="Donated drugs"
    B  =sumif(C161:X161,"<>#DIV/0!")   <- as written in B161  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1520.990396
    C:P  =C145*C$91   <- as written in C161  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-159.3520252, D=-286.4927071, E=-552.6125762, F=-172.4306782, G=-89.14286858, H=-12.64226705, I=-23.94486799, J=-78.08879846, K=-0.5381494552, L=-0.3746838565, M=-82.70305587, N=-5.130034009, O=-33.60361189, P=-23.93407182
[164] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[165] A="Scenario 1: Government costs would replace philanthropic costs"
[166] A="Government financial"
    B  =sumif(C166:X166,"<>#DIV/0!")   <- as written in B166  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-360.953606
    C:P  =-C133*C117   <- as written in C166  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-84.49861002, D=-26.36119605, E=-47.46347884, F=-59.94327946, G=-21.19109876, H=-46.79837508, I=-4.519539433, J=-13.58450107, K=-1.436879798, L=-5.402269866, M=-34.3572145, N=-4.79409231, O=-2.88618897, P=-7.716881895
[167] A="Government in-kind"
    B  =sumif(C167:X167,"<>#DIV/0!")   <- as written in B167  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =-C134*C118   <- as written in C167  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[168] A="Donated drugs"
    B  =sumif(C168:X168,"<>#DIV/0!")   <- as written in B168  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =-C135*C119   <- as written in C168  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[170] A="Scenario 3: Government financial costs would stay the same"
[171] A="Government financial"
    B  =sumif(C171:X171,"<>#DIV/0!")   <- as written in B171  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =-C138*C117   <- as written in C171  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[172] A="Government in-kind"
    B  =sumif(C172:X172,"<>#DIV/0!")   <- as written in B172  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=278.9934981
    C:P  =-C139*C118   <- as written in C172  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=65.31189161, D=20.37547811, E=36.68616069, F=46.33222925, G=16.37933151, H=36.17207904, I=3.493307991, J=10.49992966, K=1.11061398, L=4.175600804, M=26.5558767, N=3.705519384, O=2.230835053, P=5.964644315
[173] A="Donated drugs"
    B  =sumif(C173:X173,"<>#DIV/0!")   <- as written in B173  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=437.3627155
    C:P  =-C140*C119   <- as written in C173  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=102.3858494, D=31.94151296, E=57.51087022, F=72.63247976, G=25.67697439, H=56.70497279, I=5.476266219, J=16.46016046, K=1.741048267, L=6.545859022, M=41.63018288, N=5.808938313, O=3.497157042, P=9.350443837
[175] A="Scenario 4: Distributions would go unfunded"
[176] A="Government financial"
    B  =sumif(C176:X176,"<>#DIV/0!")   <- as written in B176  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =-C143*C117   <- as written in C176  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[177] A="Government in-kind"
    B  =sumif(C177:X177,"<>#DIV/0!")   <- as written in B177  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=278.9934981
    C:P  =-C144*C118   <- as written in C177  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=65.31189161, D=20.37547811, E=36.68616069, F=46.33222925, G=16.37933151, H=36.17207904, I=3.493307991, J=10.49992966, K=1.11061398, L=4.175600804, M=26.5558767, N=3.705519384, O=2.230835053, P=5.964644315
[178] A="Donated drugs"
    B  =sumif(C178:X178,"<>#DIV/0!")   <- as written in B178  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=437.3627155
    C:P  =-C145*C119   <- as written in C178  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=102.3858494, D=31.94151296, E=57.51087022, F=72.63247976, G=25.67697439, H=56.70497279, I=5.476266219, J=16.46016046, K=1.741048267, L=6.545859022, M=41.63018288, N=5.808938313, O=3.497157042, P=9.350443837
[181] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[182] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sumif(C182:X182,"<>#DIV/0!")   <- as written in B182  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1531.970068
    C:P  =SUM(C149:C151,C166:C168)   <- as written in C182  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=113.8203418, D=330.1886082, E=640.281448, F=154.6524957, G=89.75019767, H=-31.06464877, I=25.28065367, J=83.59963352, K=-0.7671347113, L=-4.935963212, M=68.56951855, N=1.590407456, O=38.93463559, P=22.06987501
[183] A="Scenario 3: Government financial costs would stay the same"
    B  =sumif(C183:X183,"<>#DIV/0!")   <- as written in B183  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-2267.740212
    C:P  =SUM(C154:C156,C171:C173)   <- as written in C183  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-144.9418457, D=-509.7653638, E=-989.9973324, F=-219.3344491, G=-132.8369191, H=68.07364476, I=-38.00889139, J=-126.2456796, K=1.795843703, L=9.986351466, M=-94.07262012, N=-0.5503765014, O=-60.20037828, P=-31.64219597
[184] A="Scenario 4: Distributions would go unfunded"
    B  =sumif(C184:X184,"<>#DIV/0!")   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-2267.740212
    C:P  =SUM(C159:C161,C176:C178)   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-144.9418457, D=-509.7653638, E=-989.9973324, F=-219.3344491, G=-132.8369191, H=68.07364476, I=-38.00889139, J=-126.2456796, K=1.795843703, L=9.986351466, M=-94.07262012, N=-0.5503765014, O=-60.20037828, P=-31.64219597
[186] A="Net units of value created by philanthropic spending"
[187] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sumif(C187:X187,"<>#DIV/0!")   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=360.953606
    C:P  =C$8*C$90-C182   <- as written in C187  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=84.49861002, D=26.36119605, E=47.46347884, F=59.94327946, G=21.19109876, H=46.79837508, I=4.519539433, J=13.58450107, K=1.436879798, L=5.402269866, M=34.3572145, N=4.79409231, O=2.88618897, P=7.716881895
[188] A="Scenario 3: Government financial costs would stay the same"
    B  =sumif(C188:X188,"<>#DIV/0!")   <- as written in B188  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4160.663887
    C:P  =C$8*C$90-C183   <- as written in C188  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=343.2607976, D=866.3151681, E=1677.742259, F=433.9302242, G=243.7782155, H=-52.33991845, I=67.80908449, J=223.4298142, K=-1.126098616, L=-9.520044812, M=196.9993532, N=6.934876268, O=102.0212028, P=61.42895288
[189] A="Scenario 4: Distributions would go unfunded"
    B  =sumif(C189:X189,"<>#DIV/0!")   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4160.663887
    C:P  =C$8*C$90-C184   <- as written in C189  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=343.2607976, D=866.3151681, E=1677.742259, F=433.9302242, G=243.7782155, H=-52.33991845, I=67.80908449, J=223.4298142, K=-1.126098616, L=-9.520044812, M=196.9993532, N=6.934876268, O=102.0212028, P=61.42895288
[190] A="Overall"
    B  =sum(C190:P190)   <- as written in B190  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3400.721831
    C:P  =SUMPRODUCT(C187:C189,C122:C124)   <- as written in C190  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=291.5083601, D=698.3243737, E=1351.686503, F=359.1328353, G=199.2607922, H=-32.51225974, I=55.15117548, J=181.4607516, K=-0.6135029336, L=-6.535581876, M=164.4709254, N=6.506719476, O=82.19420007, P=50.68653868
[193] A="Results after leverage / funging"
[195] A="Total units of value generated, after accounting for leverage and funging"
    B:P  =B190   <- as written in B195  fmt #,##0
        values: B=3400.721831, C=291.5083601, D=698.3243737, E=1351.686503, F=359.1328353, G=199.2607922, H=-32.51225974, I=55.15117548, J=181.4607516, K=-0.6135029336, L=-6.535581876, M=164.4709254, N=6.506719476, O=82.19420007, P=50.68653868
[196] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:P  =B195/B106   <- as written in B196  fmt 0.000
        values: B=0.03400721831, C=0.01245239345, D=0.09561884083, E=0.102794007, F=0.02162549215, G=0.03394061927, H=-0.002507654887, I=0.0440465582, J=0.04821591336, K=-0.001541159508, L=-0.004366760462, M=0.01727915796, N=0.004898995903, O=0.102794007, P=0.02370839565
[198] A="Cost-effectiveness in multiples of cash transfers, after accounting for leverage/funging" [note]
    B:P  =B196/index(GiveDirectly!$B:$B,match("Units of value generated per dollar spent",GiveDirectly!$A:$A,0))   <- as written in B198  fmt #,##0.0
        values: B=9.88627329, C=3.620048062, D=27.79745122, E=29.88335113, F=6.286768989, G=9.866912215, H=-0.7290029224, I=12.80482008, J=14.01689759, K=-0.4480320602, L=-1.26946541, M=5.023241721, N=1.42419212, O=29.88335113, P=6.892292
[199] A="% change in cost-effectiveness from leverage and funging"
    B:P  =iferror((B198-B93)/B93,"N/A")   <- as written in B199  fmt 0%
        values: B=0.7965446131, C=0.4698966356, D=0.9585605301, E=0.965389275, F=0.6735317137, G=0.7960921551, H=-3.066405574, I=0.8506985941, J=0.8671849306, K=-1.916024538, L=-15.01563074, M=0.5979417646, N=0.01914319278, O=0.965389275, P=0.7016467702
```
