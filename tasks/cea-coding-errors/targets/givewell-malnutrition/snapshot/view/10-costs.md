# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="ALIMA"
[2] B="Niger, Dakoro and Mirriah departments" | C="Nigeria, Kaita LGA" | D="Total"
[3] A="Total three-year budget (excluding RUTF, survey costs, and indirect costs), $" | E="ALIMA, 2023-2025 Niger budget proposal (including 10% of RUTF costs) ALIMA, 2023-2025 Nigeria budget proposal (excluding RUTF costs)"
    B  =11084112-(1061072+989360+991458)-sum(B6:B7)   <- as written in B3  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=7201046
    C  =5178461-30000   <- as written in C3  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=5148461
[4] A="Total three-year budget (including full RUTF needs and excluding survey costs and indirect costs), $" | E="ALIMA, 2023-2025 Nigeria budget proposal (including full RUTF costs)"
    C  =8736573-30000   <- as written in C4  fmt "$"#,##0
        values: C=8706573
[5] A="% of full RUTF budget needed by ALIMA" | E="ALIMA told us they would like 10% of total RUTF needs as a buffer in Niger and 20% in Nigeria." [note]
    B:C  entered values: B=0.1, C=0.2  fmt 0%
[6] A="Three-year RUTF budget needed by ALIMA, $" | E="Niger: ALIMA, 2023-2025 Niger budget proposal (including 10% of RUTF costs) Nigeria: Calc"
    B  =100340+102347+101945+104805+107364+111076+10034+10235+10195+10481+10736+11108   <- as written in B6  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=690666
    C  =(C4-C3)*C5   <- as written in C6  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=711622.4
[7] A="Three-year budget for annual coverage and mortality surveys, $" | E="Niger: ALIMA, 2023-2025 Niger budget proposal (including 10% of RUTF costs) Nigeria: Calc" [note]
    B  =25085*6   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=150510
    C  =25085*3   <- as written in C7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=75255
[8] A="ALIMA indirect cost rate" | E="ALIMA assumes a rate of 7% for indirect costs. See "COÛTS INDIRECTS" rows in budgets linked above."
    B:C  entered values: B=0.07, C=0.07  fmt 0%
[9] A="Total three-year budget (including RUTF budget needed by ALIMA, survey costs, and indirect costs), $" | E="Calc"
    B:C  =(B3+B6+B7)*(1+B8)   <- as written in B9  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=8605177.54, C=6350812.088
    D  =SUM(B9:C9)   <- as written in D9  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=14955989.63
[10] A="Total three-year budget (including survey costs, and indirect costs), $"
    B:C  =B9-(B6*(1+B8))   <- as written in B10  fmt "$"#,##0
        values: B=7866164.92, C=5589376.12
```
