# Vaccine efficacy in older age g

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] D="Under 5, after the recommended age of vaccination" | E="5-14 years" | F="15-49 years" | G="50 to 74 years" | H="Under 5, after the recommended age of vaccination" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[3] A="Vaccine" | B="Vaccine efficacy (VE)" [note] | C="Risk reduction (RR, equals 1 - VE)" | D:G="Probability of death from diseases prevented by vaccine" | H:K="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[4] A="PCV vaccine (three doses)"
    B  ='Vaccine efficacy data'!B17   <- as written in B4  (pattern 1 of 7 in this row)
        values: B=0.58
    C  =1-B4   <- as written in C4  (pattern 2 of 7 in this row)
        values: C=0.42
    D  =SUM('Probability of death'!E11,'Probability of death'!E31)   <- as written in D4  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.01288597679
    E  =SUM('Probability of death'!E12,'Probability of death'!E32)   <- as written in E4  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0006240574688
    F  =SUM('Probability of death'!E13,'Probability of death'!E33)   <- as written in F4  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.003120165956
    G  =SUM('Probability of death'!E14,'Probability of death'!E34)   <- as written in G4  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.01748050499
    H:K  =D4/sum(D$4:D$9)   <- as written in H4  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.3902240993, I=0.2463935317, J=0.177793049, K=0.2489150994
[5] A="DTP vaccine (three doses)"
    B  ='Vaccine efficacy data'!B18   <- as written in B5  (pattern 1 of 7 in this row)
        values: B=0.84
    C  =1-B5   <- as written in C5  (pattern 2 of 7 in this row)
        values: C=0.16
    D  =SUM('Probability of death'!E45,'Probability of death'!E52,'Probability of death'!E59)   <- as written in D5  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.00543464584
    E  =SUM('Probability of death'!E46,'Probability of death'!E53,'Probability of death'!E60)   <- as written in E5  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0005273243333
    F  =SUM('Probability of death'!E47,'Probability of death'!E54,'Probability of death'!E61)   <- as written in F5  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.00056579
    G  =SUM('Probability of death'!E48,'Probability of death'!E55,'Probability of death'!E62)   <- as written in G5  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.001041918333
    H:K  =D5/sum(D$4:D$9)   <- as written in H5  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.1645765636, I=0.208200865, J=0.03223980089, K=0.01483648245
[6] A="HiB vaccine (three doses)"
    B  ='Vaccine efficacy data'!B19   <- as written in B6  (pattern 1 of 7 in this row)
        values: B=0.82
    C  =1-B6   <- as written in C6  (pattern 2 of 7 in this row)
        values: C=0.18
    D  =SUM('Probability of death'!E17,'Probability of death'!E38)   <- as written in D6  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.0007954327642
    E  =SUM('Probability of death'!E18,'Probability of death'!E39)   <- as written in E6  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=4.484386821e-05
    F  =SUM('Probability of death'!E19,'Probability of death'!E40)   <- as written in F6  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.0002056229227
    G  =SUM('Probability of death'!E20,'Probability of death'!E41)   <- as written in G6  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.00104346225
    H:K  =D6/sum(D$4:D$9)   <- as written in H6  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.02408797091, I=0.01770548325, J=0.01171678907, K=0.01485846718
[7] A="Measles vaccine"
    B  ='Vaccine efficacy data'!B20   <- as written in B7  (pattern 1 of 7 in this row)
        values: B=0.85
    C  =1-B7   <- as written in C7  (pattern 2 of 7 in this row)
        values: C=0.15
    D  ='Probability of death'!E66   <- as written in D7  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.001525855215
    E  ='Probability of death'!E67   <- as written in E7  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0002541353333
    F  ='Probability of death'!E68   <- as written in F7  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=4.02e-05
    G  ='Probability of death'!E69   <- as written in G7  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=3.646666667e-06
    H:K  =D7/sum(D$4:D$9)   <- as written in H7  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.04620724427, I=0.1003389999, J=0.002290673211, K=5.192701221e-05
[8] A="BCG vaccine"
    B  ='Vaccine efficacy data'!B21   <- as written in B8  (pattern 1 of 7 in this row)
        values: B=0.85
    C  =1-B8   <- as written in C8  (pattern 2 of 7 in this row)
        values: C=0.15
    D  ='Probability of death'!E73   <- as written in D8  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.001868324
    E  ='Probability of death'!E74   <- as written in E8  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0002663596667
    F  ='Probability of death'!E75   <- as written in F8  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.008659468333
    G  ='Probability of death'!E76   <- as written in G8  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.02670207067
    H:K  =D8/sum(D$4:D$9)   <- as written in H8  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.05657817503, I=0.1051654731, J=0.4934331376, K=0.3802263481
[9] A="Rotavirus vaccine (two doses)"
    B  ='Vaccine efficacy data'!B22   <- as written in B9  (pattern 1 of 7 in this row)  fmt 0.00
        values: B=0.46
    C  =1-B9   <- as written in C9  (pattern 2 of 7 in this row)  fmt 0.00
        values: C=0.54
    D  ='Probability of death'!E86   <- as written in D9  (pattern 3 of 7 in this row)  fmt 0.00%
        values: D=0.01051175663
    E  ='Probability of death'!E87   <- as written in E9  (pattern 4 of 7 in this row)  fmt 0.00%
        values: E=0.0008160465841
    F  ='Probability of death'!E88   <- as written in F9  (pattern 5 of 7 in this row)  fmt 0.00%
        values: F=0.004958178786
    G  ='Probability of death'!E89   <- as written in G9  (pattern 6 of 7 in this row)  fmt 0.00%
        values: G=0.02395517332
    H:K  =D9/sum(D$4:D$9)   <- as written in H9  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.3183259469, I=0.3221956469, J=0.2825265502, K=0.3411116758
[11] G="Weighted VE"
    H:K  =sumproduct($B$4:$B$9,H4:H9)   <- as written in H11  fmt 0.00
        values: H=0.6181239691, I=0.655204271, J=0.6911366205, K=0.6491652508
[12] G="Weighted RR"
    H:K  =sumproduct($C$4:$C$9,H4:H9)   <- as written in H12  fmt 0.00
        values: H=0.3818760309, I=0.344795729, J=0.3088633795, K=0.3508347492
```
