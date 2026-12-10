# Cash

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Supplemental intervention-level adjustments" | F="Rough best guess of effect size" [note] | G="Can it be objectively justified?" | H="Ease of modeling" | I="Consistency" | K="3 criteria score" | L="Weighting of best guess of effect" | M="Weighted best guess of effect (if excluded)" | N="Impacts cost per life saved estimates? (if excluded)"
[2] A="Note: We only explicitly model some of the potential outcomes of each top charity's intervention. Many other potential outcomes of each intervention are excluded to keep the core models tractable. On this sheet, we include rough guesses on how much other potential impacts of our top charity's interventions would change our overall cost-effectiveness estimates if they were explicitly modeled. We al…"
[3] A="Unconditional cash transfers"
[5] C="Explicitly modeled outcomes"
[6] E="Immediate consumption benefit" [note] | F="-"
    G:I  entered values: G=3, H=3, I=3  fmt #,##0
[7] E="Investment of income increases" [note] | F="-"
    G:I  entered values: G=2, H=2, I=1  fmt #,##0
[9] C="Not explicitly modeled outcomes"
[10] E="Changes in PPP and exchange rates" [note] | N="-"
    F  entered values: F=-0.1  fmt 0%
    G:I  entered values: G=3, H=2, I=2  fmt #,##0
    K  =SUM(G10:I10)   <- as written in K10  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=7
    L  =K10/10   <- as written in L10  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =IFERROR(F10*L10,"Not specified")   <- as written in M10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.07
    J  EMPTY (no value, no formula)
[11] E="Developmental effects" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=1, H=2, I=2  fmt #,##0
    K  =SUM(G11:I11)   <- as written in K11  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K11/10   <- as written in L11  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F11*L11,"Not specified")   <- as written in M11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[12] E="Reduced morbidity" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=1, H=2, I=1  fmt #,##0
    K  =SUM(G12:I12)   <- as written in K12  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K12/10   <- as written in L12  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F12*L12,"Not specified")   <- as written in M12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[13] E="Child mortality effects" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=1, H=2, I=1  fmt #,##0
    K  =SUM(G13:I13)   <- as written in K13  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K13/10   <- as written in L13  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F13*L13,"Not specified")   <- as written in M13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
```
