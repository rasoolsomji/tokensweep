# CEA treatment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MDMA-assisted psychotherapy for PTSD cost-effectiveness analysis of treatment" | B="90% LB" | C="Best guess estimate" | D="90% UB" | E="Sources"
[2] A="Average placebo-controlled standardised reduction in CAPS-IV score per participant d, conditional on d >= 0.3" [note] | E="Bayesian analysis" | F="Usona CEA" | G="Watts et al. 2013" [note]
    B  =median('BA effect size'!O4,'Non-Bayesian effect size'!E9)   <- as written in B2  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.3155
    C  =median('BA effect size'!N4,'Non-Bayesian effect size'!D9)   <- as written in C2  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.589
    D  =median('BA effect size'!P4,'Non-Bayesian effect size'!F9)   <- as written in D2  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=1.051
[3] A="Average placebo-controlled reduction in CAPS-IV score per participant, conditional on d >=0.3" | E="Bayesian analysis" | F="Calculation"
    C  ='BA effect size'!G24*C2   <- as written in C3  fmt 0.00
        values: C=10.26049577
[5] A="Minimum CAPS-IV score" | E="Blake et al. 2000"
    C  entered values: C=0
[6] A="Typical CAPS-IV score for PTSD" [note]
    C  entered values: C=84.5
    E  =hyperlink("https://pubmed.ncbi.nlm.nih.gov/31065731/","Mithoefer et al. 2019")   <- as written in E6  fmt #,##0.00
        values: E=Mithoefer et al. 2019
[7] A="DALY weighting of PTSD" | E="Freed et al. 2010" [note] | F="Haagsma et al.2011" [note] | G="Ock et al. 2016" [note]
    B:D  entered values: B=0.1, C=0.35, D=0.6
[8] A="DALY weighting per point on CAPS-IV scale" | E="Calculation"
    C  =C7/(C6-C5)   <- as written in C8  fmt 0.000
        values: C=0.004142011834
[10] A="Health benefits per participant directly post-treatment in expectation (DALYs), conditional on d >= 0.3" | E="Calculation"
    C  =C3*C8   <- as written in C10  fmt 0.000
        values: C=0.04249909491
[12] A="Average CAPS-IV score directly post-treatment" [note] | E="Jerome et al. 2020"
    C  entered values: C=40.2
[13] A="Yearly spontaneous remission rate" [note] | E="Morina et al. 2014" | F="Calculation"
    C  =1-0.56^(12/40)   <- as written in C13  fmt 0.00
        values: C=0.1596573457
[14] A="Yearly remission rate post-treatment" [note] | E="Jerome et al. 2020" | F="Calculation"
    C  =1-(35/40.2)^(2/3)   <- as written in C14  fmt 0.00
        values: C=0.08821034421
[15] A="Expected CAPS-IV score at 1 year follow-up due to spontaneous remission" [note] | E="Calculation"
    C  =C12*(1-C13)   <- as written in C15  fmt 0.00
        values: C=33.7817747
[16] A="Average CAPS-IV score 1 year post-treatment" [note] | E="Calculation"
    C  =C12*(1-C14)   <- as written in C16  fmt 0.00
        values: C=36.65394416
[17] A="Average absolute effect size loss from treatment to 1 year post-treatment" [note] | E="Calculation"
    C  =C16-C15   <- as written in C17  fmt 0.00
        values: C=2.872169461
[18] A="Average placebo-controlled reduction in CAPS-IV score per participant directly post-treatment" [note] | E="Mithoefer et al. 2019"
    C  entered values: C=22  fmt 0
[19] A="Yearly retention rate of benefits suggested by studies" [note] | E="Calculation"
    C  =1-C17/C18   <- as written in C19  fmt #,##0.00
        values: C=0.8694468427
[21] A="Yearly retention rate of benefits" | E="Subjective estimate"
    B:D  entered values: B=0.65, C=0.83, D=0.95  fmt #,##0.00
[22] A="Retention multiplier" [note] | E="Calculation"
    C  =1/(1-C21)*(1+C21)/2   <- as written in C22  fmt 0.0000
        values: C=5.382352941
[23] A="Total DALYs-equivalent averted per participant, conditional on d >= 0.3" | E="Calculation"
    C  =C22*C10   <- as written in C23  fmt 0.0000
        values: C=0.2287451285
[25] A="Cost of treatment per participant at scale" | E="Elliot Marseille CEA via communication with MAPS 22 March 2020"
    B:D  entered values: B=10000, C=7686, D=5500  fmt "$"#,##0
[27] A="Cost-effectiveness of treatment, conditional on d >= 0.3 (DALYs per million dollars)" | E="Calculation"
    C  =C23/C25*1000000   <- as written in C27  fmt #,##0
        values: C=29.76127095
```
