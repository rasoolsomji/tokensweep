# Moral weights and discount rate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights and discount rate" | B="Active" | C="GiveWell 2020" [note] | D="Anyone" | E="Conventional" [note] | F="Alex" [note] | G="Andrew" | H="Caitlin" | I="Dan" [note] | J="Isabel" | K="James" | L="Josh" | M="Marinella" | N="Michael" | O="Natalie" | P="Nicole" | Q="Olivia" | R="Stephan" | S="Tom" [note] | T="Notes"
[2] A="Moral weights"
[4] A="Consumption Increases"
[5] A="Value assigned to doubling consumption for one person for one year" [note]
    B  =index($A$1:$V$35,match($A5,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=1
    C  entered values: C=1  fmt 0
    E  =1/2.5   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.4
    D  EMPTY (no value, no formula)
[7] A="Averting deaths"
[8] A="Value assigned to averting the death of an individual under 5 from malaria" [note]
    B  =index($A$1:$V$35,match($A8,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0
        values: B=116.9
    C,E  entered values: C=116.9, E=36.53  fmt 0
    T  =HYPERLINK("http://journals.plos.org/plosone/article/figure/image?size=large&id=info:doi/10.1371/journal.pone.0008988.g002","Chart from Carneiro et al. 2010 showing malaria deaths by age")   <- as written in T8  (pattern 2 of 2 in this row)  fmt 0
        values: T=Chart from Carneiro et al. 2010 showing …
    D,F:S  EMPTY (no value, no formula)
[9] A="Value assigned to averting the death of an individual 5 or older from malaria"
    B  =index($A$1:$V$35,match($A9,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B9  (pattern 1 of 2 in this row)  fmt 0
        values: B=83.1
    C,E  entered values: C=83.1, E=29.77  fmt 0
    T  =HYPERLINK("https://docs.google.com/spreadsheets/d/1i_f1yJE0x5zHIG89fkcA579Ij37keQPRYfMUxIXg2MU/edit?usp=sharing","Malaria deaths by age based on 2015 Global Burden of Disease estimates")   <- as written in T9  (pattern 2 of 2 in this row)  fmt 0
        values: T=Malaria deaths by age based on 2015 Glob…
    D,F:S  EMPTY (no value, no formula)
[10] A="Value assigned to averting the death of a 6- to 59-month-old child (VAS)" | T="Lopez et al. 2006" [note]
    B  =index($A$1:$V$35,match($A10,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B10  fmt 0
        values: B=118.4
    C,E  entered values: C=118.4, E=36.53  fmt 0
    D  EMPTY (no value, no formula)
[12] A="Active column pulls from:" [note]
[13]
    A  =Results!B6   <- as written in A13  fmt 0.0
        values: A=GiveWell 2020
[15] A="Derived value assignments"
[16] A="Value assigned to increasing consumption by 10% for one person for one year"
    B,E  =B5*(ln(1.1)/ln(2))   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.1375035237, E=0.0550014095
    C:D  =if(C5>0,C5*(ln(1.1)/ln(2)),"")   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.1375035237, D=
[17] A="Value assigned to increasing consumption by 25% for one person for one year"
    B,E  =B5*(ln(1.25)/ln(2))   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.3219280949, E=0.128771238
    C:D  =if(C5>0,C5*(ln(1.25)/ln(2)),"")   <- as written in C17  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=0.3219280949, D=
[18] A="Value assigned to increasing ln(consumption) by one unit for one person for one year"
    B,E  =B5/ln(2)   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1.442695041, E=0.5770780164
    C:D  =if(C5>0,C5/ln(2),"")   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=1.442695041, D=
[20] A="Value assigned to increasing consumption by 10% for 100 people for one year"
    B,E  =100*B5*(ln(1.1)/ln(2))   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=13.75035237, E=5.50014095
    C:D  =if(C5>0,100*C5*(ln(1.1)/ln(2)),"")   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=13.75035237, D=
[21] A="Value assigned to increasing consumption by 25% for 100 people for one year"
    B,E  =100*B5*(ln(1.25)/ln(2))   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=32.19280949, E=12.8771238
    C:D  =if(C5>0,100*C5*(ln(1.25)/ln(2)),"")   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=32.19280949, D=
[23] A="Implications"
[24] A="Value of an age 5+ life saved relative to an under-5 life saved"
    B:E  =iferror(B9/B8, " ")   <- as written in B24  fmt 0%
        values: B=0.7108639863, C=0.7108639863, D=, E=0.8149466192
[25] A="Value of doubling consumption for one person for one year relative to saving the life of a child under-5 (AMF)"
    B:E  =iferror(B5/B8, " ")   <- as written in B25  fmt 0%
        values: B=0.008554319932, C=0.008554319932, D=, E=0.01094990419
[26]
    B:E  =iferror(B8/#REF!, " ")   <- as written in B26  fmt 0%
        values: B=, C=, D=, E=
[27] A="Discount rate" [note]
[28] A="Improving circumstances over time"
    B  =index($A$1:$V$35,match($A28,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B28  fmt 0.0%
        values: B=0.017
    C  entered values: C=0.017  fmt 0.0%
[29] A="Compounding non-monetary benefits"
    B  =index($A$1:$V$35,match($A29,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B29  fmt 0.0%
        values: B=0.009
    C  entered values: C=0.009  fmt 0.0%
[30] A="Temporal uncertainty"
    B  =index($A$1:$V$35,match($A30,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B30  fmt 0.0%
        values: B=0.014
    C  entered values: C=0.014  fmt 0.0%
[31] A="Pure time preference (donors)"
    B  =index($A$1:$V$35,match($A31,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B31  fmt 0.0%
        values: B=0
    C  entered values: C=0  fmt 0.0%
[32] A="Pure time preference (program participants)"
    B  =index($A$1:$V$35,match($A32,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B32  fmt 0.0%
        values: B=0
    C  entered values: C=0  fmt 0.0%
[33] A="Overall discount rate"
    B  =index($A$1:$V$35,match($A33,$A$1:$A$35,0),match($A$13,$A$1:$T$1,0))   <- as written in B33  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.04
    C  =sum(C28:C32)   <- as written in C33  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.04
    E  =C33   <- as written in E33  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.04
    D  EMPTY (no value, no formula)
```
