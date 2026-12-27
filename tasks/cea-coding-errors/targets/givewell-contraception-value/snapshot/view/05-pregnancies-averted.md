# Pregnancies averted

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Unintended pregnancies averted per year of modern contraception"
[2] A="Approach" | B="Value" | C="Notes"
[3] A="Model using survey data from low- and middle-income countries (more)" | C="Refer to "Adjusted pregnancies averted model using surveys" sheet"
    B  ='Adjusted pregnancies averted mo'!B10   <- as written in B3  fmt 0.00
        values: B=0.3362242585
[4] A="Study estimates from low- and middle-income countries (more)" | C="Refer to "Pregnancies averted studies" sheet"
    B  ='Pregnancies averted studies'!B10   <- as written in B4  fmt 0.00
        values: B=0.2655518705
[5] A="Average" | C="Calculation"
    B  =AVERAGE(B3:B4)   <- as written in B5  fmt 0.00
        values: B=0.3008880645
[7] A="Reference points"
[8] A="Failure rates of traditional methods" | C="Source: Polis et al 2016; Figure 3. Note: Trussell, 2011 estimates slightly higher (~20%)"
    B  =average(0.134,0.139)   <- as written in B8  fmt 0.00
        values: B=0.1365
[9] A="Success rates among couples trying to become pregnant" | C="Source: Trussell, 2011; Table 1. Guttmacher institute notes that "the commonly used estimate of 85% represents the estimated pregnancy rate during the first 12 months of couples attempting to get pregnant" and cites Trussell, 2011 as an example."
    B  entered values: B=0.85
[10] A="Adding it Up Guttmacher Institute: Likelihood of getting pregnant if using no method and sexually active" | C="Source: Adding It Up 2014 methodology report. "For the “initial” pregnancy rate for women wanting to avoid pregnancy but using no method, we used a rate of 40%. The commonly used estimate of 85% represents the estimated pregnancy rate during the first 12 months of couples attempting to get pregnant.209,211 The 40% pregnancy rate is likely more realistic for a general population of couples who are …"
    B  entered values: B=0.4
[12] A="Sense check on plausibility of estimate" | B="Low" | C="Best guess" | D="High" | E="Sources"
[13] A="Percentage of women aged 15-49 who do not want to get pregnant" | E="Refer to "Adjusted pregnancies averted model using surveys" sheet"
    B  =1-'Adjusted pregnancies averted mo'!D36   <- as written in B13  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4621005048
    C:D  =B13   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4621005048, D=0.4621005048
[14] A="Reproductive years" | E="Based on reproductive years being ages 15-49"
    B:D  entered values: B=35, C=35, D=35
[15] A="Implied reproductive years that women do not want to get pregnant (average)" | E="Calculation"
    B:D  =B13*B14   <- as written in B15  fmt 0.0
        values: B=16.17351767, C=16.17351767, D=16.17351767
[16] A="Unintended pregnancies averted per year of modern contraception" | E="Calculation"
    B  =Model!C126   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=0.2
    C  =B5   <- as written in C16  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=0.3008880645
    D  =Model!D126   <- as written in D16  (pattern 3 of 3 in this row)  fmt 0.00
        values: D=0.4
[17] A="Projected unintended pregnancies averted by contraception (lifetime)" | E="Calculation"
    B:D  =B15*B16   <- as written in B17  fmt 0.0
        values: B=3.234703533, C=4.866418427, D=6.469407067
[18] A="% of unintended pregnancies that result in abortion" | E="Refer to 'Model' sheet"
    B:D  =Model!$B$6   <- as written in B18  fmt 0%
        values: B=0.37, C=0.37, D=0.37
[19] A="Projected abortions averted by contraception (lifetime)" | E="Calculation"
    B:D  =B16*B15*B18   <- as written in B19  fmt 0.0
        values: B=1.196840307, C=1.800574818, D=2.393680615
[20] A="% of unintended pregnancies that result in unwanted or mistimed birth" | E="Refer to 'Model' sheet"
    B:D  =Model!$B$8   <- as written in B20  fmt 0%
        values: B=0.49, C=0.49, D=0.49
[21] A="Projected unintended live births averted by contraception (lifetime)" | E="Calculation"
    B:D  =B17*B20   <- as written in B21  fmt 0.0
        values: B=1.585004731, C=2.384545029, D=3.170009463
[22] A="Projected mistimed live births averted by contraception (lifetime)" | E="Calculation"
    B:D  =B21-B24   <- as written in B22  fmt 0.0
        values: B=1.056669821, C=1.589696686, D=2.113339642
[23] A="% of unwanted or mistimed births that are unwanted" | E="Refer to 'Model' sheet"
    B:D  =Model!$B$9   <- as written in B23  fmt 0%
        values: B=0.3333333333, C=0.3333333333, D=0.3333333333
[24] A="Projected unwanted live births averted by contraception (lifetime)" | E="Calculation"
    B:D  =B17*B20*B23   <- as written in B24  fmt 0.00
        values: B=0.5283349105, C=0.7948483431, D=1.056669821
[26] A="Implied effect by unwanted fertility"
[27] A="Unwanted fertility overall" | E="Track 20 report pg. 1"
    B  entered values: B=0.68  fmt 0.00
[28] A="% using modern contraceptives"
    B  ='Guttmacher data center 2015-19 '!E21   <- as written in B28  fmt 0.00
        values: B=0.63
[29] A="Unwanted live births per year if using modern contraceptives" | E="Calculation. Based on failure rates multiplied by unwanted births per unintended pregnancy."
    B  =Model!B9*Model!B8*'Guttmacher data center 2015-19 '!C21   <- as written in B29  fmt #,##0.00
        values: B=0.004769333333
[30] A="Projected unwanted live births if using modern contraceptives (lifetime)"
    B  =B29*B15   <- as written in B30  fmt 0.00
        values: B=0.07713689693
[31] A="Projected unwanted live births if not using modern contraceptives (lifetime)"
    B  =(B27-B30*(B28))/(1-B28)   <- as written in B31  fmt 0.0
        values: B=1.706496635
```
