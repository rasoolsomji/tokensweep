# Impact Numbers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Tree Specie" | B="Grevillea" | C="Decurrens" | D="Gesho" | E="Wanza" | F="Total" | G="Substitution" | H="Totals after substitution effects"
[2] G="Level 3"
[3] G="Eucalyptus" | K="Moved to" | L="ET 2021 Impact Models"
[4] A="Incremental Scale Numbers" | B="Final Planting Numbers +Placeholder Survival Rates" | L="ET 2021 Impact Model_Banja Woreda"
[5] A="Tree NPV Calculations" | B="Using old value methodology"
[6] A="Program Scale Numbers"
[7] A="Headlines"
[8] A="Total Trees Planted"
    B:F,H  entered values: B=1665007, C=990796, D=1453950, E=668348, F=4778101, H=4778101  fmt #,##0
    G  EMPTY (no value, no formula)
[9] A="Total Trees Survived"
    B:F,H  entered values: B=1078502, C=367058, D=1812260, E=187958, F=3445778, H=3445778  fmt #,##0
    G  EMPTY (no value, no formula)
[10] A="Total Incremental Trees"
    B:H  entered values: B=1037874, C=198265, D=510037, E=158422, F=1904598, G=-794252, H=1110346  fmt #,##0
[11] A="Total Impact"
    B:H  entered values: B=3352508, C=123399, D=3289631, E=1851142, F=8616681, G=-1032528, H=7584153  fmt "$"#,##0
[12] A="Impact per Adopter"
    B:E,G  entered values: B=57.2, C=2.1, D=56.1, E=31.6, G=-17.6  fmt "$"#,##0.0
    F,H  entered values: F=147, H=129  fmt "$"#,##0
[13] A="Impact per Tree"
    B:G  entered values: B=3.2, C=0.6, D=6.4, E=11.7, F=5.1, G=1.3  fmt "$"#,##0.0
[14] A="Tree Totals"
[15] A="Total Eligible Farmers Living in Area"
    B:F  entered values: B=97712, C=97712, D=97712, E=97712, F=97712  fmt #,##0
[16] A="% Adoption amongst Eligible farmers"
    B:F  entered values: B=0.6, C=0.6, D=0.6, E=0.6, F=0.6  fmt 0%
[17] A="Total Adopting Farmers"
    B:F  entered values: B=58627, C=58627, D=58627, E=58627, F=58627  fmt #,##0
[18] A="Total Trees Distributed"
    F  entered values: F=5843154  fmt #,##0
[19] A="Source Links to tree total numbers"
[20] A="Per Adopter"
[21] A="Trees Distributed"
    B:E  entered values: B=35.4, C=21, D=30.9, E=14.2
    F  entered values: F=102  fmt 0
[22] A="OAF Trees Planted"
    B:E  entered values: B=28.4, C=16.9, D=24.8, E=11.4  fmt #,##0.0
    F  entered values: F=82  fmt #,##0
[23] A="Planting Rate"
    B:F  entered values: B=0.8, C=0.8, D=0.8, E=0.8, F=0.8  fmt 0%
[24] A="All Trees verified at Planting survey"
    B:E  entered values: B=29.2, C=13.7, D=50.1, E=7  fmt #,##0.0
    F,H  entered values: F=100, H=77  fmt #,##0
    G  entered values: G=-23.05
[25] A="All Trees Survived at Incremental survey"
    B  entered values: B=18.4  fmt #,##0.00
    C:E,H  entered values: C=6.3, D=30.9, E=3.2, H=45.2  fmt #,##0.0
    F  entered values: F=59  fmt #,##0
    G  entered values: G=-13.55  fmt 0.00
[26] A="Survived % from verified planting to survived"
    B:G  entered values: B=0.63, C=0.46, D=0.62, E=0.46, F=0.59, G=0.59  fmt 0%
[27] A="Incremental Trees Planted"
    B:E  =#REF!   <- as written in B27  (pattern 1 of 2 in this row)
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!
    F  =SUM(B27:E27)   <- as written in F27  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: F=#REF!
[28] A="Incremental Trees Survived"
    B:F,H  entered values: B=17.7, C=3.4, D=8.7, E=2.7, F=32.5, H=18.9  fmt #,##0.0
    G  entered values: G=-13.55  fmt 0.00
[29] A="Incremental %"
    B:F  =B27/B22   <- as written in B29  fmt 0%
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!, F=#REF!
[30] A="Impact / Incremental Tree"
    B:E,G:H  entered values: B=3.23, C=0.62, D=6.45, E=11.68, G=1.3, H=1.3  fmt "$"#,##0.00
    F  EMPTY (no value, no formula)
[31] A="% of Total Planted (By Species)"
    B:F  entered values: B=0.29, C=0.14, D=0.5, E=0.07, F=1  fmt 0%
[32] A="% of Total Survived (By Species)"
    B:F  entered values: B=0.31, C=0.11, D=0.53, E=0.05, F=1  fmt 0%
[33]
    B:E  =B22/B21   <- as written in B33
        values: B=0.802259887, C=0.8047619048, D=0.8025889968, E=0.8028169014
[35] B="Grevillea" | C="Decurrens" | D="Gesho" | E="Wanza"
[36]
    B:E  entered values: B=2073057, C=1125394, D=1809411, E=835292  fmt #,##0
[37] A="distributed (self reported from tab oct9)" | H="Is this distributed number per adopter of the species or per adopter of any trees"
    B:E  entered values: B=40.6463, C=40.64172, D=48.91032, E=20.22654  fmt 0.0
    F  =sum(B37:E37)   <- as written in F37  (pattern 1 of 2 in this row)  fmt 0.0
        values: F=150.42488
    G  =F37*54000   <- as written in G37  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=8122943.52
[38] H="Do we need to apply the species adoption rates?"
[40] A="planted / distributed"
    B:E  =B22/B37   <- as written in B40  fmt 0.00%
        values: B=0.6987105837, C=0.4158288576, D=0.5070504548, E=0.5636159224
```
