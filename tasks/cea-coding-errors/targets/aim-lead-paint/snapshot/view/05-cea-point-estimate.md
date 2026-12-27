# CEA point estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs" | B="Expected" | C="Description"
[2] A="Fixed charity costs" | C="Fixed costs of starting the charity"
    B  entered values: B=100000  fmt "$"#,##0
[3] A="Ongoing charity costs" | C="Costs based roughly on three staff members. After conversation with IPEN and GiveWell's conversation notes with IPEN, it could likely be run on a lower budget, but we've assumed higher amount to be consistent with our other reports."
    B  entered values: B=150000  fmt "$"#,##0
[4] A="Reduced ongoing charity costs" | C="Reduced costs at 50% of the normal ongoing costs, roughly aligned with point at which policy is introduced"
    B  =B3*0.5   <- as written in B4  fmt "$"#,##0
        values: B=75000
[5] A="Charity years operating" | C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B  entered values: B=10
[6] A="Stopping point if charity is unsuccessful" | C="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B  entered values: B=5
[7] A="Per capita ongoing cost of regulation" | C="No information on costs found, so assumed it's the same as the cost of WHO's best buys - https://www.ncbi.nlm.nih.gov/pubmed/30079865"
    B  entered values: B=0.1  fmt "$"#,##0.00
[8] A="Ongoing cost of regulation" | C="Cost of regulation per person * number of people"
    B  =B7*B20   <- as written in B8  fmt "$"#,##0
        values: B=2343478.261
[9] A="Discount to government costs" | C="Government expenditure is expected to have less counterfactual impact than philanthropic expenditure. We discount government costs at 50% in line with GiveWell's model on pesticides regulation: https://docs.google.com/spreadsheets/d/1bVbJGuzpSldE2RaPH_XieXjnIunXlwkzJ5Q9Ec8GMp4/edit#gid=2093722027"
    B  =0.5   <- as written in B9  fmt 0.00%
        values: B=0.5
[10] A="Time taken to introduce regulation" | C="Assume this will take 5 years; see main report for full explanation"
    B  entered values: B=5
[11] A="Year at which regulation costs begin" | C="Assume regulatory costs will start halfway between the time the charity starts and the time the regulation is eventually introduced"
    B  =round(B10*0.5, 0)   <- as written in B11
        values: B=3
[12] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0.00%
[13] A="Years policy brought forward" | C="The number of years we expect the policy to be brought forward (it will be introduced at some point later anyway)"
    B  entered values: B=8
[14] A="Time horizon" | C="Impacts assumed to continue for 20 years after regulation introduced"
    B  entered values: B=20
[15] A="Counterfactual impact" | C="We assume 100% for this input, as we have made an adjustment for the counterfactual impact of the organization in the 'Years policy brought forward' input"
    B  entered values: B=1  fmt 0.00%
[16] A="Proportion of lead exposure attributable to lead paint" | C="Not all lead exposure is due to lead paint; there are other sources. This paper assumes 70% - https://www.ecocenter.org/sites/default/files/Lead.Report.Designed.Final__0.pdf, https://pdfs.semanticscholar.org/b3cc/98eaaf2cbb604d38fb94b62f137fab3088ae.pdf. After conversations with experts about the proportion in low income countries, we assume 25%"
    B  entered values: B=0.25  fmt 0.00%
[17] A="Compliance to regulations" | C="From conversations with experts, compliance in India is 75-80%. Likely to be challenging in Africa, where testing facilities are less available."
    B  entered values: B=0.5  fmt 0.00%
[18] A="Probability of success" | C="The probability that regulation will be introduced. Probability assumed relatively high because of historic successes and support from IPEN. See main report for further discussion."
    B  entered values: B=0.2  fmt 0.00%
[19] A="Population in SSA" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=ZG"
    B  entered values: B=1078000000  fmt #,##0
[20] A="Population affected" | C="Population of country X - average in SSA"
    B  =B19/46   <- as written in B20  fmt #,##0
        values: B=23434782.61
[21] A="Population growth rate" | C="https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-ZF"
    B  entered values: B=0.0268  fmt 0.00%
[22] A="Country income per capita" | C="Per capita income country X - https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=ZG"
    B  entered values: B=3919  fmt "$"#,##0
