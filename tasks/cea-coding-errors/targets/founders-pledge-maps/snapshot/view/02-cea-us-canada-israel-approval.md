# CEA US, Canada, Israel approval

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MDMA-assisted psychotherapy for PTSD cost-effectiveness analysis of drug development" | B="90% LB" | C="Best guess estimate" | D="90% UB" | E="Source"
[2] A="US population in 2019" | E="Our World In Data"
    C  entered values: C=329060000  fmt #,##0
[3] A="Canadian population in 2019" | E="Our World In Data"
    C  entered values: C=37410000  fmt #,##0
[4] A="Israeli population in 2019" | E="Our World In Data"
    C  entered values: C=8520000  fmt #,##0
[5] A="Yearly fraction of people with PTSD in the US"
    C  entered values: C=0.036
    E  =HYPERLINK("https://www.nimh.nih.gov/health/statistics/post-traumatic-stress-disorder-ptsd.shtml","National Institute of Mental Health")   <- as written in E5  fmt #,##0.00
        values: E=National Institute of Mental Health
[6] A="Yearly fraction of people with PTSD in Canada"
    C  =9.2%/6.8%*3.6%   <- as written in C6  (pattern 1 of 3 in this row)  fmt 0.000
        values: C=0.04870588235
    E  =hyperlink("https://pubmed.ncbi.nlm.nih.gov/18801110/","Van Ameringen et al. 2008")   <- as written in E6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=Van Ameringen et al. 2008
    F  =HYPERLINK("https://www.nimh.nih.gov/health/statistics/post-traumatic-stress-disorder-ptsd.shtml","National Institute of Mental Health")   <- as written in F6  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: F=National Institute of Mental Health
    D  EMPTY (no value, no formula)
[7] A="Yearly fraction of people with PTSD in Israel" | E="Subjective estimate"
    C  =(C5+C6)/2   <- as written in C7  fmt 0.000
        values: C=0.04235294118
[8] A="Yearly number of people with PTSD in the US" | E="Calculation"
    C  =C2*C5   <- as written in C8  fmt #,##0
        values: C=11846160
[9] A="Yearly number of people with PTSD in Canada" | E="Calculation"
    C  =C3*C6   <- as written in C9  fmt #,##0
        values: C=1822087.059
[10] A="Yearly number of people with PTSD in Israel" | E="Calculation"
    C  =C4*C7   <- as written in C10  fmt #,##0
        values: C=360847.0588
[11] A="Yearly number of people with PTSD in the US, Canada and Israel" | E="Calculation"
    C  =C8+C9+C10   <- as written in C11  fmt #,##0
        values: C=14029094.12
[12] A="Yearly fraction of people in the US, Canada and Israel with PTSD receiving minimally adequate treatment" | E="Usona CEA"
    B:D  entered values: B=0.13, C=0.266, D=0.45
[13] A="Yearly fraction of people with PTSD in the US, Canada and Israel currently receiving minimally adequate treatment that will receive MDMA-assisted therapy after roll-out, conditional on d >= 0.3" | E="Subjective estimate"
    B:D  entered values: B=0.01, C=0.1, D=0.3
[14] A="Yearly fraction of people with PTSD in the US, Canada and Israel receiving MDMA-assisted therapy after roll-out, conditional on d >= 0.3" | E="Calculation"
    C  =C12*C13   <- as written in C14
        values: C=0.0266
[15] A="Yearly amount of MDMA-assisted therapy treatments after roll-out due to MAPS's drug development, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C11*C14   <- as written in C15  fmt #,##0
        values: C=373173.9035
[17] A="Number of years roll-out is advanced by filling funding gap MAPS by 10 September 2020" | E="Communication with MAPS 18 July 2020" | F="MAPS website 21 July 2020"
    B:D  entered values: B=0.5, C=1, D=1.5
[18] A="Additional treatments due to filling funding gap MAPS by 10 September 2020" [note] | E="Calculation"
    C  =C15*C17   <- as written in C18  fmt #,##0
        values: C=373173.9035
[20] A="Cost of treatment per participant at scale" | E="Elliot Marseille CEA via communication with MAPS 22 March 2020"
    B:D  entered values: B=10000, C=7686, D=5500  fmt "$"#,##0
[21] A="Additional treatment cost due to filling funding gap MAPS by 10 September 2020" | E="Calculation"
    C  =C18*C20   <- as written in C21  fmt "$"#,##0
        values: C=2868214623
