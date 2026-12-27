# Model

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Best guess" | C="Notes"
[3] A="Unintended pregnancies averted"
[4] A="Unintended pregnancies averted per year of modern contraception" | C="See "Pregnancies averted" tab"
    B  ='Pregnancies averted'!B5   <- as written in B4  fmt 0.00
        values: B=0.3008880645
[5] A="Breakdown of unintended pregnancies:" | C="Source: Sedgh, Singh, and Hussain 2014, Pg 310, Table 4. Unintended pregnancies lead to the following outcomes in Africa: about 33% abortions, about 14% miscarriages, about 53% unplanned births (of which roughly 2/3rds are "mistimed" births and 1/3rd is an "unwanted" birth). We have not vetted the estimates of Sedgh, Singh, and Hussain 2014."
[6] A="% of unintended pregnancies that result in abortion" | C="Source: Bearak et al, 2020 estimates that 37% of unintended pregnancies in sub-Saharan Africa end in abortion"
    B  entered values: B=0.37  fmt 0%
[7] A="% of unintended pregnancies that result in miscarriage" | C="Source: Sedgh, Singh, and Hussain, 2014, “Miscarriages are estimated to equal approximately the sum of 20 percent of live births and 10 percent of induced abortions. The miscarriages that represent 10 percent of all abortions and 20 percent of unplanned births are classified as unintended pregnancies.”"
    B  entered values: B=0.14  fmt 0%
[8] A="% of unintended pregnancies that result in unwanted or mistimed birth" | C="Source: Sedgh, Singh, and Hussain, 2014. These rates of unintended pregnancies are based on “nationally representative Demographic and Health Surveys conducted among women in 64 countries by Macro International, Reproductive Health Surveys conducted in six countries by the Centers for Disease Control, and similar surveys conducted in Brazil and Mexico. Most of these surveys asked women about the i…"
    B  =1-B6-B7   <- as written in B8  fmt 0%
        values: B=0.49
[9] A="of those, % that are unwanted" | C="Source: Sedgh, Singh, and Hussain 2014, Pg 310, Table 4. Unintended pregnancies lead to the following outcomes in Africa: about 33% abortions, about 14% miscarriages, about 53% unplanned births (of which roughly 2/3rds are "mistimed" births and 1/3rd is an "unwanted" birth). We have not vetted the estimates of Sedgh, Singh, and Hussain 2014."
    B  =1/3   <- as written in B9  fmt 0%
        values: B=0.3333333333
[10] A="Number of abortions averted per year of modern contraception" | C="Calculation"
    B  =B6*B4   <- as written in B10  fmt #,##0.000
        values: B=0.1113285839
[11] A="Number of miscarriages averted per year of modern contraception" | C="Calculation"
    B  =B7*B4   <- as written in B11  fmt #,##0.000
        values: B=0.04212432903
[12] A="Number of mistimed births averted per year of modern contraception" | C="Calculation"
    B  =B4*B8*(1-B9)   <- as written in B12  fmt 0.000
        values: B=0.09829010107
[13] A="Number of unwanted births averted per year of modern contraception" | C="Calculation"
    B  =B4*B8*B9   <- as written in B13  fmt 0.000
        values: B=0.04914505053
[15] A="More resources for existing children due to fewer unwanted births"
[16] A="Number of unwanted births averted per year of modern contraception" | C="Calculation. See above"
    B  =B13   <- as written in B16  fmt 0.000
        values: B=0.04914505053
[17] A="Effect of averting an unwanted birth on years of schooling for existing children" | C="See 'Benefits for existing children' sheet for the derivation of this figure"
    B  ='Benefits for existing childrenf'!B7   <- as written in B17  fmt 0.00
        values: B=0.534
[18] A="Effect of years of schooling on income" | C="See "Income effects" sheet. We take a geometric mean of the estimate of returns to education for women and men."
    B  =GEOMEAN('Income effects'!B29,'Income effects'!B30)   <- as written in B18  fmt 0.0%
        values: B=0.04824031141
[19] A="Effect of averting an unwanted birth on income for existing children" | C="Calculation"
    B  =B17*B18   <- as written in B19  fmt 0.0%
        values: B=0.02576032629
