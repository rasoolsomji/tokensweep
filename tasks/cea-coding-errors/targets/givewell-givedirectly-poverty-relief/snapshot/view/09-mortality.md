# Mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Sense checks"
[2] A="How does the Egger et al. estimate triangulate with x-country correlations between u5 mortality and baseline consumption?"
[3] C="Source"
[4] A="u5 mortality rate during the trial" | C="Egger et al. (2024), Table 1"
    B  entered values: B=0.057  fmt 0.0%
[5] A="Reduction due to GD progam" | C=""Unconditional cash transfers (accounting for spillovers) lead to 48% fewer infant deaths before age one and 45% fewer child deaths before age five", Walker et al. (2025), page 1"
    B  entered values: B=0.45  fmt 0%
[6] A="Implied u5 mortality rate during GD program"
    B  =B4*(1-B5)   <- as written in B6  fmt 0.0%
        values: B=0.03135
[8] A="Household consumption in control group in Egger et al. (PPP)" | C="Egger et al. (2022), Table 1"
    B  entered values: B=2536  fmt "$"#,##0
[9] A="Size of transfer per household (PPP)" | C=""These households received a series of three transfers totaling KES 87,000, or USD 1871 PPP (USD 1000 nominal)", Egger et al. (2022), page 2"
    B  entered values: B=1871  fmt "$"#,##0
[10] A="Average household size"
    B  =Baseline!B4   <- as written in B10
        values: B=4.2
[11] A="Size of transfer per member (PPP)"
    B  =B9/B10   <- as written in B11  fmt "$"#,##0
        values: B=445.4761905
[12] A="Marginal propensity to consume" | C=""These estimates are broadly in line with what a simple model would imply from households’ marginal propensity to consume local value added, which we estimate to be approximately 0.76 over the study period", page 4"
    B  entered values: B=0.76
[13] A="Timing of follow-up (years)" | C=""The 5th/95th percentiles of timing ranged from 12 to 27 months, and the median survey was conducted 19 months after the experimental start month", Egger et al. (2022), page 7"
    B  entered values: B=1.5
[14] A="Consumption per capita (non-recipients)"
    B  =B8/B10   <- as written in B14  fmt "$"#,##0
        values: B=603.8095238
[15] A="Consumption per capita (recipients)"
    B  =B14+(B11*B12)/B13   <- as written in B15  fmt "$"#,##0
        values: B=829.5174603
[17] B="Year consumption estimate pertains to" | C="Annual consumption per capita (2017 PPP)" [note] | D="under-5 mortality rate (%)" [note]
[18] A="Egger et al - control" | B="2015-17"
    C  =B14   <- as written in C18  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=603.8095238
    D  =B4   <- as written in D18  (pattern 2 of 2 in this row)  fmt 0.0%
        values: D=0.057
[19] A="Egger et al - recipients" | B="2015-17"
    C  =B15   <- as written in C19  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=829.5174603
    D  =B6   <- as written in D19  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.03135
    E  =(D23-D19)/D23   <- as written in E19  (pattern 3 of 3 in this row)  fmt 0%
        values: E=0.3221797488
