# CEA with counterfactuals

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
[5] A="Proportion of costs from GW top charities" | C="Proportion of funds that are expected to come from GiveWell top charities (AMF) versus GiveDirectly equivalent charities"
    B  entered values: B=0.25  fmt 0.00%
[6] A="Counterfactual impact of GW top charities" | C="Estimated return on donating to AMF equivalent charities. GiveWell estimates that a $100k donation to AMF averts 27 under-5 lives and 16 over-5 lives, as well as economic benefits https://docs.google.com/spreadsheets/d/1zLmPuddUmKsy3v55AfG_e1Quk-ngDdNzW-FDx0T-Y94/edit#gid=1364064522; in its iron fortification model it assigns the value of averting a death of an under 5 at 47, an over 5 at 85, and …"
    B  =((27+16)*30*(B26*B38)*1.39*1.26*0.8)/100000   <- as written in B6  fmt "$"#,##0
        values: B=198.3345328
[7] A="Counterfactual impact of other charities" | C="Estimated return on donating to GiveDirectly equivalent charities. AMF is 17.3 times better than GiveDirectly according to GiveWell models."
    B  =B6/17.3   <- as written in B7  fmt "$"#,##0
        values: B=11.46442386
[8] A="Counterfactual impact of cofounder time (DALYs)" | C="Assumes cofounders would contribute the equivalent of a $25k each donation per year to GiveWell top charities"
    B  =50000*B6   <- as written in B8  fmt "$"#,##0
        values: B=9916726.64
[9] A="Charity years operating" | C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B  entered values: B=10
[10] A="Stopping point if charity is unsuccessful" | C="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B  entered values: B=5
[11] A="Per capita ongoing cost of regulation" | C="No information on costs found, so assumed it's the same as the cost of WHO's best buys - https://www.ncbi.nlm.nih.gov/pubmed/30079865"
    B  entered values: B=0.1  fmt "$"#,##0.00
[12] A="Ongoing cost of regulation" | C="Cost of regulation per person * number of people"
    B  =B11*B24   <- as written in B12  fmt "$"#,##0
        values: B=2343478.261
[13] A="Discount to government costs" | C="Government expenditure is expected to have less counterfactual impact than philanthropic expenditure. We discount government costs at 50% in line with GiveWell's model on pesticides regulation: https://docs.google.com/spreadsheets/d/1bVbJGuzpSldE2RaPH_XieXjnIunXlwkzJ5Q9Ec8GMp4/edit#gid=2093722027"
    B  =0.5   <- as written in B13  fmt 0.00%
        values: B=0.5
[14] A="Time taken to introduce regulation" | C="Assume this will take 5 years; see main report for full explanation"
    B  entered values: B=5
[15] A="Year at which regulation costs begin" | C="Assume regulatory costs will start halfway between the time the charity starts and the time the regulation is eventually introduced"
    B  =round(B14*0.5, 0)   <- as written in B15
        values: B=3
[16] A="Discount rate" | C="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0.00%
[17] A="Years policy brought forward" | C="The number of years we expect the policy to be brought forward (it will be introduced at some point later anyway)"
    B  entered values: B=8
[18] A="Time horizon" | C="Impacts assumed to continue for 20 years after regulation introduced"
    B  entered values: B=20
[19] A="Counterfactual impact" | C="We assume 100% for this input, as we have made an adjustment for the counterfactual impact of the organization in the 'Years policy brought forward' input"
    B  entered values: B=1  fmt 0.00%
[20] A="Proportion of lead exposure attributable to lead paint" | C="Not all lead exposure is due to lead paint; there are other sources. This paper assumes 70% - https://www.ecocenter.org/sites/default/files/Lead.Report.Designed.Final__0.pdf, https://pdfs.semanticscholar.org/b3cc/98eaaf2cbb604d38fb94b62f137fab3088ae.pdf. After conversations with experts about the proportion in low income countries, we assume 25%"
    B  entered values: B=0.25  fmt 0.00%
