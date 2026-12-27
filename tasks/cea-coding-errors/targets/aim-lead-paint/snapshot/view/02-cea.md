# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs" | B="Expected" | C="Minimum" | D="Maximum" | E="Randomized" | F="Description"
[2] A="Fixed charity costs" | F="Fixed costs of starting the charity"
    B:D  entered values: B=100000, C=50000, D=150000  fmt "$"#,##0
    E  =NORMINV(rand(), $B2, (($D2-$C2)/(1.96*2)))   <- as written in E2  fmt "$"#,##0
        values: E=116284.7308
[3] A="Ongoing charity costs" | F="Costs based roughly on three staff members. After conversation with IPEN and GiveWell's conversation notes with IPEN, it could likely be run on a lower budget, but we've assumed higher amount to be consistent with our other reports."
    B:D  entered values: B=150000, C=100000, D=400000  fmt "$"#,##0
    E  =NORMINV(rand(), $B3, (($D3-$C3)/(1.96*2)))   <- as written in E3  fmt "$"#,##0
        values: E=262798.3667
[4] A="Reduced ongoing charity costs" | F="Reduced costs at 50% of the normal ongoing costs, roughly aligned with point at which policy is introduced"
    B  =B3*0.5   <- as written in B4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=75000
    C:D  entered values: C=50000, D=100000  fmt "$"#,##0
    E  =NORMINV(rand(), $B4, (($D4-$C4)/(1.96*2)))   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=51563.62343
[5] A="Charity years operating" | F="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B:D  entered values: B=10, C=5, D=15
    E  =NORMINV(rand(), $B5, (($D5-$C5)/(1.96*2)))   <- as written in E5  fmt #,##0
        values: E=7.704201887
[6] A="Stopping point if charity is unsuccessful" | F="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B:D  entered values: B=5, C=3, D=7
    E  =NORMINV(rand(), $B6, (($D6-$C6)/(1.96*2)))   <- as written in E6  fmt #,##0
        values: E=5.565220685
[7] A="Per capita ongoing cost of regulation" | F="No information on costs found, so assumed it's the same as the cost of WHO's best buys - https://www.ncbi.nlm.nih.gov/pubmed/30079865"
    B:D  entered values: B=0.1, C=0.05, D=0.15  fmt "$"#,##0.00
    E  =NORMINV(rand(), $B7, (($D7-$C7)/(1.96*2)))   <- as written in E7  fmt "$"#,##0.00
        values: E=0.1289436177
[8] A="Ongoing cost of regulation" | F="Cost of regulation per person * number of people"
    B,E  =B7*B20   <- as written in B8  fmt "$"#,##0
        values: B=2343478.261, E=3155330.953
[9] A="Discount to government costs" | F="Government expenditure is expected to have less counterfactual impact than philanthropic expenditure. We discount government costs at 50% in line with GiveWell's model on pesticides regulation: https://docs.google.com/spreadsheets/d/1bVbJGuzpSldE2RaPH_XieXjnIunXlwkzJ5Q9Ec8GMp4/edit#gid=2093722027"
    B  =0.5   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.5
    C:D  entered values: C=0.25, D=0.75  fmt 0.00%
    E  =NORMINV(rand(), $B9, (($D9-$C9)/(1.96*2)))   <- as written in E9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.5000464521
[10] A="Time taken to introduce regulation" | F="Assume this will take 5 years; see main report for full explanation"
    B:D  entered values: B=5, C=3, D=7
    E  =NORMINV(rand(), $B10, (($D10-$C10)/(1.96*2)))   <- as written in E10  fmt #,##0
        values: E=3.646537852
[11] A="Year at which regulation costs begin" | F="Assume regulatory costs will start halfway between the time the charity starts and the time the regulation is eventually introduced"
    B,E  =round(B10*0.5, 0)   <- as written in B11  fmt #,##0
        values: B=3, E=2
