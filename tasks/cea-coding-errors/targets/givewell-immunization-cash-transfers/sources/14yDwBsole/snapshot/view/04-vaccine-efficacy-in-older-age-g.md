# Vaccine efficacy in older age g

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] D="Under 5, adjusted" | E="5-14 years" | F="15-49 years" | G="50 to 74 years" | H="Under 5, adjusted" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[3] A="Vaccine" | B="Vaccine efficacy (VE)" [note] | C="Risk reduction (RR, equals 1 - VE)" | D:G="Probability of death from diseases prevented by vaccine" | H:K="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[4] A="PCV vaccine (three doses)"
    B  ='Vaccine efficacy data'!B17   <- as written in B4  (pattern 1 of 7 in this row)
        values: B=0.58
    C  =1-B4   <- as written in C4  (pattern 2 of 7 in this row)
        values: C=0.42
    D  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$H$5:$H$17)   <- as written in D4  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.007820385349
    E  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$I$5:$I$17)   <- as written in E4  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0003956893714
    F  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$J$5:$J$17)   <- as written in F4  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.001597539559
    G  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$K$5:$K$17)   <- as written in G4  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.0116656736
    H:K  =D4/sum(D$4:D$9)   <- as written in H4  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.4602278013, I=0.2897721027, J=0.1699049205, K=0.2512555401
[5] A="DTP vaccine (three doses)"
    B  ='Vaccine efficacy data'!B18   <- as written in B5  (pattern 1 of 7 in this row)
        values: B=0.84
    C  =1-B5   <- as written in C5  (pattern 2 of 7 in this row)
        values: C=0.16
    D  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$H$5:$H$17)   <- as written in D5  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.001550473836
    E  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$I$5:$I$17)   <- as written in E5  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.000157
    F  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$J$5:$J$17)   <- as written in F5  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0001923813705
    G  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$K$5:$K$17)   <- as written in G5  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.0005088372638
    H:K  =D5/sum(D$4:D$9)   <- as written in H5  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.09124501321, I=0.1149745821, J=0.02046055214, K=0.01095934842
[6] A="HiB vaccine (three doses)"
    B  ='Vaccine efficacy data'!B19   <- as written in B6  (pattern 1 of 7 in this row)
        values: B=0.82
    C  =1-B6   <- as written in C6  (pattern 2 of 7 in this row)
        values: C=0.18
    D  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$H$5:$H$17)   <- as written in D6  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.000477562672
    E  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$I$5:$I$17)   <- as written in E6  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=2.830210218e-05
    F  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$J$5:$J$17)   <- as written in F6  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=9.126320209e-05
    G  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$K$5:$K$17)   <- as written in G6  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.0006585138333
    H:K  =D6/sum(D$4:D$9)   <- as written in H6  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.02810444866, I=0.02072625714, J=0.009706217917, K=0.01418308574
[7] A="Measles vaccine"
    B  ='Vaccine efficacy data'!B20   <- as written in B7  (pattern 1 of 7 in this row)
        values: B=0.85
    C  =1-B7   <- as written in C7  (pattern 2 of 7 in this row)
        values: C=0.15
    D  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$H$5:$H$17)   <- as written in D7  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.00212867806
    E  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$I$5:$I$17)   <- as written in E7  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0004329899324
    F  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$J$5:$J$17)   <- as written in F7  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=7.24e-05
    G  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$K$5:$K$17)   <- as written in G7  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=6.85e-06
    H:K  =D7/sum(D$4:D$9)   <- as written in H7  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.125272193, I=0.3170881308, J=0.007700038582, K=0.000147535454
[8] A="BCG vaccine"
    B  ='Vaccine efficacy data'!B21   <- as written in B8  (pattern 1 of 7 in this row)
        values: B=0.85
    C  =1-B8   <- as written in C8  (pattern 2 of 7 in this row)
        values: C=0.15
    D  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$H$5:$H$17)   <- as written in D8  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.001478135779
    E  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$I$5:$I$17)   <- as written in E8  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0001977328385
    F  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$J$5:$J$17)   <- as written in F8  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.006636925413
    G  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$K$5:$K$17)   <- as written in G8  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.02870386783
    H:K  =D8/sum(D$4:D$9)   <- as written in H8  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.08698793592, I=0.1448041431, J=0.7058643887, K=0.6182245505
[9] A="Rotavirus vaccine (two doses)"
    B  ='Vaccine efficacy data'!B22   <- as written in B9  (pattern 1 of 7 in this row)  fmt 0.00
        values: B=0.46
    C  =1-B9   <- as written in C9  (pattern 2 of 7 in this row)  fmt 0.00
        values: C=0.54
    D  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$H$5:$H$17)   <- as written in D9  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.003537187028
    E  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$I$5:$I$17)   <- as written in E9  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0001538049611
    F  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$J$5:$J$17)   <- as written in F9  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0008120407449
    G  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$K$5:$K$17)   <- as written in G9  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.004885775373
    H:K  =D9/sum(D$4:D$9)   <- as written in H9  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.2081626079, I=0.1126347842, J=0.08636388212, K=0.1052299398
[11] G="Weighted VE"
    H:K  =sumproduct($B$4:$B$9,H4:H9)   <- as written in H11  fmt 0.00
        values: H=0.642799493, I=0.7260624329, J=0.7699479654, K=0.7405862416
[12] G="Weighted RR"
    H:K  =sumproduct($C$4:$C$9,H4:H9)   <- as written in H12  fmt 0.00
        values: H=0.357200507, I=0.2739375671, J=0.2300520346, K=0.2594137584
```
