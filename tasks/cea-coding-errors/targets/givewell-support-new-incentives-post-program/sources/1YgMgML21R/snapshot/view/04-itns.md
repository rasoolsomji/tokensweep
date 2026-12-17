# ITNs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Supplemental intervention-level adjustments" | F="Rough best guess of effect size" [note] | G="Can it be objectively justified?" | H="Ease of modeling" | I="Consistency" | K="3 criteria score" | L="Weighting of best guess of effect" | M="Weighted best guess of effect (if excluded)" | N="Impacts cost per life saved estimates? (if excluded)"
[2] A="Note: We only explicitly model some of the potential outcomes of each top charity's intervention. Many other potential outcomes of each intervention are excluded to keep the core models tractable. On this sheet, we include rough guesses on how much other potential impacts of our top charity's interventions would change our overall cost-effectiveness estimates if they were explicitly modeled. We al…"
[3] A="Long-lasting insecticide-treated nets (LLINs)"
[5] C="Explicitly modeled outcomes"
[6] E="Malaria child mortality" [note] | F="-"
    G:I  entered values: G=3, H=3, I=3  fmt #,##0
[7] E="Malaria adult mortality" [note] | F="-"
    G:I  entered values: G=2, H=3, I=3  fmt #,##0
[8] E="Developmental effects" [note] | F="-"
    G:I  entered values: G=2, H=1, I=3  fmt #,##0
[10] C="Not explicitly modeled outcomes"
[11] E="Malaria morbidity" [note] | N="-"
    F  entered values: F=0.15  fmt 0%
    G:I  entered values: G=3, H=2, I=1  fmt #,##0
    K  =SUM(G11:I11)   <- as written in K11  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=6
    L  =K11/10   <- as written in L11  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =IFERROR(F11*L11,"Not specified")   <- as written in M11  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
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
[13] E="Prevention of diseases other than malaria (e.g. dengue, yellow fever, zika, encephalitis)" [note] | N="-"
    F  entered values: F=0.05  fmt 0%
    G:I  entered values: G=2, H=1, I=1  fmt #,##0
    K  =SUM(G13:I13)   <- as written in K13  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K13/10   <- as written in L13  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F13*L13,"Not specified")   <- as written in M13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.02
    J  EMPTY (no value, no formula)
[14] E="Prevention of stillbirths" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=3, H=3, I=3  fmt #,##0
    K  =SUM(G14:I14)   <- as written in K14  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=9
    L  =K14/10   <- as written in L14  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =IFERROR(F14*L14,"Not specified")   <- as written in M14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.09
    J  EMPTY (no value, no formula)
[15] E="Investment of income increases" [note] | N="-"
    F  entered values: F=0.05  fmt 0%
    G:I  entered values: G=1, H=2, I=2  fmt #,##0
    K  =SUM(G15:I15)   <- as written in K15  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K15/10   <- as written in L15  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F15*L15,"Not specified")   <- as written in M15  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.025
    J  EMPTY (no value, no formula)
[16] E="Rebound effects / decreased immunity development" [note] | N="Yes"
    F  entered values: F=-0.1  fmt 0%
    G:I  entered values: G=2, H=1, I=1  fmt #,##0
    K  =SUM(G16:I16)   <- as written in K16  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K16/10   <- as written in L16  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F16*L16,"Not specified")   <- as written in M16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[17] E="Treatment costs averted from prevention" [note] | G:I="N/A" | K:L="N/A" | N="-"
    F  entered values: F=0.2  fmt 0%
    M  entered values: M=0.2  fmt 0.00%
[18] E="Subnational adjustments" [note] | N="-"
    F  entered values: F=0.03  fmt 0%
    G:I  entered values: G=3, H=3, I=2  fmt #,##0
    K  =SUM(G18:I18)   <- as written in K18  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=8
    L  =K18/10   <- as written in L18  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.8
    M  =IFERROR(F18*L18,"Not specified")   <- as written in M18  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.024
    J  EMPTY (no value, no formula)
[19] E="Marginal funding going to lower priority areas" [note] | F="Varies" | N="Yes"
    G:I  entered values: G=2, H=1, I=2  fmt #,##0
    K  =SUM(G19:I19)   <- as written in K19  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K19/10   <- as written in L19  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F19*L19,"Not specified")   <- as written in M19  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=Not specified
    J  EMPTY (no value, no formula)
[20] E="Mosquito insecticide resistance in trials underlying our estimates" [note] | N="Yes"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=2, H=2, I=1  fmt #,##0
    K  =SUM(G20:I20)   <- as written in K20  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K20/10   <- as written in L20  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F20*L20,"Not specified")   <- as written in M20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[21] E="Differences in mosquito species" [note] | N="Yes"
    F  entered values: F=-0.05  fmt 0%
    G:I  entered values: G=1, H=2, I=1  fmt #,##0
    K  =SUM(G21:I21)   <- as written in K21  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K21/10   <- as written in L21  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F21*L21,"Not specified")   <- as written in M21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.02
    J  EMPTY (no value, no formula)
```
