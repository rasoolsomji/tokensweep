# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral Weights" | B="Active" | C="GiveWell 2019" [note] | D="Anyone" | E="Conventional" [note] | F="Alex" [note] | G="Andrew" | H="Caitlin" | I="Dan" [note] | J="Isabel" | K="James" | L="Josh" | M="Marinella" | N="Michael" | O="Natalie" | P="Nicole" | Q="Olivia" | R="Stephan" | S="Tom" [note] | T="Notes"
[2] A="Consumption Increases"
[3] A="Value assigned to doubling consumption for one person for one year" [note]
    B  =index($A$1:$V$28,match($A3,$A$1:$A$28,0),match($A$11,$A$1:$T$1,0))   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=1
    C  entered values: C=1  fmt 0.00
    E  =1/2.5   <- as written in E3  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.4
    D  EMPTY (no value, no formula)
[5] A="Averting deaths"
[6] A="Value assigned to averting the death of an individual under 5" [note]
    B  =index($A$1:$V$28,match($A6,$A$1:$A$28,0),match($A$11,$A$1:$T$1,0))   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0
        values: B=100
    C,E  entered values: C=100, E=36.53  fmt 0
    T  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in T6  (pattern 2 of 2 in this row)  fmt 0
        values: T=Chart from Carneiro et al. 2010 showing …
    D,F:S  EMPTY (no value, no formula)
[7] A="Value assigned to averting the death of an individual 5 or older"
    B  =index($A$1:$V$28,match($A7,$A$1:$A$28,0),match($A$11,$A$1:$T$1,0))   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0
        values: B=100
    C,E  entered values: C=100, E=29.77  fmt 0
    T  =HYPERLINK("https://docs.google.com/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU/edit?usp=sharing","Malaria deaths by age based on 2015 Global Burden of Disease estimates")   <- as written in T7  (pattern 2 of 2 in this row)  fmt 0
        values: T=Malaria deaths by age based on 2015 Glob…
    D,F:S  EMPTY (no value, no formula)
[10] A="Active column pulls from:" [note]
[11]
    A  =Results!B7   <- as written in A11  fmt 0.0
        values: A=GiveWell 2019
[13] A="Derived value assignments"
[14] A="Value assigned to increasing consumption by 10% for one person for one year"
    B,E  =B3*(ln(1.1)/ln(2))   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.1375035237, E=0.0550014095
    C:D  =if(C3>0,C3*(ln(1.1)/ln(2)),"")   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.1375035237, D=
[15] A="Value assigned to increasing consumption by 25% for one person for one year"
    B,E  =B3*(ln(1.25)/ln(2))   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.3219280949, E=0.128771238
    C:D  =if(C3>0,C3*(ln(1.25)/ln(2)),"")   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.3219280949, D=
[16] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B,E  =B3/ln(2)   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.442695041, E=0.5770780164
    C:D  =if(C3>0,C3/ln(2),"")   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=1.442695041, D=
[18] A="Value assigned to increasing consumption by 10% for 100 people for one year"
    B,E  =100*B3*(ln(1.1)/ln(2))   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=13.75035237, E=5.50014095
    C:D  =if(C3>0,100*C3*(ln(1.1)/ln(2)),"")   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=13.75035237, D=
[19] A="Value assigned to increasing consumption by 25% for 100 people for one year"
    B,E  =100*B3*(ln(1.25)/ln(2))   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=32.19280949, E=12.8771238
    C:D  =if(C3>0,100*C3*(ln(1.25)/ln(2)),"")   <- as written in C19  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=32.19280949, D=
[21] A="Implications"
[22] A="Value of an age 5+ life saved relative to an under-5 life saved"
    B:E  =iferror(B7/B6, " ")   <- as written in B22  fmt 0%
        values: B=1, C=1, D=, E=0.8149466192
[23] A="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)"
    B:E  =iferror(B3/B6, " ")   <- as written in B23  fmt 0%
        values: B=0.01, C=0.01, D=, E=0.01094990419
[24]
    B:E  =iferror(B6/#REF!, " ")   <- as written in B24  fmt 0%
        values: B=, C=, D=, E=
```
