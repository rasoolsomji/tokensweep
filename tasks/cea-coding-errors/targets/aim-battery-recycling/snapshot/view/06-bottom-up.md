# Bottom Up

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Bangladesh" | D="Argentina" | E="Thailand" | F="Units" | G="Description" | H="Source"
[2] A="Total DALY burden in 90 countries" | F="DALY" | H="Paper by Bret Ericson: https://annalsofglobalhealth.org/articles/231/files/submission/proof/231-1-536-1-10-20180511.pdf"
    C  ='Overall GBD ULAB recycling'!E3*10^6   <- as written in C2  fmt #,##0
        values: C=869862
[3] A="Amount of Informal recyclers" | F="Amount of sites" | H="Paper by Bret Ericson: https://annalsofglobalhealth.org/articles/231/files/submission/proof/231-1-536-1-10-20180511.pdf"
    C  =Average(10599,29241)   <- as written in C3  fmt #,##0
        values: C=19920
[4] A="Naive average DALY burden per informal site" | F="DALY / site"
    C  =C2/C3   <- as written in C4  fmt #,##0.0
        values: C=43.66777108
[5] A="Discount for being densely populated compared to average" | F="%" | H="Intution"
    C:E  entered values: C=-0.3, D=0.1, E=0  fmt 0%
[6] A="Daly burden per informal site" | F="DALY / site"
    C:E  =$C$4*(1-C5)   <- as written in C6  fmt 0
        values: C=56.76810241, D=39.30099398, E=43.66777108
[8] A="Overall population" | H="https://ourworldindata.org/grapher/population?tab=table"
    C:E  entered values: C=171466986, D=45538402, E=71702438  fmt #,##0
[9] A="Size of ULAB market compared to Bangladesh [Very naive]" | G="This is naive, I think ULAB is comperatively big in Bangladesh, so wouldn't scale with population directly"
    C:E  =C8/$C$8   <- as written in C9  fmt #,##0.0
        values: C=1, D=0.2655811656, E=0.4181705159
[10] A="Amount of informal sites per country" | F="Informal recycling sites per country" | H="https://www.unep.org/topics/chemicals-and-pollution-action/pollution-and-health/heavy-metals/used-lead-acid-batteries claims there are over 1.100 sites in Bangladesh."
    C  entered values: C=1300  fmt #,##0
    D  =C10*D9   <- as written in D10  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=345.2555153
    E  =C10*E9   <- as written in E10  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=543.6216707
[11] A="Total DALY burden per country due to informal ULAB recycling"
    C:E  =C10*C6   <- as written in C11  fmt #,##0
        values: C=73798.53313, D=13568.88493, E=23738.74667
[14] A="From here onwards: Similar to the Top down approach!"
[15] A="Decrease of total ULAB burden of a country when policies are improved substantially"
    C  =' Top Down - GBD'!C27   <- as written in C15  fmt 0%
        values: C=0.3590620631
[17] A="Decrease of DALY burden when policies are implemented" | F="DALY"
    C:E  =$C$15*C11   <- as written in C17  fmt #,##0
        values: C=26498.25356, D=4872.071815, E=8523.683355
[19] A="Probability of succes (improved policies are adopted)" | G="Intuition"
    C:E  entered values: C=0.05, D=0.2, E=0.1  fmt 0%
[20] A="Discount for enforcement not being as good as in Brazil" | G="Intuition"
    C:E  entered values: C=0.4, D=0.2, E=0.3  fmt 0%
[21] A="Expected decrease of DALY burden with advocacy initiative" | F="DALY"
    C:E  =C17*C19*(1-C20)   <- as written in C21  fmt #,##0
        values: C=794.9476067, D=779.5314903, E=596.6578348
[23] A="Years of counterfactual impact" | F="Years" | G="Intuition, also given LEAF things might move a bit quicker"
    C  entered values: C=7
    D:E  =C23   <- as written in D23
        values: D=7, E=7
[24] A="Discount for time discounting" | F="%" | G="Quick number to finish the calculation"
    C:E  entered values: C=0.85, D=0.85, E=0.85  fmt 0%
[25] A="Total NPV Daly averted" | F="DALY"
    C:E  =C21*C23*C24   <- as written in C25  fmt #,##0
        values: C=4729.93826, D=4638.212367, E=3550.114117
[27] A="Cost for the charity at scale" | F="$"
    C  ='Main CEA - Top down GBD'!B14   <- as written in C27  (pattern 1 of 2 in this row)
        values: C=#REF!
    D:E  =C27   <- as written in D27  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: D=#REF!, E=#REF!
[28] A="Years needed for advocacy work" | F="Amount" | G="Intuition, this might be optimistic?"
    C  entered values: C=3
    D:E  =C28   <- as written in D28
        values: D=3, E=3
[29] A="Total costs" | F="$"
    C:E  =C27*C28   <- as written in C29  fmt [$$]#,##0
        values: C=#REF!, D=#REF!, E=#REF!
[31] A="Cost-effectiveness (Dollar per daly)" | F="$/Daly"
    C:E  =C29/C25   <- as written in C31
        values: C=#REF!, D=#REF!, E=#REF!
```
