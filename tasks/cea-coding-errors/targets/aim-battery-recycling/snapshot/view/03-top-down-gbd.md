#  Top Down - GBD

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="I think this approach is the best/most correct, and could do with improvements. Results are surprisingly simliar as the LeRA type top down approach"
[2] C="Bangladesh" | D="Argentina" | E="Thailand" | F="Units" | G="Description" | H="Source" | I="Review"
[3] A="Total DALY burden Lead exposure in 2021 in country" | F="DALY" | H="https://ourworldindata.org/grapher/disease-burden-lead?tab=table"
    C:E  entered values: C=927511, D=78594, E=131213  fmt #,##0
[4] A="Average increase/decrease, last 10 years ( 2011 - 2021)" | F="%" | G="Based on trajectory since 1990" | H="https://ourworldindata.org/grapher/disease-burden-lead?tab=table"
    C  entered values: C=0.21  fmt 0%
    D  =-6%   <- as written in D4  fmt 0.00%
        values: D=-0.06
    E  entered values: E=0.14  fmt 0.00%
[5] A="Increase of total DALY burden per year" | F="%"
    C:E  =(1+C4)^(1/41)-1   <- as written in C5  fmt 0.00%
        values: C=0.004660101721, D=-0.001508017985, E=0.003200923327
[6] A="Total DALY burden Lead exposure GBD in 2024" | F="DALY"
    C:E  =C3*(1+C5)^3   <- as written in C6  fmt #,##0
        values: C=940538.4077, D=78238.97243, E=132477.0458
[7] A="Percentage attributable to informal ULAB recycling"
[8] B="Directly due to informal ULAB recycling" | G="Judgement, based on tab on 'overall GBD ULAB recycling' and upcoming paper from Forsyth I heard about which states that ULAB is 50% of lead poisoning in Dhaka, Bangladesh. Bret Ericson thinks it is somewhere around 10%, Hugo said that he stated 20% in the past. Note that it differs from place to place, but is hard to get over 50% with just paint, cookware and cosmetics. Potentially, ULAB recycling…"
    C:E  entered values: C=0.35, D=0.15, E=0.15  fmt 0%
[9] B="Due to Cookware" | G="Intuition --> LeRA: help us out here!"
    C:E  entered values: C=0.15, D=0.15, E=0.15  fmt 0%
[10] B="Counterfactual effect of fewer informal ULAB recycling on the burden due to Cookware" | G="Intuition, Bret Ericson told me that in Mexico, both formal and informal recyclers sell lead (dust) to artisinal cookware makers."
    C:E  entered values: C=0.2, D=0.2, E=0.2  fmt 0%
[11] B="Additional contamination via grown crops near ULAB recycling plants/informal recyclers"
[12] A="Percentage attributable to informal ULAB recycling"
    C:E  =C8+C9*C10   <- as written in C12  fmt 0%
        values: C=0.38, D=0.18, E=0.18
[13] A="Total DALY burden Lead exposure due to ULAB recycling in 2024" | F="DALY"
    C:E  =C6*C12   <- as written in C13  fmt #,##0
        values: C=357404.5949, D=14083.01504, E=23845.86824
[15] A="Decrease of total ULAB burden of a country when policies are improved substantially"
[16] A="Model after Brazil"
[17] B="Burden due to informal recycling in Brazil before improved regulation" | H="Intutition"
    C  entered values: C=0.8  fmt 0%
[18] B="Size of informal sector in Brazil before improved regulation" | H="Carlos mentioned 45% , other sources claim 'the majority', so i went for 50%. Also, the blogpost mention some rough numbers, but that must have come from Carlos as well- https://leadbatteries.substack.com/p/how-brazil-solved-its-lead-acid-battery"
    C  entered values: C=0.5  fmt 0%
[19] B="Size of informal sector in Brazil before after regulation" | H="IBER has 75% of market in 2022, could expect this to have increased"
    C  entered values: C=0.1  fmt 0%
[20] B="Decrease of size of informal recycling due to regulations" | H="Should check what happened in Brazil, I think it was about this size. Additionally: Mark stevenson made a judgementcall, that this would happen if taxes are cut in India on this.. Hugo: This number should be at least 50%. Best info he got on this was a quote: "most was informal before", Now 75% of the battery recycling is going via IBER. Also, Pure Earth states about 80% https://www.google.com/url…"
    C  =1-C19/C18   <- as written in C20  fmt 0%
        values: C=0.8
