# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Variable" | B="Value" | C="Source" | D="Notes"
[3] A="Costs"
[4] A="Total Philanthropic Cost" | C="https://docs.google.com/spreadsheets/d/1f0UxVPYJdEfI1sVIcMD1btWEJalzzxdOB0eDa8C-HVU/edit#gid=134296518" | D="Imagine Worldwide projections, sanity checked by looking at the cost to provide a tablet amortized over 5 years and annual maintenance costs for one child. Conservatively assumes that spending on implementation and hardware does not benefit the government phase of the program, and that implementation costs generally persist on an annual basis."
    B  =Budget!B45   <- as written in B4  fmt "$"#,##0
        values: B=174670784
[5] A="Total number of student-years during ramp-up" | C="https://docs.google.com/spreadsheets/d/1f0UxVPYJdEfI1sVIcMD1btWEJalzzxdOB0eDa8C-HVU/edit#gid=134296518" | D="Summing the number of students served in each of the first six years of implementation. This is during the philanthropic funding phase, before the government takes over."
    B  =Budget!B46   <- as written in B5  fmt #,##0
        values: B=11717042.6
[6] A="Philanthropic cost per student-year" | C="calculation"
    B  =B4/B5   <- as written in B6  fmt "$"#,##0.00
        values: B=14.90741222
[8] A="Government Phase"
[9] A="Additional expected years of effective operation after government takeover" | C="subjective, based on assumption that effectiveness of program will decay to that of other government spending on education over 20 years. We do not do any time discounting because both costs and benefits are in the future."
    B  entered values: B=10
[10] A="Total students served per year" | C="https://docs.google.com/spreadsheets/d/1f0UxVPYJdEfI1sVIcMD1btWEJalzzxdOB0eDa8C-HVU/edit#gid=134296518"
    B  ='Budget inputs'!B2   <- as written in B10  fmt #,##0
        values: B=3446189
[11] A="Probability of government takeover happening" | C="subjective" | D="Based on the assumption that there is a 10%-20% chance that each of the following may lead Malawi to cancel their plan to take over implementation nationwide: 1) IW is not able to get enough funding, or otherwise fails to implement the program in all schools, 2) IW is not able to get sufficient learning gains as it scales up, 3) The leadership or funding situation in Malawi changes sufficiently fo…"
    B  entered values: B=0.5
[12] A="Government cost per student-year after takeover" | C="https://docs.google.com/spreadsheets/d/1f0UxVPYJdEfI1sVIcMD1btWEJalzzxdOB0eDa8C-HVU/edit#gid=134296518"
    B  ='Budget inputs'!H49   <- as written in B12  fmt "$"#,##0.00
        values: B=10.43900842
[13] A="Total Government Cost" | C="calculation"
    B  =B12*B10*B9*B11   <- as written in B13  fmt "$"#,##0
        values: B=179873980
[15] A="Impacts"
[16] A="Initial standard deviation impact on learning gains per year" | C="https://docs.google.com/spreadsheets/d/1f0UxVPYJdEfI1sVIcMD1btWEJalzzxdOB0eDa8C-HVU/edit#gid=1879027745" | D="Weighted Average effect size from 6 studies tracking impact on math and literacy scores, weighted by relevance to current program."
    B  entered values: B=0.33
[17] A="Learning gains adjusted for sample size and reduced effectiveness at scale-up" | C="calculation" | D="Even though our general recommendation would be only a 25% weight on the prior of 0.1 given the adjusted sample size >2000, we increase the weight on the prior to 50% because this is a national scale-up with some government involvement. The adjustment is based on the recommendation in Section III.A of the Education recommendations report."
    B  =0.5*0.1+0.5*B16   <- as written in B17  fmt 0.00
        values: B=0.215
[18] A="Units of ln(income) per 1 SD increase" | C="https://docs.google.com/spreadsheets/d/1V-Dk9VeaRaSgbak9C-Ube1paUALtPASByZ_DdiMUX78/edit#gid=1236602313"
    B  ='Income benefits of Education'!B10   <- as written in B18  fmt 0.000
        values: B=0.9890441006
[19] A="Value Assigned to 1 unit of ln(income)" | C="Moral Weights tab"
    B  ='Moral weights'!B21   <- as written in B19  fmt 0.00
        values: B=2.73773049
[20] A="WELLBYs Per Student" | C="calculation"
    B  =product(B17:B19)   <- as written in B20  fmt #,##0.00
        values: B=0.5821632808
[21] A="Total Value of Learning Impact generated during ramp-up" | C="calculation"
    B  =B20*B5   <- as written in B21  fmt #,##0
        values: B=6821231.961
[22] A="Total Value of Learning Impact generated after government takeover" | C="calculation"
    B  =(B9*B10*B11)*B20   <- as written in B22  fmt #,##0
        values: B=10031223.47
[23] A="Total Value of Learning Impact" | C="calculation"
    B  =sum(B21:B22)   <- as written in B23  fmt #,##0
        values: B=16852455.43
[25] A="Wellby per government education dollar spent" | C="https://docs.google.com/spreadsheets/d/1Ut1EurGgvjdPf1pdW7TCU5FJ4SzIbJ_rvplWQJ_6vPw/edit#gid=1158468609" | D="Counterfactual non-philanthropic tab"
    B  entered values: B=0.004951
[26] A="Units of value that could have been generated counterfactually by government spending" | C="calculation"
    B  =B25*B13   <- as written in B26  fmt #,##0
        values: B=890556.075
[28] A="Total value generated net of counterfactual government value" | C="calculation"
    B  =B23-B26   <- as written in B28  fmt #,##0
        values: B=15961899.36
[30] A="Cost Effectiveness"
[31] A="Value generated per philanthropic dollar before accounting for government phase" | C="calculation"
    B  =B21/B4   <- as written in B31  fmt #,##0.0000
        values: B=0.03905193419
[32] A="Value generated by GiveDirectly per philanthropic dollar" | C="Results Tab of internal Current Gen Sheet"
    B  entered values: B=0.00586
[33] A="Multiple of Givedirectly before leverage" | C="calculation"
    B  =B31/B32   <- as written in B33  fmt 0.0
        values: B=6.664152592
[35] A="Value generated per philanthropic dollar after accounting for government funding" | C="calculation"
    B  =B28/B4   <- as written in B35  fmt #,##0.0000
        values: B=0.09138276587
[36] A="Value generated by GiveDirectly per philanthropic dollar" | C="Results Tab of internal Current Gen Sheet"
    B  entered values: B=0.00586
[37] A="Multiple of Givedirectly after leverage from government spending" | C="calculation"
    B  =B35/B36   <- as written in B37  fmt 0.0
        values: B=15.59432865
[39] A="Discount for counterfactuality of funding" | C="subjective" | D="Based on IW's success raising funds for the first year of their program, and external anecdotal information about their connections in the philanthropic sector. We assume that there is some chance that money ends up counterfactually increasing the size of less effective IW programs because the Malawi program would have been fully funded without FP."
    B  entered values: B=0.7
[40] A="Multiple of Givedirectly after discounting for counterfactuality" | C="calculation"
    B  =B37*B39   <- as written in B40  fmt 0.0
        values: B=10.91603005
```
