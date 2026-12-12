# Unlimit Health

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - Unlimit Health (formerly known as the SCI Foundation (SCI))" | B="Overall" | C="Ethiopia" | D="DRC" | E="Madagascar" | F="Tanzania" | G="Cote d'Ivoire" | H="Uganda" | I="Liberia" | J="Burundi" | K="Pemba, Zanzibar" | L="Unguja, Zanzibar" | M="Sudan" | N="Niger" | O="Mauritania" | P="Malawi"
[5] A="Funding allocation"
[7] A="Percentage of funding to be allocated to each country with marginal donations" [note]
    B  =sum(C7:P7)   <- as written in B7  fmt 0%
        values: B=1
    C:P  entered values: C=0.234098257, D=0.07303208945, E=0.1314946798, F=0.166069208, G=0.05870864955, H=0.1296520503, I=0.01252110897, J=0.03763503353, K=0.00398078804, L=0.01496665991, M=0.09518457198, N=0.013281741, O=0.007996010904, P=0.02137915168  fmt 0%
[8] A="Percentage of total costs covered by Unlimit Health" [note]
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
[13] A="Number of children dewormed per year with hypothetical donation (Unlimit Health)"
[15] A="Donation to Unlimit Health (arbitrary size)" [note]
    B  entered values: B=100000  fmt "$"#,##0
    C:P  =100000*C7   <- as written in C15  fmt "$"#,##0
        values: C=23409.8257, D=7303.208945, E=13149.46798, F=16606.9208, G=5870.864955, H=12965.20503, I=1252.110897, J=3763.503353, K=398.078804, L=1496.665991, M=9518.457198, N=1328.1741, O=799.6010904, P=2137.915168
