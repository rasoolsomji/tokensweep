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
        values: D=0.006802835347
    E  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$I$5:$I$17)   <- as written in E4  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0002710623625
    F  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$J$5:$J$17)   <- as written in F4  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.001733148554
    G  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$K$5:$K$17)   <- as written in G4  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.01281684192
    H:K  =D4/sum(D$4:D$9)   <- as written in H4  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.4125602596, I=0.2564093211, J=0.1937889212, K=0.3140546766
[5] A="DTP vaccine (three doses)"
    B  ='Vaccine efficacy data'!B18   <- as written in B5  (pattern 1 of 7 in this row)
        values: B=0.84
    C  =1-B5   <- as written in C5  (pattern 2 of 7 in this row)
        values: C=0.16
    D  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$H$5:$H$17)   <- as written in D5  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.002705972782
    E  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$I$5:$I$17)   <- as written in E5  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.000228
    F  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$J$5:$J$17)   <- as written in F5  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.000193
    G  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$K$5:$K$17)   <- as written in G5  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.000395
    H:K  =D5/sum(D$4:D$9)   <- as written in H5  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.1641046382, I=0.2156748161, J=0.02157995153, K=0.009678795922
[6] A="HiB vaccine (three doses)"
    B  ='Vaccine efficacy data'!B19   <- as written in B6  (pattern 1 of 7 in this row)
        values: B=0.82
    C  =1-B6   <- as written in C6  (pattern 2 of 7 in this row)
        values: C=0.18
    D  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$H$5:$H$17)   <- as written in D6  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.0004175810232
    E  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$I$5:$I$17)   <- as written in E6  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=2.133470769e-05
    F  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$J$5:$J$17)   <- as written in F6  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=9.826270436e-05
    G  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$K$5:$K$17)   <- as written in G6  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.0007158195989
    H:K  =D6/sum(D$4:D$9)   <- as written in H6  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.02532434295, I=0.02018139982, J=0.01098706942, K=0.01753992865
[7] A="Measles vaccine"
    B  ='Vaccine efficacy data'!B20   <- as written in B7  (pattern 1 of 7 in this row)
        values: B=0.85
    C  =1-B7   <- as written in C7  (pattern 2 of 7 in this row)
        values: C=0.15
    D  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$H$5:$H$17)   <- as written in D7  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.0007178051015
    E  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$I$5:$I$17)   <- as written in E7  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0001
    F  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$J$5:$J$17)   <- as written in F7  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=1.4e-05
    G  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$K$5:$K$17)   <- as written in G7  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=1.2e-06
    H:K  =D7/sum(D$4:D$9)   <- as written in H7  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.04353153412, I=0.0945942176, J=0.001565385085, K=2.940393698e-05
[8] A="BCG vaccine"
    B  ='Vaccine efficacy data'!B21   <- as written in B8  (pattern 1 of 7 in this row)
        values: B=0.85
    C  =1-B8   <- as written in C8  (pattern 2 of 7 in this row)
        values: C=0.15
    D  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$H$5:$H$17)   <- as written in D8  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.00097
    E  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$I$5:$I$17)   <- as written in E8  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.00015
    F  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$J$5:$J$17)   <- as written in F8  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0055
    G  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$K$5:$K$17)   <- as written in G8  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.02
    H:K  =D8/sum(D$4:D$9)   <- as written in H8  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.05882597937, I=0.1418913264, J=0.6149727121, K=0.4900656163
[9] A="Rotavirus vaccine (two doses)"
    B  ='Vaccine efficacy data'!B22   <- as written in B9  (pattern 1 of 7 in this row)  fmt 0.00
        values: B=0.46
    C  =1-B9   <- as written in C9  (pattern 2 of 7 in this row)  fmt 0.00
        values: C=0.54
    D  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$H$5:$H$17)   <- as written in D9  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.004875118978
    E  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$I$5:$I$17)   <- as written in E9  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.00028675
    F  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$J$5:$J$17)   <- as written in F9  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.001405075
    G  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$K$5:$K$17)   <- as written in G9  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.006882
    H:K  =D9/sum(D$4:D$9)   <- as written in H9  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.2956532458, I=0.271248919, J=0.1571059606, K=0.1686315786
[11] G="Weighted VE"
    H:K  =sumproduct($B$4:$B$9,H4:H9)   <- as written in H11  fmt 0.00
        values: H=0.6209031874, I=0.6722202148, J=0.735860255, K=0.6988159358
[12] G="Weighted RR"
    H:K  =sumproduct($C$4:$C$9,H4:H9)   <- as written in H12  fmt 0.00
        values: H=0.3790968126, I=0.3277797852, J=0.264139745, K=0.3011840642
```