[20] A="Burundi"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A20,WB!$C$70:$C$524,0)),0)   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0
        values: B=2020
    C  =INDEX(WB!$R$70:$R$114,MATCH($A20,WB!$C$70:$C$524,0))*365   <- as written in C20  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=854.58326
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A20,UNICEF!$B$12:$B$211,0),MATCH($B20,UNICEF!$H$11:$R$11,0))/1000   <- as written in D20  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0542285
[21] A="Democratic Republic of the Congo"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A21,WB!$C$70:$C$524,0)),0)   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0
        values: B=2020
    C  =INDEX(WB!$R$70:$R$114,MATCH($A21,WB!$C$70:$C$524,0))*365   <- as written in C21  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=637.925465
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A21,UNICEF!$B$12:$B$211,0),MATCH($B21,UNICEF!$H$11:$R$11,0))/1000   <- as written in D21  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0808046
[22] A="Ethiopia"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A22,WB!$C$70:$C$524,0)),0)   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0
        values: B=2016
    C  =INDEX(WB!$R$70:$R$114,MATCH($A22,WB!$C$70:$C$524,0))*365   <- as written in C22  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1364.72989
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A22,UNICEF!$B$12:$B$211,0),MATCH($B22,UNICEF!$H$11:$R$11,0))/1000   <- as written in D22  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0598782
[23] A="Kenya"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A23,WB!$C$70:$C$524,0)),0)   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0
        values: B=2016
    C  =INDEX(WB!$R$70:$R$114,MATCH($A23,WB!$C$70:$C$524,0))*365   <- as written in C23  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1549.830515
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A23,UNICEF!$B$12:$B$211,0),MATCH($B23,UNICEF!$H$11:$R$11,0))/1000   <- as written in D23  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0462512
[24] A="Lesotho"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A24,WB!$C$70:$C$524,0)),0)   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0
        values: B=2017
    C  =INDEX(WB!$R$70:$R$114,MATCH($A24,WB!$C$70:$C$524,0))*365   <- as written in C24  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1694.839905
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A24,UNICEF!$B$12:$B$211,0),MATCH($B24,UNICEF!$H$11:$R$11,0))/1000   <- as written in D24  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.075958
[25] A="Madagascar"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A25,WB!$C$70:$C$524,0)),0)   <- as written in B25  (pattern 1 of 3 in this row)  fmt 0
        values: B=2013
    C  =INDEX(WB!$R$70:$R$114,MATCH($A25,WB!$C$70:$C$524,0))*365   <- as written in C25  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=580.591995
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A25,UNICEF!$B$12:$B$211,0),MATCH($B25,UNICEF!$H$11:$R$11,0))/1000   <- as written in D25  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0668041
[26] A="Mozambique"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A26,WB!$C$70:$C$524,0)),0)   <- as written in B26  (pattern 1 of 3 in this row)  fmt 0
        values: B=2020
    C  =INDEX(WB!$R$70:$R$114,MATCH($A26,WB!$C$70:$C$524,0))*365   <- as written in C26  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=765.08453
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A26,UNICEF!$B$12:$B$211,0),MATCH($B26,UNICEF!$H$11:$R$11,0))/1000   <- as written in D26  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0701006
[27] A="Malawi"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A27,WB!$C$70:$C$524,0)),0)   <- as written in B27  (pattern 1 of 3 in this row)  fmt 0
        values: B=2019
    C  =INDEX(WB!$R$70:$R$114,MATCH($A27,WB!$C$70:$C$524,0))*365   <- as written in C27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=755.317495
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A27,UNICEF!$B$12:$B$211,0),MATCH($B27,UNICEF!$H$11:$R$11,0))/1000   <- as written in D27  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0454005
[28] A="Rwanda"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A28,WB!$C$70:$C$524,0)),0)   <- as written in B28  (pattern 1 of 3 in this row)  fmt 0
        values: B=2017
    C  =INDEX(WB!$R$70:$R$114,MATCH($A28,WB!$C$70:$C$524,0))*365   <- as written in C28  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1126.68054
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A28,UNICEF!$B$12:$B$211,0),MATCH($B28,UNICEF!$H$11:$R$11,0))/1000   <- as written in D28  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0447029
[29] A="Tanzania"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A29,WB!$C$70:$C$524,0)),0)   <- as written in B29  (pattern 1 of 3 in this row)  fmt 0
        values: B=2018
    C  =INDEX(WB!$R$70:$R$114,MATCH($A29,WB!$C$70:$C$524,0))*365   <- as written in C29  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1202.58375
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A29,UNICEF!$B$12:$B$211,0),MATCH($B29,UNICEF!$H$11:$R$11,0))/1000   <- as written in D29  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0478895
[30] A="Uganda"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A30,WB!$C$70:$C$524,0)),0)   <- as written in B30  (pattern 1 of 3 in this row)  fmt 0
        values: B=2017
    C  =INDEX(WB!$R$70:$R$114,MATCH($A30,WB!$C$70:$C$524,0))*365   <- as written in C30  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1290.87141
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A30,UNICEF!$B$12:$B$211,0),MATCH($B30,UNICEF!$H$11:$R$11,0))/1000   <- as written in D30  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0500448
[31] A="Zambia"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A31,WB!$C$70:$C$524,0)),0)   <- as written in B31  (pattern 1 of 3 in this row)  fmt 0
        values: B=2015
    C  =INDEX(WB!$R$70:$R$114,MATCH($A31,WB!$C$70:$C$524,0))*365   <- as written in C31  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1085.66184
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A31,UNICEF!$B$12:$B$211,0),MATCH($B31,UNICEF!$H$11:$R$11,0))/1000   <- as written in D31  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0680389
[32] A="Zimbabwe"
    B  =ROUND(INDEX(WB!$I$70:$I$114,MATCH($A32,WB!$C$70:$C$524,0)),0)   <- as written in B32  (pattern 1 of 3 in this row)  fmt 0
        values: B=2017
    C  =INDEX(WB!$R$70:$R$114,MATCH($A32,WB!$C$70:$C$524,0))*365   <- as written in C32  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=1609.359825
    D  =INDEX(UNICEF!$H$12:$R$211,MATCH($A32,UNICEF!$B$12:$B$211,0),MATCH($B32,UNICEF!$H$11:$R$11,0))/1000   <- as written in D32  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.0557896
```
