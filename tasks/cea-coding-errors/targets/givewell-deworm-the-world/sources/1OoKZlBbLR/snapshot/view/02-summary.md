# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Cost per output: "&B3&", "&B4   <- as written in A1
        values: A=Cost per output: Deworm the World, 2022
[3] A="Organization:" | B="Deworm the World"
[4] A="Estimated costs for year(s):"
    B  entered values: B=2022
[5] A="Source data from years:" | B="2014-2021" [note]
[7] A="Summary"
[8] B="India" | C="Kenya" | D="Vietnam" | E="Nigeria" | F="Pakistan"
[9] A="Total cost per child dewormed per year"
    B:D  ='Detailed summary'!N17   <- as written in B9  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.3505447738, C=0.6475703603, D=0.6783862364
    E  ='Detailed summary'!AD17   <- as written in E9  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=0.9185625878
    F  ='Detailed summary'!AH17   <- as written in F9  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: F=0.742468653
[10] A="Deworming treatment rounds per year for cost estimate" [note] | B="Varied" | E="Varied"
    C:D  entered values: C=1, D=1  fmt #,##0
    F  entered values: F=1
[11] A="Fraction of costs covered by governments"
    B:D  =sum('Detailed summary'!N21:N22)/'Detailed summary'!N17   <- as written in B11  (pattern 1 of 3 in this row)  fmt #%
        values: B=0.8529988321, C=0.3097786893, D=0.5926013535
    E  =sum('Detailed summary'!AD21:AD22)/'Detailed summary'!AD17   <- as written in E11  (pattern 2 of 3 in this row)  fmt #%
        values: E=0.3003296982
    F  =sum('Detailed summary'!AH21:AH22)/'Detailed summary'!AH17   <- as written in F11  (pattern 3 of 3 in this row)  fmt 0%
        values: F=0.2999999522
[12] A="Fraction of costs covered by drug donations"
    B:D  ='Detailed summary'!N20/'Detailed summary'!N17   <- as written in B12  (pattern 1 of 3 in this row)  fmt #%
        values: B=0.03234726605, C=0.05736438846, D=0.06663403615
    E  ='Detailed summary'!AC20/'Detailed summary'!AD17   <- as written in E12  (pattern 2 of 3 in this row)  fmt #%
        values: E=0.1205995701
    F  ='Detailed summary'!AH20/'Detailed summary'!AH17   <- as written in F12  (pattern 3 of 3 in this row)  fmt #%
        values: F=0.04115580955
[13] A="Fraction of costs covered by philanthropic actors"
    B:F  =1-sum(B11:B12)   <- as written in B13  fmt #%
        values: B=0.1146539019, C=0.6328569222, D=0.3407646104, E=0.5790707317, F=0.6588442383
[16] A="Explanatory notes"
```
