# END Fund

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Deworming - END Fund" | B="Ethiopia" | C="Angola" | D="DRC" | E="Rwanda" | F="Zimbabwe"
[5] A="Funding allocation"
[7] A="Percentage of total costs covered by The END Fund" [note]
    B:F  entered values: B=0.3329512957, C=0.3329512957, D=0.3329512957, E=0.3329512957, F=0.3329512957  fmt 0%
[8] A="Percentage of total costs covered by other philanthropic actors" [note]
    B:F  entered values: B=0.241700568, C=0.241700568, D=0.241700568, E=0.241700568, F=0.241700568  fmt 0%
[9] A="Percentage of total costs covered by domestic governments (financial costs)" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[10] A="Percentage of total costs covered by domestic governments (government in-kind costs)" [note]
    B:F  entered values: B=0.3, C=0.3, D=0.3, E=0.3, F=0.3  fmt 0%
[11] A="Percentage of total costs covered by drug donations" [note]
    B:F  entered values: B=0.1253481362, C=0.1253481362, D=0.1253481362, E=0.1253481362, F=0.1253481362  fmt 0%
[13] A="Number of children dewormed per year with hypothetical donation (The END Fund)"
[15] A="Donation to The END Fund (arbitrary size)" [note]
    B:F  entered values: B=100000, C=100000, D=100000, E=100000, F=100000  fmt "$"#,##0
[16] A="Total spending by all contributors" [note]
    B:F  =B15/B7   <- as written in B16  fmt "$"#,##0
        values: B=300344.2284, C=300344.2284, D=300344.2284, E=300344.2284, F=300344.2284
[17] A="Proportion of deworming going to children — END Fund" [note]
    B:F  ='Unlimit Health'!$B$17   <- as written in B17  fmt 0%
        values: B=0.7862707986, C=0.7862707986, D=0.7862707986, E=0.7862707986, F=0.7862707986
[18] A="Worm burden adjustment — END Fund" [note]
    B:F  entered values: B=0.02198631343, C=0.1975124799, D=0.07754617686, E=0.05730851612, F=0.1030039831  fmt 0.0%
[19] A="Adjusted long-term benefits per year of deworming per person treated in terms of ln(consumption)"
    B:F  ='Deworm the World'!$B$27   <- as written in B19  fmt #,##0.00
        values: B=0.2062707248, C=0.2062707248, D=0.2062707248, E=0.2062707248, F=0.2062707248
[20] A="Present value of lifetime benefits from a year of deworming — in terms of increases in ln(consumption) — END Fund"
    B:F  =B18*B17*B19   <- as written in B20  fmt #,##0.00000
        values: B=0.003565842494, C=0.03203349193, D=0.01257679936, E=0.009294561488, F=0.0167056647
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:F  =index('Moral weights and discount rate'!$A$1:$ZU$39,match($A21,'Moral weights and discount rate'!$A$1:$A$39,0),match('Moral weights and discount rate'!$A$17,'Moral weights and discount rate'!$A$1:$ZU$1,0))   <- as written in B21  fmt #,##0.00
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=1.442695041, F=1.442695041
[22] A="Units of value from each year of deworming — END Fund"
    B:F  =(B20*B21)   <- as written in B22  fmt #,##0.0000
        values: B=0.005144423283, C=0.04621455995, D=0.01814448607, E=0.01340921777, F=0.02410117962
[23] A="Cost per person dewormed (per year) — END Fund" [note]
    B:F  entered values: B=0.805121139, C=0.805121139, D=0.805121139, E=0.805121139, F=0.805121139  fmt "$"#,##0.00
[24] A="Total number of children dewormed (per year) — END Fund"
    B:F  =B16/B23   <- as written in B24  fmt #,##0
        values: B=373042.2837, C=373042.2837, D=373042.2837, E=373042.2837, F=373042.2837
[26] A="Initial results"
[28] A="Total units of value generated"
    B:F  =B22*B24   <- as written in B28  fmt #,##0
        values: B=1919.08741, C=17239.98499, D=6768.660521, E=5002.205218, F=8990.759086