[20] A="Duration of benefit" | C="GiveWell guesstimate. Our best guess is that individuals work for ~40 years"
    B  =40   <- as written in B20  fmt #,##0.00
        values: B=40
[21] A="Average number of years between intervention and the beginning of long-term benefits" | C="GiveWell guesstimate. Our best guess is that child begins working full-time around 13 years after averted birth on average. This is based on adding 5 to the 8 years estimate from the deworming CEA since children could be under 5 in this setting."
    B  entered values: B=13  fmt #,##0.00
[22] A="Discount rate" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=0.04  fmt #,##0.00
[23] A="Benefit on one year's income (discounted back because of delay between intervention and working for income)" | C="Calculation"
    B  =(B18*B17)/(1+B22)^B21   <- as written in B23  fmt #,##0.00
        values: B=0.01547098442
[24] A="Present value of income per affected child in terms of ln(consumption)" | C="Calculation"
    B  =pv(B22,B20,-B23,,1)   <- as written in B24  fmt #,##0.00
        values: B=0.3184622443
[25] A="Multiplier for resource sharing within households" | C="Source: Based on our Deworming CEA"
    B  entered values: B=2  fmt #,##0.00
[26] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | C="Source: GiveWell's moral weights and discount rate"
    B  =1/ln(2)   <- as written in B26  fmt #,##0.00
        values: B=1.442695041
[27] A="Total fertility rate in low-income countries" | C="Source: World Bank. ( 1 ) United Nations Population Division. World Population Prospects: 2022 Revision; ( 2 ) Statistical databases and publications from national statistical offices; ( 3 ) Eurostat: Demographic Statistics."
    B  entered values: B=4.550631304  fmt #,##0.00
[28] A="Annual under-20 mortality rate in low-income countries" | C="Source: IHME GBD 2021"
    B  =(1-(20*(499/100000)))   <- as written in B28  fmt #,##0.00
        values: B=0.9002
[29] A="Averted unwanted birth (lifetime)" | C="See "Pregnancies averted" sheet"
    B  ='Pregnancies averted'!C24   <- as written in B29  fmt #,##0.00
        values: B=0.7948483431
[30] A="Number of children surviving to adulthood (with contraception)" | C="Calculation. Estimate based on total fertility rate in low-income countries, subtracting averted unwanted births, and children who pass away before the age of 20 (using estimate of annual mortality rate under 20 in low SDI from IHME)"
    B  =(B27-'Pregnancies averted'!C24)*B28   <- as written in B30  fmt #,##0.00
        values: B=3.380955821
[31] A="Additional benefits for existing children" | C="GiveWell guesstimate. Intended to capture children having greater consumption due to more resources and the limited evidence of contraception resulting in better physical/cognitive development for children (Maggio, Karra, and Canning, 2023)"
    B  entered values: B=0.25  fmt 0%
[32] A="Units of value from more resources for existing children due to fewer unwanted births" | C="Calculation"
    B  =B16*B30*B24*B25*B26*(1+B31)   <- as written in B32  fmt 0.00
        values: B=0.1908498315
[34] A="Increases in household income through increased economic activity for women"
[35] A="Percentage annual increase in income per year of modern contraception" | C="See "Income effects" tab"
    B  ='Income effects'!B6   <- as written in B35  fmt 0.00%
        values: B=0.001677507064
[36] A="Share of household income from user of contraception" | C="GiveWell guesstimate. We assume there are two main income-earners per household and each account for roughly half of household income."
    B  entered values: B=0.5  fmt 0%
[37] A="Household size with contraception" | C="Calculation. Subtracting projected lifetime unintended pregnancies averted from counterfactual household size."
    B  ='Household size'!B20-'Pregnancies averted'!C24   <- as written in B37  fmt 0.0
        values: B=3.855151657
[38] A="Duration of benefits" | C="GiveWell guesstimate. We guess that the duration of benefits lasts 15 years. This estimate likely depends on the age profile of workers. Younger users who receive more education due to modern contraception might receive lifelong economic benefits. In contrast, older users may only receive temporary benefits because they have fewer years left in their career and are less likely to be making long-te…"
    B  entered values: B=15