[23] A="Country growth rate" | C="https://www.worldbank.org/en/region/afr/overview"
    B  entered values: B=0.026  fmt 0.00%
[24] A="Years until benefits will be felt" | C="The benefits of lead paint regulation will take some time to be felt because lead exposure affects IQ in childhood, and the earnings impacts occur in adulthood. It will also take some time for existing lead in the environment to be removed and to pass the regulation."
    B  entered values: B=20
[25] A="Total annual DALYs due to lead exposure" | C="Total DALYs due to lead exposure in SSA - GBD 2017"
    B  =DALYs!I29   <- as written in B25  fmt #,##0
        values: B=1210995.367
[26] A="Total annual DALYs due to lead exposure in country X" | C="Calculation - proportion in Country X"
    B  =B25*(B20/B19)   <- as written in B26  fmt #,##0
        values: B=26325.98624
[27] A="Annual earnings costs in Africa (2020 prices)" | C="$134.7bn from https://med.nyu.edu/departments-institutes/pediatrics/divisions/environmental-pediatrics/sites/default/files/pediatrics/worldmap/images/Attina-Trasande_EHP2013.pdf, uprated to 2020 prices using https://www.usinflationcalculator.com/. Quite wide uncertainty interval assumed for this, as it's based on one study with several assumptions."
    B  entered values: B=1.491635525e+11  fmt "$"#,##0
[28] A="Annual earnings costs in SSA" | C="Minus 48.8bn from North Africa, in 2020 prices: https://med.nyu.edu/departments-institutes/pediatrics/divisions/environmental-pediatrics/sites/default/files/pediatrics/worldmap/images/Attina-Trasande_EHP2013.pdf"
    B  =B27-53300000000   <- as written in B28  fmt "$"#,##0
        values: B=9.58635525e+10
[29] A="Annual earnings cost in SSA (uplifted to year 2020 in line with growth)" | C="Annual earnings cost uplifted in line with growth and additional exposure through paint market to 2020"
    B  =B28*(1+B23+B33)^9   <- as written in B29  fmt "$"#,##0
        values: B=1.441239631e+11
[30] A="Discount factor to IQ effect" | C="The paper assumes a 1 unit increase in IQ associated with a 2% increase in earnings. We assume a 1:1 relationship. See report for further discussion."
    B  entered values: B=0.5
[31] A="Annual earnings costs in country X (2020 prices)" | C="Calculation - proportion in Country X"
    B  =B29*(B20/B19)*B30   <- as written in B31  fmt "$"#,##0
        values: B=1566564817
[32] A="Other economic impacts" | C="Other economic impacts calculated as proportion of earnings impacts - see 'Other economic impacts' tab"
    B  =B31*'Other economic impacts'!B12   <- as written in B32  fmt "$"#,##0
        values: B=268087260.5
[33] A="Additional lead paint impact per year" | C="Additional exposure to lead through lead paint per year - see 'Paint market' tab"
    B  ='Paint market'!B20   <- as written in B33  fmt 0.00%
        values: B=0.02034728795
[34] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.0
[36] A="Calculations"
[37] A="Year"
    B  entered values: B=1
    C:BU  =if(B37+1<=$B$14+$B$24, B37+1, "-")   <- as written in C37
        values: C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=-, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=#VALUE!, AV=#VALUE!, AW=#VALUE!, AX=#VALUE!, AY=#VALUE!, AZ=#VALUE!, BA=#VALUE!, BB=#VALUE!, BC=#VALUE!, BD=#VALUE!, BE=#VALUE!, BF=#VALUE!, BG=#VALUE!, BH=#VALUE!, BI=#VALUE!, BJ=#VALUE!, BK=#VALUE!, BL=#VALUE!, BM=#VALUE!, BN=#VALUE!, BO=#VALUE!, BP=#VALUE!, BQ=#VALUE!, BR=#VALUE!, BS=#VALUE!, BT=#VALUE!, BU=#VALUE!
