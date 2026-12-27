# CEA European Medicines Agency a

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MDMA-assisted psychotherapy for PTSD cost-effectiveness analysis of drug development" | B="90% LB" | C="Best guess estimate" | D="90% UB" | E="Source"
[2] A="European Economic Area (EEA) and UK population in 2020" [note] | E="countryeconomy.com"
    C  entered values: C=525500000  fmt #,##0
[3] A="Population of European countries in which MAPS has Phase 3 sites" [note] | E="Our World in Data"
    C  =1000000*(83.78+67.89+17.14+10.71+10.2+5.54+5.42)   <- as written in C3  fmt #,##0
        values: C=200680000
[4] A="Yearly PTSD prevalence in countries in which MAPS has Phase 3 sites" | E="Estimate informed by available data"
    B  entered values: B=0.01  fmt 0%
    C  ='Europe PTSD prevalence estimate'!C15   <- as written in C4  fmt 0.00%
        values: C=0.0163116806
    D  entered values: D=0.035  fmt 0.00%
[5] A="Yearly PTSD prevalence in countries in which MAPS does not have Phase 3 sites" | E="Estimate informed by available data"
    B,D  entered values: B=0.004, D=0.035  fmt 0.00%
    C  ='Europe PTSD prevalence estimate'!C26   <- as written in C5  fmt 0.00%
        values: C=0.01055384985
[6] A="Yearly number of people with PTSD in Phase 3 countries" | E="Calculation"
    C  =C4*C3   <- as written in C6  fmt #,##0
        values: C=3273428.064
[7] A="Yearly number of people with PTSD in non-Phase 3 countries" | E="Calculation"
    C  =C5*(C2-C3)   <- as written in C7  fmt #,##0
        values: C=3428101.509
[8] A="Yearly fraction of people in the EEA and UK with PTSD receiving minimally adequate treatment" | E="Usona CEA"
    B:D  entered values: B=0.13, C=0.266, D=0.45
[9] A="Yearly fraction of people with PTSD in Phase 3 countries currently receiving minimally adequate treatment that will receive MDMA-assisted therapy after roll-out, conditional on d >= 0.3" [note] | E="Subjective estimate"
    B:D  ='CEA US, Canada, Israel approval'!B13   <- as written in B9  fmt 0.000
        values: B=0.01, C=0.1, D=0.3
[10] A="Yearly fraction of people with PTSD in non-Phase 3 countries currently receiving minimally adequate treatment that will receive MDMA-assisted therapy after roll-out, conditional on d >= 0.3" [note] | E="Subjective estimate"
    B,D  entered values: B=0.003, D=0.1
    C  entered values: C=0.03  fmt 0.000
[11] A="Yearly fraction of people with PTSD in Phase 3 countries receiving MDMA-assisted therapy after roll-out, conditional on d >= 0.3" | E="Calculation"
    C  =C9*C$8   <- as written in C11  fmt #,##0.000
        values: C=0.0266
[12] A="Yearly fraction of people with PTSD in non-Phase 3 countries receiving MDMA-assisted therapy after roll-out, conditional on d >= 0.3" | E="Calculation"
    C  =C10*C$8   <- as written in C12  fmt #,##0.000
        values: C=0.00798
[13] A="Yearly amount of MDMA-assisted therapy treatments after roll-out due to MAPS's drug development, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C11*C6+C12*C7   <- as written in C13  fmt #,##0
        values: C=114429.4365
[15] A="Number of years roll-out is advanced by filling funding gap MAPS by 1 July 2021" | E="Communication with MAPS 18 July 2020" | F="MAPS IRS Form 990: 2018"
    B:D  entered values: B=0.5, C=1.2, D=2
[16] A="Additional treatments due to filling funding gap MAPS by 1 July 2021" [note] | E="Calculation"
    C  =C13*C15   <- as written in C16  fmt #,##0
        values: C=137315.3238
[18] A="Cost of treatment per participant at scale" | E="Communication with MAPS 18 July 2020"
    B:D  entered values: B=15000, C=10000, D=6000  fmt "$"#,##0
[19] A="Additional treatment cost due to filling funding gap MAPS by 1 July 2021" | E="Calculation"
    C  =C16*C18   <- as written in C19  fmt "$"#,##0
        values: C=1373153238
[20] A="Cost-effectiveness of counterfactual healthcare spending (DALYs-equivalent per million dollars)" [note] | E="Neumann et al. 2014" [note] | F="Feng et al. 2020" [note]
    B  =1/50000*1000000   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=20
    C  =1/100000*1000000   <- as written in C20  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=10
    D  entered values: D=5  fmt #,##0
[22] A="DALYs-equivalent averted per treatment of MDMA-assisted therapy, conditional on d >= 0.3" | E="CEA treatment"
    C  ='CEA treatment'!C23   <- as written in C22  fmt 0.0000
        values: C=0.2287451285
