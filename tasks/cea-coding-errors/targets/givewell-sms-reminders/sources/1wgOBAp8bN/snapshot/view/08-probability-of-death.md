# Probability of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Percent of deaths caused by pathogens addressed by vaccine (etiology adjustment)" [note] | F="% of under 5 deaths that occur after vaccine started" [note] | G="Under 5" | H="Under 5, adjusted for etiological fraction and % after recommended age of vaccination" | I="5-14 years" | J="15-49 years" | K="50-74 years"
[2] A="Probability of death in this age bracket if alive at start of age bracket" | M="Vaccine"
[3] B="Lower respiratory infections"
    G,I:K  entered values: G=0.007, I=0.00055, J=0.0012, K=0.0085  fmt 0.00%
    H  =G3   <- as written in H3  fmt 0.00%
        values: H=0.007
[4] C="Of which S.pneumoniae" [note]
    E  entered values: E=0.42  fmt 0%
[5] D="Lower respiratory infections (S.Pneumoniae)" | M="PCV vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I4   <- as written in F5  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6424295721
    G,I:K  =G3*$E$4   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.00294, I=0.000231, J=0.000504, K=0.00357
    H  =G5*F5   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.001888742942
[6] C="Of which HiB"
    E  entered values: E=0  fmt 0%
[7] D="Lower respiratory infections (HiB)" | M="HiB vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I5   <- as written in F7  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.6424295721
    G,I:K  =G3*$E$6   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0, I=0, J=0, K=0
    H  =G7*F7   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0
[8] B="Pneumococcal meningitis" | M="PCV vaccine (3 doses)"
    E  entered values: E=0.54  fmt 0%
    F  =1-'Deaths before vaccine administe'!I6   <- as written in F8  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8785271019
    G  =0.000161218669618335*$E$8   <- as written in G8  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=8.705808159e-05
    H  =G8*F8   <- as written in H8  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=7.648288412e-05
    I  =0.0000274427238491404*$E$8   <- as written in I8  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=1.481907088e-05
    J  =0.0000813317661204196*$E$8   <- as written in J8  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=4.391915371e-05
    K  =0.000203730574767624*$E$8   <- as written in K8  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=0.0001100145104
[9] B="Whooping cough" | M="DTP vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I7   <- as written in F9  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9397952467
    G,I:K  entered values: G=0.00088, I=9.6e-05, J=2.7e-05, K=6.5e-06  fmt 0.00%
    H  =G9*F9   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0008270198171
[10] B="Diphtheria" | M="DTP vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I8   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9582069472
    G,I:K  entered values: G=6.2e-06, I=3.5e-06, J=2.9e-06, K=1.5e-06  fmt 0.00%
    H  =G10*F10   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=5.940883072e-06
[11] B="Tetanus" | M="DTP vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I9   <- as written in F11  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.1348634614
    G,I:K  entered values: G=0.00031, I=3e-05, J=0.00018, K=0.00051  fmt 0.00%
    H  =G11*F11   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=4.180767303e-05
[12] B="H influenzae type B meningitis" | M="HiB vaccine (3 doses)"
    E  entered values: E=0.01  fmt 0%
    F  =1-'Deaths before vaccine administe'!I10   <- as written in F12  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8796808274
    G  =0.000960055202054486*$E$12   <- as written in G12  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=9.600552021e-06
    H  =G12*F12   <- as written in H12  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=8.445421544e-06
    I  =0.000199824783677073*$E$12   <- as written in I12  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=1.998247837e-06
    J  =0.00042756783161017*$E$12   <- as written in J12  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=4.275678316e-06
    K  =0.00082497086441438*$E$12   <- as written in K12  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=8.249708644e-06
[13] B="Measles" | M="Measles vaccine (2 doses)"
    F  =1-'Deaths before vaccine administe'!I11   <- as written in F13  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.8368625737
    G,I:K  entered values: G=0.00035, I=7.9e-05, J=1.6e-05, K=9.6e-07  fmt 0.00%
    H  =G13*F13   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0002929019008
[14] B="Tuberculosis" | M="BCG vaccine"
    F  =1-'Deaths before vaccine administe'!I12   <- as written in F14  (pattern 1 of 2 in this row)  fmt 0%
        values: F=1
    G,I:K  entered values: G=0.00076, I=0.00049, J=0.0088, K=0.022  fmt 0.00%
    H  =G14*F14   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.00076
[15] B="Diarrhea"
    G,I:K  entered values: G=0.0049, I=0.00079, J=0.002, K=0.016  fmt 0.00%
    H  =G15*F15   <- as written in H15  fmt 0.00%
        values: H=0
[16] C="Of which rotavirus"
    E  entered values: E=0.37  fmt 0%
[17] D="Diarrhea (rotavirus)" | M="Rotavirus vaccine (2 doses)"
    F  =1-'Deaths before vaccine administe'!I13   <- as written in F17  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.9109658845
    G,I:K  =G15*$E$16   <- as written in G17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.001813, I=0.0002923, J=0.00074, K=0.00592
    H  =G17*F17   <- as written in H17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.001651581149
[19] B="Total"
    H:K  =sum(H5:H14,H17)   <- as written in H19  fmt 0.00%
        values: H=0.00555292267, I=0.001238617319, J=0.01031809483, K=0.03212722422
[21] B="Percentage from different age groups"
    H:K  =H19/sum($H$19:$K$19)   <- as written in H21  fmt 0.0%
        values: H=0.112779791, I=0.02515630247, J=0.2095603788, K=0.6525035278
```