[12] A="Discount rate" | F="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0.00%
    C  =B12-0.02   <- as written in C12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.02
    D  =B12+0.02   <- as written in D12  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.06
    E  =NORMINV(rand(), $B12, (($D12-$C12)/(1.96*2)))   <- as written in E12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.03871814596
[13] A="Years policy brought forward" | F="The number of years we expect the policy to be brought forward (it will be introduced at some point later anyway)"
    B:D  entered values: B=8, C=4, D=12
    E  =NORMINV(rand(), $B13, (($D13-$C13)/(1.96*2)))   <- as written in E13  fmt #,##0
        values: E=6.906267135
[14] A="Time horizon" | F="Impacts assumed to continue for 20 years after regulation introduced"
    B  entered values: B=20
    C  =B14-5   <- as written in C14  (pattern 1 of 3 in this row)
        values: C=15
    D  =B14+5   <- as written in D14  (pattern 2 of 3 in this row)
        values: D=25
    E  =NORMINV(rand(), $B14, (($D14-$C14)/(1.96*2)))   <- as written in E14  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=17.01880761
[15] A="Counterfactual impact" | F="We assume 100% for this input, as we have made an adjustment for the counterfactual impact of the organization in the 'Years policy brought forward' input"
    B  entered values: B=1  fmt 0.00%
    E  =B15   <- as written in E15  fmt 0.00%
        values: E=1
[16] A="Proportion of lead exposure attributable to lead paint" | F="Not all lead exposure is due to lead paint; there are other sources. This paper assumes 70% - https://www.ecocenter.org/sites/default/files/Lead.Report.Designed.Final__0.pdf, https://pdfs.semanticscholar.org/b3cc/98eaaf2cbb604d38fb94b62f137fab3088ae.pdf. After conversations with experts about the proportion in low income countries, we assume 25%"
    B  entered values: B=0.25  fmt 0.00%
    C  =B16-0.1   <- as written in C16  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.15
    D  =B16+0.1   <- as written in D16  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.35
    E  =NORMINV(rand(), $B16, (($D16-$C16)/(1.96*2)))   <- as written in E16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.223602594
[17] A="Compliance to regulations" | F="From conversations with experts, compliance in India is 75-80%. Likely to be challenging in Africa, where testing facilities are less available."
    B:D  entered values: B=0.5, C=0.3, D=0.7  fmt 0.00%
    E  =NORMINV(rand(), $B17, (($D17-$C17)/(1.96*2)))   <- as written in E17  fmt 0.00%
        values: E=0.2896872469
[18] A="Probability of success" | F="The probability that regulation will be introduced. Probability assumed relatively high because of historic successes and support from IPEN. See main report for further discussion."
    B:D  entered values: B=0.2, C=0.1, D=0.3  fmt 0.00%
    E  =NORMINV(rand(), $B18, (($D18-$C18)/(1.96*2)))   <- as written in E18  fmt 0.00%
        values: E=0.1445742641
[19] A="Population in SSA" | F="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=ZG"
    B  entered values: B=1078000000  fmt #,##0
    C  =B19-(B19/10)   <- as written in C19  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=970200000
    D  =B19+(B19/10)   <- as written in D19  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=1185800000
    E  =NORMINV(rand(), $B19, (($D19-$C19)/(1.96*2)))   <- as written in E19  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=1125648763
[20] A="Population affected" | F="Population of country X - average in SSA"
    B,E  =B19/46   <- as written in B20  fmt #,##0
        values: B=23434782.61, E=24470625.29
[21] A="Population growth rate" | F="https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-ZF"
    B  entered values: B=0.0268  fmt 0.00%
    C  =B21-(B21/5)   <- as written in C21  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.02144
    D  =B21+(B21/5)   <- as written in D21  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.03216
    E  =NORMINV(rand(), $B21, (($D21-$C21)/(1.96*2)))   <- as written in E21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.03018835872
