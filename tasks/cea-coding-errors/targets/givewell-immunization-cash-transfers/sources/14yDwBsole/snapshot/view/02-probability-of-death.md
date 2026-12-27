# Probability of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Percent of deaths caused by pathogens addressed by vaccine (etiology adjustment)" [note] | F="% of under 5 deaths that occur after vaccine started" [note] | G="Under 5" | H="Under 5, adjusted for etiological fraction and % after recommended age of vaccination" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[2] A="Probability of death in this age bracket if alive at start of age bracket" | M="Vaccine"
[3] B="Lower respiratory infections" [note]
    G:K  entered values: G=0.02000430678, H=0.02, I=0.0006156403234, J=0.002502722894, K=0.02065768572  fmt 0.00%
[4] C="Of which S.pneumoniae" [note]
    E  entered values: E=0.53  fmt 0%
[5] D="Lower respiratory infections (S.Pneumoniae)" | M="PCV vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I4   <- as written in F5  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.659102014
    G,I:K  =G3*$E$4   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.01060228259, I=0.0003262893714, J=0.001326443134, K=0.01094857343
    H  =G5*F5   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.006987985811
[6] C="Of which HiB"
    E  entered values: E=0.03  fmt 0%
[7] D="Lower respiratory infections (HiB)" | M="HiB vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I5   <- as written in F7  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.659102014
    G,I:K  =G3*$E$6   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0006001292034, I=1.84692097e-05, J=7.508168682e-05, K=0.0006197305716
    H  =G7*F7   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0003955463666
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
        values: F=0.9289052933
    G,I:K  entered values: G=0.001395128113, I=9.89e-05, J=2.32e-05, K=8.93e-06  fmt 0.00%
    H  =G9*F9   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.001295941889
[10] B="Diphtheria" | M="DTP vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I8   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9764930118
    G,I:K  entered values: G=0.0002152860127, I=2.82e-05, J=1.51e-05, K=1e-05  fmt 0.00%
    H  =G10*F10   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0002102252869
[11] B="Tetanus" | M="DTP vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I9   <- as written in F11  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.1511927346
    G,I:K  entered values: G=0.0002930475464, I=2.99e-05, J=0.0001540813705, K=0.0004899072638  fmt 0.00%
    H  =G11*F11   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=4.43066599e-05
[12] B="H influenzae type B meningitis" | M="HiB vaccine (three doses)"
    E  entered values: E=0.11  fmt 0%
    F  =1-'Deaths before vaccine administe'!I10   <- as written in F12  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.884377378
    G  =0.0843082144026163%*$E$12   <- as written in G12  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=9.273903584e-05
    H  =G12*F12   <- as written in H12  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=8.201630536e-05
    I  =0.00893899316467841%*$E$12   <- as written in I12  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=9.832892481e-06
    J  =0.014710468428791%*$E$12   <- as written in J12  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=1.618151527e-05
    K  =0.0352575106067314%*$E$12   <- as written in K12  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=3.878326167e-05
[13] B="Measles" | M="Measles vaccine"
    F  =1-'Deaths before vaccine administe'!I11   <- as written in F13  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.7924092546
    G,I:K  entered values: G=0.002686336697, I=0.0004329899324, J=7.24e-05, K=6.85e-06  fmt 0.00%
    H  =G13*F13   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.00212867806
[14] B="Tuberculosis" | M="BCG vaccine"
    F  =1-'Deaths before vaccine administe'!I12   <- as written in F14  (pattern 1 of 2 in this row)  fmt 0%
        values: F=1
    G,I:K  entered values: G=0.001478135779, I=0.0001977328385, J=0.006636925413, K=0.02870386783  fmt 0.00%
    H  =G14*F14   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.001478135779
[15] B="Diarrhea"
    G,I:K  entered values: G=0.01366843618, I=0.0005592907675, J=0.002952875436, K=0.0177664559  fmt 0.00%
    H  =G15*F15   <- as written in H15  fmt 0.00%
        values: H=0
[16] C="Of which rotavirus"
    E  =0.33*E23   <- as written in E16  fmt 0%
        values: E=0.275
[17] D="Diarrhea (rotavirus)" [note] | M="Rotavirus vaccine (two doses)"
    F  =1-'Deaths before vaccine administe'!I13   <- as written in F17  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.9410365689
    G,I:K  =G15*$E$16   <- as written in G17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.00375881995, I=0.0001538049611, J=0.0008120407449, K=0.004885775373
    H  =G17*F17   <- as written in H17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.003537187028
[19] B="Total"
    H:K  =sum(H5:H14,H17)   <- as written in H19  fmt 0.00%
        values: H=0.01699242272, I=0.001365519206, J=0.00940255029, K=0.04642951789
[21] B="Percentage from different age groups"
    H:K  =H19/sum($H$19:$K$19)   <- as written in H21  fmt 0.0%
        values: H=0.2290392291, I=0.01840570184, J=0.1267360697, K=0.6258189994
[23] D="% of vaccinated infants in years 2021-2023 covered by rotavirus" [note]
    E  =5/6   <- as written in E23  fmt 0%
        values: E=0.8333333333
```
