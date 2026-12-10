# Immunizations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Supplemental intervention-level adjustments" | F="Rough best guess of effect size" [note] | G="Can it be objectively justified?" | H="Ease of modeling" | I="Consistency" | K="3 criteria score" | L="Weighting of best guess of effect" | M="Weighted best guess of effect (if excluded)" | N="Impacts cost per life saved estimates? (if excluded)"
[2] A="Note: We only explicitly model some of the potential outcomes of each top charity's intervention. Many other potential outcomes of each intervention are excluded to keep the core models tractable. On this sheet, we include rough guesses on how much other potential impacts of our top charity's interventions would change our overall cost-effectiveness estimates if they were explicitly modeled. We al…"
[3] A="Incentives for immunization"
[5] C="Explicitly modeled outcomes"
[6] E="Vaccine-preventable disease mortality for individuals under 5" [note] | F="-"
    G:I  entered values: G=3, H=3, I=3  fmt #,##0
[7] E="Vaccine-preventable disease mortality for individuals 5 and older" [note] | F="-"
    G:I  entered values: G=2, H=3, I=3  fmt #,##0
[8] E="Developmental effects" [note] | F="-"
    G:I  entered values: G=2, H=1, I=3  fmt #,##0
[9] E="Consumption benefits" [note] | F="-"
    G:I  entered values: G=3, H=3, I=3  fmt #,##0
[11] C="Not explicitly modeled outcomes"
[12] E="Lower likelihood of infecting others" [note] | N="Yes"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=2, H=2, I=2  fmt #,##0
    K  =SUM(G12:I12)   <- as written in K12  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=6
    L  =K12/10   <- as written in L12  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =IFERROR(F12*L12,"Not specified")   <- as written in M12  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[13] E="Herd immunity" [note] | N="Yes"
    F  entered values: F=0.25  fmt 0%
    G:I  entered values: G=2, H=1, I=2  fmt #,##0
    K  =SUM(G13:I13)   <- as written in K13  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K13/10   <- as written in L13  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F13*L13,"Not specified")   <- as written in M13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.125
    J  EMPTY (no value, no formula)
[14] E="Morbidity effects from directly incentivized vaccines and rotavirus" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=3, H=2, I=1  fmt #,##0
    K  =SUM(G14:I14)   <- as written in K14  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=6
    L  =K14/10   <- as written in L14  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.6
    M  =IFERROR(F14*L14,"Not specified")   <- as written in M14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.06
    J  EMPTY (no value, no formula)
[15] E="Mortality effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" [note] | N="Yes"
    F  entered values: F=0.04  fmt 0%
    G:I  entered values: G=3, H=3, I=3  fmt #,##0
    K  =SUM(G15:I15)   <- as written in K15  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=9
    L  =K15/10   <- as written in L15  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.9
    M  =IFERROR(F15*L15,"Not specified")   <- as written in M15  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.036
    J  EMPTY (no value, no formula)
[16] E="Morbidity effects of indirectly incentivized vaccines besides rotavirus (i.e., polio, yellow fever, rubella, mumps, varicella meningitis A)" [note] | N="-"
    F  entered values: F=0.01  fmt 0%
    G:I  entered values: G=3, H=3, I=1  fmt #,##0
    K  =SUM(G16:I16)   <- as written in K16  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=7
    L  =K16/10   <- as written in L16  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =IFERROR(F16*L16,"Not specified")   <- as written in M16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.007
    J  EMPTY (no value, no formula)
[17] E="Effects during outbreaks" [note] | N="Yes"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=2, H=1, I=1  fmt #,##0
    K  =SUM(G17:I17)   <- as written in K17  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K17/10   <- as written in L17  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F17*L17,"Not specified")   <- as written in M17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.04
    J  EMPTY (no value, no formula)
[18] E="Increasing vaccination rates independent of New Incentives program" [note] | N="Yes"
    F  entered values: F=-0.25  fmt 0%
    G:I  entered values: G=2, H=3, I=2  fmt #,##0
    K  =SUM(G18:I18)   <- as written in K18  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=7
    L  =K18/10   <- as written in L18  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =IFERROR(F18*L18,"Not specified")   <- as written in M18  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.175
    J  EMPTY (no value, no formula)
[19] E="Vaccine-derived polio outbreaks" [note] | N="Yes"
    F  entered values: F=-0.05  fmt 0%
    G:I  entered values: G=1, H=1, I=2  fmt #,##0
    K  =SUM(G19:I19)   <- as written in K19  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K19/10   <- as written in L19  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F19*L19,"Not specified")   <- as written in M19  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.02
    J  EMPTY (no value, no formula)
[20] E="Serotype replacement" [note] | N="Yes"
    F  entered values: F=-0.1  fmt 0%
    G:I  entered values: G=1, H=1, I=2  fmt #,##0
    K  =SUM(G20:I20)   <- as written in K20  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=4
    L  =K20/10   <- as written in L20  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.4
    M  =IFERROR(F20*L20,"Not specified")   <- as written in M20  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.04
    J  EMPTY (no value, no formula)
[21] E="Inflation" [note] | N="-"
    F  entered values: F=-0.1  fmt 0%
    G:I  entered values: G=1, H=2, I=2  fmt #,##0
    K  =SUM(G21:I21)   <- as written in K21  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K21/10   <- as written in L21  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F21*L21,"Not specified")   <- as written in M21  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=-0.05
    J  EMPTY (no value, no formula)
[22] E="Treatment costs averted from prevention" [note] | G:I="N/A" | K:L="N/A" | N="-"
    F  entered values: F=0.2  fmt 0%
    M  entered values: M=0.2  fmt 0.00%
[23] E="Increased timeliness of vaccination" [note] | N="Yes"
    F  entered values: F=0.05  fmt 0%
    G:I  entered values: G=2, H=3, I=2  fmt #,##0
    K  =SUM(G23:I23)   <- as written in K23  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=7
    L  =K23/10   <- as written in L23  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.7
    M  =IFERROR(F23*L23,"Not specified")   <- as written in M23  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.035
    J  EMPTY (no value, no formula)
[24] E="Investment of income increases" [note] | N="-"
    F  entered values: F=0.1  fmt 0%
    G:I  entered values: G=1, H=2, I=2  fmt #,##0
    K  =SUM(G24:I24)   <- as written in K24  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K24/10   <- as written in L24  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F24*L24,"Not specified")   <- as written in M24  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.05
    J  EMPTY (no value, no formula)
[25] E="Increased clinic utilization" [note] | N="-"
    F  entered values: F=0  fmt 0%
    G:I  entered values: G=2, H=1, I=2  fmt #,##0
    K  =SUM(G25:I25)   <- as written in K25  (pattern 1 of 3 in this row)  fmt #,##0
        values: K=5
    L  =K25/10   <- as written in L25  (pattern 2 of 3 in this row)  fmt 0%
        values: L=0.5
    M  =IFERROR(F25*L25,"Not specified")   <- as written in M25  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0
    J  EMPTY (no value, no formula)
```