[39] A="Units of value per increase in ln(consumption)" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=1.44
[40] A="Discount rate" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=0.04  fmt 0%
[41] A="Units of value from increases in income per year of modern contraception" | C="Calculation"
    B  =pv(B40,B38,-ln(1+B35)*B36*B37*B39)   <- as written in B41  fmt 0.00
        values: B=0.05172685967
[43] A="Reduction in maternal mortality due to fewer unwanted births, miscarriages, and abortions"
[44] A="Number of unwanted births averted per year of modern contraception" | C="Calculation. See above"
    B  =B13   <- as written in B44  fmt 0.000
        values: B=0.04914505053
[45] A="Number of abortions averted per year of modern contraception" | C="Calculation. See above"
    B  =B10   <- as written in B45  fmt #,##0.00
        values: B=0.1113285839
[46] A="Number of miscarriages averted per year of modern contraception" | C="Calculation. See above"
    B  =B11   <- as written in B46  fmt #,##0.000
        values: B=0.04212432903
[47] A="Maternal mortality ratio (Ratio of maternal deaths to live births)" | C="See 'Heterogeneity across locations' sheet. Source: IHME GBD 2021 and UN IGME 2022. Note that this is maternal deaths from "any cause related to or aggravated by pregnancy or its management (excluding accidental or incidental causes) during pregnancy and childbirth or within 42 days of termination of pregnancy". We cannot apply this directly to the number of live births averted because this ratio …"
    B  ='Heterogeneity across locations'!B5   <- as written in B47  fmt #,##0.0000
        values: B=0.00347745
[48] A="Maternal deaths per birth" | C="See "Maternal mortality calculations" sheet"
    B  ='Maternal mortality calculations'!B38   <- as written in B48  fmt #,##0.0000
        values: B=0.0030949305
[49] A="Maternal deaths per abortion" | C="See "Maternal mortality calculations" sheet"
    B  ='Maternal mortality calculations'!B28   <- as written in B49  fmt #,##0.0000
        values: B=0.001139507676
[50] A="Maternal deaths per miscarriage" | C="See "Maternal mortality calculations" sheet"
    B  ='Maternal mortality calculations'!B33   <- as written in B50  fmt 0.0000
        values: B=0.000704058291
[51] A="Maternal deaths averted per year of modern contraception" | C="Calculation"
    B  =B13*B48+B49*B10+B50*B11   <- as written in B51  fmt 0.0000
        values: B=0.0003086182748
[52] A="Units of value per maternal death averted" | C="Source: GiveWell's Facility-based MNH BOTEC"
    B  entered values: B=125
[53] A="Units of value from less maternal mortality due to fewer unwanted births and abortions per year of modern contraception" | C="Calculation"
    B  =B52*B51   <- as written in B53  fmt 0.00
        values: B=0.03857728435
[55] A="Reduction in maternal mortality due to fewer mistimed births"
[56] A="Number of mistimed births averted per year of modern contraception" | C="Calculation. See above"
    B  =B12   <- as written in B56  fmt #,##0.000
        values: B=0.09829010107
[57] A="Maternal deaths per birth" | C="See "Maternal mortality calculations" sheet"
    B  =B48   <- as written in B57  fmt #,##0.0000
        values: B=0.0030949305
[58] A="Reduction in maternal mortality due to improved birth timing" | C="See "Mortality benefits from improved spacing""
    B  ='Mortality benefits due to impro'!B43   <- as written in B58  fmt 0%
        values: B=0.2699351842
[59] A="Maternal deaths averted per year of modern contraception" | C="Calculation"
    B  =B58*B12*B57   <- as written in B59  fmt 0.00000
        values: B=8.21145615e-05
[60] A="Units of value per maternal death averted" | C="Source: GiveWell's Facility-based MNH BOTEC"
    B  entered values: B=125
