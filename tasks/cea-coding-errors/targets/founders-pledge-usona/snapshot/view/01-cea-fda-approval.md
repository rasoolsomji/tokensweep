# CEA FDA approval

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Psilocybin-assisted therapy for MDD cost-effectiveness analysis of drug development" | B="90% LB" [note] | C="Best guess estimate" | D="90% UB" [note] | E="Sources"
[2] A="US population in 2019" | E="Our World In Data"
    C  entered values: C=329060000  fmt #,##0
[3] A="Yearly fraction of people with MDD in the US"
    C  entered values: C=0.063
    E  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5288082/","Thornicroft et al. 2017, Table 1")   <- as written in E3  fmt #,##0.00
        values: E=Thornicroft et al. 2017, Table 1
[4] A="Yearly amount of people with MDD in the US" | E="Calculation"
    C  =C2*C3   <- as written in C4  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=20730780
    F  =HYPERLINK("https://www.samhsa.gov/data/sites/default/files/cbhsq-reports/NSDUHDetailedTabs2017/NSDUHDetailedTabs2017.htm#tab8-57A","US National Survey on Drug Use and Health, 2017, Table 8.57A")   <- as written in F4  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=US National Survey on Drug Use and Healt…
[5] A="Yearly fraction of people with MDD in the US receiving minimally adequate treatment" [note]
    B:D  entered values: B=0.2, C=0.266, D=0.35
    E  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5288082/","Thornicroft et al. 2017, Table 1")   <- as written in E5  fmt #,##0.00
        values: E=Thornicroft et al. 2017, Table 1
[6] A="Yearly fraction of people with MDD in the US receiving minimally adequate treatment that will receive psilocybin-assisted therapy after roll-out, conditional on d >= 0.3" | E="Subjective estimate"
    B:D  entered values: B=0.01, C=0.1, D=0.3
[7] A="Yearly fraction of people with MDD in the US receiving psilocybin-assisted therapy after roll-out, conditional on d >= 0.3" | E="Calculation"
    C  =C5*C6   <- as written in C7
        values: C=0.0266
[8] A="Yearly amount of people with MDD in the US receiving psilocybin-assisted therapy after roll-out, conditional on d >= 0.3" | E="Calculation"
    C  =C4*C7   <- as written in C8  fmt #,##0
        values: C=551438.748
[9] A="Probability of Compass Pathways completing TRD drug development before Usona completes MDD drug development, conditional on d >= 0.3" [note] | E="Compass Pathways"
    B:D  entered values: B=0.9, C=0.8, D=0.6
[10] A="Fraction of MDD patients who have TRD" | E="Fife et al. 2018" [note] | F="Wiles et al. 2014, chapter 8" [note]
    B:D  entered values: B=0.5, C=0.3, D=0.1
[11] A="Yearly amount of psilocybin-assisted therapy treatments after roll-out due to Usona's drug development, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C$8*(1-C$9*C$10)   <- as written in C11  fmt #,##0
        values: C=419093.4485
[13] A="Number of years roll-out for psilocybin-assisted therapy for MDD is advanced by filling funding gap Usona by 31 December 2020, conditional on d >= 0.3" | E="Communication with Usona 22 July 2020" | F="Communication with Usona 9 June 2020"
    B:D  entered values: B=0.5, C=1.5, D=2.5
[14] A="Additional treatments due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C11*C13   <- as written in C14  fmt #,##0
        values: C=628640.1727
[16] A="Cost of treatment per participant at scale" | E="Communication with Usona 4 November 2019"
    B:D  entered values: B=10000, C=3000, D=1000  fmt "$"#,##0
[17] A="Additional treatment costs due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3" | E="Calculation"
    C  =C14*C16   <- as written in C17  fmt "$"#,##0
        values: C=1885920518
[18] A="Cost-effectiveness of counterfactual healthcare spending (DALYs-equivalent per million dollars)" [note] | E="Neumann et al. 2014" [note] | F="Feng et al. 2020" [note]
    B  =1/50000*1000000   <- as written in B18  (pattern 1 of 2 in this row)
        values: B=20
    C  =1/100000*1000000   <- as written in C18  (pattern 2 of 2 in this row)
        values: C=10
    D  entered values: D=5  fmt #,##0
[20] A="DALYs-equivalent averted per treatment of psilocybin-assisted therapy, conditional on d >= 0.3" | E="CEA treatment"
    C  ='CEA treatment'!C16   <- as written in C20  fmt 0.0000
        values: C=0.2278048066
