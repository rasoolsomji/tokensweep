# Probability of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Percent of deaths caused by pathogens addressed by vaccine (etiology adjustment)" [note] | F="% of under 5 deaths that occur after vaccine started" [note] | G="Under 5" | H="Under 5, adjusted for etiological fraction and % after recommended age of vaccination" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[2] A="Probability of death in this age bracket if alive at start of age bracket" | M="Vaccine"
[3] B="Lower respiratory infections"
    G:K  entered values: G=0.017, H=0.017, I=0.0004, J=0.0029, K=0.024  fmt 0.00%
[4] C="Of which S.pneumoniae" [note]
    E  entered values: E=0.5041559064  fmt 0%
[5] D="Lower respiratory infections (S.Pneumoniae)" | M="PCV vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I4   <- as written in F5  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6966140869
    G,I:K  =G3*$E$4   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.008570650408, I=0.0002016623625, J=0.001462052128, K=0.01209974175
    H  =G5*F5   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.005970435808
[6] C="Of which HiB"
    E  entered values: E=0.02817152146  fmt 0%
[7] D="Lower respiratory infections (HiB)" | M="HiB vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I5   <- as written in F7  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6966140869
    G,I:K  =G3*$E$6   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0004789158648, I=1.126860858e-05, J=8.169741223e-05, K=0.000676116515
    H  =G7*F7   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0003336195378
[8] B="Pneumococcal meningitis" | M="PCV vaccine (three doses)"
    E  entered values: E=1  fmt 0%
    F  =1-'Deaths before vaccine administe'!I6   <- as written in F8  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8643894079
    G  =0.09629913681%*$E$8   <- as written in G8  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=0.0009629913681
    H  =G8*F8   <- as written in H8  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=0.0008323995384
    I  =0.00694%*$E$8   <- as written in I8  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=6.94e-05
    J  =0.02710964256%*$E$8   <- as written in J8  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=0.0002710964256
    K  =0.07171001634%*$E$8   <- as written in K8  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=0.0007171001634
[9] B="Whooping cough" | M="DTP vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I7   <- as written in F9  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9482339481
    G,I:K  entered values: G=0.0024, I=0.00015, J=3.3e-05, K=1.1e-05  fmt 0.00%
    H  =G9*F9   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.002275761475
[10] B="Diphtheria" | M="DTP vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I8   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9747563363
    G,I:K  entered values: G=0.00038, I=4.2e-05, J=2e-05, K=1.4e-05  fmt 0.00%
    H  =G10*F10   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0003704074078
[11] B="Tetanus" | M="DTP vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I9   <- as written in F11  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.157378682
    G,I:K  entered values: G=0.00038, I=3.6e-05, J=0.00014, K=0.00037  fmt 0.00%
    H  =G11*F11   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=5.980389915e-05
[12] B="H influenzae type B meningitis" | M="HiB vaccine (three doses)"
    E  entered values: E=0.1126088691  fmt 0%
    F  =1-'Deaths before vaccine administe'!I10   <- as written in F12  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.884377378
    G  =0.0843082144026163%*$E$12   <- as written in G12  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=9.493852679e-05
    H  =G12*F12   <- as written in H12  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=8.396148539e-05
    I  =0.00893899316467841%*$E$12   <- as written in I12  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=1.006609911e-05
    J  =0.014710468428791%*$E$12   <- as written in J12  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=1.656529214e-05
    K  =0.0352575106067314%*$E$12   <- as written in K12  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=3.970308396e-05
[13] B="Measles" | M="Measles vaccine"
    F  =1-'Deaths before vaccine administe'!I11   <- as written in F13  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.8648254235
    G,I:K  entered values: G=0.00083, I=0.0001, J=1.4e-05, K=1.2e-06  fmt 0.00%
    H  =G13*F13   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0007178051015
[14] B="Tuberculosis" | M="BCG vaccine"
    F  =1-'Deaths before vaccine administe'!I12   <- as written in F14  (pattern 1 of 2 in this row)  fmt 0%
        values: F=1
    G,I:K  entered values: G=0.00097, I=0.00015, J=0.0055, K=0.02  fmt 0.00%
    H  =G14*F14   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.00097
[15] B="Diarrhea"
    G,I:K  entered values: G=0.018, I=0.001, J=0.0049, K=0.024  fmt 0.00%
    H  =G15*F15   <- as written in H15  fmt 0.00%
        values: H=0
[16] C="Of which rotavirus"
    E  =0.3441*E23   <- as written in E16  fmt 0%
        values: E=0.28675
[17] D="Diarrhea (rotavirus)" | M="Rotavirus vaccine (two doses)"
    F  =1-'Deaths before vaccine administe'!I13   <- as written in F17  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.9445159309
    G,I:K  =G15*$E$16   <- as written in G17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0051615, I=0.00028675, J=0.001405075, K=0.006882
    H  =G17*F17   <- as written in H17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.004875118978
[19] B="Total"
    H:K  =sum(H5:H14,H17)   <- as written in H19  fmt 0.00%
        values: H=0.01648931323, I=0.00105714707, J=0.008943486258, K=0.04081086152
[21] B="Percentage from different age groups"
    H:K  =H19/sum($H$19:$K$19)   <- as written in H21  fmt 0.0%
        values: H=0.2450091418, I=0.01570779164, J=0.1328882448, K=0.6063948217
[23] D="% of vaccinated infants in years 2021-2023 covered by rotavirus" [note]
    E  =5/6   <- as written in E23  fmt 0%
        values: E=0.8333333333
```
