# Overall GBD ULAB recycling

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] D="Lower estimate (10%)" | E="Best-guess (50%)" | F="High estimate(90%)" | G="Units" | H="Description" | I="Source"
[3] A="Informal recycling" | B="Estimate DALY burden in 2013 by researchers of *Informal recycling* (90 countries)" | G="Million DALY" | H="Based on paper, best guess is average" | I="https://annalsofglobalhealth.org/articles/231/files/submission/proof/231-1-536-1-10-20180511.pdf"
    D,F  entered values: D=0.127248, F=1.612476  fmt 0.000
    E  =AVERAGE(D3,F3)   <- as written in E3  fmt 0.000
        values: E=0.869862
[4] B="Correct for being conservative"
[5] C="Correction for predictions of increase in BLL are lower than actual BLL found in studies" | G="%" | H=""We further stated that these predictions are much lower than actual the BLLs found by researchers at sites in the field53-57 and that our predictions are very likely underestimates.""
    D:F  entered values: D=0.05, E=0.15, F=0.25  fmt 0%
[6] C="Correction detailed vs. limited assesment page 6" | G="%" | H="Unclear how much a increase in soil translate to the overall increase in a burden"
    D:F  entered values: D=0.1, E=0.25, F=0.5  fmt 0%
[7] B="Improved estimate DALY burden 2013" | G="Million DALY"
    D:F  =D3*(1+D5)*(1+D6)   <- as written in D7  fmt 0.000
        values: D=0.14697144, E=1.250426625, F=3.0233925
[8] B="Growth of market per year" | G="%" | H="Quick numbers, based on what I think I have read in places. Should be easy to source from the internet"
    D:F  entered values: D=0.03, E=0.04, F=0.05  fmt 0%
[9] B="Number of years since 2013" | G="Years"
    D  =2024-2013   <- as written in D9  (pattern 1 of 2 in this row)
        values: D=11
    E:F  =D9   <- as written in E9  (pattern 2 of 2 in this row)
        values: E=11, F=11
[10] B="Undiscounted estimate of Daly Burden 2024" | G="Million DALY"
    D:F  =D7*(1+D8)^D9   <- as written in D10  fmt 0.000
        values: D=0.2034428453, E=1.92497434, F=5.171027188
[11] B="Discount for less recycling being done by informal recyclers" | G="%" | H="Andreas mentioned it is limited in Africa but still seems rampant in Asia. So expect share to be similar in Asia, and less so in Africa. I expect the market in Asia to be bigger"
    D:F  entered values: D=0.4, E=0.2, F=0.1  fmt 0%
[12] B="Updated estimate of DALY burden 2024" | G="Million DALY"
    D:F  =D10*(1-D11)   <- as written in D12  fmt 0.000
        values: D=0.1220657072, E=1.539979472, F=4.653924469
[14] B="Total DALY burden lead exposure GBD in 2021" | G="Million DALY" | I="https://ourworldindata.org/grapher/disease-burden-lead?tab=table"
    D:F  entered values: D=33.89055, E=33.89055, F=33.89055  fmt 0.0
[15] B="Increase of total DALY burden per year" | G="%" | H="Based on trajectory since 1990" | I="https://ourworldindata.org/grapher/disease-burden-lead?tab=table"
    D  =(1+0.55)^(1/41)-1   <- as written in D15  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.01074647766
    E:F  =D15   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.01074647766, F=0.01074647766
[16] B="Total DALY burden lead exposure GBD in 2024" | G="Million DALY"
    D:F  =D14*(1+D15)^3   <- as written in D16  fmt 0.0
        values: D=34.99494591, E=34.99494591, F=34.99494591
[17] B="Discount for the fact that the paper only looks at 90 contries, rather than all 238 countries" | H="This is a guess. The paper looked at 90 LMIC countries. So DALY burden outside of that should be limited, but does leave out HICS, which might altogether have some part of the burden. They did leave out the balkans and countries in conflict (e.g. Syria)"
    D:F  entered values: D=0.2, E=0.2, F=0.2  fmt 0%
[18] B="Total DALY burden Lead exposure GBD in 2024 for the 90 countries"
    D:F  =D16*(1-D17)   <- as written in D18  fmt 0.0
        values: D=27.99595673, E=27.99595673, F=27.99595673
[19] B="Percentage attributable to informal ULAB recycling"
    D:F  =D12/D18   <- as written in D19  fmt 0.00%
        values: D=0.004360119154, E=0.05500721004, F=0.166235593
[21] A="Formal recycling" | B="Amount of informal recycler for every formal recycler"
[22] C="Total number of informal recyclers in all 90 countries in 2013" | G="Amount" | H="Based on paper, best guess is average" | I="https://annalsofglobalhealth.org/articles/231/files/submission/proof/231-1-536-1-10-20180511.pdf"
    D,F  entered values: D=30000, F=10000  fmt #,##0
    E  =AVERAGE(D22,F22)   <- as written in E22  fmt #,##0
        values: E=20000
[23] C="Total number of informal recyclers in all 90 countries in 2024" | G="Amount"
    D:F  =D22*(1+D8)^D9   <- as written in D23  fmt #,##0
        values: D=41527.01612, E=30789.08113, F=17103.39358
[24] C="Estimate of average amount of formal recyclers per country" | G="Amount" | H="Intuition, might be much higher if you also incorporate the informal but large recyclers (unclear if paper includes these)"
    D:F  entered values: D=2, E=5, F=10  fmt #,##0
[25] C="Total amount of formal recyclers" | G="Amount"
    D:F  =D24*90   <- as written in D25  fmt #,##0
        values: D=180, E=450, F=900
[26] C="Amount of informal recycler for every formal recycler" | G="Amount"
    D:F  =D23/D25   <- as written in D26  fmt 0
        values: D=230.7056451, E=68.42018028, F=19.00377065
[27] B="Undiscounted additional DALY due to formal recycling" | G="Million DALY"
    D:F  =D12/D26   <- as written in D27  fmt 0.000
        values: D=0.000529097184, E=0.02250767925, F=0.2448947925
[28] B="More contamination per formal site, because troughput is higher" | G="Factor" | H="Intution"
    D:F  entered values: D=1.5, E=3, F=5  fmt #,##0.0
[29] B="Discount for formal sites being less so in populated areas" | G="%"
    D:F  entered values: D=0.8, E=0.6, F=0.3  fmt 0%
[30] B="Discounted additional DALY due to formal recycling" | G="Million DALY"
    D:F  =D27*D28*(1-D29)   <- as written in D30  fmt 0.000
        values: D=0.0001587291552, E=0.0270092151, F=0.8571317738
[31] B="Sanity check - formal recyclers account for x% of total burden of ULAB recycling" | G="%"
    D:F  =D30/D33   <- as written in D31  fmt 0.0%
        values: D=0.001298669562, E=0.01723638168, F=0.1555294913
[33] A="Total burden of ULAB recycling in 2024 in the 90 countries" | G="Million DALY"
    D:F  =D30+D12   <- as written in D33  fmt 0.000
        values: D=0.1222244363, E=1.566988687, F=5.511056243
[34] A="Total burden of lead exposure in 2024 in the 90 countries" | G="Million DALY" | H="IHME"
    D:F  =D18   <- as written in D34  fmt 0.0
        values: D=27.99595673, E=27.99595673, F=27.99595673
[35] A="Percentage of Lead exposure burden attributable to ULAB recycling" | G="%"
    D:F  =D33/D34   <- as written in D35  fmt 0.0%
        values: D=0.004365788871, E=0.05597196418, F=0.1968518632
```
