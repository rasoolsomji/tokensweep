# RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Note: This is out of date."
[2] A="Geography" | B="All of Sindh" | D="Bottom 15" | F="Half of Sindh (for evaluation purposes)" | H="Half of Bottom 15 (for evaluation purposes)"
[3] A="Incentive" | B="High incentive" | C="Low incentive" | D="High incentive" | E="Low incentive" | F="High incentive" | G="Low incentive" | H="High incentive" | I="Low incentive" | J="Notes"
[4] A="Annual birth cohort" | J=""All Sindh" from Govt. of Sindh's estimated annual live birth cohort here."
    B  entered values: B=1852565  fmt #,##0
    C  =$B$4   <- as written in C4  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=1852565
    D:G  =$B$4/2   <- as written in D4  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=926282.5, E=926282.5, F=926282.5, G=926282.5
    H:I  =$B$4/4   <- as written in H4  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=463141.25, I=463141.25
[5] A="% excluded" | J="Rough guess. Excluding those without a phone or other criteria"
    B:I  entered values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15, G=0.15, H=0.15, I=0.15  fmt 0%
[6] A="Cost per person" | J="See "Costs" tab"
    B,D,F,H  =Costs!$B$8   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=#REF!, D=#REF!, F=#REF!, H=#REF!
    C,E,G,I  =Costs!$C$8   <- as written in C6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=#REF!, E=#REF!, G=#REF!, I=#REF!
[7] A="Annual RFMF (m)" | J="Calculation"
    B:I  =B4*(1-B5)*B6/1000000   <- as written in B7  fmt "$"#,##0
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!, H=#REF!, I=#REF!
[8] A="RFMF over 3 years (m)" | J="Calculation"
    B:I  =B7*3   <- as written in B8  fmt "$"#,##0
        values: B=#REF!, C=#REF!, D=#REF!, E=#REF!, F=#REF!, G=#REF!, H=#REF!, I=#REF!
[9] A="CE (x cash)" | J="CEA (all of Sindh, bottom 15)"
    B,F  ='CEA Summary'!$B$17   <- as written in B9  (pattern 1 of 4 in this row)  fmt 0
        values: B=#REF!, F=#REF!
    C,G  ='CEA Summary'!$C$17   <- as written in C9  (pattern 2 of 4 in this row)  fmt 0
        values: C=#REF!, G=#REF!
    D,H  ='CEA Summary'!$D$17   <- as written in D9  (pattern 3 of 4 in this row)  fmt 0
        values: D=#REF!, H=#REF!
    E,I  ='CEA Summary'!$E$17   <- as written in E9  (pattern 4 of 4 in this row)  fmt 0
        values: E=#REF!, I=#REF!
```
