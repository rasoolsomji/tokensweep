# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Assumptions"
[2] A="One year of doubled consumption to DALY equivalents (DALYe)" | D="ratio"
    B  =1/2.5   <- as written in B2  fmt #,##0.000
        values: B=0.4
[3] A="Discount rate for impacts [1.5% for health, 4% for income/other]" | D="%"
    B  entered values: B=4  fmt 0.0
[5] A="Costs of intervention"
[6] A="Ordinary costs"
[7] A="Fixed costs in [first] year [Suggest: $130,000]" | D="USD" | F="Estimate (from Joey) for 90% confidence interval for CE seed grant is $100k to $190k"
    B  entered values: B=130000  fmt [$$]#,##0
[8] A="Ongoing annual fixed costs when at scale [Suggest: $280,000]" | D="USD"
    B  entered values: B=280000  fmt [$$]#,##0
[10] A="Annual maintenance cost" | D="USD" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=1600  fmt [$$]#,##0
[11] A="Adjustment for missed costs" | D="x" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=1.15  fmt #,##0.00
[12] A="Total: System delivery - Delivery (annual maintenace costs)" | D="USD" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  =B10*B11   <- as written in B12  fmt #,##0
        values: B=1840
[14] A="Additional up-front costs"
[15] A="Development hours required" | D="Hours" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=40  fmt #,##0
[16] A="Cost per hour" | D="USD / hour" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=30  fmt #,##0
[17] A="Regulatory registration" | D="USD" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=684  fmt #,##0
[18] A="Telecommunication company set-up cost" | D="USD" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=1138  fmt #,##0
[19] A="Adjustment for missed costs" | D="x" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  entered values: B=1.15  fmt #,##0.00
[20] A="Total: Set up (one off)" | D="$" | F="Taken from 2023 - MM - #24 Vaccine reminders CEA"
    B  =(B15*B16+B17+B18)*B19   <- as written in B20  fmt #,##0
        values: B=3475.3
[22] A="SMS messaging costs"
[23] A="Cost for 1 SMS" | D="USD" | F="South Africa two way SMS from twilio."
    B  entered values: B=0.0757  fmt #,##0.00
[24] A="Number of messages sent per month per student" | D="#"
    B  entered values: B=6  fmt #,##0
[25] A="Number of months per year" | D="#"
    B  entered values: B=10  fmt #,##0
[26] A="SMS messages sent per student per year"
    B  =B24*B25   <- as written in B26  fmt #,##0
        values: B=60
[27] A="SMS costs per student per year"
    B  =B26*B23   <- as written in B27  fmt #,##0.00
        values: B=4.542
[29] A="Effects of intervention"
[30] A="Test score and income effect"
[31] A="Impact on student learning" | D="SD" | F="Taken from Berlinski et al. (2022). This was the lower of the effect sizes of Lichand et al. (2022) (0.141 standard deviations) and Berlinksi et al. (2022) (0.088 standard deviations)."
    B  entered values: B=0.088  fmt #,##0.00
[32] A="Replicability adjustment factor" | D="x" | F="Have used Coville & Vivalt's (2017) figure as taken from Rosie Bettle's Replicability and generalisability (2023)."
    B  entered values: B=0.69  fmt #,##0.00
[33] A="Study literacy rate" | D="%" | F=""Parents in our sample are literate""
    B  entered values: B=100  fmt #,##0.0
[34] A="South African female literacy rate" | D="%" | F="Taken from OWID"
    B  entered values: B=89.4  fmt #,##0.0
[35] A="Actual effect" | F="For comparison, Evans & Acosta (2024) found an average effect size of 0.05 SD on student learning for the interventions captured in its meta-analysis."
    B  =B31*B32*(B34/B33) +N("B33/B32 is the ratio of South African to Chilean literacy to account for differences in environment between the original study and this context")   <- as written in B35  fmt #,##0.00
        values: B=0.05428368
[36] A="Income increase from 1 SD increase in test scores" | D="%" | F="AIM guidance - When modeling, we will model both a conservative case (10%) and an optimistic case (40%). We think the conservative case is likely closer to the true returns."
    B:C  entered values: B=10, C=40  fmt 0.0
[37] A="Per cent increase in income per student" | D="%"
    B  =B36*B35   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.5428368
    C  =C36*B35   <- as written in C37  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=2.1713472
[38] A="Income doublings per student per year"
    B:C  =log(1+B37/100,2)   <- as written in B38  fmt #,##0.00
        values: B=0.007810300129, C=0.03099066547
