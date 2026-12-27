# Deworming

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Supplemental intervention-level adjustments" | F="Rough best guess of effect size" [note] | G="Can it be objectively justified?" | H="Ease of modeling" | I="Consistency" | K="3 criteria score" | L="Weighting of best guess of effect" | M="Weighted best guess of effect (if excluded)" | N="Impacts cost per life saved estimates? (if excluded)"
[2] A="Deworming"
[4] C="Explicitly modeled outcomes"
[5] E="Developmental effects" [note] | F="-"
    G:I  entered values: G=2, H=1, I=3  fmt #,##0
[7] C="Not explicitly modeled outcomes"
[8] E="Direct health effects" [note] | N="-"
    F  entered values: F=0.02  fmt 0%
    G:I  entered values: G=2, H=1, I=1  fmt #,##0
    K  =SUM(G8:I8)   <- as written in K8  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K8/10   <- as written in L8  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F8*L8,"Not specified")   <- as written in M8  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.008
    J  EMPTY (no value, no formula)
[9] E="HIV reduction" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=2, H=2, I=2  fmt #,##0
    K  =SUM(G9:I9)   <- as written in K9  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=6
    L  =K9/10   <- as written in L9  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =IFERROR(F9*L9,"Not specified")   <- as written in M9  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[10] E="Possible increases in diseases of affluence (harms of deworming)" [note] | N="-"
    F  entered values: F=-0.05  fmt 0%
    G:I  entered values: G=2, H=1, I=2  fmt #,##0
    K  =SUM(G10:I10)   <- as written in K10  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K10/10   <- as written in L10  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F10*L10,"Not specified")   <- as written in M10  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.025
    J  EMPTY (no value, no formula)
[11] E="Averted mortality" [note] | N="-"
    F  entered values: F=0.05  fmt 0%
    G:I  entered values: G=1, H=3, I=3  fmt #,##0
    K  =SUM(G11:I11)   <- as written in K11  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=7
    L  =K11/10   <- as written in L11  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =IFERROR(F11*L11,"Not specified")   <- as written in M11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.035
    J  EMPTY (no value, no formula)
[12] E="Short-term anemia effects" [note] | N="-"
    F  entered values: F=0.15  fmt 0%
    G:I  entered values: G=3, H=2, I=1  fmt #,##0
    K  =SUM(G12:I12)   <- as written in K12  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=6
    L  =K12/10   <- as written in L12  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =IFERROR(F12*L12,"Not specified")   <- as written in M12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[13] E="Investment of income increases" [note] | N="-"
    F  entered values: F=0.2  fmt 0%
    G:I  entered values: G=1, H=2, I=2  fmt #,##0
    K  =SUM(G13:I13)   <- as written in K13  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K13/10   <- as written in L13  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F13*L13,"Not specified")   <- as written in M13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.1
    J  EMPTY (no value, no formula)
[14] E="Non-income long-run benefits of deworming" [note] | N="-"
    F  entered values: F=0.4  fmt 0%
    G:I  entered values: G=0, H=0, I=1  fmt #,##0
    K  =SUM(G14:I14)   <- as written in K14  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=1
    L  =K14/10   <- as written in L14  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.1
    M  =IFERROR(F14*L14,"Not specified")   <- as written in M14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[15] E="Other NTD prevention (relevant to Sightsavers and END Fund)" [note] | N="-"
    F  entered values: F=0.2  fmt 0%
    G:I  entered values: G=3, H=2, I=2  fmt #,##0
    K  =SUM(G15:I15)   <- as written in K15  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=7
    L  =K15/10   <- as written in L15  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =IFERROR(F15*L15,"Not specified")   <- as written in M15  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.14
    J  EMPTY (no value, no formula)
[16] E="Drug resistance" [note] | N="-"
    F  entered values: F=-0.1  fmt 0%
    G:I  entered values: G=1, H=1, I=2  fmt #,##0
    K  =SUM(G16:I16)   <- as written in K16  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K16/10   <- as written in L16  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F16*L16,"Not specified")   <- as written in M16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[17] E="Unprogrammed deworming" [note] | N="-"
    F  entered values: F=-0.35  fmt 0%
    G:I  entered values: G=1, H=1, I=2  fmt #,##0
    K  =SUM(G17:I17)   <- as written in K17  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K17/10   <- as written in L17  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F17*L17,"Not specified")   <- as written in M17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.14
    J  EMPTY (no value, no formula)
[18] E="Marginal funding going to lower priority areas" [note] | N="-"
    F  entered values: F=-0.05  fmt 0%
    G:I  entered values: G=2, H=1, I=2  fmt #,##0
    K  =SUM(G18:I18)   <- as written in K18  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K18/10   <- as written in L18  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F18*L18,"Not specified")   <- as written in M18  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.025
    J  EMPTY (no value, no formula)
[19] E="General equilibrium effects" [note] | N="-"
    F  entered values: F=-0.1  fmt 0%
    G:I  entered values: G=1, H=1, I=1  fmt #,##0
    K  =SUM(G19:I19)   <- as written in K19  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=3
    L  =K19/10   <- as written in L19  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.3
    M  =IFERROR(F19*L19,"Not specified")   <- as written in M19  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.03
    J  EMPTY (no value, no formula)
```