[61] A="Units of value from less maternal mortality due to fewer mistimed births per year of modern contraception" | C="Calculation. Note: in general, we are not discounting for the time between a potential mistimed birth and the later intended birth. That's because we do not think it would make a large difference. We would only be discounting for temporal uncertainty (1.4% discount rate) and the gap between these potential births is likely <10 years."
    B  =B60*B59   <- as written in B61  fmt 0.00
        values: B=0.01026432019
[63] A="Reduction in maternal morbidity due to fewer unintended pregnancies"
[64] A="Units of value per DALY" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=2.3
[65] A="Number of unwanted births averted per year of modern contraception" | C="Calculation. See above."
    B  =B13   <- as written in B65  fmt 0.000
        values: B=0.04914505053
[66] A="DALY loss from unwanted births" | C="GiveWell guesstimate. We based this on our Maternal Health Initiatives CEA which estimated the DALYs lost based on the prevalence and duration of common health conditions brought about by pregnancy. Also evidence that maternal morbidity being associated with high fertility rates - bone density loss, tooth loss, etc. See Conde-Agudelo et al. 2006 and Conde-Agudelo et al. 2012."
    B  ='Maternal morbidity'!B10   <- as written in B66  fmt 0.00
        values: B=0.1055095911
[67] A="Units of value from lower maternal morbidity due to fewer unwanted pregnancies" | C="Calculation"
    B  =B66*B13*B64   <- as written in B67  fmt #,##0.00
        values: B=0.01192613062
[68] A="Number of mistimed births averted per year of modern contraception" | C="Calculation. See above."
    B  =B12   <- as written in B68  fmt #,##0.000
        values: B=0.09829010107
[69] A="DALY loss from mistimed births" | C="GiveWell guesstimate. We use short-spaced pregnacies as a proxy for benefits of better-timed births. Bauserman et al (2020) Table 4 shows that short-spaced pregnancies are associated with ~30% higher rates of adverse delivery outcomes. We adjust this estimate downward by 40% to account for confounding factors since Bauserman et al (2020) is observational and that not all mistimed pregnancies are s…"
    B  =B66*(0.3*0.6)   <- as written in B69  fmt #,##0.00
        values: B=0.01899172639
[70] A="Units of value from lower maternal morbidity due to fewer mistimed pregnancies" | C="Calculation"
    B  =B12*B69*B64   <- as written in B70  fmt 0.000
        values: B=0.004293407025
[71] A="Number of abortions averted per year of modern contraception" | C="Calculation. See above."
    B  =B10   <- as written in B71  fmt #,##0.00
        values: B=0.1113285839
[72] A="DALY loss per abortion" | C="Source: We adjust the value of .121 DALYs lost per abortion from Higashi et al. (2014) Table 1 downwards by 55% to avoid double-counting DALYs from maternal deaths based on the deaths and DALYs burdens reported in Table 2. In Table 2, they estimate 34 deaths due to abortion in LMICs and 2128 DALYs lost. Assuming each maternal death loses 35 DALYs, this implies that 45% of the burden of abortion is…"
    B  =0.121*0.45   <- as written in B72  fmt #,##0.00
        values: B=0.05445
[73] A="Units of value from lower maternal morbidity due to fewer abortions" | C="Calculation"
    B  =B10*B72*B64   <- as written in B73  fmt 0.00
        values: B=0.0139422352
[74] A="Number of miscarriages averted per year of modern contraception" | C="Calculation. See above."
    B  =B11   <- as written in B74  fmt #,##0.000
        values: B=0.04212432903
[75] A="DALY loss per miscarriage" | C="GiveWell guesstimate. We assume the burden of miscarriage (also known as ‘spontaneous abortion’) is low. For instance, a WHO paper reports that “Spontaneous abortions seldom have severe complications and are rarely fatal. No attempt has been made to quantify the burden of disability and deaths due to spontaneous abortion for the GBD 2000" (source). Any increase in risk of maternal mortality from m…"
    B  =B72*2/3   <- as written in B75  fmt #,##0.00
        values: B=0.0363
[76] A="Units of value from lower maternal morbidity due to fewer miscarriages" | C="Calculation"
    B  =B11*B75*B64   <- as written in B76  fmt 0.000
        values: B=0.003516960231
