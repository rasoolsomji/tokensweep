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
        values: B=0.09210438715
    C:P  entered values: C=0.0567455697, D=0.205235143, E=0.205235143, F=0.06944020916, G=0.09264443428, H=0.009041740638, I=0.1675665592, J=0.1258687365, K=0.03339906736, L=0.006185012474, M=0.07545486395, N=0.0436878408, O=0.205235143, P=0.1046303574  fmt 0.0%
[19] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:P  ='Deworm the World'!$B$25   <- as written in B19  fmt #,##0.00
        values: B=0.2291896943, C=0.2291896943, D=0.2291896943, E=0.2291896943, F=0.2291896943, G=0.2291896943, H=0.2291896943, I=0.2291896943, J=0.2291896943, K=0.2291896943, L=0.2291896943, M=0.2291896943, N=0.2291896943, O=0.2291896943, P=0.2291896943
[20] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — SCI"
    B:P  =B19*B17*B18   <- as written in B20  fmt #,##0.00000
        values: B=0.01659768619, C=0.009474491218, D=0.04408903435, E=0.04703777968, F=0.01445348679, G=0.02123314957, H=0.000948986722, I=0.02710936056, J=0.02884781723, K=0.001937276583, L=0.0003587549228, M=0.01245711272, N=0.003829190062, O=0.04703777968, P=0.01567190363
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:P  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A21,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B21  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
[22] A="Units of value from each year of deworming — SCI"
    B  =(B20*$B$21)   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.02394539955
    C:P  =(C20*C21)   <- as written in C22  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: C=0.0136688015, D=0.06360703121, E=0.06786117148, F=0.02085197372, G=0.03063295958, H=0.001369098438, I=0.03911054004, J=0.04161860286, K=0.002794899319, L=0.000517573948, M=0.01797181474, N=0.005524353513, O=0.06786117148, P=0.02260977765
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
        values: B=0.0107762133, C=0.006639231655, D=0.02401251173, E=0.02401251173, F=0.008124504472, G=0.01083939881, H=0.001057883655, I=0.01960528743, J=0.01472664217, K=0.003907690881, L=0.0007236464594, M=0.008828219082, N=0.005111477374, O=0.02401251173, P=0.01224175181
[32] A="Initial results"
[34]
    A:P  =A20   <- as written in A34  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, B=0.01659768619, C=0.009474491218, D=0.04408903435, E=0.04703777968, F=0.01445348679, G=0.02123314957, H=0.000948986722, I=0.02710936056, J=0.02884781723, K=0.001937276583, L=0.0003587549228, M=0.01245711272, N=0.003829190062, O=0.04703777968, P=0.01567190363
[35]
    A:P  =A21   <- as written in A35  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
