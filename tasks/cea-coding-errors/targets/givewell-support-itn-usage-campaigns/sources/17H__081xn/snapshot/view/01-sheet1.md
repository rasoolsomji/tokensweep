# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Adjustment for non-response bias" | C="User input" [note]
    B  entered values: B=0.1  fmt 0%
[4] A="Country" | B="Distribution year" | C="PDM" | D="% of selected households that were visited" [note] | E="% of visited households that were "spares"" [note] | F="Response rate" | G="Net presence, respondents" | H="Non-response rate" | I="Assumed net presence, non-respondents" | J="Assumed net presence, selected households" | K="Adjustment factor"
[5] A="Togo"
    B:C  entered values: B=2017, C=18
    D:E  entered values: D=0.95, E=0.216  fmt 0.0%
    F  =D5*(1-E5)   <- as written in F5  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.7448
    G  ='Results Summary'!E5   <- as written in G5  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9646497506
    H  =1-F5   <- as written in H5  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.2552
    I  =G5*(1-$B$2)   <- as written in I5  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8681847755
    J  =(F5*G5)+(H5*I5)   <- as written in J5  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.940031889
    K  =J5/G5   <- as written in K5  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.97448
[6]
    C  entered values: C=24
    D:E  entered values: D=0.99, E=0.243  fmt 0.0%
    F  =D6*(1-E6)   <- as written in F6  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.74943
    G  ='Results Summary'!F5   <- as written in G6  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9871814475
    H  =1-F6   <- as written in H6  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.25057
    I  =G6*(1-$B$2)   <- as written in I6  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8884633028
    J  =(F6*G6)+(H6*I6)   <- as written in J6  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.962445642
    K  =J6/G6   <- as written in K6  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.974943
[7] A="Uganda"
    B:C  entered values: B=2017, C=24
    D:E  entered values: D=0.93, E=0.174  fmt 0.0%
    F  =D7*(1-E7)   <- as written in F7  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.76818
    G  ='Results Summary'!F6   <- as written in G7  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9410252365
    H  =1-F7   <- as written in H7  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.23182
    I  =G7*(1-$B$2)   <- as written in I7  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8469227129
    J  =(F7*G7)+(H7*I7)   <- as written in J7  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.9192103895
    K  =J7/G7   <- as written in K7  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.976818
[8] A="Zambia"
    B:C  entered values: B=2017, C=12
    D:E  entered values: D=0.82, E=0.27  fmt 0.0%
    F  =D8*(1-E8)   <- as written in F8  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.5986
    G  ='Results Summary'!D7   <- as written in G8  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9591712566
    H  =1-F8   <- as written in H8  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.4014
    I  =G8*(1-$B$2)   <- as written in I8  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8632541309
    J  =(F8*G8)+(H8*I8)   <- as written in J8  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.9206701223
    K  =J8/G8   <- as written in K8  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.95986
[9] A="Ghana"
    B:C  entered values: B=2018, C=9
    D:E  entered values: D=0.98, E=0.046  fmt 0.0%
    F  =D9*(1-E9)   <- as written in F9  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.93492
    G  ='Results Summary'!C8   <- as written in G9  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9564707852
    H  =1-F9   <- as written in H9  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.06508
    I  =G9*(1-$B$2)   <- as written in I9  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8608237067
    J  =(F9*G9)+(H9*I9)   <- as written in J9  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.9502460733
    K  =J9/G9   <- as written in K9  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.993492
[10] A="Malawi"
    B:C  entered values: B=2018, C=9
    D:E  entered values: D=0.78, E=0.177  fmt 0.0%
    F  =D10*(1-E10)   <- as written in F10  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.64194
    G  ='Results Summary'!C9   <- as written in G10  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9811054109
    H  =1-F10   <- as written in H10  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.35806
    I  =G10*(1-$B$2)   <- as written in I10  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8829948698
    J  =(F10*G10)+(H10*I10)   <- as written in J10  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.9459759506
    K  =J10/G10   <- as written in K10  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.964194
[11] A="Guinea"
    B:C  entered values: B=2019, C=9
    D:E  entered values: D=0.9, E=0.068  fmt 0.0%
    F  =D11*(1-E11)   <- as written in F11  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8388
    G  ='Results Summary'!C10   <- as written in G11  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.9603795478
    H  =1-F11   <- as written in H11  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.1612
    I  =G11*(1-$B$2)   <- as written in I11  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.8643415931
    J  =(F11*G11)+(H11*I11)   <- as written in J11  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.9448982295
    K  =J11/G11   <- as written in K11  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.98388
[12] A="DRC (Équateur)" [note]
    B:C  entered values: B=2019, C=9
    D:E  entered values: D=0.79, E=0.06  fmt 0.0%
    F  =D12*(1-E12)   <- as written in F12  (pattern 1 of 5 in this row)  fmt 0%
        values: F=0.7426
    G  entered values: G=0.98  fmt 0%
    H  =1-F12   <- as written in H12  (pattern 2 of 5 in this row)  fmt 0%
        values: H=0.2574
    I  =G12*(1-$B$2)   <- as written in I12  (pattern 3 of 5 in this row)  fmt 0%
        values: I=0.882
    J  =(F12*G12)+(H12*I12)   <- as written in J12  (pattern 4 of 5 in this row)  fmt 0%
        values: J=0.9547748
    K  =J12/G12   <- as written in K12  (pattern 5 of 5 in this row)  fmt 0%
        values: K=0.97426
[13] A="Average"
    K  =AVERAGE(K5:K12)   <- as written in K13  fmt 0%
        values: K=0.975240875
```
