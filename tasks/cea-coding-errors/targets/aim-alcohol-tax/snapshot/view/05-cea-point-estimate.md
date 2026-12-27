# CEA point estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs" | B="Expected" | C="Description"
[2] C="Fixed costs of starting the charity. $100k set up costs assumed."
    A  =CEA!A2   <- as written in A2
        values: A=Fixed charity costs
    B  entered values: B=100000  fmt "$"#,##0
[3] C="Costs roughly based on 4 staff members plus additional buffer."
    A  =CEA!A3   <- as written in A3
        values: A=Ongoing charity costs
    B  entered values: B=250000  fmt "$"#,##0
[4] A="Reduced ongoing charity costs" | C="Reduced costs at 50% of the normal ongoing costs, roughly aligned with point at which policy is introduced"
    B  =B3/2   <- as written in B4  fmt "$"#,##0
        values: B=125000
[5] C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    A  =CEA!A5   <- as written in A5
        values: A=Charity years operating
    B  entered values: B=10
[6] C="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    A  =CEA!A6   <- as written in A6
        values: A=Stopping point if charity is unsuccessfu…
    B  entered values: B=5
[7] C="WHO best buys - https://www.ncbi.nlm.nih.gov/pubmed/30079865; https://www.who.int/nmh/publications/cost_of_inaction/en/"
    A  =CEA!A7   <- as written in A7
        values: A=Per capita cost of regulation
    B  entered values: B=0.1  fmt "$"#,##0.00
[8] C="Cost of regulation per person * number of people"
    A  =CEA!A8   <- as written in A8  (pattern 1 of 2 in this row)
        values: A=Ongoing cost of regulation
    B  =B7*B24   <- as written in B8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: B=2343478.261
[9] C="Government expenditure is expected to have less counterfactual impact than philanthropic expenditure. We discount government costs at 50% in line with GiveWell's model on pesticides regulation: https://docs.google.com/spreadsheets/d/1bVbJGuzpSldE2RaPH_XieXjnIunXlwkzJ5Q9Ec8GMp4/edit#gid=2093722027"
    A  =CEA!A9   <- as written in A9
        values: A=Discount to government costs
    B  entered values: B=0.5  fmt 0%
[10] C="Assume this will take 7 years, see main report for full explanation"
    A  =CEA!A10   <- as written in A10
        values: A=Time taken to introduce regulation
    B  entered values: B=7
[11] C="Assume regulatory costs will start half way between the time the charity starts and the time the regulation is eventually introduced"
    A  =CEA!A11   <- as written in A11  (pattern 1 of 2 in this row)
        values: A=Year at which regulation costs begin
    B  =B10*0.5   <- as written in B11  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=3.5
[12] C="Discount rate for future costs and benefits"
    A  =CEA!A12   <- as written in A12
        values: A=Discount rate
    B  entered values: B=0.04  fmt 0.00%
[13] C="Impacts assumed to continue for 20 years after regulation introduced"
    A  =CEA!A13   <- as written in A13
        values: A=Time horizon
    B  entered values: B=20
[14] C="This is the proportion of the impact which can be assigned to the charity which would not happen otherwise. It is quite high, as even though a lot of work has been done on this issue, it is not currently a centre stage issue and is quite difficult for organizations to get funding for it. I think it is likely that this intervention won't be introduced in many countries, so we could probably find a …"
    A  =CEA!A14   <- as written in A14
        values: A=Counterfactual impact
    B  entered values: B=0.8  fmt 0.00%