[16] A="Total amount spent on the program by all contributors" [note]
    B  =sum(C16:P16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=257644.8362
    C:P  =C15/C8   <- as written in C16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=60314.20707, D=18816.34072, E=33878.92523, F=42786.87388, G=15125.98039, H=33404.18126, I=3225.999069, J=9696.472049, K=1025.629482, L=3856.082642, M=24523.81345, N=3421.971985, O=2060.130919, P=5508.228034
[17] A="Proportion of deworming going to children — Unlimit Health" [note]
    B  =sumproduct(C17:P17,C25:P25)   <- as written in B17  fmt 0%
        values: B=0.7862707986
    C:P  entered values: C=0.7284988187, D=0.9373111284, E=1, F=0.9081686885, G=1, H=0.4579446667, I=0.7058896864, J=1, K=0.2530825514, L=0.2530825514, M=0.7203359148, N=0.3824293866, O=1, P=0.6535351615  fmt 0%
[18] A="Worm burden adjustment — Unlimit Health" [note]
    B  =sumproduct(C18:P18,C25:P25)   <- as written in B18  fmt 0.0%
        values: B=0.09210438715
    C:P  entered values: C=0.0567455697, D=0.205235143, E=0.205235143, F=0.06944020916, G=0.09264443428, H=0.009041740638, I=0.1675665592, J=0.1258687365, K=0.03339906736, L=0.006185012474, M=0.07545486395, N=0.0436878408, O=0.205235143, P=0.1046303574  fmt 0.0%
[19] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:P  ='Deworm the World'!$B$27   <- as written in B19  fmt #,##0.00
        values: B=0.2062707248, C=0.2062707248, D=0.2062707248, E=0.2062707248, F=0.2062707248, G=0.2062707248, H=0.2062707248, I=0.2062707248, J=0.2062707248, K=0.2062707248, L=0.2062707248, M=0.2062707248, N=0.2062707248, O=0.2062707248, P=0.2062707248
[20] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — Unlimit Health"
    B:P  =B19*B17*B18   <- as written in B20  fmt #,##0.00000
        values: B=0.01493791757, C=0.008527042096, D=0.03968013091, E=0.04233400171, F=0.01300813811, G=0.01910983461, H=0.0008540880498, I=0.02439842451, J=0.02596303551, K=0.001743548925, L=0.0003228794305, M=0.01121140145, N=0.003446271056, O=0.04233400171, P=0.01410471327
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:P  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A21,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B21  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
[22] A="Units of value from each year of deworming — Unlimit Health"
    B  =(B20*$B$21)   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.0000
        values: B=0.0215508596
    C:P  =(C20*C21)   <- as written in C22  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: C=0.01230192135, D=0.05724632809, E=0.06107505433, F=0.01876677635, G=0.02756966362, H=0.001232188594, I=0.03519948604, J=0.03745674258, K=0.002515409387, L=0.0004658165532, M=0.01617463327, N=0.004971918162, O=0.06107505433, P=0.02034879988
[23] A="Cost per person dewormed (per year) — Unlimit Health" [note]
    B:P  entered values: B=1.028966226, C=1.028966226, D=1.028966226, E=1.028966226, F=1.028966226, G=1.028966226, H=1.028966226, I=1.028966226, J=1.028966226, K=1.028966226, L=1.028966226, M=1.028966226, N=1.028966226, O=1.028966226, P=1.028966226  fmt "$"#,##0.00
[24] A="Total number of children dewormed (per year) — Unlimit Health"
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
[30] A="Aggregate adjustment to Miguel and Kremer development effect — Unlimit Health"
    B:P  =product('Deworm the World'!$B$11:$B$12,B18)   <- as written in B30  fmt 0.00%
        values: B=0.0107762133, C=0.006639231655, D=0.02401251173, E=0.02401251173, F=0.008124504472, G=0.01083939881, H=0.001057883655, I=0.01960528743, J=0.01472664217, K=0.003907690881, L=0.0007236464594, M=0.008828219082, N=0.005111477374, O=0.02401251173, P=0.01224175181
[32] A="Initial results"
[34]
    A:P  =A20   <- as written in A34  fmt #,##0.00000
        values: A=Present value of lifetime benefits from …, B=0.01493791757, C=0.008527042096, D=0.03968013091, E=0.04233400171, F=0.01300813811, G=0.01910983461, H=0.0008540880498, I=0.02439842451, J=0.02596303551, K=0.001743548925, L=0.0003228794305, M=0.01121140145, N=0.003446271056, O=0.04233400171, P=0.01410471327
[35]
    A:P  =A21   <- as written in A35  fmt #,##0.0
        values: A=Value assigned to increasing ln(consumpt…, B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041
[36]
    A:P  =A24   <- as written in A36
        values: A=Total number of children dewormed (per y…, B=250391.927, C=58616.31366, D=18286.64561, E=32925.20625, F=41582.38899, G=14700.17189, H=32463.8267, I=3135.184602, J=9423.508567, K=996.757188, L=3747.530816, M=23833.44839, N=3325.640724, O=2002.136578, P=5353.166987
[37] A="Total units of value generated, before accounting for leverage and funging"
    B  =sum(C37:P37)   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6105.320061
    C:P  =product(C34:C36)   <- as written in C37  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=721.0932802, D=1046.843314, E=2010.908761, F=780.3673942, G=405.2787942, H=40.00155698, I=110.3568866, J=352.9739346, K=2.507252387, L=1.745661888, M=385.4972873, N=16.53481351, O=122.2806003, P=108.9305238
[38] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B37/B16   <- as written in B38  fmt #,##0.000
        values: B=0.02369665215, C=0.01195561237, D=0.05563479794, E=0.05935574246, F=0.01823847651, G=0.02679355543, H=0.001197501495, I=0.03420859222, J=0.03640230517, K=0.002444598591, L=0.0004527034428, M=0.01571930434, N=0.004831954669, O=0.05935574246, P=0.01977596481
[40] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:P  =B38/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B40  fmt 0.0
        values: B=7.064066894, C=3.564015922, D=16.58495604, E=17.69418451, F=5.43696288, G=7.987266164, H=0.3569799907, I=10.19771832, J=10.85167294, K=0.7287446289, L=0.1349527091, M=4.685987569, N=1.440425035, O=17.69418451, P=5.895294299
[42] A="Supplemental charity-level adjustments — Unlimit Health" [note]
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
[61] A="Total adjustment factor"
    B:P  =1-sum(B48,B53,B59)   <- as written in B61  fmt 0%
        values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85, K=0.85, L=0.85, M=0.85, N=0.85, O=0.85, P=0.85
[63] A="Results after supplemental charity-level adjustments"
[65] A="Total units of value generated"
    B  =sum(C65:P65)   <- as written in B65  (pattern 1 of 2 in this row)  fmt 0
        values: B=5189.522052
    C:P  =C37*C61   <- as written in C65  (pattern 2 of 2 in this row)  fmt 0
        values: C=612.9292882, D=889.816817, E=1709.272447, F=663.312285, G=344.4869751, H=34.00132343, I=93.80335363, J=300.0278444, K=2.131164529, L=1.483812604, M=327.6726942, N=14.05459149, O=103.9385103, P=92.5909452
[66] A="Units of value per dollar spent"
    B:P  =B65/B16   <- as written in B66  fmt #,##0.000
        values: B=0.02014215433, C=0.01016227052, D=0.04728957825, E=0.05045238109, F=0.01550270503, G=0.02277452212, H=0.00101787627, I=0.02907730338, J=0.03094195939, K=0.002077908802, L=0.0003847979264, M=0.01336140869, N=0.004107161469, O=0.05045238109, P=0.01680957009
[67] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:P  =B66/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B67  fmt 0.0
        values: B=6.00445686, C=3.029413534, D=14.09721264, E=15.04005683, F=4.621418448, G=6.789176239, H=0.3034329921, I=8.668060573, J=9.223921996, K=0.6194329345, L=0.1147098027, M=3.983089434, N=1.22436128, O=15.04005683, P=5.011000154
[69] A="Adjustments for effects excluded from our core model — Deworming"
[70] A="Outcomes included in our core model (above)"
[71]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps
        values: A=Developmental effects
[73] A="Supplemental intervention-level adjustments"
[74]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled",'Supplemental intervention-level'!B:B="Unlimit HealthDTWI")   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:P  =iferror(if(isblank($A74),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A74)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008, G=0.008, H=0.008, I=0.008, J=0.008, K=0.008, L=0.008, M=0.008, N=0.008, O=0.008, P=0.008
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=HIV reduction
    B:P  =iferror(if(isblank($A75),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A75)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06, G=0.06, H=0.06, I=0.06, J=0.06, K=0.06, L=0.06, M=0.06, N=0.06, O=0.06, P=0.06
[76]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A76; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Possible increases in diseases of afflue…
    B:P  =iferror(if(isblank($A76),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A76)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025
[77]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A77; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Averted mortality
    B:P  =iferror(if(isblank($A77),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A77)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035, G=0.035, H=0.035, I=0.035, J=0.035, K=0.035, L=0.035, M=0.035, N=0.035, O=0.035, P=0.035
[78]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term anemia effects
    B:P  =iferror(if(isblank($A78),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A78)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09, G=0.09, H=0.09, I=0.09, J=0.09, K=0.09, L=0.09, M=0.09, N=0.09, O=0.09, P=0.09
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:P  =iferror(if(isblank($A79),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A79)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B:P  =iferror(if(isblank($A80),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A80)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04
[81]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A81; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Drug resistance
    B:P  =iferror(if(isblank($A81),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A81)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04, G=-0.04, H=-0.04, I=-0.04, J=-0.04, K=-0.04, L=-0.04, M=-0.04, N=-0.04, O=-0.04, P=-0.04
[82]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A82; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Unprogrammed deworming
    B:P  =iferror(if(isblank($A82),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A82)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B82  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14, G=-0.14, H=-0.14, I=-0.14, J=-0.14, K=-0.14, L=-0.14, M=-0.14, N=-0.14, O=-0.14, P=-0.14
[83]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A83; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Marginal funding goes to lower priority …
    B:P  =iferror(if(isblank($A83),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A83)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B83  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025, G=-0.025, H=-0.025, I=-0.025, J=-0.025, K=-0.025, L=-0.025, M=-0.025, N=-0.025, O=-0.025, P=-0.025
[84]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A84; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=General equilibrium effects
    B:P  =iferror(if(isblank($A84),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A84)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B84  (pattern 2 of 2 in this row)  fmt 0%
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
        values: B=5568.357162
    C:P  =C65*C87   <- as written in C90  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=657.6731262, D=954.7734447, E=1834.049335, F=711.7340818, G=369.6345243, H=36.48342004, I=100.6509984, J=321.929877, K=2.28673954, L=1.592130925, M=351.5928009, N=15.08057666, O=111.5260215, P=99.3500842
[91] A="Units of value generated per dollar spent, before accounting for leverage/funging"
    B:P  =B90/B16   <- as written in B91  fmt #,##0.000
        values: B=0.02161253159, C=0.01090411626, D=0.05074171746, E=0.05413540491, F=0.0166344025, G=0.02443706223, H=0.001092181238, I=0.03119994653, J=0.03320072243, K=0.002229596145, L=0.000412888175, M=0.01433679152, N=0.004406984256, O=0.05413540491, P=0.01803666871
[93] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:P  =B91/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B93  fmt #,##0.0
        values: B=6.442782211, C=3.250560722, D=15.12630916, E=16.13798098, F=4.958781995, G=7.284786105, H=0.3255836005, I=9.300828994, J=9.897268301, K=0.6646515388, L=0.1230836183, M=4.273854962, N=1.313739654, O=16.13798098, P=5.376803165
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
        values: B=0.00433715893, C=0.00433715893, D=0.00433715893, E=0.00433715893, F=0.00433715893, G=0.00433715893, H=0.00433715893, I=0.00433715893, J=0.00433715893, K=0.00433715893, L=0.00433715893, M=0.00433715893, N=0.00433715893, O=0.00433715893, P=0.00433715893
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
        values: B=2161.253159
    C:P  =C133*C$91   <- as written in C149  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=255.2634611, D=370.5773649, E=711.8517734, F=276.2462048, G=143.4666923, H=14.16035368, I=39.06579303, J=124.9510302, K=0.8875549667, L=0.6179556898, M=136.4641365, N=5.85324235, O=43.2867288, P=38.56086762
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
        values: B=-1670.507148
    C:P  =C139*C$91   <- as written in C155  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-197.3019379, D=-286.4320334, E=-550.2148006, F=-213.5202246, G=-110.8903573, H=-10.94502601, I=-30.19529953, J=-96.57896311, K=-0.686021862, L=-0.4776392774, M=-105.4778403, N=-4.524172999, O=-33.45780645, P=-29.80502526
[156] A="Donated drugs"
    B  =sumif(C156:X156,"<>#DIV/0!")   <- as written in B156  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1736.596854
    C:P  =C140*C$91   <- as written in C156  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-205.1077272, D=-297.7640464, E=-571.9827614, F=-221.9676525, G=-115.2774747, H=-11.37804035, I=-31.38990589, J=-100.3998837, K=-0.7131627113, L=-0.4965359574, M=-109.6508241, N=-4.703161315, O=-34.78148625, P=-30.98419132
[158] A="Scenario 4: Distributions would go unfunded"
[159] A="Government financial"
    B  =sumif(C159:X159,"<>#DIV/0!")   <- as written in B159  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0
    C:P  =C143*C$91   <- as written in C159  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0
[160] A="Government in-kind"
    B  =sumif(C160:X160,"<>#DIV/0!")   <- as written in B160  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1670.507148
    C:P  =C144*C$91   <- as written in C160  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-197.3019379, D=-286.4320334, E=-550.2148006, F=-213.5202246, G=-110.8903573, H=-10.94502601, I=-30.19529953, J=-96.57896311, K=-0.686021862, L=-0.4776392774, M=-105.4778403, N=-4.524172999, O=-33.45780645, P=-29.80502526
[161] A="Donated drugs"
    B  =sumif(C161:X161,"<>#DIV/0!")   <- as written in B161  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-1736.596854
    C:P  =C145*C$91   <- as written in C161  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-205.1077272, D=-297.7640464, E=-571.9827614, F=-221.9676525, G=-115.2774747, H=-11.37804035, I=-31.38990589, J=-100.3998837, K=-0.7131627113, L=-0.4965359574, M=-109.6508241, N=-4.703161315, O=-34.78148625, P=-30.98419132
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
        values: B=348.4967284
    C:P  =-C140*C119   <- as written in C173  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=81.58247668, D=25.45144424, E=45.82546571, F=57.87457566, G=20.4597723, H=45.18331536, I=4.363565511, J=13.11568606, K=1.387291608, L=5.215832015, M=33.17151193, N=4.628643288, O=2.78658364, P=7.450564418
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
        values: B=348.4967284
    C:P  =-C145*C119   <- as written in C178  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=81.58247668, D=25.45144424, E=45.82546571, F=57.87457566, G=20.4597723, H=45.18331536, I=4.363565511, J=13.11568606, K=1.387291608, L=5.215832015, M=33.17151193, N=4.628643288, O=2.78658364, P=7.450564418
[181] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[182] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sumif(C182:X182,"<>#DIV/0!")   <- as written in B182  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1803.381942
    C:P  =SUM(C149:C151,C166:C168)   <- as written in C182  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=171.4864329, D=344.4412821, E=664.7936122, F=216.8148152, G=122.4565564, H=-32.23838342, I=34.58484852, J=111.4825349, K=-0.5370544959, L=-4.738181117, M=102.4003178, N=1.100089525, O=40.42518664, P=30.90988457
[183] A="Scenario 3: Government financial costs would stay the same"
    B  =sumif(C183:X183,"<>#DIV/0!")   <- as written in B183  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-2781.99626
    C:P  =SUM(C154:C156,C171:C173)   <- as written in C183  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-256.0730323, D=-538.5431553, E=-1039.99922, F=-331.6767294, G=-189.4686006, H=58.72343405, I=-53.75816327, J=-173.452896, K=1.08923685, L=8.381599751, M=-155.6280515, N=-0.9248151835, O=-63.24092438, P=-47.42494334
[184] A="Scenario 4: Distributions would go unfunded"
    B  =sumif(C184:X184,"<>#DIV/0!")   <- as written in B184  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=-2781.99626
    C:P  =SUM(C159:C161,C176:C178)   <- as written in C184  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=-256.0730323, D=-538.5431553, E=-1039.99922, F=-331.6767294, G=-189.4686006, H=58.72343405, I=-53.75816327, J=-173.452896, K=1.08923685, L=8.381599751, M=-155.6280515, N=-0.9248151835, O=-63.24092438, P=-47.42494334
[186] A="Net units of value created by philanthropic spending"
[187] A="Scenario 1: Government costs would replace philanthropic costs"
    B  =sumif(C187:X187,"<>#DIV/0!")   <- as written in B187  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=357.8712176
    C:P  =C$8*C$90-C182   <- as written in C187  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=83.77702825, D=26.13608277, E=47.05816116, F=59.43138965, G=21.01013589, H=46.3987371, I=4.480944511, J=13.46849527, K=1.424609463, L=5.356136806, M=34.06381867, N=4.753152825, O=2.861542158, P=7.650983044
[188] A="Scenario 3: Government financial costs would stay the same"
    B  =sumif(C188:X188,"<>#DIV/0!")   <- as written in B188  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4943.24942
    C:P  =C$8*C$90-C183   <- as written in C188  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=511.3364934, D=909.1205201, E=1751.850993, F=607.9229342, G=332.9352929, H=-44.56308037, I=92.82395629, J=298.4039262, K=-0.2016818832, L=-7.763644061, M=292.092188, N=6.778057533, O=106.5276532, P=85.98581096
[189] A="Scenario 4: Distributions would go unfunded"
    B  =sumif(C189:X189,"<>#DIV/0!")   <- as written in B189  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4943.24942
    C:P  =C$8*C$90-C184   <- as written in C189  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=511.3364934, D=909.1205201, E=1751.850993, F=607.9229342, G=332.9352929, H=-44.56308037, I=92.82395629, J=298.4039262, K=-0.2016818832, L=-7.763644061, M=292.092188, N=6.778057533, O=106.5276532, P=85.98581096
[190] A="Overall"
    B  =sum(C190:P190)   <- as written in B190  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4026.173779
    C:P  =SUMPRODUCT(C187:C189,C122:C124)   <- as written in C190  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=425.8246004, D=732.5236327, E=1410.892427, F=498.2246253, G=270.5502615, H=-26.37071688, I=75.15535394, J=241.41684, K=0.123576386, L=-5.139687887, M=240.4865141, N=6.373076592, O=85.79443097, P=70.31884538
[193] A="Results after leverage / funging"
[195] A="Total units of value generated, after accounting for leverage and funging"
    B:P  =B190   <- as written in B195  fmt #,##0
        values: B=4026.173779, C=425.8246004, D=732.5236327, E=1410.892427, F=498.2246253, G=270.5502615, H=-26.37071688, I=75.15535394, J=241.41684, K=0.123576386, L=-5.139687887, M=240.4865141, N=6.373076592, O=85.79443097, P=70.31884538
[196] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:P  =B195/B106   <- as written in B196  fmt 0.000
        values: B=0.04026173779, C=0.01818999449, D=0.1003016124, E=0.1072965407, F=0.03000102376, G=0.04608354367, H=-0.002033960652, I=0.0600229214, J=0.06414683803, K=0.0003104319666, L=-0.003434091452, M=0.02526528293, N=0.004798374392, O=0.1072965407, P=0.03289131693
[198] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:P  =B196/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B198  fmt #,##0.0
        values: B=12.00218526, C=5.422510195, D=29.90031228, E=31.98552844, F=8.943425315, G=13.7376889, H=-0.606331815, I=17.89307322, J=19.12242928, K=0.0925410123, L=-1.023716413, M=7.531682011, N=1.43041462, O=31.98552844, P=9.805033283
[199] A="% change in cost-effectiveness from leverage and funging"
    B:P  =iferror((B198-B93)/B93,"N/A")   <- as written in B199  fmt 0%
        values: B=0.862888557, C=0.6681768652, D=0.9767090548, E=0.9820031071, F=0.8035528331, G=0.8858053896, H=-2.862292247, I=0.9238148803, J=0.9320916334, K=-0.860767625, L=-9.317243408, M=0.7622689766, N=0.08881133065, O=0.9820031071, P=0.8235804775
```
