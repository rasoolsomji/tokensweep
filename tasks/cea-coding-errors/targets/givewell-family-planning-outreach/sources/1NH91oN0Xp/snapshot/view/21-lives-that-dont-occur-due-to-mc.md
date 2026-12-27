# Lives that dont occur due to MC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Re-calculating the value of contraception varying the value assigned to lives that don't occur due to modern contraception"
[3] A="Back of the envelope calculations: Valuing lives that don't occur due to modern contraception at [Input own value]% of value of averting early neonatal death" | C="Notes"
[4] C="Unwanted births are births that mother did not want to have at anytime. Consistent with our calculations of the benefits of contraception, we assume that averting an unwanted birth leads to permanent reduction in the number of children a women has."
    A  =Model!$A$13   <- as written in A4  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…
    B  =Model!$B$13   <- as written in B4  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.04914505053
[5] A="Moral weight on averting an early neonatal death" | C="Refer to moral weights tool."
    B  =83.6   <- as written in B5
        values: B=83.6
[6] A="Value of lives that don't occur due to modern contraception as % of value of averting an early neonatal death" | B="[Insert own value here]" | C="Hypothetical."
[7] A="Units of value lost due to lives that don't occur due to modern contraception if lives that don't occur due to modern contraception are [Input own value]% as valuable as averting early neonatal death" | C="Calculation"
    B  =iferror(B4*B5*B6, "[Input own value above]")   <- as written in B7  fmt 0.00
        values: B=[Input own value above]
[8] A="Units of value per year of modern contraception if lives that don't occur due to modern contraception are [Input own value]% as valuable as averting early neonatal death" | C="Calculation"
    B  =iferror(Model!B106-B7, "[Input own value above]")   <- as written in B8  fmt 0.00
        values: B=[Input own value above]
[9] A="If funding bar is 10x our benchmark, roughly implies should fund programs providing an additional year of modern contraception (to a woman in an LMIC who wouldn’t have used it otherwise) for:" | C="Calculation"
    B  =iferror(if(B8>0,B8/(10*Model!$B$118), "Net negative"), "[Insert own value above]")   <- as written in B9  fmt "$"#,##0.00
        values: B=[Insert own value above]
[11] A="Examples"
[12] A="Back of the envelope calculations: Valuing lives that don't occur due to modern contraception at 5% of value of averting early neonatal death" | C="Notes"
[13] C="Unwanted births are births that mother did not want to have at anytime. Consistent with our calculations of the benefits of contraception, we assume that averting an unwanted birth leads to permanent reduction in the number of children a women has."
    A  =Model!A19   <- as written in A13  (pattern 1 of 2 in this row)
        values: A=Effect of averting an unwanted birth on …
    B  =Model!$B$13   <- as written in B13  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.04914505053
[14] A="Moral weight on averting an neonatal death" | C="Refer to moral weights tool."
    B  =83.6   <- as written in B14
        values: B=83.6
[15] A="value of lives that don't occur due to modern contraception as % of value of averting an early neonatal death" | C="Hypothetical."
    B  =0.05   <- as written in B15  fmt 0%
        values: B=0.05
[16] A="Units of value lost due to lives that don't occur due to modern contraception if lives that don't occur due to modern contraception are 5% as valuable as averting early neonatal death" | C="Calculation"
    B  =B13*B14*B15   <- as written in B16  fmt 0.00
        values: B=0.2054263112
[17] A="Units of value per year of modern contraception if lives that don't occur due to modern contraception are 5% as valuable as averting early neonatal death" | C="Calculation"
    B  =Model!$B$106-B16   <- as written in B17  fmt 0.00
        values: B=0.4942753168
[18] A="If funding bar is 10x our benchmark, roughly implies should fund programs providing an additional year of modern contraception (to a woman in an LMIC who wouldn’t have used it otherwise) for:" | C="Calculation"
    B  =B17/(10*Model!$B$118)   <- as written in B18  fmt "$"#,##0
        values: B=14.84310261
[20] A="Back of the envelope calculations: Valuing lives that don't occur due to modern contraception at 20% of value of averting early neonatal death" | C="Notes"
[21] C="Unwanted births are births that mother did not want to have at anytime. Consistent with our calculations of the benefits of contraception, we assume that averting an unwanted birth leads to permanent reduction in the number of children a women has."
    A  =Model!A13   <- as written in A21  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…
    B  =Model!$B$13   <- as written in B21  (pattern 2 of 2 in this row)  fmt #,##0.000
        values: B=0.04914505053
[22] A="Moral weight on averting an neonatal death" | C="Refer to moral weights tool."
    B  =83.6   <- as written in B22
        values: B=83.6
[23] A="value of lives that don't occur due to modern contraception as % of value of early neonates" | C="Hypothetical."
    B  =0.2   <- as written in B23  fmt 0%
        values: B=0.2
[24] A="Units of value lost due to lives that don't occur due to modern contraception if lives that don't occur due to modern contraception are 20% as valuable as averting early neonatal death" | C="Calculation"
    B  =B21*B22*B23   <- as written in B24  fmt 0.00
        values: B=0.8217052449
[25] A="Units of value per year of modern contraception if lives that don't occur due to modern contraception are 20% as valuable as averting early neonatal death" | C="Calculation"
    B  =Model!$B$106-B24   <- as written in B25  fmt 0.00
        values: B=-0.122003617
[27] A="Back of the envelope calculations: Valuing lives that don't occur due to modern contraception at 100% of value of averting early neonatal death" | C="Notes"
[28] C="Unwanted births are births that mother did not want to have at anytime. Consistent with our calculations of the benefits of contraception, we assume that averting an unwanted birth leads to permanent reduction in the number of children a women has."
    A  =Model!$A$13   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=Number of unwanted births averted per ye…
    B  =Model!$B$13   <- as written in B28  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.04914505053
[29] A="Moral weight on averting an neonatal death" | C="Refer to moral weights tool."
    B  =83.6   <- as written in B29
        values: B=83.6
[30] A="Value of lives that don't occur due to modern contraception as % of value of early neonates" | C="Hypothetical."
    B  =1   <- as written in B30  fmt 0%
        values: B=1
[31] A="Units of value lost due to lives that don't occur due to modern contraception if lives that don't occur due to modern contraception are 100% as valuable as averting early neonatal death" | C="Calculation"
    B  =B28*B29*B30   <- as written in B31  fmt 0.00
        values: B=4.108526225
[32] A="Units of value per year of modern contraception if lives that don't occur due to modern contraception are 100% as valuable as averting early neonatal death" | C="Calculation"
    B  =Model!$B$106-B31   <- as written in B32  fmt 0.00
        values: B=-3.408824597
```
