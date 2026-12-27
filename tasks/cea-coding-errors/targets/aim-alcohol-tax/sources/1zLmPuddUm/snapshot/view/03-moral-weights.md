# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral Weights" | B="Active" | C="GiveWell 2019" [note] | D="Anyone" | E="Conventional" [note] | F="Notes"
[2] A="Consumption Increases"
[3] A="Value assigned to doubling consumption for one person for one year" [note]
    B  =index($A$1:$H$33,match($A3,$A$1:$A$33,0),match($A$16,$A$1:$F$1,0))   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=1
    C  entered values: C=1  fmt 0.00
    E  =1/2.5   <- as written in E3  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.4
    D  EMPTY (no value, no formula)
[5] A="AMF"
[6] A="Value assigned to averting the death of an individual under 5 — AMF" [note]
    B  =index($A$1:$H$33,match($A6,$A$1:$A$33,0),match($A$16,$A$1:$F$1,0))   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0
        values: B=100
    C,E  entered values: C=100, E=36.53  fmt 0
    F  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0
        values: F=Chart from Carneiro et al. 2010 showing …
    D  EMPTY (no value, no formula)
[7] A="Value assigned to averting the death of an individual 5 or older"
    B  =index($A$1:$H$33,match($A7,$A$1:$A$33,0),match($A$16,$A$1:$F$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0
        values: B=100
    C,E  entered values: C=100, E=29.77  fmt 0
    F  =HYPERLINK("https://docs.google.com/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU/edit?usp=sharing","Malaria deaths by age based on 2015 Global Burden of Disease estimates")   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0
        values: F=Malaria deaths by age based on 2015 Glob…
    D  EMPTY (no value, no formula)
[9] A="Malaria Consortium"
[10] A="Value assigned to averting the death of a 3- to 59-month old child— SMC" [note]
    B  =index($A$1:$H$33,match($A10,$A$1:$A$33,0),match($A$16,$A$1:$F$1,0))   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0
        values: B=100
    C,E  entered values: C=100, E=36.53  fmt 0
    F  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0
        values: F=Chart from Carneiro et al. 2010 showing …
    D  EMPTY (no value, no formula)
[12] A="Helen Keller International (HKI)"
[13] A="Value assigned to averting the death of a 6- to 59-month old child — HKI"
    B  =index($A$1:$H$33,match($A13,$A$1:$A$33,0),match($A$16,$A$1:$F$1,0))   <- as written in B13  fmt 0
        values: B=100
    C,E  entered values: C=100, E=36.53  fmt 0
    D  EMPTY (no value, no formula)
[15] A="Active column pulls from:" [note]
[16]
    A  =Results!C7   <- as written in A16  fmt 0.0
        values: A=GiveWell 2019
[18] A="Derived value assignments"
[19] A="Value assigned to increasing consumption by 10% for one person for one year"
    B,E  =B3*(ln(1.1)/ln(2))   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.1375035237, E=0.0550014095
    C:D  =if(C3>0,C3*(ln(1.1)/ln(2)),"")   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.1375035237, D=
[20] A="Value assigned to increasing consumption by 25% for one person for one year"
    B,E  =B3*(ln(1.25)/ln(2))   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.3219280949, E=0.128771238
    C:D  =if(C3>0,C3*(ln(1.25)/ln(2)),"")   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.3219280949, D=
[21] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B,E  =B3/ln(2)   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.442695041, E=0.5770780164
    C:D  =if(C3>0,C3/ln(2),"")   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=1.442695041, D=
[23] A="Value assigned to increasing consumption by 10% for 100 people for one year"
    B,E  =100*B3*(ln(1.1)/ln(2))   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=13.75035237, E=5.50014095
    C:D  =if(C3>0,100*C3*(ln(1.1)/ln(2)),"")   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=13.75035237, D=
[24] A="Value assigned to increasing consumption by 25% for 100 people for one year"
    B,E  =100*B3*(ln(1.25)/ln(2))   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=32.19280949, E=12.8771238
    C:D  =if(C3>0,100*C3*(ln(1.25)/ln(2)),"")   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=32.19280949, D=
[26] A="Implications"
[27] A="Value of an age 5+ life saved (AMF) relative to an under-5 life saved (AMF)"
    B:E  =iferror(B7/B6, " ")   <- as written in B27  fmt 0%
        values: B=1, C=1, D=, E=0.8149466192
[28] A="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)"
    B:E  =iferror(B3/B6, " ")   <- as written in B28  fmt 0%
        values: B=0.01, C=0.01, D=, E=0.01094990419
[29] A="Value of an under-5 life saved (AMF) relative to an under-5 life saved (SMC)"
    B:E  =iferror(B6/B10, " ")   <- as written in B29  fmt 0%
        values: B=1, C=1, D=, E=1
[31] A="Make more comparisons on the "Values explorer" tab"
[32] A="Cell notes in Row 1 give details on how individuals approached their input choices"
```
