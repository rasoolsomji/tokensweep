# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs" | B="Expected" | C="Minimum" | D="Maximum" | E="Randomized" | F="Description"
[2] A="Fixed charity costs" | F="Fixed costs of starting the charity. $100k set up costs assumed."
    B:D  entered values: B=100000, C=50000, D=150000  fmt "$"#,##0
    E  =NORMINV(rand(), $B2, (($D2-$C2)/(1.96*2)))   <- as written in E2  fmt "$"#,##0
        values: E=121254.8923
[3] A="Ongoing charity costs" | F="Costs roughly based on 4 staff members plus additional buffer."
    B  entered values: B=250000  fmt "$"#,##0
    C  =B3-150000   <- as written in C3  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=100000
    D  =B3+150000   <- as written in D3  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=400000
    E  =NORMINV(rand(), $B3, (($D3-$C3)/(1.96*2)))   <- as written in E3  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=290909.928
[4] A="Reduced ongoing charity costs" | F="Reduced costs at 50% of the normal ongoing costs, roughly aligned with point at which policy is introduced"
    B  =B3/2   <- as written in B4  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=125000
    C:D  entered values: C=75000, D=175000  fmt "$"#,##0
    E  =NORMINV(rand(), $B4, (($D4-$C4)/(1.96*2)))   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=137332.4428
[5] A="Charity years operating" | F="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    B  entered values: B=10
    C  =B5-5   <- as written in C5  (pattern 1 of 3 in this row)
        values: C=5
    D  =B5+5   <- as written in D5  (pattern 2 of 3 in this row)
        values: D=15
    E  =NORMINV(rand(), $B5, (($D5-$C5)/(1.96*2)))   <- as written in E5  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=10.74274582
[6] A="Stopping point if charity is unsuccessful" | F="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    B:D  entered values: B=5, C=3, D=7
    E  =NORMINV(rand(), $B6, (($D6-$C6)/(1.96*2)))   <- as written in E6  fmt #,##0
        values: E=4.349386046
[7] A="Per capita cost of regulation" | F="WHO best buys - https://www.ncbi.nlm.nih.gov/pubmed/30079865; https://www.who.int/nmh/publications/cost_of_inaction/en/"
    B  entered values: B=0.1  fmt "$"#,##0.00
    C  =B7-0.05   <- as written in C7  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: C=0.05
    D  =B7+0.05   <- as written in D7  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: D=0.15
    E  =NORMINV(rand(), $B7, (($D7-$C7)/(1.96*2)))   <- as written in E7  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.1414264111
[8] A="Ongoing cost of regulation" | F="Cost of regulation per person * number of people"
    B,E  =B7*B24   <- as written in B8  fmt "$"#,##0
        values: B=2343478.261, E=3334406.998
[9] A="Discount to government costs" | F="Government expenditure is expected to have less counterfactual impact than philanthropic expenditure. We discount government costs at 50% in line with GiveWell's model on pesticides regulation: https://docs.google.com/spreadsheets/d/1bVbJGuzpSldE2RaPH_XieXjnIunXlwkzJ5Q9Ec8GMp4/edit#gid=2093722027"
    B:D  entered values: B=0.5, C=0.25, D=0.75  fmt 0%
    E  =NORMINV(rand(), $B9, (($D9-$C9)/(1.96*2)))   <- as written in E9  fmt 0.00%
        values: E=0.4567217175
[10] A="Time taken to introduce regulation" | F="Assume this will take 7 years, see main report for full explanation"
    B:D  entered values: B=7, C=4, D=10
    E  =NORMINV(rand(), $B10, (($D10-$C10)/(1.96*2)))   <- as written in E10  fmt #,##0
        values: E=8.157755829
[11] A="Year at which regulation costs begin" | F="Assume regulatory costs will start half way between the time the charity starts and the time the regulation is eventually introduced"
    B,E  =B10*0.5   <- as written in B11  fmt #,##0
        values: B=3.5, E=4.078877915
[12] A="Discount rate" | F="Discount rate for future costs and benefits"
    B  entered values: B=0.04  fmt 0.00%
    C  =B12-0.02   <- as written in C12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.02
    D  =B12+0.02   <- as written in D12  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.06
    E  =NORMINV(rand(), $B12, (($D12-$C12)/(1.96*2)))   <- as written in E12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.05651844566
