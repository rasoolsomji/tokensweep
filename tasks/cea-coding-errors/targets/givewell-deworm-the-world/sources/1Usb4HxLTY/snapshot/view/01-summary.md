# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Cost per output: "&B3&", "&B4   <- as written in A1
        values: A=Cost per output: Deworm the World, 2019
[3] A="Organization:" | B="Deworm the World"
[4] A="Estimated costs for years:"
    B  entered values: B=2019
[5] A="Source data from years:" | B="2014-2018"
[7] A="Summary"
[8] B="India" | C="Kenya" | D="Vietnam" | E="Nigeria" | F="Pakistan"
[9] A="Total cost per: child dewormed per year"
    B:D  ='Detailed summary'!N17   <- as written in B9  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.3505447738, C=0.6555847527, D=0.6783862364
    E:F  ='Detailed summary'!AB17   <- as written in E9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1.016520008, F=0.9802710804
[10] A="Treatment rounds per year for cost estimate" | B="Varied" | E="Varied"
    C:D  entered values: C=1, D=1  fmt #,##0
    F  entered values: F=1
[12] A="Fraction of costs covered by governments"
    B:D  =sum('Detailed summary'!N21:N22)/'Detailed summary'!N17   <- as written in B12  (pattern 1 of 2 in this row)  fmt #%
        values: B=0.8529988321, C=0.3033300292, D=0.5926013535
    E:F  =sum('Detailed summary'!AB21:AB22)/'Detailed summary'!AB17   <- as written in E12  (pattern 2 of 2 in this row)  fmt #%
        values: E=0.3005639572, F=0.3005428247
[13] A="Fraction of costs covered by drug donations"
    B:D  ='Detailed summary'!N20/'Detailed summary'!N17   <- as written in B13  (pattern 1 of 2 in this row)  fmt #%
        values: B=0.03234726605, C=0.06462273601, D=0.06663403615
    E:F  ='Detailed summary'!AB20/'Detailed summary'!AB17   <- as written in E13  (pattern 2 of 2 in this row)  fmt #%
        values: E=0.06658848364, F=0.06682312458
[14] A="Fraction of costs covered by philanthropic actors"
    B:F  =1-sum(B12:B13)   <- as written in B14  fmt #%
        values: B=0.1146539019, C=0.6320472347, D=0.3407646104, E=0.6328475591, F=0.6326340507
[17]
    A  =HYPERLINK("https://docs.google.com/document/d/1_S54mHGICePpqMYRLGC0ipsi-mC80tbjZDHAnmBMKzg/edit?usp=sharing","Explanatory notes ")   <- as written in A17
        values: A=Explanatory notes
```
