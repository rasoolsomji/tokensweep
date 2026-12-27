# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="These tabulations are based on Gavi's budget"
[3] A="Total grant (assuming 100% uptake)" | B="Dollars" | C="% of total funding" | F="Expected value of grant (accounting for the likelihood that countries take up the funding)" | G="Dollars" | H="% of total funding"
[4] A="Above 20x" | F="Above 20x"
    B  =SUMIFS(Inputs!$I$65:$AK$65,CEA!$I$5:$AK$5,">=20")   <- as written in B4  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=15900257.22
    C  =B4/$B$10   <- as written in C4  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.06928409044
    G  =SUMPRODUCT(Inputs!$I$65:$AK$65*CEA!$I$24:$AK$24*(CEA!$I$5:$AK$5>=20))   <- as written in G4  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=6137517.716
    H  =G4/$G$10   <- as written in H4  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.03193006088
    D:E  EMPTY (no value, no formula)
[5] A="15x-20x" | F="15x-20x"
    B  =SUMIFS(Inputs!$I$65:$AK$65,CEA!$I$5:$AK$5,">=15",CEA!$I$5:$AK$5,"<20")   <- as written in B5  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=5355218.671
    C  =B5/$B$10   <- as written in C5  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.02333493412
    G  =SUMPRODUCT(Inputs!$I$65:$AK$65*CEA!$I$24:$AK$24*(CEA!$I$5:$AK$5>=15)*(CEA!$I$5:$AK$5<20))   <- as written in G5  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=5355218.671
    H  =G5/$G$10   <- as written in H5  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.0278601979
    D:E  EMPTY (no value, no formula)
[6] A="10x-15x" | F="10x-15x"
    B  =SUMIFS(Inputs!$I$65:$AK$65,CEA!$I$5:$AK$5,">=10",CEA!$I$5:$AK$5,"<15")   <- as written in B6  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=78479250.76
    C  =B6/$B$10   <- as written in C6  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3419670156
    G  =SUMPRODUCT(Inputs!$I$65:$AK$65*CEA!$I$24:$AK$24*(CEA!$I$5:$AK$5>=10)*(CEA!$I$5:$AK$5<15))   <- as written in G6  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=77024900.95
    H  =G6/$G$10   <- as written in H6  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.4007173405
    D:E  EMPTY (no value, no formula)
[7] A="6x-10x" | F="6x-10x"
    B  =SUMIFS(Inputs!$I$65:$AK$65,CEA!$I$5:$AK$5,">=6",CEA!$I$5:$AK$5,"<10")   <- as written in B7  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=73561986.99
    C  =B7/$B$10   <- as written in C7  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.3205404347
    G  =SUMPRODUCT(Inputs!$I$65:$AK$65*CEA!$I$24:$AK$24*(CEA!$I$5:$AK$5>=6)*(CEA!$I$5:$AK$5<10))   <- as written in G7  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=61951473.83
    H  =G7/$G$10   <- as written in H7  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.322298757
    D:E  EMPTY (no value, no formula)
[8] A="4x-6x" | F="4x-6x"
    B  =SUMIFS(Inputs!$I$65:$AK$65,CEA!$I$5:$AK$5,">=4",CEA!$I$5:$AK$5,"<6")   <- as written in B8  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=53418319.18
    C  =B8/$B$10   <- as written in C8  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.2327660243
    G  =SUMPRODUCT(Inputs!$I$65:$AK$65*CEA!$I$24:$AK$24*(CEA!$I$5:$AK$5>=4)*(CEA!$I$5:$AK$5<6))   <- as written in G8  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=40438963.83
    H  =G8/$G$10   <- as written in H8  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.2103812383
    D:E  EMPTY (no value, no formula)
[9] A="<4x" | F="<4x"
    B  =SUMIFS(Inputs!$I$65:$AK$65,CEA!$I$5:$AK$5,"<4")   <- as written in B9  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=2778594.288
    C  =B9/$B$10   <- as written in C9  (pattern 2 of 4 in this row)  fmt 0%
        values: C=0.01210750086
    G  =SUMPRODUCT(Inputs!$I$65:$AK$65*CEA!$I$24:$AK$24*(CEA!$I$5:$AK$5<4))   <- as written in G9  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=1309463.8
    H  =G9/$G$10   <- as written in H9  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.006812405403
    D:E  EMPTY (no value, no formula)
[10] A="Total" | F="Total"
    B,G  =SUM(B4:B9)   <- as written in B10  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=229493627.1, G=192217538.8
    C  =B10/$B$10   <- as written in C10  (pattern 2 of 3 in this row)  fmt 0%
        values: C=1
    H  =G10/$G$10   <- as written in H10  (pattern 3 of 3 in this row)  fmt 0%
        values: H=1
    D:E  EMPTY (no value, no formula)
[11] F="Total grant, accounting for the likelihood that countries take up the funding, minus M&E costs:"
    G  =SUMPRODUCT(Inputs!$I$64:$AK$64, CEA!$I$24:$AK$24)   <- as written in G11  fmt "$"#,##0
        values: G=179653952.1
[12] A="Overall CE estimate" | F="Overall CE Estimate"
    B  =SUMPRODUCT(CEA!$I$21:$AK$21,CEA!$I$58:$AK$58)/SUM(CEA!$I$21:$AK$21)   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=11.9178963
    G  =SUMPRODUCT(CEA!$I$21:$AK$21*CEA!$I$24:$AK$24*CEA!$I$58:$AK$58)/SUMPRODUCT(CEA!$I$21:$AK$21,CEA!$I$24:$AK$24)   <- as written in G12  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=10.38130652
```