[22] A="Country income per capita ($)" | F="Per capita income country X - https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=ZG"
    B  entered values: B=3919  fmt #,##0
    C  =B22-(B22/10)   <- as written in C22  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=3527.1
    D  =B22+(B22/10)   <- as written in D22  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=4310.9
    E  =NORMINV(rand(), $B22, (($D22-$C22)/(1.96*2)))   <- as written in E22  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=4130.446758
[23] A="Country growth rate" | F="https://www.worldbank.org/en/region/afr/overview"
    B  entered values: B=0.026  fmt 0.00%
    C  =B23-(B23/5)   <- as written in C23  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.0208
    D  =B23+(B23/5)   <- as written in D23  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0312
    E  =NORMINV(rand(), $B23, (($D23-$C23)/(1.96*2)))   <- as written in E23  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.02989712831
[24] A="Years until benefits will be felt" | F="The benefits of lead paint regulation will take some time to be felt because lead exposure affects IQ in childhood, and the earnings impacts occur in adulthood. It will also take some time for existing lead in the environment to be removed and to pass the regulation."
    B:D  entered values: B=20, C=15, D=25
    E  =NORMINV(rand(), $B24, (($D24-$C24)/(1.96*2)))   <- as written in E24  fmt #,##0
        values: E=21.90550919
[25] A="Total annual DALYs due to lead exposure" | F="Total DALYs due to lead exposure in SSA - GBD 2017"
    B  =DALYs!I29   <- as written in B25  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1210995.367
    C  =B25-(B25/3)   <- as written in C25  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=807330.2446
    D  =B25+(B25/3)   <- as written in D25  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=1614660.489
    E  =NORMINV(rand(), $B25, (($D25-$C25)/(1.96*2)))   <- as written in E25  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=1094975.663
[26] A="Total annual DALYs due to lead exposure in country X" | F="Calculation - proportion in Country X"
    B,E  =B25*(B20/B19)   <- as written in B26  fmt #,##0
        values: B=26325.98624, E=23803.81876
[27] A="Annual earnings costs in Africa (2020 prices)" | F="$134.7bn from https://med.nyu.edu/departments-institutes/pediatrics/divisions/environmental-pediatrics/sites/default/files/pediatrics/worldmap/images/Attina-Trasande_EHP2013.pdf, uprated to 2020 prices using https://www.usinflationcalculator.com/. Quite wide uncertainty interval assumed for this, as it's based on one study with several assumptions."
    B  entered values: B=1.491635525e+11  fmt "$"#,##0
    C  =B27-(B27/2)   <- as written in C27  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=7.458177625e+10
    D  =B27+(B27/2)   <- as written in D27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=2.237453288e+11
    E  =NORMINV(rand(), $B27, (($D27-$C27)/(1.96*2)))   <- as written in E27  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=9.68227091e+10
[28] A="Annual earnings costs in SSA" | F="Minus 48.8bn from North Africa, in 2020 prices: https://med.nyu.edu/departments-institutes/pediatrics/divisions/environmental-pediatrics/sites/default/files/pediatrics/worldmap/images/Attina-Trasande_EHP2013.pdf"
    B  =B27-53300000000   <- as written in B28  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=9.58635525e+10
    C  =B28-(B28/2)   <- as written in C28  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=4.793177625e+10
    D  =B28+(B28/2)   <- as written in D28  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=1.437953288e+11
    E  =NORMINV(rand(), $B28, (($D28-$C28)/(1.96*2)))   <- as written in E28  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=1.114672115e+11
[29] A="Annual earnings cost in SSA (uplifted to year 2020 in line with growth)" | F="Annual earnings cost uplifted in line with growth and additional exposure through paint market to 2020"
    B,E  =B28*(1+B23+B33)^9   <- as written in B29  fmt "$"#,##0
        values: B=1.441239631e+11, E=1.932203152e+11