[21] A="Compliance to regulations" | C="From conversations with experts, compliance in India is 75-80%. Likely to be challenging in Africa, where testing facilities are less available."
    B  entered values: B=0.5  fmt 0.00%
[22] A="Probability of success" | C="The probability that regulation will be introduced. Probability assumed relatively high because of historic successes and support from IPEN. See main report for further discussion."
    B  entered values: B=0.2  fmt 0.00%
[23] A="Population in SSA" | C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=ZG"
    B  entered values: B=1078000000  fmt #,##0
[24] A="Population affected" | C="Population of country X - average in SSA"
    B  =B23/46   <- as written in B24  fmt #,##0
        values: B=23434782.61
[25] A="Population growth rate" | C="https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-ZF"
    B  entered values: B=0.0268  fmt 0.00%
[26] A="Country income per capita ($)" | C="Per capita income country X - https://data.worldbank.org/indicator/NY.GDP.PCAP.CD?locations=ZG"
    B  entered values: B=3919  fmt "$"#,##0
[27] A="Country growth rate" | C="https://www.worldbank.org/en/region/afr/overview"
    B  entered values: B=0.026  fmt 0.00%
[28] A="Years until benefits will be felt" | C="The benefits of lead paint regulation will take some time to be felt because lead exposure affects IQ in childhood, and the earnings impacts occur in adulthood. It will also take some time for existing lead in the environment to be removed and to pass the regulation."
    B  entered values: B=20
[29] A="Total annual DALYs due to lead exposure" | C="Total DALYs due to lead exposure in SSA - GBD 2017"
    B  =DALYs!I29   <- as written in B29  fmt #,##0
        values: B=1210995.367
[30] A="Total annual DALYs due to lead exposure in country X" | C="Calculation - proportion in Country X"
    B  =B29*(B24/B23)   <- as written in B30  fmt #,##0
        values: B=26325.98624
[31] A="Annual earnings costs in Africa (2020 prices)" | C="$134.7bn from https://med.nyu.edu/departments-institutes/pediatrics/divisions/environmental-pediatrics/sites/default/files/pediatrics/worldmap/images/Attina-Trasande_EHP2013.pdf, uprated to 2020 prices using https://www.usinflationcalculator.com/. Quite wide uncertainty interval assumed for this, as it's based on one study with several assumptions."
    B  entered values: B=1.491635525e+11  fmt "$"#,##0
[32] A="Annual earnings costs in SSA" | C="Minus 48.8bn from North Africa, in 2020 prices: https://med.nyu.edu/departments-institutes/pediatrics/divisions/environmental-pediatrics/sites/default/files/pediatrics/worldmap/images/Attina-Trasande_EHP2013.pdf"
    B  =B31-53300000000   <- as written in B32  fmt "$"#,##0
        values: B=9.58635525e+10
[33] A="Annual earnings cost in SSA (uplifted to year 2020 in line with growth)" | C="Annual earnings cost uplifted in line with growth and additional exposure through paint market to 2020"
    B  =B32*(1+B27+B37)^9   <- as written in B33  fmt "$"#,##0
        values: B=1.441239631e+11
[34] A="Discount rate to IQ effect" | C="The paper assumes a 1 unit increase in IQ associated with a 2% increase in earnings. We assume a 1:1 relationship. See report for further discussion."
    B  entered values: B=0.5
[35] A="Annual earnings costs in country X (2020 prices)" | C="Calculation - proportion in Country X"
    B  =B33*(B24/B23)*B34   <- as written in B35  fmt "$"#,##0
        values: B=1566564817
[36] A="Other economic impacts" | C="Other economic impacts calculated as proportion of earnings impacts - see 'Other economic impacts' tab"
    B  =B35*'Other economic impacts'!B12   <- as written in B36  fmt "$"#,##0
        values: B=268087260.5
