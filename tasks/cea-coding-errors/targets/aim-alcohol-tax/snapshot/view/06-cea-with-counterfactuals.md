# CEA with counterfactuals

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
[5] A="Proportion of costs from GW top charities" | C="Proportion of funds that are expected to come from GiveWell top charities (AMF) versus GiveDirectly equivalent charities"
    B  entered values: B=0.25  fmt 0.00%
[6] A="Counterfactual impact of GW top charities ($)" | C="Estimated return on donating to AMF equivalent charities. GiveWell estimates that a $100k donation to AMF averts 27 under-5 lives and 16 over-5 lives, as well as economic benefits https://docs.google.com/spreadsheets/d/1zLmPuddUmKsy3v55AfG_e1Quk-ngDdNzW-FDx0T-Y94/edit#gid=1364064522; in its iron fortification model it assigns the value of averting a death of an under 5 at 47, an over 5 at 85, and …"
    B  =((27+16)*30*(B30*B39)*1.39*1.26*0.8)/100000   <- as written in B6  fmt "$"#,##0
        values: B=198.3345328
[7] A="Counterfactual impact of other charities ($)" | C="Estimated return on donating to GiveDirectly equivalent charities. AMF is 17.3 times better than GiveDirectly according to GiveWell models."
    B  =B6/17.3   <- as written in B7  fmt "$"#,##0
        values: B=11.46442386
[8] A="Counterfactual impact of cofounder time ($)" | C="Assumes cofounders would contribute the equivalent of a $25k each donation per year to GiveWell top charities"
    B  =50000*B6   <- as written in B8  fmt "$"#,##0
        values: B=9916726.64
[9] C="Implementation period - from WHO CEA guidelines: https://www.who.int/choice/publications/p_2003_generalised_cea.pdf"
    A  =CEA!A5   <- as written in A9
        values: A=Charity years operating
    B  entered values: B=10
[10] C="If after 5 years it looks unlikely the charity will be successful, we assume they will end the operation. Costs after this point will therefore be incurred probabilistically."
    A  =CEA!A6   <- as written in A10
        values: A=Stopping point if charity is unsuccessfu…
    B  entered values: B=5
[11] C="WHO best buys - https://www.ncbi.nlm.nih.gov/pubmed/30079865; https://www.who.int/nmh/publications/cost_of_inaction/en/"
    A  =CEA!A7   <- as written in A11
        values: A=Per capita cost of regulation
    B  entered values: B=0.1  fmt "$"#,##0.00
[12] C="Cost of regulation per person * number of people"
    A  =CEA!A8   <- as written in A12  (pattern 1 of 2 in this row)
        values: A=Ongoing cost of regulation
    B  =B11*B28   <- as written in B12  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: B=2343478.261
[13] C="Government expenditure is expected to have less counterfactual impact than philanthropic expenditure. We discount government costs at 50% in line with GiveWell's model on pesticides regulation: https://docs.google.com/spreadsheets/d/1bVbJGuzpSldE2RaPH_XieXjnIunXlwkzJ5Q9Ec8GMp4/edit#gid=2093722027"
    A  =CEA!A9   <- as written in A13
        values: A=Discount to government costs
    B  entered values: B=0.5  fmt 0%
[14] C="Assume this will take 7 years, see main report for full explanation"
    A  =CEA!A10   <- as written in A14
        values: A=Time taken to introduce regulation
    B  entered values: B=8
[15] C="Assume regulatory costs will start half way between the time the charity starts and the time the regulation is eventually introduced"
    A  =CEA!A11   <- as written in A15  (pattern 1 of 2 in this row)
        values: A=Year at which regulation costs begin
    B  =B14*0.5   <- as written in B15  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=4
[16] C="Discount rate for future costs and benefits"
    A  =CEA!A12   <- as written in A16
        values: A=Discount rate
    B  entered values: B=0.04  fmt 0.00%
[17] C="Impacts assumed to continue for 20 years after regulation introduced"
    A  =CEA!A13   <- as written in A17
        values: A=Time horizon
    B  entered values: B=20
[18] C="This is the proportion of the impact which can be assigned to the charity which would not happen otherwise. It is quite high, as even though a lot of work has been done on this issue, it is not currently a centre stage issue and is quite difficult for organizations to get funding for it. I think it is likely that this intervention won't be introduced in many countries, so we could probably find a …"
    A  =CEA!A14   <- as written in A18
        values: A=Counterfactual impact
    B  entered values: B=0.8  fmt 0.00%