[30] A="Discount factor to IQ effect" | F="The paper assumes a 1 unit increase in IQ associated with a 2% increase in earnings. We assume a 1:1 relationship. See report for further discussion."
    B:D  entered values: B=0.5, C=0.35, D=0.65
    E  =NORMINV(rand(), $B30, (($D30-$C30)/(1.96*2)))   <- as written in E30  fmt #,##0.00
        values: E=0.4396258747
[31] A="Annual earnings costs in country X (2020 prices)" | F="Calculation - proportion in Country X"
    B  =B29*(B20/B19)*B30   <- as written in B31  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1566564817
    E  =E28*(E20/E19)   <- as written in E31  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=2423200251
[32] A="Other economic impacts" | F="Other economic impacts calculated as proportion of earnings impacts - see 'Other economic impacts' tab"
    B  =B31*'Other economic impacts'!B12   <- as written in B32  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=268087260.5
    C  =B32-(B32/2)   <- as written in C32  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=134043630.2
    D  =B32+(B32/2)   <- as written in D32  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=402130890.7
    E  =E31*'Other economic impacts'!B12   <- as written in E32  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=414683841.9
[33] A="Additional lead paint impact per year" | F="Additional exposure to lead through lead paint per year - see 'Paint market' tab"
    B  ='Paint market'!B20   <- as written in B33  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.02034728795
    C  =B33-0.015   <- as written in C33  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.005347287945
    D  =B33+0.015   <- as written in D33  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.03534728795
    E  =NORMINV(rand(), $B33, (($D33-$C33)/(1.96*2)))   <- as written in E33  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.03313177296
[34] A="Moral weight" | F="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B:D  entered values: B=2.8, C=1.8, D=3.8  fmt #,##0.0
    E  =NORMINV(rand(), $B34, (($D34-$C34)/(1.96*2)))   <- as written in E34  fmt #,##0.00
        values: E=1.760804484
[36] A="Calculations"
[37] A="Year"
    B  entered values: B=1
    C:BU  =if(B37+1<=round($E$14+$E$24,0), B37+1, "-")   <- as written in C37
        values: C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=-, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=#VALUE!, AV=#VALUE!, AW=#VALUE!, AX=#VALUE!, AY=#VALUE!, AZ=#VALUE!, BA=#VALUE!, BB=#VALUE!, BC=#VALUE!, BD=#VALUE!, BE=#VALUE!, BF=#VALUE!, BG=#VALUE!, BH=#VALUE!, BI=#VALUE!, BJ=#VALUE!, BK=#VALUE!, BL=#VALUE!, BM=#VALUE!, BN=#VALUE!, BO=#VALUE!, BP=#VALUE!, BQ=#VALUE!, BR=#VALUE!, BS=#VALUE!, BT=#VALUE!, BU=#VALUE!