[13] A="Time horizon" | F="Impacts assumed to continue for 20 years after regulation introduced"
    B:D  entered values: B=20, C=15, D=25
    E  =NORMINV(rand(), $B13, (($D13-$C13)/(1.96*2)))   <- as written in E13  fmt #,##0
        values: E=21.4533057
[14] A="Counterfactual impact" | F="This is the proportion of the impact which can be assigned to the charity which would not happen otherwise. It is quite high, as even though a lot of work has been done on this issue, it is not currently a centre stage issue and is quite difficult for organizations to get funding for it. I think it is likely that this intervention won't be introduced in many countries, so we could probably find a …"
    B:D  entered values: B=0.8, C=0.65, D=0.95  fmt 0.00%
    E  =NORMINV(rand(), $B14, (($D14-$C14)/(1.96*2)))   <- as written in E14  fmt 0.00%
        values: E=0.6523348694
[15] A="Current level of alcohol consumption (litres pure alcohol per year, SSA)" | F="Our world in data: https://ourworldindata.org/alcohol-consumption"
    B  entered values: B=6.24  fmt #,##0.00
    C  =B15-2   <- as written in C15  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=4.24
    D  =B15+2   <- as written in D15  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=8.24
    E  =NORMINV(rand(), $B15, (($D15-$C15)/(1.96*2)))   <- as written in E15  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=4.043975805
[16] A="Trend in alcohol consumption" | F="Chapter 3.1.6 - relatively stable in Africa: https://apps.who.int/iris/bitstream/handle/10665/274603/9789241565639-eng.pdf?ua=1. However various sources suggest that the market in Africa and other lower income areas is growing, so this may be a conservative assumption."
    B:D  entered values: B=0, C=-0.005, D=0.005  fmt 0.00%
    E  =NORMINV(rand(), $B16, (($D16-$C16)/(1.96*2)))   <- as written in E16  fmt 0.00%
        values: E=0.0004402537653
[17] A="Price elasticity of alcohol" | F="A few sources consider 0.5 to be a good estimate, e.g. see https://davidroodman.com/david/The%20impacts%20of%20alcohol%20taxes%206.pdf"
    B  entered values: B=-0.5  fmt #,##0.00
    C  =B17-0.2   <- as written in C17  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: C=-0.7
    D  =B17+0.2   <- as written in D17  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: D=-0.3
    E  =NORMINV(rand(), $B17, (($D17-$C17)/(1.96*2)))   <- as written in E17  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=-0.4091750613
[18] A="Alcohol excise tax rate" | F="The average excise tax in the sub-Saharan African countries where data is available, taken from Bird and Wallace (2010)"
    B  ='Africa excise taxes'!E20/100   <- as written in B18  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.3670718954
    C  =B18-0.25   <- as written in C18  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.1170718954
    D  =B18+0.25   <- as written in D18  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.6170718954
    E  =NORMINV(rand(), $B18, (($D18-$C18)/(1.96*2)))   <- as written in E18  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.4013531845
[19] A="Alcohol excise tax rate increase" | F="We assume a 50% tax increase will be achieved"
    B:D  entered values: B=0.5, C=0.3, D=0.7  fmt 0.00%
    E  =NORMINV(rand(), $B19, (($D19-$C19)/(1.96*2)))   <- as written in E19  fmt 0.00%
        values: E=0.529252471
[20] A="Price increase" | F="Calculation - excise tax rate * tax rate increase"
    B,E  =B18*B19   <- as written in B20  fmt 0.00%
        values: B=0.1835359477, E=0.2124171646
[21] A="New alcohol consumption level" | F="Calculation - reduction by initial level * price increase * elasticity"
    B,E  =B15-(B15*B20*-B17)   <- as written in B21  fmt #,##0.00
        values: B=5.667367843, E=3.692490387
