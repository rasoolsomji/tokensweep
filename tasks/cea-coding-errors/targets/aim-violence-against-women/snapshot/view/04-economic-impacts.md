# Economic impacts

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Economic Impact"
[2] A="Estimating the economic impact of VAWG on an individual woman affected by violence is extremely challenging; I have taken conservative estimates"
[3] A="Method: I looked at the economic impact in the year affected by violence from three areas (productivity, workforce participation and healthcare and legal costs). I then looked at how long the economic effects persisted for I finally converted the economic burden to a DALY buden using Open Philanthropy's updated methodology"
[5] A="Economic burden of a year affected by IPV (converted to DALY)"
    B  =B38   <- as written in B5  fmt 0.000
        values: B=0.04004304535
[7] A="Economic Impact in the year affected by violence"
[8] B="Estimate" | C="Notes"
[9] A="1. Productivity effects"
[10] A="Workforce participation" | C="Source is World Bank. Modeled for Kenya, which seems representative of the type of country where this intervention would be."
    B  entered values: B=0.7098  fmt 0.00%
[11] A="Proportion of year missed" | C="Almost impossible to estimate, due to high variance in literature, which varied from 2-15% of the year being taken off. Average of 8% of year missed due to IPV taken based on several studies, summarised below in the Table "Time taken off work", which aggregates the findings from 5 studies."
    B  entered values: B=0.08  fmt 0.00%
[12] A="Lost productivity when at work" | C="Estimate taken from two studies- Gupta et al 2018 and Wathen et al 2015"
    B  entered values: B=0.035  fmt 0.00%
[13] A="Lost income per woman working affected by IPV"
    B  =(B11+(1-B11)*B12)   <- as written in B13  fmt 0.00%
        values: B=0.1122
[14] A="Change in total household income per year free from IPV"
    B  =B10*B13   <- as written in B14  fmt 0.00%
        values: B=0.07963956
[16] A="2. Workforce participation effects"
[17] A="Workforce participation" | C="As above"
    B  entered values: B=0.7098  fmt 0.00%
[18] A="Proportion of women currently not participating in workforce due to being affected by violence" | C="Weak evidence, but some longitudinal studies (Lindhorst et al 2007) and other studies suggesting higher unemployment and lower workforce participation due to violence or the threat of violence. Given low quality of evidence, a conservative estimate was taken"
    B  entered values: B=0.03  fmt 0.00%
[19] A="Loss of in household income by not participating" | C="A pretty subjective guess that estimates that a woman's income, if she was working, would comprise 25% of the total household income."
    B  entered values: B=0.25  fmt 0.00%
[20] A="Loss in total household income due to lack of workforce participation"
    B  =(1-B17)*B18*B19   <- as written in B20  fmt 0.00%
        values: B=0.0021765
[22] A="3. Healthcare and legal costs"
[23] A="Healthcare and legal costs as a % of yearly income, on average" | C="Based on an aggregate of several studies - IWPR, Peterson et al 2018 and European Centre for Gender Equality . Note that most of these are done in higher income countries and so might not be as relevant in LMIC, where most of the other economic effects are modelled. Practically, I think this means in LMIC, you might have less legal costs, but likely healthcare costs are higher due to relative cost…"
    B  entered values: B=0.035  fmt 0.00%
[26] A="Total income effect in year affected by violence"
    B  =B14+B20+B23   <- as written in B26  fmt 0.00%
        values: B=0.11681606
[28]
    B  =1-B26   <- as written in B28  fmt 0.00
        values: B=0.88318394
[29] A="Persistence of effects"
[30] A="Year 2" | C="Fairly subjectively assumed that the economic effects of violence persist for 1 more year and that the effect half as much in second year"
    B  =B26/2   <- as written in B30
        values: B=0.05840803
[31] A="Year 3 awards" | C="As above"
    B  entered values: B=0  fmt #,##0.00
[33] A="Converting income effect to DALY"
[34] A="log income effect"
    B  =-log(B28)   <- as written in B34  fmt 0.000
        values: B=0.05394883684
[35] A="log income effect"
    B  =-log(1-B30)   <- as written in B35  fmt 0.000
        values: B=0.02613725386
[36] A="Log of total income lost"
    B  =B34+B35   <- as written in B36  fmt 0.000
        values: B=0.0800860907
[37] A="Moral weight" | C="Open Philanthropy weightage"
    B  entered values: B=2  fmt 0.000
[38] A="Economic effect of IPV per woman affected, converted to DALY"
    B  =B36/B37   <- as written in B38  fmt 0.000
        values: B=0.04004304535
[40] A="References"
[42] A="Time taken off work"
[43] A="Peterson et al 2018" | B="5 days of work missed each year according to linked study"
[44] A="TUC report" | B="Home Office report in 2009 found that 20 percent of victims of domestic abuse had to take a month or more off work in the previous year due to the abuse. Other research has found that 56 percent of abused women arrive late for work at least five times a month and 53 per cent miss at least three days of work a month."
[45] A="Duvury et al 2013" [note] | B=""For LDV, we used the figure of 5.5 days missed per incident for women and 6.5 days for men and the proportions of 5.5 days missed per incident for women and 6.5 days for men and the proportions of 14 percent and 7 percent respectively.""
[46] A="UN Women" | B="5 to 11 days a year lost per event of violence in India and Uganda on average"
[47] A="Merino et al 2019" | B="Ghana- the total days of lost productivity was 26 days per woman in the past 12 months"
[49] A="Macro-impact"
[50] A="GDP" | C="UN Women 2016- Used to sense to check the data above"
    B  entered values: B=0.02  fmt 0.00%
```