[22] A="DALYs-equivalent averted due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C20*C14   <- as written in C22  fmt #,##0
        values: C=143207.253
[23] A="DALYs-equivalent added due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" [note] | E="Calculation"
    C  =C17*C18/1000000   <- as written in C23  fmt #,##0
        values: C=18859.20518
[24] A="Net DALYs averted due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3, undiscounted for uncertainty and other donors stepping in" | E="Calculation"
    C  =C22-C23   <- as written in C24  fmt #,##0
        values: C=124348.0478
[26] A="Years until psilocybin-assisted therapy is rolled out, conditional on this happening, conditional on d >= 0.3" | E="Communication with Usona 22 July 2020" | F="MAPS CEA"
    B:D  entered values: B=11, C=9, D=8  fmt 0
[27] A="Yearly discount rate for inherent uncertainty of prediction, conditional on d >= 0.3" [note]
    B:D  entered values: B=0.275, C=0.125, D=0.05
    E  =HYPERLINK("https://docs.google.com/spreadsheets/d/1AVbQ4uV18A8DbFQACCI6vkqWBNYlKWpIIMyZDzKLkcM/edit#gid=511184847","Action for Happiness CEA")   <- as written in E27  fmt #,##0.00
        values: E=Action for Happiness CEA
[28] A="Net DALYs-equivalent averted due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3, undiscounted for other donors stepping in" | E="Calculation"
    C  =C24*exp(-C26*C27)   <- as written in C28  fmt #,##0
        values: C=40369.90052
[30] A="Funding gap Usona funding opportunity"
    C  entered values: C=6500000  fmt "$"#,##0
[32] A="Probability of other donors stepping in to fill funding gap Usona by 31 December 2020 if FP members don't, conditional on d >= 0.3" | E="Communication with Usona 22 July 2020" | F="MAPS CEA"
    B:D  entered values: B=0.9, C=0.8, D=0.65
[33] A="Average cost-effectiveness of counterfactual alternative donor spending, conditional on d >= 0.3 (DALYs-equivalent per million dollars)" [note] | E="GiveWell CEAs 2019" [note]
    B  =C18   <- as written in B33  (pattern 1 of 2 in this row)
        values: B=10
    C  =C18*10   <- as written in C33  (pattern 2 of 2 in this row)
        values: C=100
    D  entered values: D=400
[34] A="Extra funds needed for Usona to get to roll-out after current funding gap is filled, conditional on d >= 0.3" | E="Communication with Usona 22 July 2020"
    B:D  entered values: B=50000000, C=40000000, D=32000000  fmt "$"#,##0
[35] A="DALYs-equivalent added due to extra funds being donated to Usona to get to roll-out after current funding gap is filled, conditional on d >= 0.3" [note] | E="Calculation"
    C  =C34*C33/1000000   <- as written in C35  fmt #,##0
        values: C=4000
[36] A="DALYs-equivalent averted by alternative donors not stepping in to fill funding gap Usona by 31 December 2020, conditional on that they would if FP members don't fill the funding gap, conditional on d >= 0.3" | E="Calculation"
    C  =C30*C33/1000000   <- as written in C36  fmt #,##0
        values: C=650
[37] A="Net DALYs-equivalent averted due to filling funding gap Usona by 31 December 2020, conditional on d >= 0.3" | E="Calculation"
    C  =(1-C32)*(C28-C35)+C32*C36   <- as written in C37  fmt #,##0
        values: C=7793.980104
[39] A="Probability of d >= 0.3" [note] | E="Bayesian analysis"
    C  =median('Bayesian effect size'!M4,'Non-Bayesian effect size'!C9)   <- as written in C39  fmt 0.00
        values: C=0.4145
[40] A="Net DALYs-equivalent averted due to filling funding gap Usona by 31 December 2020" [note] | E="Calculation"
    C  =C37*C39   <- as written in C40  fmt #,##0
        values: C=3230.604753
[42] A="Cost-effectiveness of filling funding gap Usona by 31 December 2020 (DALYs-equivalent per million dollars)" | E="Calculation"
    C  =C40/C30*1000000   <- as written in C42  fmt #,##0
        values: C=497.0161159
[43] A="Cost per DALY-equivalent from filling funding gap Usona by 31 December 2020" | E="Calculation"
    C  =1/(C42/1000000)   <- as written in C43  fmt "$"#,##0
        values: C=2012.007193
```