[22] A="Probability of success" | F="The probability that the price increase will be implemented. Probability assumed low because it's difficult to get policy change passed, and there's likely to be industry resistance to this policy. See main report for further discussion."
    B  entered values: B=0.055  fmt 0.00%
    C  =B22-0.04   <- as written in C22  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.015
    D  =B22+0.04   <- as written in D22  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.095
    E  =NORMINV(rand(), $B22, (($D22-$C22)/(1.96*2)))   <- as written in E22  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.03815005267
[23] A="Population in SSA" | F="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=ZG"
    B  entered values: B=1078000000  fmt #,##0
    C  =B23-(B23/10)   <- as written in C23  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=970200000
    D  =B23+(B23/10)   <- as written in D23  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=1185800000
    E  =NORMINV(rand(), $B23, (($D23-$C23)/(1.96*2)))   <- as written in E23  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=1084540863
[24] A="Population affected" | F="Population of country X - average in sub Saharan Africa based on 46 countries"
    B,E  =B23/46   <- as written in B24  fmt #,##0
        values: B=23434782.61, E=23576975.28
[25] A="Population growth rate" | F="https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-ZF"
    B  entered values: B=0.0268  fmt 0.00%
    C  =B25-(B25/5)   <- as written in C25  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.02144
    D  =B25+(B25/5)   <- as written in D25  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.03216
    E  =NORMINV(rand(), $B25, (($D25-$C25)/(1.96*2)))   <- as written in E25  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.03016398598
[26] A="Country income per capita" | F="Per capita income country X in international dollars - https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD?locations=ZG"
    B  entered values: B=3919  fmt "$"#,##0
    C  =B26-(B26/10)   <- as written in C26  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=3527.1
    D  =B26+(B26/10)   <- as written in D26  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=4310.9
    E  =NORMINV(rand(), $B26, (($D26-$C26)/(1.96*2)))   <- as written in E26  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: E=3945.521522
[27] A="Country growth rate" | F="https://www.worldbank.org/en/region/afr/overview"
    B  entered values: B=0.026  fmt 0.00%
    C  =B27-(B27/5)   <- as written in C27  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.0208
    D  =B27+(B27/5)   <- as written in D27  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0312
    E  =NORMINV(rand(), $B27, (($D27-$C27)/(1.96*2)))   <- as written in E27  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.02563962185
[28] A="Years until benefits will be felt" | F="Average based on estimates of proportion of immediate vs. delayed health and economic benefits"
    B  =B10*((DALYs!D50+'Economic impacts'!B53)/2)+(B10+15)*((DALYs!D51+'Economic impacts'!B54)/2)   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0
        values: B=17.7419354
    E  =E10*((DALYs!$D$50+'Economic impacts'!$B$53)/2)+(E10+15)*((DALYs!$D$51+'Economic impacts'!$B$54)/2)   <- as written in E28  (pattern 2 of 2 in this row)  fmt 0
        values: E=18.89969123
[29] A="Total annual DALYs due to alcohol consumption in SSA" | F="Total DALYs due to alcohol use in SSA - GBD 2017"
    B  =DALYs!I48   <- as written in B29  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=12390193.68
    C  =B29-(B29/3)   <- as written in C29  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=8260129.123
    D  =B29+(B29/3)   <- as written in D29  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=16520258.25
    E  =NORMINV(rand(), $B29, (($D29-$C29)/(1.96*2)))   <- as written in E29  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=14025667.55
[30] A="Total annual DALYs due to alcohol consumption in country X" | F="Calculation - proportion in Country X"
    B,E  =B29*(B24/B23)   <- as written in B30  fmt #,##0
        values: B=269352.0366, E=304905.8164
[31] A="DALYs averted" | F="Calculation - based on the reduction in alcohol consumption and assuming a linear trend with health"
    B,E  =B30*((B15-B21)/B15)   <- as written in B31  fmt #,##0
        values: B=24717.89065, E=26501.13489
[32] A="Country GDP" | F="Calculation - income * population"
    B,E  =B26*B24   <- as written in B32  fmt "$"#,##0
        values: B=9.184091304e+10, E=9.30234634e+10