[21] B="Undiscounted decrease of total ULAB burden due to regulations"
    C  =C17*C20   <- as written in C21  fmt 0%
        values: C=0.64
[22] A="Discounts"
[23] B="Improvement not being as large/effective in other countries (potentially as the problem at the start wasnt as big, i.e. the informal sector was smaller to start with)" | G="Just intution, I consider this quite a big discount (thus being conservative)"
    C  entered values: C=0.15  fmt 0%
[24] B="Decrease of informal leads to an increase in formal (which is better, but still not great)" | G="Because informal is in populated area's and in so many more places"
    C  entered values: C=0.05  fmt 0%
[25] B="When informal recyclers are gone: site is still contaminated indefenitely (untill cleaned)" | G="Impact comes from Informal recyclers not relocating and no new informal recyclers starting. Carlos explained that as part of the Brazil legislation, one needs to clean up the plot before it can be used. Therefore, this is much a smaller problem. Updated the discount from 70% to 40%, as i expect this legislation not to be watertight, and potentially now viable to introduce in other countries."
    C  entered values: C=0.4  fmt 0%
[26] B="Growth of the ULAB market in the upcoming years" | G="Take 4% growth. This is quick and dirty, should put this in a proper model"
    C  =-average(1.04^7,1)+1   <- as written in C26  fmt 0%
        values: C=-0.1579658896
[27] A="Decrease of total ULAB burden of a country when policies are improved substantially"
    C  =C21*(1-C23)*(1-C24)*(1-C25)*(1-C26)   <- as written in C27  fmt 0%
        values: C=0.3590620631
[29] A="Decrease of DALY burden when policies are implemented" | F="DALY"
    C:E  =C13*$C$27   <- as written in C29  fmt #,##0
        values: C=128330.4312, D=5056.676433, E=8562.146644
[31] A="Probability of succes (improved policies are adopted)" | G="Intuition"
    C:E  entered values: C=0.05, D=0.4, E=0.35  fmt 0%
[32] A="Discount for enforcement not being as good as in Brazil" | G="Intuition"
    C:E  entered values: C=0.99, D=0.1, E=0.2  fmt 0%
[33] A="Expected decrease of DALY burden with advocacy initiative" | F="DALY"
    C:E  =C29*C31*(1-C32)   <- as written in C33  fmt #,##0
        values: C=64.1652156, D=1820.403516, E=2397.40106
[35] A="Years of counterfactual impact" | F="Years" | G="Intuition, also given LEAF things might move a bit quicker"
    C  entered values: C=7
    D:E  =C35   <- as written in D35
        values: D=7, E=7
[36] A="Discount for time discounting" | F="%" | G="Quick number to finish the calculation"
    C:E  entered values: C=0.85, D=0.85, E=0.85  fmt 0%
[37] A="Total NPV Daly averted" | F="DALY"
    C:E  =C33*C35*C36   <- as written in C37  fmt #,##0
        values: C=381.7830328, D=10831.40092, E=14264.53631
[39] A="Cost for the charity at scale" | F="$"
    C  ='Main CEA - Top down GBD'!B14   <- as written in C39  (pattern 1 of 2 in this row)  fmt [$$]#,##0
        values: C=#REF!
    D:E  =C39   <- as written in D39  (pattern 2 of 2 in this row)  fmt [$$]#,##0
        values: D=#REF!, E=#REF!
[40] A="Years needed for advocacy work" | F="Amount" | G="Intuition, this might be optimistic?"
    C  entered values: C=3
    D:E  =C40   <- as written in D40
        values: D=3, E=3
[41] A="Total costs" | F="$"
    C:E  =C39*C40   <- as written in C41  fmt [$$]#,##0
        values: C=#REF!, D=#REF!, E=#REF!
[43] A="Cost-effectiveness (Dollar per daly)" | F="$/Daly"
    C:E  =C41/C37   <- as written in C43
        values: C=#REF!, D=#REF!, E=#REF!
[46] A="Remarks"
[47] B="Consider looking at the CEA of Pure Earth by Givewell: https://docs.google.com/spreadsheets/d/1x0BchpoMphvAqSe71hJqM2gBByeRIf2oaz3WGVrVdow/edit?gid=109713399#gid=109713399"
```
