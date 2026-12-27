# Vaccine efficacy in order age g

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] D="Under 5, adjusted" | E="5-14 years" | F="15-49 years" | G="50 to 74 years" | H="Under 5, adjusted" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[3] A="Vaccine" | B="Vaccine efficacy (VE)" [note] | C="Risk reduction (RR, equals 1 - VE)" | D:G="Probability of death from diseases prevented by vaccine" | H:K="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[4] A="PCV vaccine (3 doses)"
    B  ='Vaccine efficacy data'!B17   <- as written in B4  (pattern 1 of 7 in this row)
        values: B=#REF!
    C  =1-B4   <- as written in C4  (pattern 2 of 7 in this row)
        values: C=#REF!
    D  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$H$5:$H$17)   <- as written in D4  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.001965225826
    E  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$I$5:$I$17)   <- as written in E4  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0002458190709
    F  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$J$5:$J$17)   <- as written in F4  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0005479191537
    G  =sumif('Probability of death'!$M$5:$M$17,$A4,'Probability of death'!$K$5:$K$17)   <- as written in G4  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.00368001451
    H:K  =D4/sum(D$4:D$9)   <- as written in H4  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.3539083727, I=0.1984624849, J=0.05310274451, K=0.1145450502
[5] A="DTP vaccine (3 doses)"
    B  ='Vaccine efficacy data'!B18   <- as written in B5  (pattern 1 of 7 in this row)
        values: B=#REF!
    C  =1-B5   <- as written in C5  (pattern 2 of 7 in this row)
        values: C=#REF!
    D  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$H$5:$H$17)   <- as written in D5  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.0008747683732
    E  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$I$5:$I$17)   <- as written in E5  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0001295
    F  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$J$5:$J$17)   <- as written in F5  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0002099
    G  =sumif('Probability of death'!$M$5:$M$17,$A5,'Probability of death'!$K$5:$K$17)   <- as written in G5  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.000518
    H:K  =D5/sum(D$4:D$9)   <- as written in H5  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.1575329651, I=0.1045520663, J=0.02034290278, K=0.01612339729
[6] A="HiB vaccine (3 doses)"
    B  ='Vaccine efficacy data'!B19   <- as written in B6  (pattern 1 of 7 in this row)
        values: B=#REF!
    C  =1-B6   <- as written in C6  (pattern 2 of 7 in this row)
        values: C=#REF!
    D  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$H$5:$H$17)   <- as written in D6  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=8.445421544e-06
    E  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$I$5:$I$17)   <- as written in E6  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=1.998247837e-06
    F  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$J$5:$J$17)   <- as written in F6  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=4.275678316e-06
    G  =sumif('Probability of death'!$M$5:$M$17,$A6,'Probability of death'!$K$5:$K$17)   <- as written in G6  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=8.249708644e-06
    H:K  =D6/sum(D$4:D$9)   <- as written in H6  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.00152089666, I=0.001613289114, J=0.0004143864139, K=0.0002567824904
[7] A="Measles vaccine (2 doses)"
    B  ='Vaccine efficacy data'!B20   <- as written in B7  (pattern 1 of 7 in this row)
        values: B=#REF!
    C  =1-B7   <- as written in C7  (pattern 2 of 7 in this row)
        values: C=#REF!
    D  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$H$5:$H$17)   <- as written in D7  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.0002929019008
    E  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$I$5:$I$17)   <- as written in E7  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=7.9e-05
    F  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$J$5:$J$17)   <- as written in F7  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=1.6e-05
    G  =sumif('Probability of death'!$M$5:$M$17,$A7,'Probability of death'!$K$5:$K$17)   <- as written in G7  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=9.6e-07
    H:K  =D7/sum(D$4:D$9)   <- as written in H7  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.05274734013, I=0.06378079719, J=0.001550673866, K=2.988119962e-05
[8] A="BCG vaccine"
    B  ='Vaccine efficacy data'!B21   <- as written in B8  (pattern 1 of 7 in this row)
        values: B=#REF!
    C  =1-B8   <- as written in C8  (pattern 2 of 7 in this row)
        values: C=#REF!
    D  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$H$5:$H$17)   <- as written in D8  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.00076
    E  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$I$5:$I$17)   <- as written in E8  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.00049
    F  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$J$5:$J$17)   <- as written in F8  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0088
    G  =sumif('Probability of death'!$M$5:$M$17,$A8,'Probability of death'!$K$5:$K$17)   <- as written in G8  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.022
    H:K  =D8/sum(D$4:D$9)   <- as written in H8  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.1368648629, I=0.3956024129, J=0.8528706261, K=0.6847774912
[9] A="Rotavirus vaccine (2 doses)"
    B  ='Vaccine efficacy data'!B22   <- as written in B9  (pattern 1 of 7 in this row)  fmt 0.00
        values: B=#REF!
    C  =1-B9   <- as written in C9  (pattern 2 of 7 in this row)  fmt 0.00
        values: C=#REF!
    D  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$H$5:$H$17)   <- as written in D9  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.001651581149
    E  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$I$5:$I$17)   <- as written in E9  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0002923
    F  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$J$5:$J$17)   <- as written in F9  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.00074
    G  =sumif('Probability of death'!$M$5:$M$17,$A9,'Probability of death'!$K$5:$K$17)   <- as written in G9  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.00592
    H:K  =D9/sum(D$4:D$9)   <- as written in H9  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.2974255625, I=0.2359889496, J=0.07171866629, K=0.1842673976
[11] G="Weighted VE"
    H:K  =sumproduct($B$4:$B$9,H4:H9)   <- as written in H11  fmt 0.00
        values: H=#REF!, I=#REF!, J=#REF!, K=#REF!
[12] G="Weighted RR"
    H:K  =sumproduct($C$4:$C$9,H4:H9)   <- as written in H12  fmt 0.00
        values: H=#REF!, I=#REF!, J=#REF!, K=#REF!
```