[19] C="Our world in data: https://ourworldindata.org/alcohol-consumption"
    A  =CEA!A15   <- as written in A19
        values: A=Current level of alcohol consumption (li…
    B  entered values: B=6.24  fmt #,##0.00
[20] C="Chapter 3.1.6 - relatively stable in Africa: https://apps.who.int/iris/bitstream/handle/10665/274603/9789241565639-eng.pdf?ua=1. However various sources suggest that the market in Africa and other lower income areas is growing, so this may be a conservative assumption."
    A  =CEA!A16   <- as written in A20
        values: A=Trend in alcohol consumption
    B  entered values: B=0  fmt 0.00%
[21] C="A few sources consider 0.5 to be a good estimate, e.g. see https://davidroodman.com/david/The%20impacts%20of%20alcohol%20taxes%206.pdf"
    A  =CEA!A17   <- as written in A21
        values: A=Price elasticity of alcohol
    B  entered values: B=-0.5  fmt #,##0.00
[22] C="The average excise tax in the sub-Saharan African countries where data is available, taken from Bird and Wallace (2010)"
    A  =CEA!A18   <- as written in A22  (pattern 1 of 2 in this row)
        values: A=Alcohol excise tax rate
    B  ='Africa excise taxes'!E20/100   <- as written in B22  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.3670718954
[23] A="Alcohol excise tax rate increase" | C="We assume a 50% tax increase will be achieved"
    B  entered values: B=0.5  fmt 0.00%
[24] C="Calculation - excise tax rate * tax rate increase"
    A  =CEA!A20   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=Price increase
    B  =B22*B23   <- as written in B24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.1835359477
[25] C="Calculation - reduction by initial level * price increase * elasticity"
    A  =CEA!A21   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=New alcohol consumption level
    B  =B19-(B19*B24*-B21)   <- as written in B25  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: B=5.667367843
[26] C="The probability that the price increase will be implemented. Probability assumed low because it's difficult to get policy change passed, and there's likely to be industry resistance to this policy. See main report for further discussion."
    A  =CEA!A22   <- as written in A26
        values: A=Probability of success
    B  entered values: B=0.055  fmt 0.00%
[27] C="https://data.worldbank.org/indicator/SP.POP.TOTL?locations=ZG"
    A  =CEA!A23   <- as written in A27
        values: A=Population in SSA
    B  entered values: B=1078000000  fmt #,##0
[28] C="Population of country X - average in sub Saharan Africa based on 46 countries"
    A  =CEA!A24   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=Population affected
    B  =B27/46   <- as written in B28  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=23434782.61
[29] C="https://data.worldbank.org/indicator/SP.POP.GROW?locations=ZG-ZF"
    A  =CEA!A25   <- as written in A29
        values: A=Population growth rate
    B  entered values: B=0.0268  fmt 0.00%
[30] C="Per capita income country X in international dollars - https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD?locations=ZG"
    A  =CEA!A26   <- as written in A30
        values: A=Country income per capita
    B  entered values: B=3919  fmt "$"#,##0
[31] C="https://www.worldbank.org/en/region/afr/overview"
    A  =CEA!A27   <- as written in A31
        values: A=Country growth rate
    B  entered values: B=0.026  fmt 0.00%
[32] C="Average based on estimates of proportion of immediate vs. delayed health and economic benefits"
    A  =CEA!A28   <- as written in A32
        values: A=Years until benefits will be felt
    B  entered values: B=20
[33] C="Total DALYs due to alcohol use in SSA - GBD 2017"
    A  =CEA!A29   <- as written in A33
        values: A=Total annual DALYs due to alcohol consum…
    B  entered values: B=12390194  fmt #,##0
[34] C="Calculation - proportion in Country X"
    A  =CEA!A30   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=Total annual DALYs due to alcohol consum…
    B  =B33*(B28/B27)   <- as written in B34  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=269352.0435
[35] C="Calculation - based on the reduction in alcohol consumption and assuming a linear trend with health"
    A  =CEA!A31   <- as written in A35  (pattern 1 of 2 in this row)
        values: A=DALYs averted
    B  =B34*((B19-B25)/B19)   <- as written in B35  (pattern 2 of 2 in this row)  fmt #,##0
        values: B=24717.89128
[36] C="Calculation - income * population"
    A  =CEA!A32   <- as written in A36  (pattern 1 of 2 in this row)
        values: A=Country GDP
    B  =B30*B28   <- as written in B36  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: B=9.184091304e+10
[37] C="Estimated from reviews by Baumberg (2009) and Thavorncharoensap et al. (2009), a study by Matzopoulos (2014) on South Africa. Includes direct and indirect costs."
    A  =CEA!A33   <- as written in A37  (pattern 1 of 2 in this row)
        values: A=Alcohol economic impact (% of GDP)
    B  ='Economic impacts'!B52   <- as written in B37  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.009785539216
[38] C="Calculation - based on the reduction in alcohol consumption and assuming a linear trend with economic impact"
    A  =CEA!A34   <- as written in A38  (pattern 1 of 2 in this row)
        values: A=Economic benefits
    B  =B37*B36*((B19-B25)/B19)   <- as written in B38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: B=82473057.89
[39] C="GiveWell/CE moral weight - 1 DALY equal to 2.8 years of income. Each DALY is converted to a monetary amount based on this conversion factor: https://docs.google.com/spreadsheets/d/1epyGHcuM9A7YjtddVpEPByBs_lxFY5fh1FQbVLlPneA/edit#gid=171561146"
    A  =CEA!A35   <- as written in A39
        values: A=Moral weight
    B  entered values: B=2.8
[41] A="Calculations"
[42] A="Year"
    B  entered values: B=1
    C:BN  =if(B42+1<=$B$17+$B$32, B42+1, "-")   <- as written in C42
        values: C=2, D=3, E=4, F=5, G=6, H=7, I=8, J=9, K=10, L=11, M=12, N=13, O=14, P=15, Q=16, R=17, S=18, T=19, U=20, V=21, W=22, X=23, Y=24, Z=25, AA=26, AB=27, AC=28, AD=29, AE=30, AF=31, AG=32, AH=33, AI=34, AJ=35, AK=36, AL=37, AM=38, AN=39, AO=40, AP=-, AQ=#VALUE!, AR=#VALUE!, AS=#VALUE!, AT=#VALUE!, AU=#VALUE!, AV=#VALUE!, AW=#VALUE!, AX=#VALUE!, AY=#VALUE!, AZ=#VALUE!, BA=#VALUE!, BB=#VALUE!, BC=#VALUE!, BD=#VALUE!, BE=#VALUE!, BF=#VALUE!, BG=#VALUE!, BH=#VALUE!, BI=#VALUE!, BJ=#VALUE!, BK=#VALUE!, BL=#VALUE!, BM=#VALUE!, BN=#VALUE!
[43] A="Charity costs" [note]
    B  =if(isnumber(B42), $B$2)   <- as written in B43  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=100000
    C:BN  =if(isnumber(C42), if(C42<=round($B$10,0), $B$3, if(and(round(C42>=$B$10,0), round(C42<=$B$9,0)), $B$4*$B$18*$B$26, 0)))   <- as written in C43  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=250000, D=250000, E=250000, F=250000, G=5500, H=5500, I=5500, J=5500, K=5500, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[44] A="Government costs" [note]
    B:BN  =if(isnumber(B42), if(and(B42>=round($B$15,0), B42<=round(($B$15+$B$17), 0)), $B$12*$B$13*$B$26*$B$18*(1+$B$29)^B42, 0), 0)   <- as written in B44  fmt "$"#,##0
        values: B=0, C=0, D=0, E=57309.55681, F=58845.45294, G=60422.51108, H=62041.83437, I=63704.55553, J=65411.83762, K=67164.87487, L=68964.89352, M=70813.15266, N=72710.94515, O=74659.59848, P=76660.47572, Q=78714.97647, R=80824.53784, S=82990.63546, T=85214.78449, U=87498.54071, V=89843.5016, W=92251.30745, X=94723.64249, Y=97262.2361, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0, AZ=0, BA=0, BB=0, BC=0, BD=0, BE=0, BF=0, BG=0, BH=0, BI=0, BJ=0, BK=0, BL=0, BM=0, BN=0
[45] A="Cofounder countefactual benefit" [note]
    B:BN  =if(isnumber(B42), if(B42<=round($B$10,0), $B$8*(1+$B$31)^B42, if(and(B42>$B$10, B42<=$B$9), $B$8*$B$18*$B$26*(1+$B$31)^B42, 0)))   <- as written in B45  fmt "$"#,##0
        values: B=10174561.53, C=10439100.13, D=10710516.74, E=10988990.17, F=11274703.92, G=508985.2335, H=522218.8496, I=535796.5397, J=549727.2497, K=564020.1582, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[46] A="Fundraising counterfactual benefit" [note]
    B  =(($B$2*$B$5*$B$6)+($B$2*(1-$B$5)*$B$7))*(1+$B$31)^B42   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5969468.182
    C:BN  =if(isnumber(C42), if(C42<=round($B$10,0), (($B$3*$B$5*$B$6)+($B$3*(1-$B$5)*$B$7))*(1+$B$31)^C42, if(and(C42>$B$10, C42<=$B$9), (($B$4*$B$5*$B$6)+($B$4*(1-$B$5)*$B$7))*$B$18*$B$26*(1+$B$31)^C42, 0)))   <- as written in C46  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=15311685.89, D=15709789.72, E=16118244.25, F=16537318.6, G=373280.3555, H=382985.6448, I=392943.2715, J=403159.7966, K=413641.9513, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0, AP=FALSE, AQ=FALSE, AR=FALSE, AS=FALSE, AT=FALSE, AU=FALSE, AV=FALSE, AW=FALSE, AX=FALSE, AY=FALSE, AZ=FALSE, BA=FALSE, BB=FALSE, BC=FALSE, BD=FALSE, BE=FALSE, BF=FALSE, BG=FALSE, BH=FALSE, BI=FALSE, BJ=FALSE, BK=FALSE, BL=FALSE, BM=FALSE, BN=FALSE
[47] A="Health benefit" [note]
    B:BN  =if(isnumber(B42), if(B42<=round($B$32,0), 0, (($B$35*$B$18*$B$26*(1+$B$20)^B42))*($B$30*$B$39*(1+$B$31)^B42)), 0)   <- as written in B47  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=20459356.29, W=20991299.55, X=21537073.34, Y=22097037.24, Z=22671560.21, AA=23261020.78, AB=23865807.32, AC=24486318.31, AD=25122962.59, AE=25776159.61, AF=26446339.76, AG=27133944.6, AH=27839427.16, AI=28563252.26, AJ=29305896.82, AK=30067850.14, AL=30849614.24, AM=31651704.21, AN=32474648.52, AO=33318989.38, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0, AZ=0, BA=0, BB=0, BC=0, BD=0, BE=0, BF=0, BG=0, BH=0, BI=0, BJ=0, BK=0, BL=0, BM=0, BN=0
[48] A="Economic benefit" [note]
    B:BN  =if(isnumber(B42), if(B42<=round($B$32,0), 0, $B$38*((1+$B$20)^B42)*((1+$B$31)^B42)*$B$18*$B$26), 0)   <- as written in B48  fmt "$"#,##0
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=6220987.808, W=6382733.491, X=6548684.561, Y=6718950.36, Z=6893643.069, AA=7072877.789, AB=7256772.612, AC=7445448.699, AD=7639030.366, AE=7837645.155, AF=8041423.929, AG=8250500.951, AH=8465013.976, AI=8685104.339, AJ=8910917.052, AK=9142600.896, AL=9380308.519, AM=9624196.54, AN=9874425.65, AO=10131160.72, AP=0, AQ=0, AR=0, AS=0, AT=0, AU=0, AV=0, AW=0, AX=0, AY=0, AZ=0, BA=0, BB=0, BC=0, BD=0, BE=0, BF=0, BG=0, BH=0, BI=0, BJ=0, BK=0, BL=0, BM=0, BN=0
[50] A="Outputs"
[51] A="Discounted health benefit"
    B  =npv($B$16, 47:47)   <- as written in B51  fmt "$"#,##0
        values: B=158354512.6
[52] A="Discounted income benefit"
    B  =npv($B$16, 48:48)   <- as written in B52  fmt "$"#,##0
        values: B=48150170.44
[53] A="Discounted counterfactual disbenefits"
    B  =npv($B$16, 45:45)+npv($B$16, 46:46)   <- as written in B53  fmt "$"#,##0
        values: B=112243272.4
[54] A="Total discounted benefit"
    B  =B52+B51-B53   <- as written in B54  fmt "$"#,##0
        values: B=94261410.65
[55] A="Discounted costs"
    B  =npv($B$16, 43:43)+npv($B$16, 44:44)   <- as written in B55  fmt "$"#,##0
        values: B=1896955.691
[56] A="Net benefit"
    B  =B54-B55   <- as written in B56  fmt #,##0.0
        values: B=92364454.95
[57] A="Benefit-cost ratio"
    B  =B54/B55   <- as written in B57  fmt #,##0.0
        values: B=49.69088688
[58] A="Cost per DALY equivalent" [note]
    B  =(B55/(B54/(B30*B39)))   <- as written in B58  fmt "$"#,##0
        values: B=220.8292242
```