[24] A="Total DALYs-equivalent averted due to filling funding gap MAPS by 1 July 2021, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C22*C16   <- as written in C24  fmt #,##0
        values: C=31410.2114
[25] A="DALYs-equivalent added due to filling funding gap MAPS by 1 July 2021, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C19*C20/1000000   <- as written in C25  fmt #,##0
        values: C=13731.53238
[26] A="Net DALYs averted due to filling funding gap MAPS by 1 July 2021, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C24-C25   <- as written in C26  fmt #,##0
        values: C=17678.67901
[28] A="Years until MDMA-assisted therapy is rolled out in Europe, conditional on this happening, conditional on d >= 0.3" | E="Communication with MAPS 8 August 2020"
    B:D  entered values: B=12, C=10, D=8  fmt 0
[29] A="Years until MDMA-assisted therapy is rolled out in the US, Canada and Israel, conditional on this happening, conditional on d >= 0.3"
    B:D  ='CEA US, Canada, Israel approval'!B30   <- as written in B29  fmt 0
        values: B=9, C=7, D=6
[30] A="Yearly discount rate for inherent uncertainty of prediction, conditional on d >= 0.3" [note]
    B:D  entered values: B=0.275, C=0.125, D=0.05
    E  =HYPERLINK("https://docs.google.com/spreadsheets/d/1AVbQ4uV18A8DbFQACCI6vkqWBNYlKWpIIMyZDzKLkcM/edit#gid=511184847","Action for Happiness CEA")   <- as written in E30  fmt #,##0.00
        values: E=Action for Happiness CEA
[31] A="Yearly discount rate for inherent uncertainty of prediction, conditional on d >= 0.3 and successful roll out in the US, Canada and Israel" [note]
    B:D  entered values: B=0.1, C=0.05, D=0.02
[32] A="Net DALYs-equivalent averted due to filling funding gap MAPS by 1 July 2021, conditional on d >= 0.3, undiscounted for other donors stepping in" | E="Calculation"
    C  =C26*exp(-C29*C30-(C28-C29)*C31)   <- as written in C32  fmt #,##0
        values: C=6343.047543
[34] A="Funding gap MAPS funding opportunity" | E="Communication with MAPS 8 August 2020"
    C  entered values: C=5700000  fmt "$"#,##0
[36] A="Probability of other donors stepping in to fill funding gap MAPS by 1 July 2021 if FP members don't, conditional on d >= 0.3" | E="MAPS website 21 July 2020"
    B:D  entered values: B=0.95, C=0.85, D=0.7
[37] A="Average cost-effectiveness of counterfactual alternative donor spending, conditional on d >= 0.3 (DALYs-equivalent per million dollars)" [note] | E="GiveWell CEAs 2019" [note]
    B  =C20   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=10
    C  =C20*10   <- as written in C37  (pattern 2 of 2 in this row)
        values: C=100
    D  entered values: D=400
[38] A="Extra funds needed for MAPS to get to roll-out after current funding gap is filled, conditional on d >= 0.3" | E="Communication with MAPS 8 August 2020"
    B:D  entered values: B=33000000, C=26000000, D=20000000  fmt "$"#,##0
[39] A="DALYs-equivalent added due to extra funds being donated to MAPS to get to roll-out after current funding gap is filled, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C38*C37/1000000   <- as written in C39  fmt #,##0
        values: C=2600
[40] A="DALYs-equivalent averted by alternative donors not stepping in to fill funding gap MAPS by 1 July 2021, conditional on that they would if FP members don't fill the funding gap, conditional on d >= 0.3" | E="Calculation"
    C  =C34*C37/1000000   <- as written in C40  fmt #,##0
        values: C=570
[41] A="Net DALYs-equivalent averted due to filling funding gap MAPS by 1 July 2021, conditional on d >= 0.3" | E="Calculation"
    C  =((1-C36)*(C32-C39)+C36*(C32-C39))-((1-C36)*0+C36*(C32-C39-C40))   <- as written in C41  fmt #,##0
        values: C=1045.957131
[43] A="Probability of d >= 0.3" [note] | E="Bayesian analysis"
    C  =median('BA effect size'!M4,'Non-Bayesian effect size'!C9)   <- as written in C43  fmt 0.00
        values: C=0.4645
[44] A="Net DALYs-equivalent averted due to filling funding gap MAPS by 1 July 2021" [note] | E="Calculation"
    C  =C41*C43   <- as written in C44  fmt #,##0
        values: C=485.8470876
[46] A="Cost-effectiveness of filling funding gap MAPS by 1 July 2021 (DALYs-equivalent per million dollars)" | E="Calculation"
    C  =C44/C34*1000000   <- as written in C46  fmt #,##0
        values: C=85.23633115
[47] A="Cost per DALY-equivalent from filling funding gap MAPS by 1 July 2021" | E="Calculation"
    C  =1/(C46/1000000)   <- as written in C47  fmt "$"#,##0
        values: C=11732.08638
```