[38] A="Charity cost" [note]
    B  =if(isnumber(B37), B2, 0)   <- as written in B38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:BU  =if(isnumber(C37), if(C37<=round($B$10,0), $B$3, if(and(round(C37>=$B$6,0), round(C37<=$B$5,0)), $B$4*$B$15*$B$18, 0)))   <- as written in C38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=150000, D=150000, E=150000, F=150000, G=15000, H=15000, I=15000, J=15000, K=15000, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[39] A="Government cost" [note]
    B:BU  =if(isnumber(B37), if(and(B37>=round($B$11,0),B37<=round($B$13+$B$11,0)), $B$8*$B$9*$B$18*$B$15*(1+$B$21)^B37, 0))   <- as written in B39  fmt "$"#,##0
        values: B=0, C=0, D=253698.8562, E=260497.9855, F=267479.3315, G=274647.7776, H=282008.3381, I=289566.1615, J=297326.5346, K=305294.8858, L=313476.7887, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[40] A="Health costs total due to lead paint with no policy (DALYs)" [note]
    B:BU  =if(isnumber(B37), ($B$26*$B$16*((1+$B$33)^B37)))   <- as written in B40  fmt #,##0
        values: B=6715.412165, C=6852.05259, D=6991.473277, E=7133.730797, F=7278.882871, G=7426.988397, H=7578.107468, I=7732.301403, J=7889.632766, K=8050.165396, L=8213.964429, M=8381.096329, N=8551.628909, O=8725.631365, P=8903.174299, Q=9084.32975, R=9269.171223, S=9457.773719, T=9650.213764, U=9846.569442, V=10046.92043, W=10251.34801, X=10459.93514, Y=10672.76645, Z=10889.9283, AA=11111.50881, AB=11337.59788, AC=11568.28725, AD=11803.67052, AE=12043.8432, AF=12288.90275, AG=12538.94859, AH=12794.08219, AI=13054.40706, AJ=13320.02884, AK=13591.0553, AL=13867.59642, AM=14149.7644, AN=14437.67373, AO=14731.44123, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[41] A="Health costs with policy in year 5 (DALYs)" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($B$10, 0), ($B$26*$B$16)*((1+$B$33)^B37), A41))   <- as written in B41  fmt #,##0
        values: B=6715.412165, C=6852.05259, D=6991.473277, E=7133.730797, F=7278.882871, G=7278.882871, H=7278.882871, I=7278.882871, J=7278.882871, K=7278.882871, L=7278.882871, M=7278.882871, N=7278.882871, O=7278.882871, P=7278.882871, Q=7278.882871, R=7278.882871, S=7278.882871, T=7278.882871, U=7278.882871, V=7278.882871, W=7278.882871, X=7278.882871, Y=7278.882871, Z=7278.882871, AA=7278.882871, AB=7278.882871, AC=7278.882871, AD=7278.882871, AE=7278.882871, AF=7278.882871, AG=7278.882871, AH=7278.882871, AI=7278.882871, AJ=7278.882871, AK=7278.882871, AL=7278.882871, AM=7278.882871, AN=7278.882871, AO=7278.882871, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[42] A="Health costs with policy delayed by eight years (DALYs)" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($B$10+$B$13, 0), ($B$26*$B$16)*((1+$B$33)^B37), A42))   <- as written in B42  fmt #,##0
        values: B=6715.412165, C=6852.05259, D=6991.473277, E=7133.730797, F=7278.882871, G=7426.988397, H=7578.107468, I=7732.301403, J=7889.632766, K=8050.165396, L=8213.964429, M=8381.096329, N=8551.628909, O=8551.628909, P=8551.628909, Q=8551.628909, R=8551.628909, S=8551.628909, T=8551.628909, U=8551.628909, V=8551.628909, W=8551.628909, X=8551.628909, Y=8551.628909, Z=8551.628909, AA=8551.628909, AB=8551.628909, AC=8551.628909, AD=8551.628909, AE=8551.628909, AF=8551.628909, AG=8551.628909, AH=8551.628909, AI=8551.628909, AJ=8551.628909, AK=8551.628909, AL=8551.628909, AM=8551.628909, AN=8551.628909, AO=8551.628909, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[43] A="Counterfactual health benefit vs policy delayed by eight years (DALYs)" [note]
    B:BU  =if(isnumber(B37), (B42-B41)*$B$15*$B$17*$B$18)   <- as written in B43  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=14.81055257, H=29.92245972, I=45.34185319, J=61.0749895, K=77.12825247, L=93.5081558, M=110.2213457, N=127.2746038, O=127.2746038, P=127.2746038, Q=127.2746038, R=127.2746038, S=127.2746038, T=127.2746038, U=127.2746038, V=127.2746038, W=127.2746038, X=127.2746038, Y=127.2746038, Z=127.2746038, AA=127.2746038, AB=127.2746038, AC=127.2746038, AD=127.2746038, AE=127.2746038, AF=127.2746038, AG=127.2746038, AH=127.2746038, AI=127.2746038, AJ=127.2746038, AK=127.2746038, AL=127.2746038, AM=127.2746038, AN=127.2746038, AO=127.2746038, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[44] A="Counterfactual health benefit" [note]
    B:BU  =if(isnumber(B37), B43*$B$22*$B$34*(1+$B$23)^B37)   <- as written in B44  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=189578.3423, H=392972.4561, I=610958.1288, J=844350.8459, K=1094007.739, L=1360829.625, M=1645763.148, N=1949803.019, O=2000497.898, P=2052510.843, Q=2105876.125, R=2160628.904, S=2216805.256, T=2274442.193, U=2333577.69, V=2394250.71, W=2456501.228, X=2520370.26, Y=2585899.887, Z=2653133.284, AA=2722114.749, AB=2792889.733, AC=2865504.866, AD=2940007.992, AE=3016448.2, AF=3094875.853, AG=3175342.625, AH=3257901.534, AI=3342606.973, AJ=3429514.755, AK=3518682.138, AL=3610167.874, AM=3704032.239, AN=3800337.077, AO=3899145.841, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[45] A="Economic cost total due to lead paint with no policy" [note]
    B:BU  =if(isnumber(B37),(($B$31+$B$32)*$B$16*$B$15)*((1+$B$33+$B$23)^B37))   <- as written in B45  fmt "$"#,##0
        values: B=479920806.3, C=502163834.1, D=525437765.9, E=549790381.4, F=575271674.5, G=601933956.4, H=629831962.8, I=659022966.2, J=689566893.3, K=721526448.7, L=754967242.8, M=789957927, N=826570334.5, O=864879627.8, P=904964452.9, Q=946907101, R=990793677.1, S=1036714277, T=1084763172, U=1135039003, V=1187644983, W=1242689107, X=1300284376, Y=1360549031, Z=1423606789, AA=1489587102, AB=1558625425, AC=1630863486, AD=1706449586, AE=1785538896, AF=1868293781, AG=1954884131, AH=2045487709, AI=2140290517, AJ=2239487177, AK=2343281335, AL=2451886069, AM=2565524339, AN=2684429434, AO=2808845458, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[46] A="Economic cost with policy in year 5" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($B$10, 0), (($B$31+$B$32)*$B$16*$B$15)*((1+$B$33+$B$23)^B37), A46*(1+$B$23)^(B37-A37)))   <- as written in B46  fmt "$"#,##0
        values: B=479920806.3, C=502163834.1, D=525437765.9, E=549790381.4, F=575271674.5, G=590228738, H=605574685.2, I=621319627, J=637473937.3, K=654048259.7, L=671053514.4, M=688500905.8, N=706401929.4, O=724768379.5, P=743612357.4, Q=762946278.7, R=782782881.9, S=803135236.9, T=824016753, U=845441188.6, V=867422659.5, W=889975648.6, X=913115015.5, Y=936856005.9, Z=961214262.1, AA=986205832.9, AB=1011847185, AC=1038155211, AD=1065147247, AE=1092841075, AF=1121254943, AG=1150407572, AH=1180318169, AI=1211006441, AJ=1242492608, AK=1274797416, AL=1307942149, AM=1341948645, AN=1376839310, AO=1412637132, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[47] A="Economic cost with policy delayed by eight years" [note]
    B:BU  =if(isnumber(B37), if(B37<=round($B$10+$B$13, 0), (($B$31+$B$32)*$B$16*$B$15)*((1+$B$33+$B$23)^B37), A47*(1+$B$23)^(B37-A37)))   <- as written in B47  fmt "$"#,##0
        values: B=479920806.3, C=502163834.1, D=525437765.9, E=549790381.4, F=575271674.5, G=601933956.4, H=629831962.8, I=659022966.2, J=689566893.3, K=721526448.7, L=754967242.8, M=789957927, N=826570334.5, O=848061163.2, P=870110753.4, Q=892733633, R=915944707.4, S=939759269.8, T=964193010.9, U=989262029.1, V=1014982842, W=1041372396, X=1068448078, Y=1096227728, Z=1124729649, AA=1153972620, AB=1183975908, AC=1214759282, AD=1246343023, AE=1278747942, AF=1311995388, AG=1346107268, AH=1381106057, AI=1417014815, AJ=1453857200, AK=1491657487, AL=1530440582, AM=1570232037, AN=1611058070, AO=1652945580, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[48] A="Counterfactual benefit vs policy delayed by eight years" [note]
    B:BU  =if(isnumber(B37), (B47-B46)*$B$17*$B$18)   <- as written in B48  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=1170521.841, H=2425727.762, I=3770333.914, J=5209295.602, K=6747818.901, L=8391372.833, M=10145702.11, N=12016840.51, O=12329278.36, P=12649839.6, Q=12978735.43, R=13316182.55, S=13662403.3, T=14017625.78, U=14382084.05, V=14756018.24, W=15139674.71, X=15533306.26, Y=15937172.22, Z=16351538.7, AA=16776678.7, AB=17212872.35, AC=17660407.03, AD=18119577.61, AE=18590686.63, AF=19074044.48, AG=19569969.64, AH=20078788.85, AI=20600837.36, AJ=21136459.13, AK=21686007.07, AL=22249843.25, AM=22828339.18, AN=23421876, AO=24030844.77, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[49] A="Total counterfactual health benefit" [note]
    B:BU  =if(isnumber(B37), if(B37>=$B$24, B44, 0))   <- as written in B49  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=2333577.69, V=2394250.71, W=2456501.228, X=2520370.26, Y=2585899.887, Z=2653133.284, AA=2722114.749, AB=2792889.733, AC=2865504.866, AD=2940007.992, AE=3016448.2, AF=3094875.853, AG=3175342.625, AH=3257901.534, AI=3342606.973, AJ=3429514.755, AK=3518682.138, AL=3610167.874, AM=3704032.239, AN=3800337.077, AO=3899145.841, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[50] A="Total counterfactual economic benefit" [note]
    B:BU  =if(isnumber(B37), if(B37>=$B$24, B48, 0))   <- as written in B50  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=14382084.05, V=14756018.24, W=15139674.71, X=15533306.26, Y=15937172.22, Z=16351538.7, AA=16776678.7, AB=17212872.35, AC=17660407.03, AD=18119577.61, AE=18590686.63, AF=19074044.48, AG=19569969.64, AH=20078788.85, AI=20600837.36, AJ=21136459.13, AK=21686007.07, AL=22249843.25, AM=22828339.18, AN=23421876, AO=24030844.77, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE, BO=FALSE, BP=FALSE, BQ=FALSE, BR=FALSE, BS=FALSE, BT=FALSE, BU=FALSE
[53] A="Outputs"
[54] A="Discounted health benefit"
    B  =npv($B$12, B49:BU49)   <- as written in B54  fmt "$"#,##0
        values: B=19596408.98
[55] A="Discounted income benefit"
    B  =npv($B$12, B50:BU50)   <- as written in B55  fmt "$"#,##0
        values: B=120774723.9
[56] A="Total discounted benefit"
    B  =B54+B55   <- as written in B56  fmt "$"#,##0
        values: B=140371132.8
[57] A="Discounted costs"
    B  =npv($B$12, $38:$38)+npv($B$12, $39:$39)   <- as written in B57  fmt "$"#,##0
        values: B=2604360.126
[58] A="Net benefit"
    B  =B56-B57   <- as written in B58  fmt "$"#,##0
        values: B=137766772.7
[59] A="Benefit-cost ratio"
    B  =B56/B57   <- as written in B59  fmt #,##0.0
        values: B=53.89851098
[60] A="Cost per DALY equivalent" [note]
    B  =B57/(B56/(B34*B22))   <- as written in B60  fmt "$"#,##0
        values: B=203.5900399
```