[39] A="Multiplier to capture household size" | F="Using GiveWell's multiplier assumption of two for simplicity."
    B  entered values: B=2  fmt 0
[40] A="Income doublings per household per year"
    B  =B38*B39   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01562060026
    C  =C38*B39   <- as written in C40  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.06198133094
[42] A="Timing of effect"
[43] A="Number of years that impact spread over" | F="Assumed retirement age of 60 less current age of students."
    B  entered values: B=45
[44] A="Delay on impact starting from intervention date" | F="Assume start work after final year of schooling. Have used expected years of schooling data (from OWID) for that metric."
    B  =14.3-5.5   <- as written in B44
        values: B=8.8
[45] A="Total years of impact per student"
    B  =B43-B44   <- as written in B45  fmt #,##0
        values: B=36.2
[47] A="Total effect"
[48] A="Present value of income doublings per student over lifetime"
    B  =(B40/(B3/100)*(1-(1/(1+ (B3/100))^B45)) +N("Present value of an annuity formula"))   <- as written in B48  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.2961022136
    C  =(C40/(B3/100)*(1-(1/(1+ (B3/100))^B45)) +N("Present value of an annuity formula"))   <- as written in C48  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: C=1.17491063
    D  =PV(B3/100,B45,-C40)   <- as written in D48  (pattern 3 of 3 in this row)  fmt [$£-809]#,##0.00
        values: D=1.17491063
[49] A="Present value of DALYS per student over lifetime"
    B  =B48*B2   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.1184408855
    C  =C48*B2   <- as written in C49  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.4699642521
[50] A="AIM’s target bar for Global Health and Well-being" | D="$ / DALYe" | F="For this "income & growth" round, we specified intended cost-effectiveness better than $30/consumption doubling. 30/0.435 ~69"
    B  =30/B2   <- as written in B50
        values: B=75
[52] A="Students needed to reach per year to reach AIM's target bar (pre-scaling, not incl. set-up costs)"
    B  =(B7+B12)/(B50*B49-B27)   <- as written in B52  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=30370.41768
    C  =(B7+B12)/(B50*C49-B27)   <- as written in C52  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=4293.718635
[53] A="Students needed to reach per year to reach AIM's target bar (post-scaling, not incl. set-up costs)"
    B  =(B8+B12)/(B50*B49-B27)   <- as written in B53  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=64924.13924
    C  =(B8+B12)/(B50*C49-B27)   <- as written in C53  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=9178.865747
[54] A="Additional students needed to cover additional set-up costs"
    B  =B20/(B50*B49-B27)   <- as written in B54  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=800.5636571
    C  =B20/(B50*C49-B27)   <- as written in C54  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=113.1823451
[56] A="Scale"
[57] A="5-14 population" | F="Taken from OWID"
    B  entered values: B=10601111  fmt #,##0
[58] A="10-12 year old population"
    B  =3*B57/10   <- as written in B58  fmt #,##0
        values: B=3180333.3
[59] A="Share of primary-school-age children who are out of school, 2023" | D="%" | F="Taken from OWID"
    B  entered values: B=7.2  fmt #,##0.00
[60] A="Targetable population"
    B  =B58*(100-B59)/100   <- as written in B60  fmt #,##0
        values: B=2951349.302
[62] A="Cost-effectiveness"
[63] A="Students needed to reach per year to match AIM's target bar (pre-scaling, not incl. set-up costs) as per cent of target population" | F="From Lesson plans CEA "Assume we work with 1% of schools during pilot (Bridge International did this in their pilot in Kenya).""
    B  =B52/B60*100   <- as written in B63  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.029035013
    C  =C52/B$60*100   <- as written in C63  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.1454832416
[64] A="Students needed to reach per year to match AIM's target bar (post-scaling, not incl. set-up costs) as per cent of target population" | F="From Lesson plans CEA "Assume we can work with 50% of schools at scale (best guess).""
    B  =B53/B60*100   <- as written in B64  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=2.199812106
    C  =C53/B$60*100   <- as written in C64  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.3110057403
[65] A="Students needed to cover additional set-up costs as per cent of target population"
    B  =B54/B60*100   <- as written in B65  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.02712534421
    C  =C54/B$60*100   <- as written in C65  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.003834935599
[67] A="% of costs that are fixed" | F="A check - lower is better"
    B  =B8/(B8+B27*B53)   <- as written in B67  fmt 0.0%
        values: B=0.4870535594
```
