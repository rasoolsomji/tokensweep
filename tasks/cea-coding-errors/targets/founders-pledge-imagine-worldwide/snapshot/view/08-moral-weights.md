# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral Weights and Discount rate" | B="Active" | C="FP Update 2022" | D="GiveWell 2019" [note] | E="Conventional" [note] | F="FP pre-2022" | G="Anyone" | H="Notes"
[2] A="Consumption Increases"
[3] A="Value assigned to doubling consumption for one person for one year" [note]
    B  =index($A$1:$V$37,match($A3,$A$1:$A$37,0),match($A$16,$A$1:$T$1,0))   <- as written in B3  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=1.89765017
    C:D,G  entered values: C=1.89765017, D=1, G=3  fmt 0.00
    E  =1/2.5   <- as written in E3  (pattern 2 of 3 in this row)  fmt 0.00
        values: E=0.4
    F  =1.5   <- as written in F3  (pattern 3 of 3 in this row)  fmt 0.0
        values: F=1.5
[5] A="Averting deaths"
[6] A="Value assigned to averting the death of an individual under 5" [note]
    B  =index($A$1:$V$37,match($A6,$A$1:$A$37,0),match($A$16,$A$1:$T$1,0))   <- as written in B6  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=244.7968719
    C  entered values: C=244.7968719  fmt 0.0
    D:E,G  entered values: D=100, E=36.53, G=4  fmt 0
    F  =134.1   <- as written in F6  (pattern 2 of 3 in this row)  fmt 0.0
        values: F=134.1
    H  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in H6  (pattern 3 of 3 in this row)  fmt 0
        values: H=Chart from Carneiro et al. 2010 showing …
[7] A="Value assigned to averting the death of an individual 5 or older"
    B  =index($A$1:$V$37,match($A7,$A$1:$A$37,0),match($A$16,$A$1:$T$1,0))   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=166.993215
    C  entered values: C=166.993215  fmt 0.0
    D:E,G  entered values: D=100, E=29.77, G=6  fmt 0
    F  =99   <- as written in F7  (pattern 2 of 3 in this row)  fmt 0.0
        values: F=99
    H  =HYPERLINK("https://docs.google.com/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU/edit?usp=sharing","Malaria deaths by age based on 2015 Global Burden of Disease estimates")   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0
        values: H=Malaria deaths by age based on 2015 Glob…
[9] A="WELLBYs"
[10] A="Value assigned to 1 WELLBY (default to 1 if you've measured the above in WELLBYs)" [note]
    B:C,F  entered values: B=1, C=1, F=1  fmt 0
    G  entered values: G=1
    D:E  EMPTY (no value, no formula)
[12] A="DALYs"
[13] A="Value assigned to 1 DALY"
    B  =index($A$1:$V$37,match($A13,$A$1:$A$37,0),match($A$16,$A$1:$T$1,0))   <- as written in B13  fmt 0.0
        values: B=3.82
    C  entered values: C=3.82  fmt 0.0
    G  entered values: G=4
    D:F  EMPTY (no value, no formula)
[15] A="Active column pulls from:" [note]
[16] A="FP Update 2022"
[18] A="Derived value assignments"
[19] A="Value assigned to increasing consumption by 10% for one person for one year"
    B:C,E:F  =B3*(ln(1.1)/ln(2))   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.2609335852, C=0.2609335852, E=0.0550014095, F=0.2062552856
    D  =if(D3>0,D3*(ln(1.1)/ln(2)),"")   <- as written in D19  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.1375035237
[20] A="Value assigned to increasing consumption by 25% for one person for one year"
    B:C,E:F  =B3*(ln(1.25)/ln(2))   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.610906904, C=0.610906904, E=0.128771238, F=0.4828921423
    D  =if(D3>0,D3*(ln(1.25)/ln(2)),"")   <- as written in D20  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.3219280949
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B:C,E:F  =B3/ln(2)   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=2.73773049, C=2.73773049, E=0.5770780164, F=2.164042561
    D  =if(D3>0,D3/ln(2),"")   <- as written in D21  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=1.442695041
[23] A="Value assigned to increasing consumption by 10% for 100 people for one year"
    B:C,E:F  =100*B3*(ln(1.1)/ln(2))   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=26.09335852, C=26.09335852, E=5.50014095, F=20.62552856
    D  =if(D3>0,100*D3*(ln(1.1)/ln(2)),"")   <- as written in D23  (pattern 2 of 2 in this row)  fmt 0.0
        values: D=13.75035237
[24] A="Value assigned to increasing consumption by 25% for 100 people for one year"
    B:C,E:F  =100*B3*(ln(1.25)/ln(2))   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=61.0906904, C=61.0906904, E=12.8771238, F=48.28921423
    D  =if(D3>0,100*D3*(ln(1.25)/ln(2)),"")   <- as written in D24  (pattern 2 of 2 in this row)  fmt 0.0
        values: D=32.19280949
[26] A="Implications"
[27] A="Value of an age 5+ life saved relative to an under-5 life saved"
    B:F  =iferror(B7/B6, " ")   <- as written in B27  fmt 0%
        values: B=0.6821705429, C=0.6821705429, D=1, E=0.8149466192, F=0.7382550336
[28] A="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)"
    B:F  =iferror(B3/B6, " ")   <- as written in B28  fmt 0.00%
        values: B=0.007751937985, C=0.007751937985, D=0.01, E=0.01094990419, F=0.01118568233
[29]
    D:E  =iferror(D6/#REF!, " ")   <- as written in D29  fmt 0%
        values: D=, E=
[30] A="Discounts"
[31] A="Discount rate"
    B  entered values: B=0.04  fmt 0%
```