[36]
    A:P  =A24   <- as written in A36
        values: A=Total number of children dewormed (per y…, B=250391.927, C=58616.31366, D=18286.64561, E=32925.20625, F=41582.38899, G=14700.17189, H=32463.8267, I=3135.184602, J=9423.508567, K=996.757188, L=3747.530816, M=23833.44839, N=3325.640724, O=2002.136578, P=5353.166987
[37] A="Total units of value generated, before accounting for leverage and funging"
    B  =sum(C37:P37)   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6783.688957
    C:P  =product(C34:C36)   <- as written in C37  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=801.2147558, D=1163.159238, E=2234.343068, F=867.0748824, G=450.3097713, H=44.44617442, I=122.6187629, J=392.1932606, K=2.785835986, L=1.93962432, M=428.3303192, N=18.37201501, O=135.8673337, P=121.0339153
[38] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B37/B16   <- as written in B38  fmt #,##0.00
        values: B=0.0263296135, C=0.01328401375, D=0.06181644216, E=0.06595082496, F=0.0202649739, G=0.02977061715, H=0.001330557216, I=0.03800954691, J=0.04044700574, K=0.002716220657, L=0.0005030038253, M=0.01746589371, N=0.005368838521, O=0.06595082496, P=0.02197329423
[40] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:P  =B38/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B40  fmt 0.0
        values: B=7.848963215, C=3.960017691, D=18.42772894, E=19.66020501, F=6.041069867, G=8.874740182, H=0.3966444341, I=11.33079813, J=12.05741437, K=0.8097162543, L=0.1499474545, M=5.206652854, N=1.600472262, O=19.66020501, P=6.550326999
[42] A="Supplemental charity-level adjustments — SCI Foundation" [note]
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
[63] A="Results after supplemental charity-level adjustments"
[65] A="Total units of value generated"
    B  =sum(C65:P65)   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0
        values: B=5766.135613
    C:P  =C37*C61   <- as written in C65  (pattern 2 of 2 in this row)  fmt 0
        values: C=681.0325424, D=988.6853523, E=1899.191608, F=737.01365, G=382.7633056, H=37.77924826, I=104.2259485, J=333.3642715, K=2.367960588, L=1.648680672, M=364.0807713, N=15.61621276, O=115.4872336, P=102.878828
[66] A="Units of value per dollar spent"
    B:P  =B65/B16   <- as written in B66  fmt #,##0.00
        values: B=0.02238017147, C=0.01129141168, D=0.05254397584, E=0.05605820122, F=0.01722522782, G=0.02530502458, H=0.001130973634, I=0.03230811487, J=0.03437995488, K=0.002308787558, L=0.0004275532515, M=0.01484600966, N=0.004563512743, O=0.05605820122, P=0.0186773001
[67] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:P  =B66/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B67  fmt 0.0
        values: B=6.671618733, C=3.366015037, D=15.6635696, E=16.71117426, F=5.134909387, G=7.543529155, H=0.337147769, I=9.631178414, J=10.24880222, K=0.6882588162, L=0.1274553363, M=4.425654926, N=1.360401422, O=16.71117426, P=5.567777949
[69] A="Adjustments for effects excluded from our core model — Deworming"
[70] A="Outcomes included in our core model (above)"
[71]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps
        values: A=Developmental effects
[73] A="Supplemental intervention-level adjustments"
[74]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled",'Supplemental intervention-level'!B:B="SCIDTWI")   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:P  =iferror(if(isblank($A74),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A74)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008
[75] A="HIV reduction"
    B:P  =iferror(if(isblank($A75),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A75)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06
[76] A="Possible increases in diseases of affluence (harms of deworming)"
    B:P  =iferror(if(isblank($A76),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A76)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025
[77] A="Averted mortality"
    B:P  =iferror(if(isblank($A77),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A77)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035
[78] A="Short-term anemia effects"
    B:P  =iferror(if(isblank($A78),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A78)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09
[79] A="Investment of income increases"
    B:P  =iferror(if(isblank($A79),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A79)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1
[80] A="Non-income long-run benefits of deworming"
    B:P  =iferror(if(isblank($A80),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A80)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04
[81] A="Drug resistance"
    B:P  =iferror(if(isblank($A81),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A81)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04
[82] A="Unprogrammed deworming"
    B:P  =iferror(if(isblank($A82),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A82)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B82  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14
[83] A="Marginal funding goes to lower priority areas"
    B:P  =iferror(if(isblank($A83),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A83)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B83  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025
[84] A="General equilibrium effects"
    B:P  =iferror(if(isblank($A84),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A84)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B84  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03, G=-0.03, H=-0.03, I=-0.03, J=-0.03, K=-0.03, L=-0.03, M=-0.03, N=-0.03, O=-0.03, P=-0.03
[85]
    B:P  =iferror(if(isblank($A85),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A85)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B85  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=
[86]
    B:P  =iferror(if(isblank($A86),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A86)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B86  fmt 0%
        values: B=, C=, D=, E=, F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=
[87] A="Total adjustment factor"
    B:P  =1+sum(B73:B86)   <- as written in B87  fmt 0%
        values: B=1.073, C=1.073, D=1.073, E=1.073, F=1.073, G=1.073, H=1.073, I=1.073, J=1.073, K=1.073, L=1.073, M=1.073, N=1.073, O=1.073, P=1.073
[89] A="Results after supplemental intervention-level adjustments"
[90] A="Total units of value generated, before accounting for leverage and funging"
    B  =sum(C90:P90)   <- as written in B90  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6187.063513
    C:P  =C65*C87   <- as written in C90  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=730.747918, D=1060.859383, E=2037.832595, F=790.8156465, G=410.7050269, H=40.53713338, I=111.8344427, J=357.6998634, K=2.540821711, L=1.769034361, M=390.6586677, N=16.75619629, O=123.9178017, P=110.3889824
[91] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B90/B16   <- as written in B91  fmt #,##0.00
        values: B=0.02401392399, C=0.01211568474, D=0.05637968607, E=0.06015044991, F=0.01848266945, G=0.02715229137, H=0.001213534709, I=0.03466660726, J=0.03688969159, K=0.00247732905, L=0.0004587646389, M=0.01592976836, N=0.004896649173, O=0.06015044991, P=0.02004074301
[93] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:P  =B91/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B93  fmt #,##0.0
        values: B=7.158646901, C=3.611734135, D=16.80701018, E=17.93108998, F=5.509757772, G=8.094206783, H=0.3617595561, I=10.33425444, J=10.99696478, K=0.7385017097, L=0.1367595759, M=4.748727736, N=1.459710726, O=17.93108998, P=5.974225739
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
    B:P  ='Value of counterfactual spendin'!$B$41   <- as written in B117  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176, O=0.003578712176, P=0.003578712176
[118] A="Domestic government in-kind costs"
    B:P  ='Value of counterfactual spendin'!$B$41   <- as written in B118  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176, G=0.003578712176, H=0.003578712176, I=0.003578712176, J=0.003578712176, K=0.003578712176, L=0.003578712176, M=0.003578712176, N=0.003578712176, O=0.003578712176, P=0.003578712176
[119] A="Donated drug costs"
    B:P  ='Value of counterfactual spendin'!$B$43   <- as written in B119  fmt 0.000
        values: B=0.004599730719, C=0.004599730719, D=0.004599730719, E=0.004599730719, F=0.004599730719, G=0.004599730719, H=0.004599730719, I=0.004599730719, J=0.004599730719, K=0.004599730719, L=0.004599730719, M=0.004599730719, N=0.004599730719, O=0.004599730719, P=0.004599730719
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
        values: B=2401.392399
    C:P  =C133*C$91   <- as written in C149  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=283.6260679, D=411.7526277, E=790.9464149, F=306.9402276, G=159.4074358, H=15.73372631, I=43.4064367, J=138.834478, K=0.9861721852, L=0.6866174331, M=151.6268183, N=6.503602611, O=48.09636533, P=42.84540846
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
        values: B=-1856.119054
    C:P  =C139*C$91   <- as written in C155  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-219.2243754, D=-318.2578149, E=-611.3497785, F=-237.2446939, G=-123.2115081, H=-12.16114001, I=-33.55033282, J=-107.309959, K=-0.7622465133, L=-0.5307103082, M=-117.1976003, N=-5.026858888, O=-37.1753405, P=-33.11669473
[156] A="Donated drugs"
    B  =sumif(C156:X156,"<>#DIV/0!")   <- as written in B156  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1929.55206
    C:P  =C140*C$91   <- as written in C156  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-227.8974747, D=-330.8489404, E=-635.5364015, F=-246.630725, G=-128.086083, H=-12.64226705, I=-34.87767321, J=-111.5554264, K=-0.7924030125, L=-0.5517066194, M=-121.834249, N=-5.225734794, O=-38.64609584, P=-34.42687925
[158] A="Scenario 4: Distributions would go unfunded"
[159] A="Government financial"
    B  =sumif(C159:X159,"<>#DIV/0!")   <- as written in B159  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =C143*C$91   <- as written in C159  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[160] A="Government in-kind"
    B  =sumif(C160:X160,"<>#DIV/0!")   <- as written in B160  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1856.119054
    C:P  =C144*C$91   <- as written in C160  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-219.2243754, D=-318.2578149, E=-611.3497785, F=-237.2446939, G=-123.2115081, H=-12.16114001, I=-33.55033282, J=-107.309959, K=-0.7622465133, L=-0.5307103082, M=-117.1976003, N=-5.026858888, O=-37.1753405, P=-33.11669473
[161] A="Donated drugs"
    B  =sumif(C161:X161,"<>#DIV/0!")   <- as written in B161  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1929.55206
    C:P  =C145*C$91   <- as written in C161  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-227.8974747, D=-330.8489404, E=-635.5364015, F=-246.630725, G=-128.086083, H=-12.64226705, I=-34.87767321, J=-111.5554264, K=-0.7924030125, L=-0.5517066194, M=-121.834249, N=-5.225734794, O=-38.64609584, P=-34.42687925
[164] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[165] A="Scenario 1: Government costs would replace philanthropic costs"
[166] A="Government financial"
    B  =sumif(C166:X166,"<>#DIV/0!")   <- as written in B166  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-357.8712176
    C:P  =-C133*C117   <- as written in C166  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-83.77702825, D=-26.13608277, E=-47.05816116, F=-59.43138965, G=-21.01013589, H=-46.3987371, I=-4.480944511, J=-13.46849527, K=-1.424609463, L=-5.356136806, M=-34.06381867, N=-4.753152825, O=-2.861542158, P=-7.650983044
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
        values: B=276.6110137
    C:P  =-C139*C118   <- as written in C172  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=64.75415616, D=20.20148029, E=36.37287667, F=45.93657195, G=16.23945906, H=35.86318505, I=3.463476644, J=10.41026477, K=1.101129815, L=4.13994297, M=26.32910094, N=3.673875843, O=2.211784681, P=5.913708819
[173] A="Donated drugs"
    B  =sumif(C173:X173,"<>#DIV/0!")   <- as written in B173  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=369.5947354
    C:P  =-C140*C119   <- as written in C173  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=86.52148334, D=26.99227578, E=48.59974138, F=61.37830497, G=21.69840779, H=47.91871522, I=4.627735955, J=13.90971026, K=1.471278302, L=5.531598711, M=35.17971669, N=4.908861552, O=2.955283534, P=7.90162191
[175] A="Scenario 4: Distributions would go unfunded"
[176] A="Government financial"
    B  =sumif(C176:X176,"<>#DIV/0!")   <- as written in B176  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =-C143*C117   <- as written in C176  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[177] A="Government in-kind"
    B  =sumif(C177:X177,"<>#DIV/0!")   <- as written in B177  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=276.6110137
    C:P  =-C144*C118   <- as written in C177  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=64.75415616, D=20.20148029, E=36.37287667, F=45.93657195, G=16.23945906, H=35.86318505, I=3.463476644, J=10.41026477, K=1.101129815, L=4.13994297, M=26.32910094, N=3.673875843, O=2.211784681, P=5.913708819
[178] A="Donated drugs"
    B  =sumif(C178:X178,"<>#DIV/0!")   <- as written in B178  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=369.5947354
    C:P  =-C145*C119   <- as written in C178  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=86.52148334, D=26.99227578, E=48.59974138, F=61.37830497, G=21.69840779, H=47.91871522, I=4.627735955, J=13.90971026, K=1.471278302, L=5.531598711, M=35.17971669, N=4.908861552, O=2.955283534, P=7.90162191
[181] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[182] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sumif(C182:X182,"<>#DIV/0!")   <- as written in B182  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2043.521182
    C:P  =SUM(C149:C151,C166:C168)   <- as written in C182  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=199.8490397, D=385.6165449, E=743.8882537, F=247.5088379, G=138.3973, H=-30.66501078, I=38.92549218, J=125.3659827, K=-0.4384372774, L=-4.669519373, M=117.5629996, N=1.750449786, O=45.23482317, P=35.19442542
[183] A="Scenario 3: Government financial costs would stay the same"
    B  =sumif(C183:X183,"<>#DIV/0!")   <- as written in B183  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-3139.465365
    C:P  =SUM(C154:C156,C171:C173)   <- as written in C183  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-295.8462106, D=-601.9129993, E=-1161.913562, F=-376.560542, G=-213.3597242, H=58.9784932, I=-60.33679342, J=-194.5454103, K=1.017758591, L=8.589124753, M=-177.5230317, N=-1.669856287, O=-70.65436812, P=-53.72824325
[184] A="Scenario 4: Distributions would go unfunded"
    B  =sumif(C184:X184,"<>#DIV/0!")   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-3139.465365
    C:P  =SUM(C159:C161,C176:C178)   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-295.8462106, D=-601.9129993, E=-1161.913562, F=-376.560542, G=-213.3597242, H=58.9784932, I=-60.33679342, J=-194.5454103, K=1.017758591, L=8.589124753, M=-177.5230317, N=-1.669856287, O=-70.65436812, P=-53.72824325
[186] A="Net units of value created by philanthropic spending"
[187] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sumif(C187:X187,"<>#DIV/0!")   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=357.8712176
    C:P  =C$8*C$90-C182   <- as written in C187  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=83.77702825, D=26.13608277, E=47.05816116, F=59.43138965, G=21.01013589, H=46.3987371, I=4.480944511, J=13.46849527, K=1.424609463, L=5.356136806, M=34.06381867, N=4.753152825, O=2.861542158, P=7.650983044
[188] A="Scenario 3: Government financial costs would stay the same"
    B  =sumif(C188:X188,"<>#DIV/0!")   <- as written in B188  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5540.857764
    C:P  =C$8*C$90-C183   <- as written in C188  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=579.4722785, D=1013.665627, E=1952.859977, F=683.5007696, G=372.7671601, H=-43.24476689, I=103.7432301, J=333.3798883, K=-0.03158640594, L=-7.90250732, M=329.14985, N=8.173458898, O=118.7507335, P=96.57365171
[189] A="Scenario 4: Distributions would go unfunded"
    B  =sumif(C189:X189,"<>#DIV/0!")   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5540.857764
    C:P  =C$8*C$90-C184   <- as written in C189  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=579.4722785, D=1013.665627, E=1952.859977, F=683.5007696, G=372.7671601, H=-43.24476689, I=103.7432301, J=333.3798883, K=-0.03158640594, L=-7.90250732, M=329.14985, N=8.173458898, O=118.7507335, P=96.57365171
[190] A="Overall"
    B  =sum(C190:P190)   <- as written in B190  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4504.260455
    C:P  =SUMPRODUCT(C187:C189,C122:C124)   <- as written in C190  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=480.3332285, D=816.1597181, E=1571.699614, F=558.6868936, G=302.4157552, H=-25.31606609, I=83.890773, J=269.3976097, K=0.2596527678, L=-5.250778495, M=270.1326438, N=7.489397684, O=95.57289519, P=78.78911798
[193] A="Results after leverage / funging"
[195] A="Total units of value generated, after accounting for leverage and funging"
    B:P  =B190   <- as written in B195  fmt #,##0
        values: B=4504.260455, C=480.3332285, D=816.1597181, E=1571.699614, F=558.6868936, G=302.4157552, H=-25.31606609, I=83.890773, J=269.3976097, K=0.2596527678, L=-5.250778495, M=270.1326438, N=7.489397684, O=95.57289519, P=78.78911798
[196] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:P  =B195/B106   <- as written in B196  fmt 0.000
        values: B=0.04504260455, C=0.02051844532, D=0.1117535763, E=0.1195257189, F=0.03364181117, G=0.05151127774, H=-0.001952615947, I=0.06699947522, J=0.07158160481, K=0.0006522647405, L=-0.003508316836, M=0.02837987692, N=0.005638867435, O=0.1195257189, P=0.03685324803
[198] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:P  =B196/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B198  fmt #,##0.0
        values: B=13.42738078, C=6.116630711, D=33.31418859, E=35.63109543, F=10.02875862, G=15.35571816, H=-0.5820826327, I=19.97281185, J=21.33876303, K=0.194442731, L=-1.045843297, M=8.460154951, N=1.680968962, O=35.63109543, P=10.98610081
[199] A="% change in cost-effectiveness from leverage and funging"
    B:P  =iferror((B198-B93)/B93,"N/A")   <- as written in B199  fmt 0%
        values: B=0.875686979, C=0.6935440103, D=0.9821603149, E=0.9871126339, F=0.8201814015, G=0.8971245202, H=-2.609031808, I=0.932680482, J=0.9404229672, K=-0.7367064579, L=-8.647313106, M=0.7815624357, N=0.1515767693, O=0.9871126339, P=0.8389162528
```