[29] A="Units of value generated per dollar spent"
    B:F  =B28/B16   <- as written in B29  fmt #,##0.000
        values: B=0.006389626397, C=0.0574007534, D=0.02253634291, E=0.01665490709, F=0.02993484887
[31] A="Initial cost-effectiveness estimate in multiples of cash transfers"
    B:F  =B29/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B31  fmt #,##0.0
        values: B=1.904773215, C=17.11139444, D=6.718174063, E=4.964894495, F=8.923698317
[33] A="Intuition check"
[35] A="Aggregate adjustment to Miguel and Kremer development effect — END Fund"
    B:F  =product('Deworm the World'!$B$11:$B$12,B18)   <- as written in B35  fmt 0.00%
        values: B=0.002572398671, C=0.02310896014, D=0.009072902692, E=0.006705096386, F=0.01205146603
[37] A="Supplemental charity-level adjustments — END Fund" [note]
[39] A="Risk of wastage"
[40] A="Double treatment" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[41] A="Ineffective goods" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[42] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[43] A="Total adjustment for risk of wastage"
    B:F  =SUM(B40:B42)   <- as written in B43  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[45] A="Quality of monitoring and evaluation"
[46] A="Misappropriation without monitoring results" [note]
    B:F  entered values: B=0.07, C=0.07, D=0.07, E=0.07, F=0.07  fmt 0%
[47] A="False monitoring results" [note]
    B:F  entered values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1  fmt 0%
[48] A="Total adjustment for quality of monitoring and evaluation"
    B:F  =sum(B45:B47)   <- as written in B48  fmt 0%
        values: B=0.17, C=0.17, D=0.17, E=0.17, F=0.17
[50] A="Confidence in funds being used for intended purpose"
[51] A="Change of priorities" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[52] A="Non-funding bottlenecks" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[53] A="Within-org fungibility" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[54] A="Total adjustment for confidence in funds being used for intended purpose"
    B:F  =sum(B51:B53)   <- as written in B54  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[56] A="Total adjustment factor"
    B:F  =1-sum(B43,B48,B54)   <- as written in B56  fmt 0%
        values: B=0.83, C=0.83, D=0.83, E=0.83, F=0.83
[58] A="Results after supplemental charity-level adjustments"
[60] A="Total units of value generated"
    B:F  =B28*B56   <- as written in B60  fmt #,##0
        values: B=1592.84255, C=14309.18754, D=5617.988232, E=4151.830331, F=7462.330042
[61] A="Units of value per dollar spent"
    B:F  =B60/B16   <- as written in B61  fmt #,##0.000
        values: B=0.005303389909, C=0.04764262532, D=0.01870516461, E=0.01382357288, F=0.02484592457
[62] A="Cost-effectiveness in multiples of cash transfers, after supplemental charity-level adjustments"
    B:F  =B61/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B62  fmt #,##0.0
        values: B=1.580961768, C=14.20245738, D=5.576084472, E=4.120862431, F=7.406669603
[64] A="Supplemental intervention-level adjustments — Deworming" [note]
[65] A="Outcomes included in our core model (above)"
[66]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A66; the stored result is all the export keeps
        values: A=Developmental effects