[38] A="Charity cost" [note]
    B  =if(isnumber(B37), E2, 0)   <- as written in B38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=116284.7308
    C:BU  =if(isnumber(C37), if(C37<=round($E$10,0), $E$3, if(and(round(C37>=$E$6,0), round(C37<=$E$5,0)), $E$4*$E$15*$E$18, 0)))   <- as written in C38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=262798.3667, D=262798.3667, E=262798.3667, F=0, G=7454.772911, H=7454.772911, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[39] A="Government cost ($)" [note]
    B:BU  =if(isnumber(B37), if(and(B37>=round($E$11,0),B37<=round($E$13+$E$11,0)), $E$8*$E$9*$E$18*$E$15*(1+$E$21)^B37, 0))   <- as written in B39  fmt "$"#,##0
        values: B=0, C=242091.4961, D=249399.8411, E=256928.8129, F=264685.0721, G=272675.48, H=280907.1052, I=289387.2297, J=298123.3552, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[40] A="Health costs total due to lead paint with no policy (DALYs)" [note]
    B:BU  =if(isnumber(B37), ($E$26*$E$16)*((1+$E$33)^B37))   <- as written in B40  fmt #,##0
        values: B=5498.942653, C=5681.132372, D=5869.35836, E=6063.820609, F=6264.725736, G=6472.287207, H=6686.725557, I=6908.26863, J=7137.151818, K=7373.618311, L=7617.919359, M=7870.314534, N=8131.072008, O=8400.46884, P=8678.791266, Q=8966.335008, R=9263.405583, S=9570.318634, T=9887.400258, U=10214.98736, V=10553.428, W=10903.08178, X=11264.32021, Y=11637.52711, Z=12023.09902, AA=12421.4456, AB=12832.99012, AC=13258.16983, AD=13697.43651, AE=14151.25686, AF=14620.11309, AG=15104.50336, AH=15604.94234, AI=16121.96174, AJ=16656.11092, AK=17207.9574, AL=17778.08754, AM=18367.1071, AN=18975.64192, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[41] A="Health costs with policy in year 5 (DALYs)" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($E$10, 0), ($E$26*$E$16)*((1+$E$33)^B37), A41))   <- as written in B41  fmt #,##0
        values: B=5498.942653, C=5681.132372, D=5869.35836, E=6063.820609, F=6063.820609, G=6063.820609, H=6063.820609, I=6063.820609, J=6063.820609, K=6063.820609, L=6063.820609, M=6063.820609, N=6063.820609, O=6063.820609, P=6063.820609, Q=6063.820609, R=6063.820609, S=6063.820609, T=6063.820609, U=6063.820609, V=6063.820609, W=6063.820609, X=6063.820609, Y=6063.820609, Z=6063.820609, AA=6063.820609, AB=6063.820609, AC=6063.820609, AD=6063.820609, AE=6063.820609, AF=6063.820609, AG=6063.820609, AH=6063.820609, AI=6063.820609, AJ=6063.820609, AK=6063.820609, AL=6063.820609, AM=6063.820609, AN=6063.820609, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[42] A="Health costs with policy delayed by eight years (DALYs)" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($E$10+$E$13, 0), ($E$26*$E$16)*((1+$E$33)^B37), A42))   <- as written in B42  fmt #,##0
        values: B=5498.942653, C=5681.132372, D=5869.35836, E=6063.820609, F=6264.725736, G=6472.287207, H=6686.725557, I=6908.26863, J=7137.151818, K=7373.618311, L=7617.919359, M=7617.919359, N=7617.919359, O=7617.919359, P=7617.919359, Q=7617.919359, R=7617.919359, S=7617.919359, T=7617.919359, U=7617.919359, V=7617.919359, W=7617.919359, X=7617.919359, Y=7617.919359, Z=7617.919359, AA=7617.919359, AB=7617.919359, AC=7617.919359, AD=7617.919359, AE=7617.919359, AF=7617.919359, AG=7617.919359, AH=7617.919359, AI=7617.919359, AJ=7617.919359, AK=7617.919359, AL=7617.919359, AM=7617.919359, AN=7617.919359, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[43] A="Counterfactual health benefit vs policy delayed by eight years (DALYs)" [note]
    B:BU  =if(isnumber(B37), (B42-B41)*$E$15*$E$17*$E$18)   <- as written in B43  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=8.414172048, G=17.10712053, H=26.08808181, I=35.36659827, J=44.95252842, K=54.85605743, L=65.08770792, M=65.08770792, N=65.08770792, O=65.08770792, P=65.08770792, Q=65.08770792, R=65.08770792, S=65.08770792, T=65.08770792, U=65.08770792, V=65.08770792, W=65.08770792, X=65.08770792, Y=65.08770792, Z=65.08770792, AA=65.08770792, AB=65.08770792, AC=65.08770792, AD=65.08770792, AE=65.08770792, AF=65.08770792, AG=65.08770792, AH=65.08770792, AI=65.08770792, AJ=65.08770792, AK=65.08770792, AL=65.08770792, AM=65.08770792, AN=65.08770792, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[44] A="Counterfactual health benefit" [note]
    B:BU  =if(isnumber(B37), B43*$E$22*$E$34*(1+$E$23)^B37)   <- as written in B44  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=70906.94722, G=148473.232, H=233188.5609, I=325575.8858, J=426193.5894, K=535637.8117, L=654544.9268, M=674113.9405, N=694268.0115, O=715024.6313, P=736401.8144, Q=758418.114, R=781092.6376, S=804445.0644, T=828495.6617, U=853265.3028, V=878775.4851, W=905048.3485, X=932106.6951, Y=959974.0086, Z=988674.4747, AA=1018233.002, AB=1048675.245, AC=1080027.623, AD=1112317.348, AE=1145572.442, AF=1179821.769, AG=1215095.051, AH=1251422.904, AI=1288836.855, AJ=1327369.376, AK=1367053.909, AL=1407924.895, AM=1450017.806, AN=1493369.174, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[45] A="Economic cost total due to lead paint with no policy" [note]
    B:BU  =if(isnumber(B37), (($E$31+$E$32)*$E$15*$E$16*$E$17*$E$18)*((1+$E$33+$E$23)^B37))   <- as written in B45  fmt "$"#,##0
        values: B=28251201.97, C=30031844.19, D=31924718.33, E=33936898.25, F=36075903.66, G=38349728.23, H=40766869.47, I=43336360.46, J=46067803.64, K=48971406.69, L=52058020.65, M=55339180.49, N=58827148.23, O=62534958.75, P=66476468.49, Q=70666407.26, R=75120433.27, S=79855191.64, T=84888376.63, U=90238797.73, V=95926450.01, W=101972588.8, X=108399809, Y=115232129.8, Z=122495084.4, AA=130215815, AB=138423174.7, AC=147147835.3, AD=156422401.7, AE=166281533.8, AF=176762076.2, AG=187903195.6, AH=199746527.6, AI=212336331.8, AJ=225719657.4, AK=239946519.4, AL=255070084.9, AM=271146872.1, AN=288236961.6, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[46] A="Economic cost with policy in year 5" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($E$10, 0), (($E$31+$E$32)*$E$15*$E$16*$E$17*$E$18)*((1+$E$33+$E$23)^B37), A46*(1+$E$23)^(B37-A37)))   <- as written in B46  fmt "$"#,##0
        values: B=28251201.97, C=30031844.19, D=31924718.33, E=33936898.25, F=34951514.05, G=35996463.96, H=37072654.86, I=38181020.78, J=39322523.65, K=40498154.19, L=41708932.7, M=42955910.01, N=44240168.37, O=45562822.36, P=46925019.9, Q=48327943.24, R=49772809.96, S=51260874.05, T=52793426.98, U=54371798.84, V=55997359.48, W=57671519.73, X=59395732.55, Y=61171494.39, Z=63000346.4, AA=64883875.84, AB=66823717.41, AC=68821554.66, AD=70879121.51, AE=72998203.7, AF=75180640.36, AG=77428325.61, AH=79743210.2, AI=82127303.18, AJ=84582673.71, AK=87111452.75, AL=89715835.03, AM=92398080.87, AN=95160518.15, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[47] A="Economic cost with policy delayed by eight years" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($E$10+$E$13, 0), (($E$31+$E$32)*$E$15*$E$16*$E$17*$E$18)*((1+$E$33+$E$23)^B37), A47*(1+$E$23)^(B37-A37)))   <- as written in B47  fmt "$"#,##0
        values: B=28251201.97, C=30031844.19, D=31924718.33, E=33936898.25, F=36075903.66, G=38349728.23, H=40766869.47, I=43336360.46, J=46067803.64, K=48971406.69, L=52058020.65, M=53614405.97, N=55217322.74, O=56868162.13, P=58568356.87, Q=60319382.55, R=62122758.87, S=63980050.96, T=65892870.75, U=67862878.36, V=69891783.54, W=71981347.16, X=74133382.74, Y=76349757.99, Z=78632396.5, AA=80983279.35, AB=83404446.84, AC=85898000.29, AD=88466103.83, AE=91110986.29, AF=93834943.13, AG=96640338.47, AH=99529607.07, AI=102505256.5, AJ=105569869.3, AK=108726105.2, AL=111976703.6, AM=115324485.4, AN=118772356.4, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[48] A="Counterfactual benefit vs policy delayed by eight years" [note]
    B:BU  =if(isnumber(B37), B47-B46)   <- as written in B48  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=1124389.608, G=2353264.277, H=3694214.61, I=5155339.682, J=6745279.989, K=8473252.501, L=10349087.95, M=10658495.96, N=10977154.38, O=11305339.77, P=11643336.96, Q=11991439.3, R=12349948.9, S=12719176.91, T=13099443.77, U=13491079.52, V=13894424.06, W=14309827.44, X=14737650.19, Y=15178263.61, Z=15632050.1, AA=16099403.51, AB=16580729.44, AC=17076445.64, AD=17586982.32, AE=18112782.59, AF=18654302.77, AG=19212012.86, AH=19786396.87, AI=20377953.32, AJ=20987195.6, AK=21614652.48, AL=22260868.52, AM=22926404.56, AN=23611838.22, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[49] A="Total counterfactual health benefit" [note]
    B:BU  =if(isnumber(B37), if(B37>=$E$24, B44, 0))   <- as written in B49  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=905048.3485, X=932106.6951, Y=959974.0086, Z=988674.4747, AA=1018233.002, AB=1048675.245, AC=1080027.623, AD=1112317.348, AE=1145572.442, AF=1179821.769, AG=1215095.051, AH=1251422.904, AI=1288836.855, AJ=1327369.376, AK=1367053.909, AL=1407924.895, AM=1450017.806, AN=1493369.174, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[50] A="Total counterfactual economic benefit" [note]
    B:BU  =if(isnumber(B37), if(B37>=$E$24, B48, 0))   <- as written in B50  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=14309827.44, X=14737650.19, Y=15178263.61, Z=15632050.1, AA=16099403.51, AB=16580729.44, AC=17076445.64, AD=17586982.32, AE=18112782.59, AF=18654302.77, AG=19212012.86, AH=19786396.87, AI=20377953.32, AJ=20987195.6, AK=21614652.48, AL=22260868.52, AM=22926404.56, AN=23611838.22, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[52] A="Outputs" [note]
