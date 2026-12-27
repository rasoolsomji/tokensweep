# CEA treatment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Psilocybin-assisted therapy for MDD cost-effectiveness analysis of treatment" | B="90% LB" [note] | C="Best guess estimate" | D="90% UB" [note] | E="Sources"
[2] A="Average placebo-controlled standardised reduction in HAM-D score per participant d, conditional on d >= 0.3" [note] | E="Bayesian analysis" | F="Cipriani et al. 2018" [note] | G="Cuijpers et al. 2014" [note]
    B  =median('Bayesian effect size'!O4,'Non-Bayesian effect size'!E9)   <- as written in B2  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.314
    C  =median('Bayesian effect size'!N4,'Non-Bayesian effect size'!D9)   <- as written in C2  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.566
    D  =median('Bayesian effect size'!P4,'Non-Bayesian effect size'!F9)   <- as written in D2  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.9475
[3] A="Average placebo-controlled reduction in HAM-D score per participant, conditional on d >=0.3" | E="Bayesian analysis" | F="Calculation"
    C  ='Bayesian effect size'!G25*C2   <- as written in C3  fmt 0.00
        values: C=2.769663302
[5] A="Minimum HAM-D score"
    C  entered values: C=0
    E  =HYPERLINK("https://academic.oup.com/occmed/article/65/4/340/1377801","The Hamilton Rating Scale for Depression, Occupational Medicine, 2015")   <- as written in E5  (pattern 1 of 2 in this row)
        values: E=The Hamilton Rating Scale for Depression…
    F  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pubmed/6080235","Hamilton 1967")   <- as written in F5  (pattern 2 of 2 in this row)
        values: F=Hamilton 1967
    D  EMPTY (no value, no formula)
[6] A="Maximum HAM-D score"
    C  entered values: C=52
    E  =HYPERLINK("https://academic.oup.com/occmed/article/65/4/340/1377801","The Hamilton Rating Scale for Depression, Occupational Medicine, 2015")   <- as written in E6  (pattern 1 of 2 in this row)
        values: E=The Hamilton Rating Scale for Depression…
    F  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pubmed/6080235","Hamilton 1967")   <- as written in F6  (pattern 2 of 2 in this row)
        values: F=Hamilton 1967
    D  EMPTY (no value, no formula)
[7] A="Cutoff HAM-D score for severe major depressive disorder"
    C  entered values: C=24
    E  =HYPERLINK("https://www.sciencedirect.com/science/article/abs/pii/S0165032713003017?via%3Dihub","Zimmerman et al. 2013")   <- as written in E7  fmt #,##0.00
        values: E=Zimmerman et al. 2013
[8] A="Typical HAM-D score for severe major depressive disorder" [note] | E="Carhart-Harris et al. 2018" | F="Calculation"
    C  =(C6+C7)/2-10   <- as written in C8
        values: C=28
[9] A="DALY weighting of severe major depressive disorder"
    C  entered values: C=0.658
    E  =HYPERLINK("http://ghdx.healthdata.org/record/global-burden-disease-study-2016-gbd-2016-disability-weights","Global Burden of Disease Study 2016 (GBD 2016) Disability Weights")   <- as written in E9
        values: E=Global Burden of Disease Study 2016 (GBD…
[10] A="DALY weighting per point on HAM-D scale" | E="Calculation"
    C  =C9/(C8-C5)   <- as written in C10  fmt 0.000
        values: C=0.0235
[12] A="Health benefits per participant directly post-treatment in expectation, conditional on d >= 0.3 (DALYs)" | E="Calculation"
    C  =C3*C10   <- as written in C12  fmt 0.000
        values: C=0.06508708759
[14] A="Yearly retention rate of benefits" | E="Reay et al. 2012" | F="MAPS CEA"
    B:D  entered values: B=0.5, C=0.75, D=0.9  fmt #,##0.00
[15] A="Retention multiplier" [note] | E="Calculation"
    C  =1/(1-C14)*(1+C14)/2   <- as written in C15  fmt 0.0000
        values: C=3.5
[16] A="Total DALYs averted per participant, conditional on d >= 0.3" | E="Calculation"
    C  =C15*C12   <- as written in C16  fmt 0.0000
        values: C=0.2278048066
[18] A="Cost of treatment per participant at scale" | E="Conversation with Usona 04-11-2019"
    B:D  entered values: B=10000, C=3000, D=1000  fmt "$"#,##0
[20] A="Cost-effectiveness of treatment, conditional on d >= 0.3 (DALYs per million dollars)" | E="Calculation" | F="Guesstimate model"
    C  =C16/C18*1000000   <- as written in C20  fmt #,##0
        values: C=75.93493553
```