[33] A="Alcohol economic impact (% of GDP)" | F="Estimated from reviews by Baumberg (2009) and Thavorncharoensap et al. (2009), a study by Matzopoulos (2014) on South Africa. Includes direct and indirect costs."
    B  ='Economic impacts'!B52   <- as written in B33  (pattern 1 of 4 in this row)  fmt 0.00%
        values: B=0.009785539216
    C  =B33-B33/2   <- as written in C33  (pattern 2 of 4 in this row)  fmt 0.00%
        values: C=0.004892769608
    D  =B33+C33   <- as written in D33  (pattern 3 of 4 in this row)  fmt 0.00%
        values: D=0.01467830882
    E  =NORMINV(rand(), $B33, (($D33-$C33)/(1.96*2)))   <- as written in E33  (pattern 4 of 4 in this row)  fmt 0.00%
        values: E=0.007664550022
[34] A="Economic benefits" | F="Calculation - based on the reduction in alcohol consumption and assuming a linear trend with economic impact"
    B,E  =B33*B32*((B15-B21)/B15)   <- as written in B34  fmt "$"#,##0
        values: B=82473057.89, E=61969491.36
[35] A="Moral weight" | F="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    B  entered values: B=2.8
    C  =B35-1   <- as written in C35  (pattern 1 of 3 in this row)
        values: C=1.8
    D  =B35+1   <- as written in D35  (pattern 2 of 3 in this row)
        values: D=3.8
    E  =NORMINV(rand(), $B35, (($D35-$C35)/(1.96*2)))   <- as written in E35  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: E=3.137422619
[37] A="Calculations"
[38] A="Year"
    B  entered values: B=1
    C:BN  =if(B38+1<=$E$13+$E$28, B38+1, "-")   <- as written in C38
        values: C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=-, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=#VALUE!, AV=#VALUE!, AW=#VALUE!, AX=#VALUE!, AY=#VALUE!, AZ=#VALUE!, BA=#VALUE!, BB=#VALUE!, BC=#VALUE!, BD=#VALUE!, BE=#VALUE!, BF=#VALUE!, BG=#VALUE!, BH=#VALUE!, BI=#VALUE!, BJ=#VALUE!, BK=#VALUE!, BL=#VALUE!, BM=#VALUE!, BN=#VALUE!
[39] A="Charity costs" [note]
    B  =if(isnumber(B38), $E$2)   <- as written in B39  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=121254.8923
    C  =if(isnumber(C38), if(C38<=round($E$6,0), $E$3, if(and(round(C38>=$E$6,0), round(C38<=$E$5,0)), $E$4*$E$14*$E$22, 0)))   <- as written in C39  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=290909.928
    D:BN  =if(isnumber(D38), if(D38<=round($E$6,0), $E$3, if(and(D38>$E$6, D38<=$E$5), $E$3*$E$14*$E$22, 0)))   <- as written in D39  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=290909.928, E=290909.928, F=7239.761816, G=7239.761816, H=7239.761816, I=7239.761816, J=7239.761816, K=7239.761816, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[40] A="Government costs" [note]
    B:BN  =if(isnumber(B38), if(and(B38>=round($E$11,0), B38<=round(($E$13+$E$11),0)), $E8*$E$9*$E$22*$E$14*(1+$E$25)^B38, 0))   <- as written in B40  fmt "$"#,##0
        values: B=0, C=0, D=0, E=42683.64112, F=43971.14987, G=45297.49502, H=46663.84803, I=48071.41568, J=49521.44119, K=51015.20525, L=52554.02719, M=54139.26612, N=55772.32219, O=57454.63773, P=59187.69862, Q=60973.03553, R=62812.22532, S=64706.89241, T=66658.7102, U=68669.4026, V=70740.7455, W=72874.56835, X=75072.75581, Y=77337.24936, Z=79670.04907, AA=82073.21531, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[41] A="Health benefit (DALYs)" [note]
    B:BN  =if(isnumber(B38), if(B38<=round($E$28,0), 0, (($E$31*$E$14*$E$22*(1+$E$16)^B38))))   <- as written in B41  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=665.3549041, V=665.6478292, W=665.9408831, X=666.2340661, Y=666.5273782, Z=666.8208193, AA=667.1143897, AB=667.4080893, AC=667.7019183, AD=667.9958765, AE=668.2899642, AF=668.5841814, AG=668.8785281, AH=669.1730044, AI=669.4676103, AJ=669.762346, AK=670.0572114, AL=670.3522066, AM=670.6473317, AN=670.9425867, AO=671.2379717, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[42] A="Health benefit" [note]
    B:BN  =if(isnumber(B38), B41*($E$26*$E$35*(1+$E$27)^B38))   <- as written in B42  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=13665533.78, V=14022083.45, W=14387935.93, X=14763333.92, Y=15148526.48, Z=15543769.16, AA=15949324.18, AB=16365460.61, AC=16792454.52, AD=17230589.19, AE=17680155.32, AF=18141451.14, AG=18614782.71, AH=19100464.05, AI=19598817.38, AJ=20110173.33, AK=20634871.15, AL=21173258.95, AM=21725693.91, AN=22292542.54, AO=22874180.92, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[43] A="Economic benefit" [note]
    B:BN  =if(isnumber(B38), if(B38<=round($E$28,0), 0, $E$34*((1+$E$16)^B38)*((1+$E$27)^B38)*$E$14*$E$22))   <- as written in B43  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=2581443.468, V=2648796.332, W=2717906.51, X=2788819.854, Y=2861583.409, Z=2936245.449, AA=3012855.51, AB=3091464.415, AC=3172124.319, AD=3254888.734, AE=3339812.568, AF=3426952.164, AG=3516365.333, AH=3608111.396, AI=3702251.221, AJ=3798847.263, AK=3897963.608, AL=3999666.014, AM=4104021.954, AN=4211100.662, AO=4320973.178, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[45] A="Outputs" [note]