[77] A="Additional morbidity benefits" | C="GiveWell guesstimate. Includes severe maternal "near miss" mortalities and disability associated with being pregnant."
    B  entered values: B=0.3  fmt 0%
[78] A="Units of value from lower morbidity due to fewer unintended pregnancies per year of modern contraception" | C="Calculation"
    B  =(B73+B76+B70+B67)*(1+B77)   <- as written in B78  fmt 0.00
        values: B=0.043782353
[80] A="Reduction in child mortality due to fewer mistimed births"
[81] A="Number of mistimed births averted per year of modern contraception" | C="Calculation. See above."
    B  =B12   <- as written in B81  fmt 0.000
        values: B=0.09829010107
[82] A="Infant mortality rate" | C="See "Heterogeneity across locations" sheet. Source: IHME GBD 2021 and UN IGME 2022"
    B  ='Heterogeneity across locations'!B8   <- as written in B82  fmt 0.0%
        values: B=0.04714965242
[83] A="Reduction in infant mortality due to improved birth timing" | C="See "Mortality benefits from improved birth timing" sheet"
    B  ='Mortality benefits due to impro'!B14   <- as written in B83  fmt 0%
        values: B=0.1138664309
[84] A="Infant deaths averted due to fewer mistimed births" | C="Calculation"
    B  =B82*B83*B81   <- as written in B84  fmt #,##0.00000
        values: B=0.0005276962226
[85] A="Units of value per infant death" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=84  fmt 0
[86] A="Under-5 mortality rate" | C="See "Heterogeneity across locations" sheet. Source: IHME GBD 2021 and UN IGME 2022"
    B  ='Heterogeneity across locations'!B11   <- as written in B86  fmt 0.0%
        values: B=0.06930822761
[87] A="Reduction in under-5 mortality due to improved birth timing" | C="See "Mortality benefits from improved spacing" sheet"
    B  ='Mortality benefits due to impro'!B15   <- as written in B87  fmt 0%
        values: B=0.1128099174
[88] A="Under-5 deaths averted due to fewer mistimed births (excluding infant deaths)" | C="Calculation. Note that we subtract out the neonatal deaths from the under-5 deaths averted to avoid double-counting."
    B  =B87*B86*B81-B84   <- as written in B88  fmt #,##0.00000
        values: B=0.0002408002097
[89] A="Units of value per under-5 death" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=116  fmt #,##0
[90] A="Additional benefits from long-term income increases ("development effects")" | C="GiveWell guesstimate. We intended this to be consistent with long-term income increase benefits from our top charities. This is based on the .25 ratio of value from projected income effects to value of lives averted used in the vitamin A supplementation CEA."
    B  entered values: B=0.25  fmt 0%
[91] A="Units of value from fewer child deaths due to improved timing per year of modern contraception" | C="Calculation."
    B  =(1+B90)*(B84*B85+B88*B89)   <- as written in B91  fmt 0.00
        values: B=0.09032413378
[93] A="Reduction in child morbidity due to fewer mistimed births"
[94] A="Additional benefit from reduced child morbidity (as % of mortality effects)" | C="GiveWell guesstimate. We intended this to be consistent with development benefits from our top charities. Seasonal malaria chemoprevention applies a 9% adjustment for child morbidity, New Incentives applies a 6% adjustment, and Vitamin A supplementation applies a 6% adjustment for morbidity."
    B  entered values: B=0.07  fmt 0%
[95] A="Units of value from lower child morbidity due to fewer mistimed births per year of modern contraception" | C="Calculation"
    B  =B91*(B94)   <- as written in B95  fmt 0.000
        values: B=0.006322689365
[97] A="Reduction in healthcare spending due to improved woman and child health"
[98] A="Units of value from improved woman and child health" | C="Calculation"
    B  =sum(B53,B61,B78,B91,B95)   <- as written in B98  fmt #,##0.00
        values: B=0.1892707807
[99] A="Additional benefit from medical costs averted (as % of health effects)" | C="GiveWell guesstimate. We're setting this to be consistent with medical costs averted from our top charities (see our figure for seasonal malaria chemoprevention)."
    B  entered values: B=0.2  fmt 0%