[22] A="Cost-effectiveness of counterfactual healthcare spending (DALYs-equivalent per million dollars)" [note] | E="Neumann et al. 2014" [note] | F="Feng et al. 2020" [note]
    B  =1/50000*1000000   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=20
    C  =1/100000*1000000   <- as written in C22  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=10
    D  entered values: D=5  fmt #,##0
[24] A="DALYs-equivalent averted per treatment of MDMA-assisted therapy, conditional on d >= 0.3" | E="CEA treatment"
    C  ='CEA treatment'!C23   <- as written in C24  fmt 0.0000
        values: C=0.2287451285
[26] A="Total DALYs-equivalent averted due to filling funding gap MAPS by 10 September 2020, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C24*C18   <- as written in C26  fmt #,##0
        values: C=85361.71252
[27] A="DALYs-equivalent added due to filling funding gap MAPS by 10 September 2020, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C21*C22/1000000   <- as written in C27  fmt #,##0
        values: C=28682.14623
[28] A="Net DALYs averted due to filling funding gap MAPS by 10 September 2020, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C26-C27   <- as written in C28  fmt #,##0
        values: C=56679.56629
[30] A="Years until MDMA-assisted therapy is rolled out, conditional on this happening, conditional on d >= 0.3" | E="Communication with MAPS 6 June 2020"
    B:D  entered values: B=9, C=7, D=6  fmt 0
[31] A="Yearly discount rate for inherent uncertainty of prediction, conditional on d >= 0.3" [note]
    B:D  entered values: B=0.275, C=0.125, D=0.05
    E  =HYPERLINK("https://docs.google.com/spreadsheets/d/1AVbQ4uV18A8DbFQACCI6vkqWBNYlKWpIIMyZDzKLkcM/edit#gid=511184847","Action for Happiness CEA")   <- as written in E31  fmt #,##0.00
        values: E=Action for Happiness CEA
[32] A="Net DALYs-equivalent averted due to filling funding gap MAPS by 10 September 2020, conditional on d >= 0.3, undiscounted for other donors stepping in" | E="Calculation"
    C  =C28*exp(-C30*C31)   <- as written in C32  fmt #,##0
        values: C=23627.55848
[34] A="Funding gap MAPS funding opportunity" | E="MAPS website 21 July 2020"
    C  entered values: C=4400000  fmt "$"#,##0
[36] A="Probability of other donors stepping in to fill funding gap MAPS by 10 September 2020 if FP members don't, conditional on d >= 0.3" | E="MAPS website 21 July 2020"
    B:D  entered values: B=0.95, C=0.85, D=0.7
[37] A="Average cost-effectiveness of counterfactual alternative donor spending, conditional on d >= 0.3 (DALYs-equivalent per million dollars)" [note] | E="GiveWell CEAs 2019" [note]
    B  =C22   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10
    C  =C22*10   <- as written in C37  (pattern 2 of 2 in this row)
        values: C=100
    D  entered values: D=400
[38] A="Funds from match" | E="MAPS website"
    C  entered values: C=10000000  fmt "$"#,##0
[39] A="DALYs-equivalent added by match funding being spent on MAPS funding opportunity, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C38*C37/1000000   <- as written in C39  fmt #,##0
        values: C=1000
[40] A="DALYs-equivalent averted by alternative donors not stepping in to fill funding gap MAPS by 10 September 2020, conditional on that they would if FP members don't fill the funding gap, conditional on d >= 0.3" | E="Calculation"
    C  =C34*C37/1000000   <- as written in C40  fmt #,##0
        values: C=440
[41] A="Net DALYs-equivalent averted due to filling funding gap MAPS by 10 September 2020, conditional on d >= 0.3" | E="Calculation"
    C  =(1-C36)*(C32-C39)+C36*C40   <- as written in C41  fmt #,##0
        values: C=3768.133772
[43] A="Probability of d >= 0.3" [note] | E="Bayesian analysis"
    C  =median('BA effect size'!M4,'Non-Bayesian effect size'!C9)   <- as written in C43  fmt 0.00
        values: C=0.4645
[44] A="Net DALYs-equivalent averted due to filling funding gap MAPS by 10 September 2020" [note] | E="Calculation"
    C  =C41*C43   <- as written in C44  fmt #,##0
        values: C=1750.298137
[46] A="Cost-effectiveness of filling funding gap MAPS by 10 September 2020 (DALYs-equivalent per million dollars)" | E="Calculation"
    C  =C44/C34*1000000   <- as written in C46  fmt #,##0
        values: C=397.7950311
[47] A="Cost per DALY-equivalent from filling funding gap MAPS by 10 September 2020" | E="Calculation"
    C  =1/(C46/1000000)   <- as written in C47  fmt "$"#,##0
        values: C=2513.857443
```