[46] A="Discounted health benefit"
    B  =SUM(42:42)   <- as written in B46  fmt "$"#,##0
        values: B=375815402.6
[47] A="Discounted income benefit"
    B  =SUM(43:43)   <- as written in B47  fmt "$"#,##0
        values: B=70992193.36
[48] A="Total discounted benefit"
    B  =SUM(B46:B47)   <- as written in B48  fmt "$"#,##0
        values: B=446807596
[49] A="Discounted costs"
    B  =SUM(B39:BN39)   <- as written in B49  fmt "$"#,##0
        values: B=1037423.247
[50] A="Net benefit"
    B  =B48-B49   <- as written in B50  fmt "$"#,##0
        values: B=445770172.7
[51] A="Benefit-cost ratio"
    B  =B48/B49   <- as written in B51  fmt #,##0.0
        values: B=430.6897856
[52] A="Credible interval upper"
[53] A="Credible interval lower"
[54] A="Cost per DALY equivalent" [note]
    B  =B49/(B48/(B26*B35))   <- as written in B54  fmt "$"#,##0
        values: B=25.47819885
[57] A="Discounted health benefit"
    B  ='Uncertainty analysis'!B1003   <- as written in B57  fmt "$"#,##0
        values: B=140641818
[58] A="Discounted income benefit"
    B  ='Uncertainty analysis'!C1003   <- as written in B58  fmt "$"#,##0
        values: B=58183271.96
[59] A="Total discounted benefit"
    B  ='Uncertainty analysis'!D1003   <- as written in B59  fmt "$"#,##0
        values: B=198825090
[60] A="Discounted costs"
    B  ='Uncertainty analysis'!E1003   <- as written in B60  fmt "$"#,##0
        values: B=2167314.727
[61] A="Net benefit"
    B  =B59-B60   <- as written in B61  fmt "$"#,##0
        values: B=196657775.3
[62] A="Benefit-cost ratio"
    B  ='Uncertainty analysis'!F1003   <- as written in B62  fmt #,##0.0
        values: B=91.73798688
[63] A="Credible interval upper"
    B  ='Uncertainty analysis'!F1005   <- as written in B63  fmt #,##0.0
        values: B=91.73798688
[64] A="Credible interval lower"
    B  ='Uncertainty analysis'!F1006   <- as written in B64  fmt #,##0.0
        values: B=91.73798688
[65] A="Cost per DALY equivalent" [note]
    B  =B60/(B59/(B26*B35))   <- as written in B65  fmt "$"#,##0
        values: B=119.6145716
```