[15] C="Our world in data: https://ourworldindata.org/alcohol-consumption"
    A  =CEA!A15   <- as written in A15  fmt "$"#,##0.00
        values: A=Current level of alcohol consumption (li…
    B  entered values: B=6.24  fmt #,##0.00
[16] C="Chapter 3.1.6 - relatively stable in Africa: https://apps.who.int/iris/bitstream/handle/10665/274603/9789241565639-eng.pdf?ua=1. However various sources suggest that the market in Africa and other lower income areas is growing, so this may be a conservative assumption."
    A  =CEA!A16   <- as written in A16
        values: A=Trend in alcohol consumption
    B  entered values: B=0  fmt 0.00%
[17] C="A few sources consider 0.5 to be a good estimate, e.g. see https://davidroodman.com/david/The%20impacts%20of%20alcohol%20taxes%206.pdf"
    A  =CEA!A17   <- as written in A17
        values: A=Price elasticity of alcohol
    B  entered values: B=-0.5  fmt #,##0.00
[18] C="The average excise tax in the sub-Saharan African countries where data is available, taken from Bird and Wallace (2010)"
    A  =CEA!A18   <- as written in A18  (pattern 1 of 2 in this row)
        values: A=Alcohol excise tax rate
    B  ='Africa excise taxes'!E20/100   <- as written in B18  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.3670718954
[19] A="Excise tax increase" | C="We assume a 50% tax increase will be achieved"
    B  entered values: B=0.5  fmt 0.00%
[20] C="Calculation - excise tax rate * tax rate increase"
    A  =CEA!A20   <- as written in A20  (pattern 1 of 2 in this row)
        values: A=Price increase
    B  =B18*B19   <- as written in B20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.1835359477
[21] C="Calculation - reduction by initial level * price increase * elasticity"
    A  =CEA!A21   <- as written in A21  (pattern 1 of 2 in this row)
        values: A=New alcohol consumption level
    B  =B15-(B15*B20*-B17)   <- as written in B21  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=5.667367843
[22] C="The probability that the price increase will be implemented. Probability assumed low because it's difficult to get policy change passed, and there's likely to be industry resistance to this policy. See main report for further discussion."
    A  =CEA!A22   <- as written in A22
        values: A=Probability of success
    B  entered values: B=0.055  fmt 0.00%
[23] C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=ZG"
    A  =CEA!A23   <- as written in A23
        values: A=Population in SSA
    B  entered values: B=1078000000  fmt #,##0
[24] C="Population of country X - average in sub Saharan Africa based on 46 countries"
    A  =CEA!A24   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Population affected
    B  =B23/46   <- as written in B24  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=23434782.61
[25] C="https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-ZF"
    A  =CEA!A25   <- as written in A25
        values: A=Population growth rate
    B  entered values: B=0.0268  fmt 0.00%
[26] C="Per capita income country X in international dollars - https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD?locations=ZG"
    A  =CEA!A26   <- as written in A26
        values: A=Country income per capita
    B  entered values: B=3919  fmt "$"#,##0
[27] C="https://www.worldbank.org/en/region/afr/overview"
    A  =CEA!A27   <- as written in A27
        values: A=Country growth rate
    B  entered values: B=0.026  fmt 0.00%
[28] C="Average based on estimates of proportion of immediate vs. delayed health and economic benefits"
    A  =CEA!A28   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=Years until benefits will be felt
    B  =B10*((DALYs!D50+'Economic impacts'!B53)/2)+(B10+15)*((DALYs!D51+'Economic impacts'!B54)/2)   <- as written in B28  (pattern 2 of 2 in this row)  fmt 0
        values: B=17.7419354
[29] C="Total DALYs due to alcohol use in SSA - GBD 2017"
    A  =CEA!A29   <- as written in A29
        values: A=Total annual DALYs due to alcohol consum…
    B  entered values: B=12390194  fmt #,##0
[30] C="Calculation - proportion in Country X"
    A  =CEA!A30   <- as written in A30  (pattern 1 of 2 in this row)
        values: A=Total annual DALYs due to alcohol consum…
    B  =B29*(B24/B23)   <- as written in B30  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=269352.0435
[31] C="Calculation - based on the reduction in alcohol consumption and assuming a linear trend with health"
    A  =CEA!A31   <- as written in A31  (pattern 1 of 2 in this row)
        values: A=DALYs averted
    B  =B30*((B15-B21)/B15)   <- as written in B31  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=24717.89128
[32] C="Calculation - income * population"
    A  =CEA!A32   <- as written in A32  (pattern 1 of 2 in this row)
        values: A=Country GDP
    B  =B26*B24   <- as written in B32  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: B=9.184091304e+10
[33] C="Estimated from reviews by Baumberg (2009) and Thavorncharoensap et al. (2009), a study by Matzopoulos (2014) on South Africa. Includes direct and indirect costs."
    A  =CEA!A33   <- as written in A33  (pattern 1 of 2 in this row)
        values: A=Alcohol economic impact (% of GDP)
    B  ='Economic impacts'!B52   <- as written in B33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.009785539216
[34] C="Calculation - based on the reduction in alcohol consumption and assuming a linear trend with economic impact"
    A  =CEA!A34   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=Economic benefits
    B  =B33*B32*((B15-B21)/B15)   <- as written in B34  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: B=82473057.89
[35] C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    A  =CEA!A35   <- as written in A35
        values: A=Moral weight
    B  entered values: B=2.8
[37] A="Calculations"
[38] A="Year"
    B  entered values: B=1
    C:BN  =if(B38+1<=round($B$13+$B$28,0), B38+1, "-")   <- as written in C38
        values: C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=-, AO=#VALUE!, AP=#VALUE!, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=#VALUE!, AV=#VALUE!, AW=#VALUE!, AX=#VALUE!, AY=#VALUE!, AZ=#VALUE!, BA=#VALUE!, BB=#VALUE!, BC=#VALUE!, BD=#VALUE!, BE=#VALUE!, BF=#VALUE!, BG=#VALUE!, BH=#VALUE!, BI=#VALUE!, BJ=#VALUE!, BK=#VALUE!, BL=#VALUE!, BM=#VALUE!, BN=#VALUE!
[39] A="Charity costs" [note]
    B  =if(isnumber(B38), $B$2)   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:BN  =if(isnumber(C38), if(C38<=round($B$6,0), $B$3, if(and(round(C38>=$B$6,0), round(C38<=$B$5,0)), $B$4*$B$14*$B$22, 0)))   <- as written in C39  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=250000, D=250000, E=250000, F=250000, G=5500, H=5500, I=5500, J=5500, K=5500, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=FALSE, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[40] A="Government costs" [note]
    B:BN  =if(isnumber(B38), if(and(B38>=round($B$11,0), B38<=round(($B$13+$B$11),0)), $B8*$B$9*$B$22*$B$14*(1+$B$25)^B38, 0))   <- as written in B40  fmt "$"#,##0
        values: B=0, C=0, D=0, E=57309.55681, F=58845.45294, G=60422.51108, H=62041.83437, I=63704.55553, J=65411.83762, K=67164.87487, L=68964.89352, M=70813.15266, N=72710.94515, O=74659.59848, P=76660.47572, Q=78714.97647, R=80824.53784, S=82990.63546, T=85214.78449, U=87498.54071, V=89843.5016, W=92251.30745, X=94723.64249, Y=97262.2361, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=FALSE, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[41] A="Health benefit (DALYs)" [note]
    B:BN  =if(isnumber(B38), if(B38<=round($B$28,0), 0, (($B$31*$B$14*$B$22*(1+$B$16)^B38))))   <- as written in B41  fmt #,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=1087.587216, U=1087.587216, V=1087.587216, W=1087.587216, X=1087.587216, Y=1087.587216, Z=1087.587216, AA=1087.587216, AB=1087.587216, AC=1087.587216, AD=1087.587216, AE=1087.587216, AF=1087.587216, AG=1087.587216, AH=1087.587216, AI=1087.587216, AJ=1087.587216, AK=1087.587216, AL=1087.587216, AM=1087.587216, AN=FALSE, AO=FALSE, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[42] A="Health benefit" [note]
    B:BN  =if(isnumber(B38), B41*($B$26*$B$35*(1+$B$27)^B38), 0)   <- as written in B42  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=19435568.29, U=19940893.07, V=20459356.29, W=20991299.55, X=21537073.34, Y=22097037.24, Z=22671560.21, AA=23261020.78, AB=23865807.32, AC=24486318.31, AD=25122962.59, AE=25776159.61, AF=26446339.76, AG=27133944.6, AH=27839427.16, AI=28563252.26, AJ=29305896.82, AK=30067850.14, AL=30849614.24, AM=31651704.21, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0, AZ=0, BA=0, BB=0, BC=0, BD=0, BE=0, BF=0, BG=0, BH=0, BI=0, BJ=0, BK=0, BL=0, BM=0, BN=0
[43] A="Economic benefit" [note]
    B:BN  =if(isnumber(B38), if(B38<=round($B$28,0), 0, $B$34*((1+$B$16)^B38)*((1+$B$27)^B38)*$B$14*$B$22), 0)   <- as written in B43  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=5909689.028, U=6063340.943, V=6220987.808, W=6382733.491, X=6548684.561, Y=6718950.36, Z=6893643.069, AA=7072877.789, AB=7256772.612, AC=7445448.699, AD=7639030.366, AE=7837645.155, AF=8041423.929, AG=8250500.951, AH=8465013.976, AI=8685104.339, AJ=8910917.052, AK=9142600.896, AL=9380308.519, AM=9624196.54, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0, AZ=0, BA=0, BB=0, BC=0, BD=0, BE=0, BF=0, BG=0, BH=0, BI=0, BJ=0, BK=0, BL=0, BM=0, BN=0
[45] A="Outputs"
[46] A="Discounted health benefit"
    B  =npv($B$12, 42:42)   <- as written in B46  fmt "$"#,##0
        values: B=162705562.6
[47] A="Discounted income benefit"
    B  =npv($B$12, 43:43)   <- as written in B47  fmt "$"#,##0
        values: B=49473175.37
[48] A="Total discounted benefit"
    B  =B47+B46   <- as written in B48  fmt "$"#,##0
        values: B=212178738
[49] A="Discounted costs"
    B  =npv($B$12, 39:39)+npv($B$12, 40:40)   <- as written in B49  fmt "$"#,##0
        values: B=1896955.691
[50] A="Net benefit"
    B  =B48-B49   <- as written in B50  fmt "$"#,##0
        values: B=210281782.3
[51] A="Benefit-cost ratio"
    B  =B48/B49   <- as written in B51  fmt #,##0.0
        values: B=111.8522373
[52] A="Cost per DALY equivalent" [note]
    B  =B49/(B48/(B26*B35))   <- as written in B52  fmt "$"#,##0
        values: B=98.10443017
```
