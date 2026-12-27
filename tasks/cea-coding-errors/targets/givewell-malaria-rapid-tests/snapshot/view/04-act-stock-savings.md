# ACT stock savings

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Approach #1 for calculating value of ACT stocks preserved"
[2] C="Nigeria" | D="Notes"
[3] A="Cost" | D="From Main CEA"
    C  =Main!C4   <- as written in C3  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=842000
[5] A="Total ACTs used (no mRDTs)" | D="Calculation"
    C  =Main!C10*Main!C37   <- as written in C5  fmt #,##0
        values: C=1825219.869
[6] A="Total ACTs used (w mRDTs)" | D="Calculation"
    C  =(Main!C29+Main!C30)*Main!C48+(Main!C33+Main!C34)*Main!C49   <- as written in C6  fmt #,##0
        values: C=1074167.426
[8] A="ACTs saved" | D="Calculation"
    C  =C5-C6   <- as written in C8  fmt #,##0
        values: C=751052.4431
[9] A="Percent of those ACTs that are not lost to e.g. waste, expiration" | D="GiveWell guesstimate"
    C  entered values: C=0.85  fmt 0%
[10] A="Percent of non-lost ACTs used for people who actually have malaria" | D="GiveWell guesstimate"
    C  entered values: C=0.4  fmt 0%
[11] A="Proportion of ACTs used on people with malaria, who otherwise would not have treatment" | D="GiveWell guesstimate"
    C  entered values: C=0.35  fmt 0%
[12] A="Number of ACTs used on people with malaria, who counterfactually would not recieve ACT treatment" | D="Calculation"
    C  =C8*C9*C10*C11   <- as written in C12  fmt #,##0
        values: C=89375.24073
[14] A="CFR for untreated malaria" | D="Calculation"
    C  ='Simple BOTEC'!D10   <- as written in C14  fmt 0.0%
        values: C=0.005795701939
[15] A="Efficacy of treatment" | D="Calculation"
    C  ='Simple BOTEC'!D9   <- as written in C15  fmt 0%
        values: C=0.84
[16] A="Deaths averted" | D="Calculation"
    C  =C12*C14*(100%-C15)   <- as written in C16  fmt 0
        values: C=82.87876095
[18] A="Cost per death averted" | D="Calculation"
    C  =C3/C16   <- as written in C18  fmt 0
        values: C=10159.41829
[19] A="Average units of value per death averted" | D="From Simple CEA"
    C  ='Simple BOTEC'!C16   <- as written in C19  fmt 0
        values: C=83.9595935
[20] A="Total units of value generated" | D="Calculation"
    C  =C16*C19   <- as written in C20  fmt 0
        values: C=6958.467079
[21] A="Initial cost-effectiveness estimate" | D="Calculation"
    C  =C16*C19/C3/0.0033545   <- as written in C21  fmt #,##0.00
        values: C=2.463619819
[22] A="Adjustments" | D="From Simple CEA"
    C  ='Simple BOTEC'!C18   <- as written in C22  fmt 0.00%
        values: C=0.01075477622
[23] A="Final cost-effectiveness estimate" | D="Calculation"
    C  =C21*(100%+C22)   <- as written in C23  fmt 0.00
        values: C=2.490115499
[24] A="Implied adjustment for ACT stocks preserved" | D="Calculation"
    C  =C20/sum(Main!C118:C119)   <- as written in C24  fmt 0%
        values: C=0.1496460531
[26] A="Approach #2 for calculating value of ACT stocks preserved" | C="Nigeria"
[27] A="Baseline probability of a one-week stockout during a two-month period" | D="GiveWell guesstimate"
    C  entered values: C=0.15  fmt 0%
[28] A="Two months of RDT procurement reduces risk of a one-week stockout by x %" | D="RDTs reduce ACT consumption by 42%, so we reason that they could reduce stockout risk proportionally"
    C  =C8/C5   <- as written in C28  fmt 0%
        values: C=0.4114860111
[30] A="Number of true malaria patients who attend facilities in average week" | D="From Main CEA"
    C  =sum(Main!C29:C30)/8   <- as written in C30  fmt #,##0
        values: C=103467.0708
[31] A="...under 5" | D="From Main CEA"
    C  =Main!C29/8   <- as written in C31  fmt #,##0
        values: C=17257.05048
[32] A="...over 5" | D="From Main CEA"
    C  =Main!C30/8   <- as written in C32  fmt #,##0
        values: C=86210.02032
[34] A="Untreated CFR malaria"
[35] A="...under 5" | D="From Main CEA"
    C  =Main!C78   <- as written in C35  fmt 0.00%
        values: C=0.009982785533
[36] A="...over 5" | D="From Main CEA"
    C  =Main!C79   <- as written in C36  fmt 0.00%
        values: C=0.004957554439
[38] A="Share of true malaria cases who receive ACTs when they are in stock" | D="From Main CEA"
    C  =Main!C48   <- as written in C38  fmt 0%
        values: C=0.8054166667
[39] A="ACT effectiveness" | D="From Main CEA"
    C  =Main!C40   <- as written in C39  fmt 0%
        values: C=0.84
[41] A="Deaths averted by preventing a stock out"
[42] A="...under 5" | D="Calculation"
    C  =C31*C35*C38*C39   <- as written in C42  fmt 0
        values: C=116.5515917
[43] A="...over 5" | D="Calculation"
    C  =C32*C36*C38*C39   <- as written in C43  fmt 0
        values: C=289.1512924
[45] A="Expected deaths averted by RDT use"
[46] A="...under 5" | D="Calculation"
    C  =C27*C28*C42   <- as written in C46  fmt #,##0
        values: C=7.193902434
[47] A="...over 5" | D="Calculation"
    C  =C27*C28*C43   <- as written in C47  fmt #,##0
        values: C=17.84725678
[49] A="Moral weight for averting the death of"
[50] A="... children under 5" | D="From Main CEA"
    C  =Main!C116   <- as written in C50  fmt 0
        values: C=116.2526158
[51] A="... people over the age of 5" | D="From Main CEA"
    C  =Main!C117   <- as written in C51  fmt 0
        values: C=73.19140463
[52] A="Total units of value for under 5 deaths averted" | D="Calculation"
    C  =C50*C46   <- as written in C52  fmt #,##0
        values: C=836.3099757
[53] A="Total units of value for over 5 deaths averted" | D="Calculation"
    C  =C51*C47   <- as written in C53  fmt #,##0
        values: C=1306.265793
[54] A="Units of value generated per dollar spent" | D="Calculation"
    C  =SUM(C52,C53)/Main!C4   <- as written in C54  fmt 0.0000
        values: C=0.002544626803
[55] A="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | D="From Main CEA"
    C  entered values: C=0.0033545  fmt 0.000
[56] A="Initial cost-effectiveness" | D="Calculation"
    C  =C54/C55   <- as written in C56  fmt 0.00
        values: C=0.7585711145
[57] A="Implied adjustment for ACT stocks preserved" | D="Calculation"
    C  =sum(C52:C53)/sum(Main!C118:C119)   <- as written in C57  fmt 0%
        values: C=0.04607739083
```