[53] A="Discounted health benefit"
    B  ='Uncertainty analysis'!B1003   <- as written in B53  fmt "$"#,##0
        values: B=19842704.25
[54] A="Discounted income benefit"
    B  ='Uncertainty analysis'!C1003   <- as written in B54  fmt "$"#,##0
        values: B=162584016.9
[55] A="Total discounted benefit"
    B  ='Uncertainty analysis'!D1003   <- as written in B55  fmt "$"#,##0
        values: B=182426721.2
[56] A="Discounted costs"
    B  ='Uncertainty analysis'!E1003   <- as written in B56  fmt "$"#,##0
        values: B=2597723.864
[57] A="Net benefit"
    B  =B55-B56   <- as written in B57  fmt "$"#,##0
        values: B=179828997.3
[58] A="Benefit-cost ratio"
    B  ='Uncertainty analysis'!F1003   <- as written in B58  fmt #,##0.0
        values: B=74.17064682
[59] A="Credible interval upper"
    B  ='Uncertainty analysis'!F1005   <- as written in B59  fmt #,##0.0
        values: B=194.813497
[60] A="Credible interval lower"
    B  ='Uncertainty analysis'!F1006   <- as written in B60  fmt #,##0.0
        values: B=11.99307324
[61] A="Cost per DALY equivalent" [note]
    B  =(B56/(B55/(B34*B22)))   <- as written in B61  fmt "$"#,##0
        values: B=156.2564043
```
