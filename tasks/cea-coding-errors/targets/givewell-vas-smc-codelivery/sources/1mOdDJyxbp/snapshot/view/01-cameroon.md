# Cameroon

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Subnational mortality rates in Cameroon" [note] | F="Cameroon overall" | G="Centre, Cameroon" | H="Littoral, Cameroon" | I="Ouest, Cameroon" | J="Sud, Cameroon" | K="Source"
[3] C="Comparing national mortality rates to mortality rates in specific regions"
[4] E="Mortalities among people under age 5 per 1,000 live births in 2017 according to IHME's Vizhub tool" | K="IHME Vizhub, Under-5 Mortality: Mean, 2017"
    F:J  entered values: F=73.5, G=66.7, H=53, I=60.1, J=82.4
[5] E="Population of 6-59-month-olds targeted for VAS in each region" | F="-" | K="David Doledec, Regional VAS Program Manager, Helen Keller International, email to GiveWell, March 23, 2021 (unpublished)"
    G:J  entered values: G=1292181, H=596538, I=524759, J=158927  fmt #,##0
[6] E="Weight assigned to mortality rates in each region" | F="-"
    G:J  =G5/SUM($G5:$J5)   <- as written in G6  fmt 0%
        values: G=0.5023240897, H=0.2318989428, I=0.2039954828, J=0.06178148464
[7] E="Average mortalities among people under age 5 per 1,000 live births, weighted by target population"
    F  =sumproduct(G4:J4,G5:J5)/sum(G5:J5)   <- as written in F7  fmt 0.0
        values: F=63.14658361
[8] E="Weighted average of regional mortality rates, relative to Cameroon overall"
    F  =F7/F4   <- as written in F8  fmt 0%
        values: F=0.8591371919
[9] E="Adjustment for differences between the national mortality rate and mortalities rates in the subnational areas targeted for VAS"
    F  =F8-1   <- as written in F9  fmt 0%
        values: F=-0.1408628081
```