[100] A="Units of value from medical costs averted per year of modern contraception" | C="Calculation"
    B  =B98*B99   <- as written in B100  fmt 0.00
        values: B=0.03785415614
[102] A="Improvements in subjective well-being not captured by improvements in health or economic outcomes"
[103] A="DALY improvement per year of modern contraception" | C="GiveWell guesstimate. This is a rough subjective guess. It is slighly higher than the average of the disability weights for moderate and mild anxiety from GBD 2021and equal to the average of the disability weights for moderate and mild anxiety from GBD 2019."
    B  =AVERAGE(0.05,0.15)   <- as written in B103  fmt 0.00
        values: B=0.1
[104] A="Units of value per DALY" | C="Source: GiveWell's moral weights and discount rate"
    B  entered values: B=2.3
[105] A="Units of value from improvements in subjective well-being not captured by improvements in health or economic outcomes per year of modern contraception" | C="Calculation"
    B  =B103*B104   <- as written in B105  fmt 0.00
        values: B=0.23
[106] A="Units of value per year of modern contraception" | C="Calculation"
    B  =sum(B32,B41,B53,B61, B78,B91,B95,B100, B105)   <- as written in B106  fmt 0.00
        values: B=0.699701628
[107] A="Units of value per unintended pregnancy averted" | C="Calculation"
    B  =B106/B4   <- as written in B107  fmt 0.0
        values: B=2.325454913
[110] A="Breakdown of units of value per benefit:" | B="Units of value" | C="%"
[111] A="Improved health for women and children"
    B  =sum(B53,B61,B78,B91,B95,B100)   <- as written in B111  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.2271249368
    C  =B111/$B$106   <- as written in C111  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3246025559
[112] A="Increased earnings for women"
    B  =B41   <- as written in B112  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.05172685967
    C  =B112/$B$106   <- as written in C112  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.0739270249
[113] A="Increased resources for existing children"
    B  =B32   <- as written in B113  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.1908498315
    C  =B113/$B$106   <- as written in C113  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2727588787
[114] A="Improved subjective well-being benefits for women"
    B  =B105   <- as written in B114  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.23
    C  =B114/$B$106   <- as written in C114  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3287115405
[115] A="Units of value per year of modern contraception"
    B:C  =SUM(B111:B114)   <- as written in B115  fmt 0.00
        values: B=0.699701628, C=1
[117] A="Cost-effectiveness of modern contraception (in terms of our benchmark)" | B="Units of value" | C="Source"
[118] A="Value generated per dollar donated, our benchmark" | C="GiveWell, Cost-effectiveness benchmark"
    B  entered values: B=0.00333  fmt 0.00000
[119] B="x benchmark"
[120] A="If 1 year of modern contraception costs $30" | C="Calculation"
    B  =B106/30/B118   <- as written in B120  fmt 0.0
        values: B=7.0040203
[121] A="If 1 year of modern contraception costs $60" | C="Calculation"
    B  =B106/60/B118   <- as written in B121  fmt 0.0
        values: B=3.50201015
[122] B="cost per year of modern contraception" | C="25th percentile" | D="75th percentile"
[123] A="If 10x our benchmark"
    B  =B106/(10*B118)   <- as written in B123  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=21.0120609
    C  =C137/(10*B118)   <- as written in C123  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=9.009009009
    D  =2/(10*B118)   <- as written in D123  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=60.06006006
[125] A="Uncertainty analysis" [note] | B="Best guess" | C="25th percentile" | D="75th percentile" | E="Notes"
[126] E="GiveWell guesstimate. The 25th percentile estimate is based on a scenario where many of the "adopters" of modern contraception were already using traditional methods/did not need modern contraception to avoid pregnancy. The 75th percentile estimate is based on a scenario where most of the women who adopt were previously sexually active and not using any method."
    A:B  =A4   <- as written in A126
        values: A=Unintended pregnancies averted per year …, B=0.3008880645
    C:D  entered values: C=0.2, D=0.4
