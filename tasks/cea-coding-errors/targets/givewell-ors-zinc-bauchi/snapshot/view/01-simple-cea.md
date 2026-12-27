# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Simple CEA"
[2] B="Estimated cost-effectiveness of program during RCT period" | C="Estimated cost-effectiveness of program at scale" | D="Notes"
[3] A="Grant size (excluding evaluation costs)"
    B:C  =CEA!B29   <- as written in B3  fmt "$"#,##0
        values: B=4402150, C=2978011
[4] A="Child mortality benefits"
[5] A="Number of children in households eligible to receive free ORS and zinc"
    B:C  =CEA!B4   <- as written in B5  fmt #,##0
        values: B=1511420.4, C=1511420.4
[6] A="Cost to NGO per child provided with ORS and zinc" | D="Calc"
    B:C  =B3/B5   <- as written in B6  fmt "$"#,##0.00
        values: B=2.912591361, C=1.970339291
[7] A="Percentage point increase in number using ORS" | D="From "CEA" tab"
    B:C  =(CEA!B21-CEA!B7)*100   <- as written in B7  fmt 0ppt
        values: B=17.34716062, C=17.34716062
[8] A="Percent of children using ORS/zinc for diarrhea in intervention" | D="From "CEA" tab"
    B:C  =CEA!B21   <- as written in B8  fmt 0%
        values: B=0.6299555062, C=0.6299555062
[9] A="Mortality rate directly and indirectly related to diarrhea among those who do not use ORS" | D="From "CEA" tab"
    B:C  =CEA!B50/1000   <- as written in B9  fmt 0.0%
        values: B=0.01278717027, C=0.01167173719
[10] A="Reduction in mortality rate due to ORS" | D="From "CEA" tab"
    B:C  =CEA!B56   <- as written in B10  fmt 0%
        values: B=0.5952, C=0.5952
[11] A="Number of deaths averted" | D="Calc"
    B:C  =B5*(B7/100)*B9*B10   <- as written in B11  fmt #,##0
        values: B=1995.496866, C=1821.428393
[12] A="$ / death averted" | D="Calc"
    B:C  =B3/B11   <- as written in B12  fmt "$"#,##0
        values: B=2206.042052, C=1634.986592
[13] A="Moral weight for each death averted based on age distribution of diarrheal mortality" | D="From "CEA" tab"
    B:C  =CEA!B63   <- as written in B13  fmt #,##0
        values: B=112.6596725, C=112.6596725
[14] A="Initial cost-effectiveness estimate" | D="Calc" [note]
    B:C  =B13/B12/0.00335   <- as written in B14  fmt #,##0
        values: B=15.24438437, C=20.56882494
[15] A="Benefit streams (% of total)"
[16] A="Child mortality benefits" | D="From "CEA" tab"
    B:C  =CEA!B64/CEA!B$86   <- as written in B16  fmt 0%
        values: B=0.9034078604, C=0.8951447591
[17] A="Development effects" | D="From "CEA" tab"
    B:C  =CEA!B73/CEA!B$86   <- as written in B17  fmt 0%
        values: B=0.02143073922, C=0.02326405992
[18] A="Medical costs averted" | D="From "CEA" tab"
    B:C  =CEA!B82/CEA!B$86   <- as written in B18  fmt 0%
        values: B=0.07516140042, C=0.08159118101
[19] A="Additional upside and downside adjustments"
[20] A="Excluded effects" | D="From "CEA" tab"
    B:C  =1+CEA!B92   <- as written in B20  fmt #,##0.00
        values: B=1.004724438, C=1.004724438
[21] A="Downstream costs to government incurred as a result of funding to NGO (leveraging)" | D="Our main CEA incorporates downstream costs incurred by governments as a result of ORS. This parameter is estimated by removing any downstream costs to government and estimating how much lower cost-effectiveness is in our main CEA, compared to when these downstream costs are removed. It is a rough approximation, so there is a small difference between the final cost-effectiveness noted on this tab a…"
    B:C  =No_leverage_CEA!B167   <- as written in B21  fmt #,##0.00
        values: B=1, C=1
[22] A="Chance that other funders fund similar programs without us (funging)" | D="Our main CEA incorporates the probability that our funders fund ORS without our funding. This parameter is estimated by removing that possibility and estimating how much lower cost-effectiveness is in our main CEA, compared to when the possibility of funging is removed. It is a rough approximation, so there is a small difference between the final cost-effectiveness noted on this tab and on our mai…"
    B:C  =No_funging_CEA!B167   <- as written in B22  fmt #,##0.00
        values: B=0.9275012305, C=0.9228522275
[23] A="Additional benefits and adjustments" | D="Calc"
    B:C  =1/B16*B20*B21*B22   <- as written in B23  fmt 0.0
        values: B=1.031519864, C=1.035823733
[24] A="Final cost-effectiveness (after all adjustments)" | D="Calc"
    B:C  =B14*B23   <- as written in B24  fmt 0
        values: B=15.72488529, C=21.30567703
```
