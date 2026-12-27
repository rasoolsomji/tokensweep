# Reach

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Reach"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
[3] A="Number of people who complete 5 of 5 sessions per year, at scale" | B="Total participants reached annually when organization is at scale (Year 5+). Assumes steady-state operations with rolling cohorts and established recruitment channels." | C="Subjective estimation" | D="Kaya Guides projections, adapted for multi-country" | E="#"
    F  =F10   <- as written in F3  fmt #,##0
        values: F=24904.78195
[4] A="Number of people recruited per year, at scale" | B="According to Huw at Kaya Guides, they expect to be able to reach 100,000 people 5 years into the program (in terms of intention to treat)" | C="Data input" | D="Nov 19 Conversation with Huw at Kaya Guides" | E="#"
    F  entered values: F=100000  fmt #,##0
[5] A="Number of total sessions completed in the RCT" | B="Number of people who completed 1 session * 1 session + Number of people who completed 2 sessions * 2 sessions + Number of people who completed 3 sessions * 3 sessions + Number of people who completed 4 sessions * 4 sessions + Number of people who completed 5 sessions * 5 sessions +" | C="Calculation" | E="#"
    F  =F6+F7*2+F8*3+F9*4+F10*5   <- as written in F5  fmt #,##0
        values: F=177005.2206
[6] A="Number of people who complete 1 session" | B="(percent people who completed 1 session - percent of people who completed 2 sessions) * total reach" | C="Calculation" | E="#"
    F  =F4*('Attrition Rates Discount from R'!F9-'Attrition Rates Discount from R'!G9)   <- as written in F6  fmt #,##0
        values: F=20061.60401
[7] A="Number of people who complete 2 sessions" | B="(percent people who completed 2 session - percent of people who completed 3 sessions) * total reach" | C="Calculation" | E="#"
    F  =F4*('Attrition Rates Discount from R'!G9-'Attrition Rates Discount from R'!H9)   <- as written in F7  fmt #,##0
        values: F=3095.200501
[8] A="Number of people who complete 3 sessions" | B="(percent people who completed 3 session - percent of people who completed 4 sessions) * total reach" | C="Calculation" | E="#"
    F  =F4*('Attrition Rates Discount from R'!H9-'Attrition Rates Discount from R'!I9)   <- as written in F8  fmt #,##0
        values: F=3397.431078
[9] A="Number of people who complete 4 sessions" | B="(percent people who completed 4 session - percent of people who completed 5 sessions) * total reach" | C="Calculation" | E="#"
    F  =F4*('Attrition Rates Discount from R'!I9-'Attrition Rates Discount from R'!J9)   <- as written in F9  fmt #,##0
        values: F=4009.253133
[10] A="Number of people who complete 5 of 5 sessions" | B="(percent of people who completed 5 sessions) * total reach" | C="Calculation" | E="#"
    F  =F4*'Attrition Rates Discount from R'!J9   <- as written in F10  fmt #,##0
        values: F=24904.78195
[11] A="Total number of calls completed by guides" | B="Total number of participants * average number of calls completed by participants" | C="Calculation" | E="#"
    F  =F12*F4   <- as written in F11  fmt #,##0
        values: F=450000
[12] A="Average number of calls completed by participants" | C="Data input" | D="Data from Kaya Guides" | E="#"
    F  entered values: F=4.5
[93]
    F  =F94/F3   <- as written in F93
        values: F=0
```