[127] E="GiveWell guesstimate. Relatively wide confidence interval reflects that the evidence here is fairly weak (natural experiments of the effect of additional children in one's family on educational attainment)."
    A:B  =A19   <- as written in A127  (pattern 1 of 3 in this row)
        values: A=Effect of averting an unwanted birth on …, B=0.02576032629
    C  =B127-1.6%   <- as written in C127  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.009760326292
    D  =B127+1.6%   <- as written in D127  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.04176032629
[128] E="GiveWell guesstimate. Relatively wide confidence interval reflects that the evidence here is fairly weak (Mostly natural experiments of the effect of family planning programs on educational attainment)."
    A:B  =A35   <- as written in A128
        values: A=Percentage annual increase in income per…, B=0.001677507064
    C  entered values: C=0.0001  fmt 0.00%
    D  entered values: D=0.007  fmt 0.0%
[129] E="GiveWell guesstimate. We did not identify strong empirical evidence on this parameter so have a relatively wide confidence interval here."
    A:B  =A38   <- as written in A129
        values: A=Duration of benefits, B=15
    C:D  entered values: C=10, D=20
[130] E="GiveWell guesstimate. Relatively wide confidence interval reflects that the evidence here is fairly weak. We rely on observational estimates of the improvements in under-5 mortality due to improved birth spacing as a proxy for the child health benefits of having a well-timed vs. a mistimed birth."
    A:B  =A87   <- as written in A130  (pattern 1 of 3 in this row)
        values: A=Reduction in under-5 mortality due to im…, B=0.1128099174
    C  =B130-10%   <- as written in C130  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.01280991736
    D  =B130+10%   <- as written in D130  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.2128099174
[131] E="GiveWell guesstimate. Relatively wide confidence interval reflects that we do not have reliable empirical evidence on the effects on well-being independent of the health and economic benefits. 25th percentile represents mild anxiety and 75th percentile represents moderate anxiety."
    A:B  =A103   <- as written in A131
        values: A=DALY improvement per year of modern cont…, B=0.1
    C:D  entered values: C=0.05, D=0.15
[132] A="Breakdown of units of value per benefit:" | B="Units of value" | C="25th percentile" | D="75th percentile"
[133] A="Improved health for women and children" | E="GiveWell guesstimate"
    B  =B111   <- as written in B133  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.2271249368
    C  ='Uncertainty analysis'!J109-0.04   <- as written in C133  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.058274725
    D  ='Uncertainty analysis'!K109+0.04   <- as written in D133  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=0.3817914696
[134] A="Increased earnings for women" | E="GiveWell guesstimate"
    B  =B112   <- as written in B134  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.05172685967
    C  ='Uncertainty analysis'!F111   <- as written in C134  (pattern 2 of 3 in this row)  fmt 0.000
        values: C=0.003085986724
    D  ='Uncertainty analysis'!G111+0.02   <- as written in D134  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=0.235277277
[135] A="Increased resources for existing children" | E="GiveWell guesstimate"
    B  =B113   <- as written in B135  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.1908498315
    C  ='Uncertainty analysis'!D110-0.03   <- as written in C135  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.04231106497
    D  ='Uncertainty analysis'!E110+0.03   <- as written in D135  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=0.339388598
[136] A="Improved subjective well-being benefits for women" | E="GiveWell guesstimate"
    B  =B114   <- as written in B136  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=0.23
    C  ='Uncertainty analysis'!L112-0.04   <- as written in C136  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=0.075
    D  ='Uncertainty analysis'!M112+0.04   <- as written in D136  (pattern 3 of 3 in this row)  fmt 0.0
        values: D=0.385
[137] E="GiveWell guesstimate. This guesstimate is partially based on the "Uncertainty analysis" sheet. In that sheet, we show the effect of changing one of the parameters on the 25th or 75th percentile outcome and of changing all of the parameters which we investigated on the 25th or 75th percentile outcome. If the parameters were uncorrelated, changing one parameter to the 25th/75th percentile would roug…"
    A:B  =A106   <- as written in A137
        values: A=Units of value per year of modern contra…, B=0.699701628
    C:D  entered values: C=0.3, D=1.1  fmt 0.0
```
