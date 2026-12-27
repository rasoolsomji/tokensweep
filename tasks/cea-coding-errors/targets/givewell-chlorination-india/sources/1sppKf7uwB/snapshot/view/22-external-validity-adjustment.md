# External validity adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Mortality"
[3] A="Vouchers low SDI countries" | D="Vouchers Kenya"
[4] A="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs low SDI countries" [note] | D="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Kenya" [note]
    B  ='Deaths linked to water quality'!E6   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.508435079
    E  ='Deaths linked to water quality'!B$6   <- as written in E4  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=1.159835444
[5] A="Adherence adjustment" [note] | D="Adherence adjustment" [note]
    B,E  ='Adherence adjustments'!$B13   <- as written in B5  fmt #,##0.00
        values: B=0.7770803683, E=0.7770803683
[6] A="External validity adjustment" | D="External validity adjustment"
    B,E  =product(B4:B5)   <- as written in B6  fmt 0.00
        values: B=1.172175287, E=0.9012853537
[8] A="ILC Kenya" | D="ILC Uganda" | G="ILC Malawi"
[9] A="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Kenya" [note] | D="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Uganda" [note] | G="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Malawi" [note]
    B  ='Deaths linked to water quality'!B$6   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.159835444
    E  ='Deaths linked to water quality'!$C$6   <- as written in E9  (pattern 2 of 3 in this row)  fmt 0.00
        values: E=0.7317106598
    H  ='Deaths linked to water quality'!$D$6   <- as written in H9  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=1.106055417
    C,F  EMPTY (no value, no formula)
[10] A="Adherence adjustment" [note] | D="Adherence adjustment" [note] | G="Adherence adjustment" [note]
    B  ='Adherence adjustments'!B$45   <- as written in B10  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=1.310255162
    E  ='Adherence adjustments'!$C$45   <- as written in E10  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.213459484
    H  ='Adherence adjustments'!$D$45   <- as written in H10  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=1.198713921
    C,F  EMPTY (no value, no formula)
[11] A="External validity adjustment" | D="External validity adjustment" | G="External validity adjustment"
    B,E,H  =product(B9:B10)   <- as written in B11  fmt 0.00
        values: B=1.519680378, E=0.8879012398, H=1.325844025
    C,F  EMPTY (no value, no formula)
[13] A="DSW Kenya" | D="DSW Uganda" | G="DSW Malawi"
[14] A="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Kenya" [note] | D="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Uganda" [note] | G="Adjustment for proportion of deaths linked to water quality in Kremer et al. vs Malawi" [note]
    B  ='Deaths linked to water quality'!$B$6   <- as written in B14  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.159835444
    E  ='Deaths linked to water quality'!$C$6   <- as written in E14  (pattern 2 of 3 in this row)  fmt 0.00
        values: E=0.7317106598
    H  ='Deaths linked to water quality'!$D$6   <- as written in H14  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=1.106055417
    C,F  EMPTY (no value, no formula)
[15] A="Adherence adjustment" [note] | D="Adherence adjustment" [note] | G="Adherence adjustment" [note]
    B  ='Adherence adjustments'!B28   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.805570031
    E  ='Adherence adjustments'!C28   <- as written in E15  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9648801785
    H  ='Adherence adjustments'!D28   <- as written in H15  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=1.045452738
    C,F  EMPTY (no value, no formula)
[16] A="External validity adjustment" | D="External validity adjustment" | G="External validity adjustment"
    B,E,H  =product(B14:B15)   <- as written in B16  fmt 0.00
        values: B=0.9343286743, E=0.7060131121, H=1.156328664
    C,F  EMPTY (no value, no formula)
[19] A="Morbidity"
[21] A="Vouchers low SDI countries" | D="Vouchers Kenya"
[22] A="Adherence adjustment" [note] | D="Adherence adjustment" [note]
    B  ='Adherence adjustments'!B13   <- as written in B22  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.7770803683
    E  ='Adherence adjustments'!B13   <- as written in E22  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.7770803683
[23] A="External validity adjustment" | D="External validity adjustment"
    B,E  =B22   <- as written in B23  fmt 0.00
        values: B=0.7770803683, E=0.7770803683
[25] A="ILC Kenya" | D="ILC Uganda" | G="ILC Malawi"
[26] A="Adherence adjustment" [note] | D="Adherence adjustment" [note] | G="Adherence adjustment" [note]
    B  ='Adherence adjustments'!B45   <- as written in B26  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1.310255162
    E  ='Adherence adjustments'!$C$45   <- as written in E26  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.213459484
    H  ='Adherence adjustments'!$D$45   <- as written in H26  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=1.198713921
    C,F  EMPTY (no value, no formula)
[27] A="External validity adjustment" | D="External validity adjustment" | G="External validity adjustment"
    B,E,H  =B26   <- as written in B27  fmt 0.00
        values: B=1.310255162, E=1.213459484, H=1.198713921
    C,F  EMPTY (no value, no formula)
[29] A="DSW Kenya" | D="DSW Uganda" | G="DSW Malawi"
[30] A="Adherence adjustment" [note] | D="Adherence adjustment" [note] | G="Adherence adjustment" [note]
    B  ='Adherence adjustments'!B28   <- as written in B30  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=0.805570031
    E  ='Adherence adjustments'!C28   <- as written in E30  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9648801785
    H  ='Adherence adjustments'!D28   <- as written in H30  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=1.045452738
    C,F  EMPTY (no value, no formula)
[31] A="External validity adjustment" | D="External validity adjustment" | G="External validity adjustment"
    B,E,H  =B30   <- as written in B31  fmt 0.00
        values: B=0.805570031, E=0.9648801785, H=1.045452738
    C,F  EMPTY (no value, no formula)
```
