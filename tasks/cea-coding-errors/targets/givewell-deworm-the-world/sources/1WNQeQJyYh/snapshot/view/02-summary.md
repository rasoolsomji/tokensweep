# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Cost per output: "&B3&", "&B4   <- as written in A1
        values: A=Cost per output: Deworm the World, 2023
[3] A="Organization:" | B="Deworm the World"
[4] A="Estimated costs for year(s):"
    B  entered values: B=2023
[5] A="Source data from years:" | B="2014-2022" [note]
[7] A="Summary" [note]
[8] B="Kenya" | C="Cross River, Nigeria" | D="Rivers, Nigeria" | E="Oyo, Nigeria" | F="Ogun, Nigeria" | G="Lagos, Nigeria" | H="Khyber Pakhtunkhwa, Pakistan"
[9] A="Estimate includes data from the following years:" [note] | B="2014-2017; 2020" | C="2016-2019; 2022" | D="2017-2019; 2022" | E="2017-2019; 2021" | F="2017-2019" | G="2021-2022" | H="2019; 2021-2022"
[10] A="Total cost per child dewormed per year"
    B  ='Detailed summary'!O17   <- as written in B10  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=0.6475703603
    C:G  ='Detailed summary'!AA17   <- as written in C10  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=1.149744282, D=0.7424582663, E=0.7897481652, F=1.518246103, G=1.113553633
    H  ='Detailed summary'!AH17   <- as written in H10  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: H=0.5582714
[11] A="Deworming treatment rounds per year for cost estimate" [note] | C:G="Varied"
    B  entered values: B=1  fmt #,##0
    H  entered values: H=1
[12] A="Fraction of costs covered by governments"
    B  =sum('Detailed summary'!O21:O22)/'Detailed summary'!O17   <- as written in B12  (pattern 1 of 3 in this row)  fmt #%
        values: B=0.3097786893
    C:G  =sum('Detailed summary'!AA21:AA22)/'Detailed summary'!AA17   <- as written in C12  (pattern 2 of 3 in this row)  fmt #%
        values: C=0.3013029575, D=0.3000000044, E=0.3000001159, F=0.3000000574, G=0.2999999746
    H  =sum('Detailed summary'!AH21:AH22)/'Detailed summary'!AH17   <- as written in H12  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.301445141
[13] A="Fraction of costs covered by drug donations"
    B  ='Detailed summary'!O20/'Detailed summary'!O17   <- as written in B13  (pattern 1 of 3 in this row)  fmt #%
        values: B=0.05736438846
    C:G  ='Detailed summary'!AA20/'Detailed summary'!AA17   <- as written in C13  (pattern 2 of 3 in this row)  fmt #%
        values: C=0.06898751086, D=0.05171601665, E=0.08255838509, F=0.07296462213, G=0.0418352383
    H  ='Detailed summary'!AH20/'Detailed summary'!AH17   <- as written in H13  (pattern 3 of 3 in this row)  fmt #%
        values: H=0.05962208168
[14] A="Fraction of costs covered by philanthropic actors"
    B:H  =1-sum(B12:B13)   <- as written in B14  fmt #%
        values: B=0.6328569222, C=0.6297095316, D=0.648283979, E=0.617441499, F=0.6270353205, G=0.6581647871, H=0.6389327773
[17] A="Explanatory notes" [note]
```
