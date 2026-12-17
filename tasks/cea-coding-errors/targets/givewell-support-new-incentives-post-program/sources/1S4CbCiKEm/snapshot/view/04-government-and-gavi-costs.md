# Government and Gavi costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Value" | D="Source"
[2] A="Cost of routine immunizations in Nigeria"
[3] A="Average of annual coverage rates by vaccine in Nigeria, 2014-2018" [note]
[4] B="BCG" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C3:G3)   <- as written in C4  fmt 0%
        values: C=0.604
[5] B="DTP1" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C4:G4)   <- as written in C5  fmt 0%
        values: C=0.578
[6] B="DTP3" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C5:G5)   <- as written in C6  fmt 0%
        values: C=0.498
[7] B="MCV1" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C6:G6)   <- as written in C7  fmt 0%
        values: C=0.49
[8] B="HiB3" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C7:G7)   <- as written in C8  fmt 0%
        values: C=0.498
[9] B="PCV3" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C9:G9)   <- as written in C9  fmt 0%
        values: C=0.386
[10] B="Average" | D="Calculation"
    C  =AVERAGE(C4:C9)   <- as written in C10  fmt 0%
        values: C=0.509
[12] A="Expenditure on vaccines and size of targeted populations in Nigeria, 2014-2018" [note]
[13] B="Government spending on routine vaccination (millions USD)" | D=""Source: WHO gov expenditure routine immunization" sheet"
    C  =sum('Source WHO gov expenditure rout'!M130:Q130)/10^6   <- as written in C13  fmt "$"#,##0.0
        values: C=459.6465869
[14] B="Total spending on routine vaccination (millions USD)" | D=""Source: WHO total expenditure routine immunization" sheet"
    C  =sum('Source WHO total expenditure ro'!M130:Q130)/10^6   <- as written in C14  fmt "$"#,##0.0
        values: C=1568.700666
[15] B="Average government spending per year on routine vaccination (millions USD)" | D="Calculation"
    C  =C13/count('Source WHO gov expenditure rout'!M3:Q3)   <- as written in C15  fmt "$"#,##0.0
        values: C=91.92931739
[16] B="Average total spending per year on routine vaccination (millions USD)" | D="Calculation"
    C  =C14/counta('Source WHO total expenditure ro'!M3:Q3)   <- as written in C16  fmt "$"#,##0.0
        values: C=313.7401331
[17] B="Government spending as % of total spending" | D="Calculation"
    C  =C13/C14   <- as written in C17  fmt 0%
        values: C=0.2930110231
[19] A="Average cost per child fully immunized, 2014-2018"
[20] B="Average population under 1 year old" | D=""Baseline vaccine coverage and population data" sheet"
    C  =average('Baseline vaccine coverage and p'!C16:G16)   <- as written in C20  fmt #,##0
        values: C=6857002.117
[21] B="Average equivalent number of children fully immunized per year" | D="Calculation"
    C  =C10*C20   <- as written in C21  fmt #,##0
        values: C=3490214.077
[22] B="Estimated percentage of total costs that are fixed costs" | D="Rough guess"
    C  entered values: C=0.3  fmt 0%
[23] B="Average government cost per equivalent child fully immunized" | D="Calculation"
    C  =C15*10^6*(1-C22)/C21   <- as written in C23  fmt "$"#,##0.00
        values: C=18.43741408
[24] B="Average total cost per equivalent child fully immunized" | D="Calculation"
    C  =(C16*10^6)*(1-C22)/C21   <- as written in C24  fmt "$"#,##0.00
        values: C=62.92396063
[26] A="Costs covered by Gavi and government"
[27] B="Government spending as % of total spending on routine immunization, 2014-2018" | D="Calculation"
    C  =C15/C16   <- as written in C27  fmt 0%
        values: C=0.2930110231
[28] B="Gavi spending as % of total spending on routine immunization, 2014-2018" | D="Calculation"
    C  =1-C27   <- as written in C28  fmt 0%
        values: C=0.7069889769
[30] B="Expected government spending as % of total spending on routine immunization, 2022-2024" | D="NIGERIA STRATEGY FOR IMMUNISATION AND PHC SYSTEM STRENGTHENING [NSIPSS] 2018 –2028, p. 24, Figure 8"
    C  =sum(146,163,181)/sum(192,205,218)   <- as written in C30  fmt 0%
        values: C=0.7967479675
[31] B="Expected Gavi spending as % of total spending on routine immunization, 2022-2024" | D="NIGERIA STRATEGY FOR IMMUNISATION AND PHC SYSTEM STRENGTHENING [NSIPSS] 2018 –2028, p. 24, Figure 8"
    C  =1-C30   <- as written in C31  fmt 0%
        values: C=0.2032520325
[33] B="Government spending as % of total spending on routine immunization, average of past and projected estimates" [note] | D="Calculation"
    C  =average(C27,C30)   <- as written in C33  fmt 0%
        values: C=0.5448794953
[34] B="Gavi spending as % of total spending on routine immunization, average of past and projected estimates" [note] | D="Calculation"
    C  =average(C28,C31)   <- as written in C34  fmt 0%
        values: C=0.4551205047
[36] B="Government cost per child fully immunized, using average of past and projected estimates for proportions of costs covered by government and Gavi" | D="Calculation"
    C  =$C$24*C33   <- as written in C36  fmt "$"#,##0.00
        values: C=34.28597591
[37] B="Gavi cost per child fully immunized, using average of past and projected estimates for proportions of costs covered by government and Gavi" | D="Calculation"
    C  =$C$24*C34   <- as written in C37  fmt "$"#,##0.00
        values: C=28.63798472
```