[37] A="Paint market growth rate" | C="Additional exposure to lead through lead paint per year - see 'Paint market' tab"
    B  ='Paint market'!B20   <- as written in B37  fmt 0.00%
        values: B=0.02034728795
[38] A="Moral weight" | C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8  fmt #,##0.0
[40] A="Calculations"
[41] A="Year"
    B  entered values: B=1
    C:BN  =if(B41+1<$B$18+$B$28, B41+1, "-")   <- as written in C41
        values: C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=-, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=#VALUE!, AV=#VALUE!, AW=#VALUE!, AX=#VALUE!, AY=#VALUE!, AZ=#VALUE!, BA=#VALUE!, BB=#VALUE!, BC=#VALUE!, BD=#VALUE!, BE=#VALUE!, BF=#VALUE!, BG=#VALUE!, BH=#VALUE!, BI=#VALUE!, BJ=#VALUE!, BK=#VALUE!, BL=#VALUE!, BM=#VALUE!, BN=#VALUE!
[42] A="Charity cost" [note]
    B  =if(isnumber(B41), B2, 0)   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:BN  =if(isnumber(C41), if(C41<=round($B$14,0), $B$3, if(and(round(C41>=$B$10,0), round(C41<=$B$9,0)), $B$4*$B$19*$B$22, 0)))   <- as written in C42  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=150000, D=150000, E=150000, F=150000, G=15000, H=15000, I=15000, J=15000, K=15000, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[43] A="Government cost" [note]
    B:BN  =if(isnumber(B41), if(and(B41>=round($B$15,0),B41<=round($B$15+$B$17,0)), $B$12*$B$13*$B$22*$B$19*(1+$B$25)^B41, 0))   <- as written in B43  fmt "$"#,##0
        values: B=0, C=0, D=253698.8562, E=260497.9855, F=267479.3315, G=274647.7776, H=282008.3381, I=289566.1615, J=297326.5346, K=305294.8858, L=313476.7887, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[44] A="Cofounder countefactual benefit" [note]
    B:BN  =if(isnumber(B41), if(B41<=round($B$10,0), $B$8*(1+$B$27)^B41, if(and(B41>$B$10, B41<=$B$9), $B$8*$B$19*$B$22*((1+$B$27)^B41), 0)))   <- as written in B44  fmt "$"#,##0
        values: B=10174561.53, C=10439100.13, D=10710516.74, E=10988990.17, F=11274703.92, G=2313569.243, H=2373722.044, I=2435438.817, J=2498760.226, K=2563727.992, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[45] A="Funding counterfactual benefit" [note]
    B  =(($B$2*$B$5*$B$6)+($B$2*(1-$B$5)*$B$7))*((1+$B$27)^B41)   <- as written in B45  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5969468.182
    C:BN  =if(isnumber(C41), if(C41<=round($B$10,0), (($B$3*$B$5*$B$6)+($B$3*(1-$B$5)*$B$7))*((1+$B$27)^C41), if(and(C41>$B$10, C41<=$B$9), (($B$4*$B$5*$B$6)+($B$4*(1-$B$5)*$B$7))*$B$19*$B$22*((1+$B$27)^C41), 0)))   <- as written in C45  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=9187011.532, D=9425873.832, E=9670946.552, F=9922391.162, G=1018037.333, H=1044506.304, I=1071663.468, J=1099526.718, K=1128114.413, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[46] A="Health costs total due to lead paint with no policy (DALYs)" [note]
    B:BN  =if(isnumber(B41), ($B$30*$B$20)*((1+$B$37)^B41))   <- as written in B46  fmt #,##0
        values: B=6715.412165, C=6852.05259, D=6991.473277, E=7133.730797, F=7278.882871, G=7426.988397, H=7578.107468, I=7732.301403, J=7889.632766, K=8050.165396, L=8213.964429, M=8381.096329, N=8551.628909, O=8725.631365, P=8903.174299, Q=9084.32975, R=9269.171223, S=9457.773719, T=9650.213764, U=9846.569442, V=10046.92043, W=10251.34801, X=10459.93514, Y=10672.76645, Z=10889.9283, AA=11111.50881, AB=11337.59788, AC=11568.28725, AD=11803.67052, AE=12043.8432, AF=12288.90275, AG=12538.94859, AH=12794.08219, AI=13054.40706, AJ=13320.02884, AK=13591.0553, AL=13867.59642, AM=14149.7644, AN=14437.67373, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[47] A="Health costs with policy in year 5 (DALYs)" [note]
    B:BN  =if(isnumber(B41), if(B41<=round($B$14, 0), ($B$30*$B$20)*((1+$B$37)^B41), A47))   <- as written in B47  fmt #,##0
        values: B=6715.412165, C=6852.05259, D=6991.473277, E=7133.730797, F=7278.882871, G=7278.882871, H=7278.882871, I=7278.882871, J=7278.882871, K=7278.882871, L=7278.882871, M=7278.882871, N=7278.882871, O=7278.882871, P=7278.882871, Q=7278.882871, R=7278.882871, S=7278.882871, T=7278.882871, U=7278.882871, V=7278.882871, W=7278.882871, X=7278.882871, Y=7278.882871, Z=7278.882871, AA=7278.882871, AB=7278.882871, AC=7278.882871, AD=7278.882871, AE=7278.882871, AF=7278.882871, AG=7278.882871, AH=7278.882871, AI=7278.882871, AJ=7278.882871, AK=7278.882871, AL=7278.882871, AM=7278.882871, AN=7278.882871, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[48] A="Health costs with policy delayed by eight years (DALYs)" [note]
    B:BN  =if(isnumber(B41), if(B41<=round($B$14+$B$17, 0), ($B$30*$B$20)*((1+$B$37)^B41), A48))   <- as written in B48  fmt #,##0
        values: B=6715.412165, C=6852.05259, D=6991.473277, E=7133.730797, F=7278.882871, G=7426.988397, H=7578.107468, I=7732.301403, J=7889.632766, K=8050.165396, L=8213.964429, M=8381.096329, N=8551.628909, O=8551.628909, P=8551.628909, Q=8551.628909, R=8551.628909, S=8551.628909, T=8551.628909, U=8551.628909, V=8551.628909, W=8551.628909, X=8551.628909, Y=8551.628909, Z=8551.628909, AA=8551.628909, AB=8551.628909, AC=8551.628909, AD=8551.628909, AE=8551.628909, AF=8551.628909, AG=8551.628909, AH=8551.628909, AI=8551.628909, AJ=8551.628909, AK=8551.628909, AL=8551.628909, AM=8551.628909, AN=8551.628909, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[49] A="Counterfactual health benefit vs policy delayed by eight years (DALYs)" [note]
    B:BN  =if(isnumber(B41), (B48-B47)*$B$19*$B$21*$B$22)   <- as written in B49  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=14.81055257, H=29.92245972, I=45.34185319, J=61.0749895, K=77.12825247, L=93.5081558, M=110.2213457, N=127.2746038, O=127.2746038, P=127.2746038, Q=127.2746038, R=127.2746038, S=127.2746038, T=127.2746038, U=127.2746038, V=127.2746038, W=127.2746038, X=127.2746038, Y=127.2746038, Z=127.2746038, AA=127.2746038, AB=127.2746038, AC=127.2746038, AD=127.2746038, AE=127.2746038, AF=127.2746038, AG=127.2746038, AH=127.2746038, AI=127.2746038, AJ=127.2746038, AK=127.2746038, AL=127.2746038, AM=127.2746038, AN=127.2746038, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[50] A="Counterfactual health benefit" [note]
    B:BN  =if(isnumber(B41), B49*$B$26*$B$38*(1+$B$27)^B41)   <- as written in B50  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=189578.3423, H=392972.4561, I=610958.1288, J=844350.8459, K=1094007.739, L=1360829.625, M=1645763.148, N=1949803.019, O=2000497.898, P=2052510.843, Q=2105876.125, R=2160628.904, S=2216805.256, T=2274442.193, U=2333577.69, V=2394250.71, W=2456501.228, X=2520370.26, Y=2585899.887, Z=2653133.284, AA=2722114.749, AB=2792889.733, AC=2865504.866, AD=2940007.992, AE=3016448.2, AF=3094875.853, AG=3175342.625, AH=3257901.534, AI=3342606.973, AJ=3429514.755, AK=3518682.138, AL=3610167.874, AM=3704032.239, AN=3800337.077, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[51] A="Economic cost total due to lead paint with no policy" [note]
    B:BN  =if(isnumber(B41),(($B$35+$B$36)*$B$21*$B$22*$B$19*$B$20)*((1+$B$37+$B$27)^B41))   <- as written in B51  fmt "$"#,##0
        values: B=47992080.63, C=50216383.41, D=52543776.59, E=54979038.14, F=57527167.45, G=60193395.64, H=62983196.28, I=65902296.62, J=68956689.33, K=72152644.87, L=75496724.28, M=78995792.7, N=82657033.45, O=86487962.78, P=90496445.29, Q=94690710.1, R=99079367.71, S=103671427.7, T=108476317.2, U=113503900.3, V=118764498.3, W=124268910.7, X=130028437.6, Y=136054903.1, Z=142360678.9, AA=148958710.2, AB=155862542.5, AC=163086348.6, AD=170644958.6, AE=178553889.6, AF=186829378.1, AG=195488413.1, AH=204548770.9, AI=214029051.7, AJ=223948717.7, AK=234328133.5, AL=245188606.9, AM=256552433.9, AN=268442943.4, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[52] A="Economic cost with policy in year 5" [note]
    B:BN  =if(isnumber(B41), if(B41<=round($B$14, 0), (($B$35+$B$36)*$B$20*$B$21*$B$19*$B$22)*((1+$B$37+$B$27)^B41), A52*(1+$B$27)^(B41-A41)))   <- as written in B52  fmt "$"#,##0
        values: B=47992080.63, C=50216383.41, D=52543776.59, E=54979038.14, F=57527167.45, G=59022873.8, H=60557468.52, I=62131962.7, J=63747393.73, K=65404825.97, L=67105351.44, M=68850090.58, N=70640192.94, O=72476837.95, P=74361235.74, Q=76294627.87, R=78278288.19, S=80313523.69, T=82401675.3, U=84544118.86, V=86742265.95, W=88997564.86, X=91311501.55, Y=93685600.59, Z=96121426.21, AA=98620583.29, AB=101184718.5, AC=103815521.1, AD=106514724.7, AE=109284107.5, AF=112125494.3, AG=115040757.2, AH=118031816.9, AI=121100644.1, AJ=124249260.8, AK=127479741.6, AL=130794214.9, AM=134194864.5, AN=137683931, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[53] A="Economic cost with policy delayed by eight years" [note]
    B:BN  =if(isnumber(B41), if(B41<=round($B$14+$B$17, 0), (($B$35+$B$36)*$B$20*$B$21*$B$19*$B$22)*((1+$B$37+$B$27)^B41), A53*(1+$B$27)^(B41-A41)))   <- as written in B53  fmt "$"#,##0
        values: B=47992080.63, C=50216383.41, D=52543776.59, E=54979038.14, F=57527167.45, G=60193395.64, H=62983196.28, I=65902296.62, J=68956689.33, K=72152644.87, L=75496724.28, M=78995792.7, N=82657033.45, O=84806116.32, P=87011075.34, Q=89273363.3, R=91594470.74, S=93975926.98, T=96419301.09, U=98926202.91, V=101498284.2, W=104137239.6, X=106844807.8, Y=109622772.8, Z=112472964.9, AA=115397262, AB=118397590.8, AC=121475928.2, AD=124634302.3, AE=127874794.2, AF=131199538.8, AG=134610726.8, AH=138110605.7, AI=141701481.5, AJ=145385720, AK=149165748.7, AL=153044058.2, AM=157023203.7, AN=161105807, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[54] A="Counterfactual benefit vs policy delayed by eight years" [note]
    B:BN  =if(isnumber(B41), B53-B52)   <- as written in B54  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=1170521.841, H=2425727.762, I=3770333.914, J=5209295.602, K=6747818.901, L=8391372.833, M=10145702.11, N=12016840.51, O=12329278.36, P=12649839.6, Q=12978735.43, R=13316182.55, S=13662403.3, T=14017625.78, U=14382084.05, V=14756018.24, W=15139674.71, X=15533306.26, Y=15937172.22, Z=16351538.7, AA=16776678.7, AB=17212872.35, AC=17660407.03, AD=18119577.61, AE=18590686.63, AF=19074044.48, AG=19569969.64, AH=20078788.85, AI=20600837.36, AJ=21136459.13, AK=21686007.07, AL=22249843.25, AM=22828339.18, AN=23421876, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[55] A="Total counterfactual health benefit" [note]
    B:BN  =if(isnumber(B41), if(B41>=$B$28, B50, 0))   <- as written in B55  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=2333577.69, V=2394250.71, W=2456501.228, X=2520370.26, Y=2585899.887, Z=2653133.284, AA=2722114.749, AB=2792889.733, AC=2865504.866, AD=2940007.992, AE=3016448.2, AF=3094875.853, AG=3175342.625, AH=3257901.534, AI=3342606.973, AJ=3429514.755, AK=3518682.138, AL=3610167.874, AM=3704032.239, AN=3800337.077, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[56] A="Total counterfactual economic benefit" [note]
    B:BN  =if(isnumber(B41), if(B41>=$B$28, B54, 0))   <- as written in B56  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=14382084.05, V=14756018.24, W=15139674.71, X=15533306.26, Y=15937172.22, Z=16351538.7, AA=16776678.7, AB=17212872.35, AC=17660407.03, AD=18119577.61, AE=18590686.63, AF=19074044.48, AG=19569969.64, AH=20078788.85, AI=20600837.36, AJ=21136459.13, AK=21686007.07, AL=22249843.25, AM=22828339.18, AN=23421876, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[58] A="Outputs"