[68] A="Supplemental intervention-level adjustments"
[69]
    A  =filter('Supplemental intervention-level'!C:C,'Supplemental intervention-level'!A:A="Deworming",'Supplemental intervention-level'!D:D="Not explicitly modeled")   <- Google-only formula recovered from the export wrapper, as in A69; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Direct health effects
    B:F  =iferror(if(isblank($A69),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A69)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B69  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.008, C=0.008, D=0.008, E=0.008, F=0.008
[70]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A70; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=HIV reduction
    B:F  =iferror(if(isblank($A70),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A70)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B70  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.06, C=0.06, D=0.06, E=0.06, F=0.06
[71]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A71; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Possible increases in diseases of afflue…
    B:F  =iferror(if(isblank($A71),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A71)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B71  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025
[72]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A72; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Averted mortality
    B:F  =iferror(if(isblank($A72),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A72)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B72  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.035, C=0.035, D=0.035, E=0.035, F=0.035
[73]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A73; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Short-term anemia effects
    B:F  =iferror(if(isblank($A73),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A73)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B73  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.09, C=0.09, D=0.09, E=0.09, F=0.09
[74]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A74; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Investment of income increases
    B:F  =iferror(if(isblank($A74),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A74)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B74  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.1, C=0.1, D=0.1, E=0.1, F=0.1
[75]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A75; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Non-income long-run benefits of dewormin…
    B:F  =iferror(if(isblank($A75),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A75)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B75  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.04, C=0.04, D=0.04, E=0.04, F=0.04
[76]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A76; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Other NTD prevention (relevant to Sights…
    B:F  =iferror(if(isblank($A76),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A76)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B76  (pattern 2 of 2 in this row)  fmt 0%
        values: B=0.14, C=0.14, D=0.14, E=0.14, F=0.14
[77]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A77; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Drug resistance
    B:F  =iferror(if(isblank($A77),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A77)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B77  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.04, C=-0.04, D=-0.04, E=-0.04, F=-0.04
[78]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A78; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Unprogrammed deworming
    B:F  =iferror(if(isblank($A78),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A78)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B78  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.14, C=-0.14, D=-0.14, E=-0.14, F=-0.14
[79]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A79; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=Marginal funding goes to lower priority …
    B:F  =iferror(if(isblank($A79),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A79)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B79  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.025, C=-0.025, D=-0.025, E=-0.025, F=-0.025
[80]
    A  ="COMPUTED_VALUE"   <- Google-only formula recovered from the export wrapper, as in A80; the stored result is all the export keeps  (pattern 1 of 2 in this row)
        values: A=General equilibrium effects
    B:F  =iferror(if(isblank($A80),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A80)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B80  (pattern 2 of 2 in this row)  fmt 0%
        values: B=-0.03, C=-0.03, D=-0.03, E=-0.03, F=-0.03
[81]
    B:F  =iferror(if(isblank($A81),"",index('Supplemental intervention-level'!$M:$M,match(1,('Supplemental intervention-level'!$C:$C=$A81)*('Supplemental intervention-level'!$A:$A="Deworming"),0))),"Not specified")   <- as written in B81  fmt 0%
        values: B=, C=, D=, E=, F=
[82] A="Total adjustment factor"
    B:F  =1+sum(B68:B81)   <- as written in B82  fmt 0%
        values: B=1.213, C=1.213, D=1.213, E=1.213, F=1.213
[84] A="Results after supplemental intervention-level adjustments"
[86] A="Total units of value generated"
    B:F  =B60*B82   <- as written in B86  fmt #,##0
        values: B=1932.118013, C=17357.04448, D=6814.619725, E=5036.170192, F=9051.80634
[87] A="Units of value per dollar spent"
    B:F  =B86/B16   <- as written in B87  fmt #,##0.000
        values: B=0.00643301196, C=0.05779050451, D=0.02268936468, E=0.01676799391, F=0.0301381065
[88] A="Cost-effectiveness in multiples of cash transfers, after supplemental intervention-level adjustments"
    B:F  =B87/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B88  fmt #,##0.0
        values: B=1.917706625, C=17.2275808, D=6.763790465, E=4.998606128, F=8.984290229
[90] A="Leverage/Funging adjustment" [note]
[92] A="Cost per treatment breakdown:" [note]
[93] A="The END Fund"
    B:F  =B7*B$23   <- as written in B93  fmt "$"#,##0.00
        values: B=0.2680661265, C=0.2680661265, D=0.2680661265, E=0.2680661265, F=0.2680661265
[94] A="Other philanthropic actors"
    B:F  =B8*B$23   <- as written in B94  fmt "$"#,##0.00
        values: B=0.1945982366, C=0.1945982366, D=0.1945982366, E=0.1945982366, F=0.1945982366
[95] A="Government financial costs"
    B:F  =B9*B$23   <- as written in B95  fmt "$"#,##0.00
        values: B=0, C=0, D=0, E=0, F=0
[96] A="Government in-kind costs"
    B:F  =B10*B$23   <- as written in B96  fmt "$"#,##0.00
        values: B=0.2415363417, C=0.2415363417, D=0.2415363417, E=0.2415363417, F=0.2415363417
[97] A="Donated drug costs"
    B:F  =B11*B$23   <- as written in B97  fmt "$"#,##0.00
        values: B=0.1009204342, C=0.1009204342, D=0.1009204342, E=0.1009204342, F=0.1009204342
[98] A="Total costs"
    B:F  =sum(B93:B97)   <- as written in B98  fmt "$"#,##0.00
        values: B=0.805121139, C=0.805121139, D=0.805121139, E=0.805121139, F=0.805121139
[99] A="CHECKSUM"
    B:F  =(B98-B23)/B98   <- as written in B99  fmt 0.00%
        values: B=0, C=0, D=0, E=0, F=0
[101] A="Total expenditure attributable to different actors:"
[102] A="The END Fund"
    B:F  =B15   <- as written in B102  fmt "$"#,##0
        values: B=100000, C=100000, D=100000, E=100000, F=100000
[103] A="Other philanthropic actors"
    B:F  =B8*B16   <- as written in B103  fmt "$"#,##0
        values: B=72593.3706, C=72593.3706, D=72593.3706, E=72593.3706, F=72593.3706
[104] A="Government financial costs"
    B:F  =(B95/B93)*B102   <- as written in B104  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0
[105] A="Government in-kind costs"
    B:F  =(B96/B93)*B102   <- as written in B105  fmt "$"#,##0
        values: B=90103.26851, C=90103.26851, D=90103.26851, E=90103.26851, F=90103.26851
[106] A="Donated drug costs"
    B:F  =(B97/B93)*B102   <- as written in B106  fmt "$"#,##0
        values: B=37647.58925, C=37647.58925, D=37647.58925, E=37647.58925, F=37647.58925
[107] A="Total expenditure"
    B:F  =sum(B102:B106)   <- as written in B107  fmt "$"#,##0
        values: B=300344.2284, C=300344.2284, D=300344.2284, E=300344.2284, F=300344.2284
[109] A="Upstream / downstream expenditure"
[110] A="Expenditure causally upstream of our donation" [note]
    B:F  =sum(B102:B104)   <- as written in B110  fmt "$"#,##0
        values: B=172593.3706, C=172593.3706, D=172593.3706, E=172593.3706, F=172593.3706
[111] A="Expenditure causally downstream of our donation" [note]
    B:F  =B105+B106   <- as written in B111  fmt "$"#,##0
        values: B=127750.8578, C=127750.8578, D=127750.8578, E=127750.8578, F=127750.8578
[113] A="Counterfactual value of spending from non-philanthropic actors (units of value per dollar)"
[114] A="Domestic government financial costs"
    B:F  ='Value of counterfactual spendin'!$B$41   <- as written in B114  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176
[115] A="Domestic government in-kind costs"
    B:F  ='Value of counterfactual spendin'!$B$41   <- as written in B115  fmt 0.000
        values: B=0.003578712176, C=0.003578712176, D=0.003578712176, E=0.003578712176, F=0.003578712176
[116] A="Donated drug costs"
    B:F  ='Value of counterfactual spendin'!$B$43   <- as written in B116  fmt 0.000
        values: B=0.00433715893, C=0.00433715893, D=0.00433715893, E=0.00433715893, F=0.00433715893
[118] A="Probability of scenarios in absence of philanthropic spending"
[119] A="Scenario 1: Government costs would replace philanthropic costs" [note]
    B:F  entered values: B=0.2, C=0.2, D=0.2, E=0.2, F=0.2  fmt 0%
[120] A="Scenario 3: Government financial costs would stay the same" [note]
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[121] A="Scenario 4: Distributions would go unfunded" [note]
    B:F  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8  fmt 0%
[123] A="What fraction of the program would still happen?"
[124] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =1   <- as written in B124  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1
[125] A="Scenario 3: Government financial costs would stay the same"
    B:F  =B104/B110   <- as written in B125  fmt 0%
        values: B=0, C=0, D=0, E=0, F=0
[126] A="Scenario 4: Distributions would go unfunded"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt 0%
[128] A="Expected change in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[129] A="Scenario 1: Government costs would replace philanthropic costs"
[130] A="Government financial"
    B:F  =sum(B102:B103)   <- as written in B130  fmt "$"#,##0
        values: B=172593.3706, C=172593.3706, D=172593.3706, E=172593.3706, F=172593.3706
[131] A="Government in-kind"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[132] A="Donated drugs"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[134] A="Scenario 3: Government financial costs would stay the same"
[135] A="Government financial"
    B:F  entered values: B=0, C=0, D=0, E=0, F=0  fmt "$"#,##0
[136] A="Government in-kind" [note]
    B:F  =(B105-B125*B105)*-1   <- as written in B136  fmt "$"#,##0
        values: B=-90103.26851, C=-90103.26851, D=-90103.26851, E=-90103.26851, F=-90103.26851
[137] A="Donated drugs" [note]
    B:F  =(B106-B106*B125)*-1   <- as written in B137  fmt "$"#,##0
        values: B=-37647.58925, C=-37647.58925, D=-37647.58925, E=-37647.58925, F=-37647.58925
[139] A="Scenario 4: Distributions would go unfunded"
[140] A="Government financial"
    B:F  =-B104   <- as written in B140  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0
[141] A="Government in-kind" [note]
    B:F  =-B105   <- as written in B141  fmt "$"#,##0
        values: B=-90103.26851, C=-90103.26851, D=-90103.26851, E=-90103.26851, F=-90103.26851
[142] A="Donated drugs" [note]
    B:F  =-B106   <- as written in B142  fmt "$"#,##0
        values: B=-37647.58925, C=-37647.58925, D=-37647.58925, E=-37647.58925, F=-37647.58925
[144] A="Units of value generated by changes in amount of funding spent on deworming by non-philanthropic actors in absence of philanthropic spending"
[145] A="Scenario 1: Government costs would replace philanthropic costs"
[146] A="Government financial"
    B  =B130*B$29   <- as written in B146  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1102.807157
    C:F  =C130*C29   <- as written in C146  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=9906.989504, D=3889.623383, E=2874.526552, F=5166.556466
[147] A="Government in-kind"
    B:F  =B131*B$29   <- as written in B147  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[148] A="Donated drugs"
    B:F  =B132*B$29   <- as written in B148  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[150] A="Scenario 3: Government financial costs would stay the same"
[151] A="Government financial"
    B:F  =B135*B$29   <- as written in B151  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[152] A="Government in-kind"
    B:F  =B136*B$29   <- as written in B152  fmt #,##0
        values: B=-575.7262229, C=-5171.995496, D=-2030.598156, E=-1500.661566, F=-2697.227726
[153] A="Donated drugs"
    B:F  =B137*B$29   <- as written in B153  fmt #,##0
        values: B=-240.55403, C=-2160.999986, D=-848.4389809, E=-627.0171011, F=-1126.974895
[155] A="Scenario 4: Distributions would go unfunded"
[156] A="Government financial"
    B:F  =B140*B$87   <- as written in B156  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[157] A="Government in-kind"
    B:F  =B141*B$87   <- as written in B157  fmt #,##0
        values: B=-579.635404, C=-5207.113345, D=-2044.385918, E=-1510.851058, F=-2715.541902
[158] A="Donated drugs"
    B:F  =B142*B$87   <- as written in B158  fmt #,##0
        values: B=-242.1873919, C=-2175.673176, D=-854.1998816, E=-631.2745472, F=-1134.627054
[161] A="Units of value generated by changes in amount of funding spent on counterfactual programs by non-philanthropic actors in absence of philanthropic spending"
[162] A="Scenario 1: Government costs would replace philanthropic costs"
[163] A="Government financial"
    B:F  =-B130*B114   <- as written in B163  fmt #,##0
        values: B=-617.6619968, C=-617.6619968, D=-617.6619968, E=-617.6619968, F=-617.6619968
[164] A="Government in-kind"
    B:F  =-B131*B115   <- as written in B164  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[165] A="Donated drugs"
    B:F  =-B132*B116   <- as written in B165  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[167] A="Scenario 3: Government financial costs would stay the same"
[168] A="Government financial"
    B:F  =-B135*B114   <- as written in B168  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[169] A="Government in-kind"
    B:F  =-B136*B115   <- as written in B169  fmt #,##0
        values: B=322.4536641, C=322.4536641, D=322.4536641, E=322.4536641, F=322.4536641
[170] A="Donated drugs"
    B:F  =-B137*B116   <- as written in B170  fmt #,##0
        values: B=163.2835779, C=163.2835779, D=163.2835779, E=163.2835779, F=163.2835779
[172] A="Scenario 4: Distributions would go unfunded"
[173] A="Government financial"
    B:F  =-B140*B114   <- as written in B173  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0
[174] A="Government in-kind"
    B:F  =-B141*B115   <- as written in B174  fmt #,##0
        values: B=322.4536641, C=322.4536641, D=322.4536641, E=322.4536641, F=322.4536641
[175] A="Donated drugs"
    B:F  =-B142*B116   <- as written in B175  fmt #,##0
        values: B=163.2835779, C=163.2835779, D=163.2835779, E=163.2835779, F=163.2835779
[178] A="Net units of value created by changes in spending by non-philanthropic actors in absence of philanthropic spending"
[179] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =sum(B146:B148,B163:B165)   <- as written in B179  fmt #,##0
        values: B=485.1451599, C=9289.327507, D=3271.961387, E=2256.864555, F=4548.894469
[180] A="Scenario 3: Government financial costs would stay the same"
    B:F  =sum(B151:B153,B168:B170)   <- as written in B180  fmt #,##0
        values: B=-330.543011, C=-6847.25824, D=-2393.299895, E=-1641.941425, F=-3338.465378
[181] A="Scenario 4: Distributions would go unfunded"
    B:F  =sum(B156:B158,B173:B175)   <- as written in B181  fmt #,##0
        values: B=-336.0855539, C=-6897.049279, D=-2412.848557, E=-1656.388363, F=-3364.431714
[183] A="Net units of value created by philanthropic spending"
[184] A="Scenario 1: Government costs would replace philanthropic costs"
    B:F  =sum(B$7:B$8)*B$86-B179   <- as written in B184  fmt #,##0
        values: B=625.1500574, C=684.9304556, D=644.0725396, E=637.1800321, F=652.7429152
[185] A="Scenario 2: Government financial costs would stay the same"
    B:F  =sum(B$7:B$8)*B$86-B180   <- as written in B185  fmt #,##0
        values: B=1440.838228, C=16821.5162, D=6309.333821, E=4535.986012, F=8540.102763
[186] A="Scenario 4: Distributions would go unfunded"
    B:F  =sum(B$7:B$8)*B$86-B181   <- as written in B186  fmt #,##0
        values: B=1446.380771, C=16871.30724, D=6328.882484, E=4550.43295, F=8566.069098
[187] A="Overall"
    B:F  =SUMPRODUCT(B184:B186,B119:B121)   <- as written in B187  fmt #,##0
        values: B=1282.134628, C=13634.03188, D=5191.920495, E=3767.782366, F=6983.403862
[189] A="Results after leverage / funging"
[190] A="Total units of value generated, after accounting for leverage and funging"
    B:F  =B187   <- as written in B190  fmt #,##0
        values: B=1282.134628, C=13634.03188, D=5191.920495, E=3767.782366, F=6983.403862
[191] A="Units of value generated per philanthropic dollar spent, after accounting for leverage/funging"
    B:F  =B190/sum(B102:B103)   <- as written in B191  fmt #,##0.000
        values: B=0.007428643545, C=0.07899510762, D=0.03008180718, E=0.02183040028, F=0.04046159964
[193] A="Cost-effectiveness in multiples of cash transfers, after all adjustments" [note]
    B:F  =B191/index(GiveDirectly!$B:$B,match("Units of value generated per philanthropic dollar spent, after accounting for all adjustments",GiveDirectly!$A:$A,0))   <- as written in B193  fmt #,##0.0
        values: B=2.214508387, C=23.5487579, D=8.967507176, E=6.507729739, F=12.06176487
[194] A="% change in cost-effectiveness from leverage and funging"
    B:F  =(B193-B88)/B88   <- as written in B194  fmt 0%
        values: B=0.1547691177, C=0.366921924, D=0.3258109078, E=0.3019088867, F=0.3425395402
```