[59] A="Discounted health benefit"
    B  =npv($B$16, $55:$55)   <- as written in B59  fmt "$"#,##0
        values: B=18784259.62
[60] A="Discounted income benefit"
    B  =npv($B$16, $56:$56)   <- as written in B60  fmt "$"#,##0
        values: B=115769362.2
[61] A="Discounted counterfactual disbenefits"
    B  =npv($B$16, 44:44)+npv($B$16, 45:45)   <- as written in B61  fmt "$"#,##0
        values: B=99467774.48
[62] A="Total discounted benefit"
    B  =B59+B60-B61   <- as written in B62  fmt "$"#,##0
        values: B=35085847.3
[63] A="Discounted costs"
    B  =npv($B$16, $42:$42)+npv($B$16, $43:$43)   <- as written in B63  fmt "$"#,##0
        values: B=2604360.126
[64] A="Net benefit"
    B  =B62-B63   <- as written in B64  fmt "$"#,##0
        values: B=32481487.17
[65] A="Benefit-cost ratio"
    B  =B62/B63   <- as written in B65  fmt #,##0.0
        values: B=13.47196455
[66] A="Cost per DALY equivalent" [note]
    B  =B63/(B62/(B38*B26))   <- as written in B66  fmt "$"#,##0
        values: B=814.5211455
```
