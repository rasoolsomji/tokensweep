# Probability of death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Percent of deaths caused by pathogens addressed by vaccine (etiology adjustment)" [note] | F="% of under 5 deaths that occur after vaccine started" [note] | G="Under 5" | H="Under 5, adjusted for etiological fraction and % after recommended age of vaccination" | I="5-14 years" | J="15-49 years" | K="50 to 74 years"
[2] A="Probability of death in this age bracket if alive at start of age bracket" | M="Vaccine"
[3] B="Lower respiratory infections" [note]
    G:K  entered values: G=0.006949783271, H=0.006949783271, I=0.0005291309622, J=0.0009906230417, K=0.007165326589  fmt 0.00%
[4] C="Of which S.pneumoniae" [note]
    E  entered values: E=0.53  fmt 0%
[5] D="Lower respiratory infections (S.Pneumoniae)" | M="PCV vaccine (three doses)"
    F  =1-'Deaths before vaccine administe'!I4   <- as written in F5  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.659102014
    G,I:K  =G3*$E$4   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.003683385133, I=0.00028043941, J=0.0005250302121, K=0.003797623092
    H  =G5*F5   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.00242772656
[6] C="Of which HiB"
    E  entered values: E=0.03  fmt 0%
[7] D="Lower respiratory infections (HiB)" | M="HiB vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I5   <- as written in F7  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.659102014
    G,I:K  =G3*$E$6   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.0002084934981, I=1.587392887e-05, J=2.971869125e-05, K=0.0002149597977
    H  =G7*F7   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.0001374184845
[8] B="Pneumococcal meningitis" | M="PCV vaccine (3 doses)"
    E  entered values: E=1  fmt 0%
    F  =1-'Deaths before vaccine administe'!I6   <- as written in F8  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8643894079
    G  =0.000161218669618335*$E$8   <- as written in G8  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=0.0001612186696
    H  =G8*F8   <- as written in H8  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=0.0001393557104
    I  =0.0000274427238491404*$E$8   <- as written in I8  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=2.744272385e-05
    J  =0.0000813317661204196*$E$8   <- as written in J8  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=8.133176612e-05
    K  =0.000717100163350048*$E$8   <- as written in K8  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=0.0007171001634
[9] B="Whooping cough" | M="DPT vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I7   <- as written in F9  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9289052933
    G,I:K  entered values: G=0.0008042928949, I=9.057322586e-05, J=2.437594259e-05, K=4.82083297e-06  fmt 0.00%
    H  =G9*F9   <- as written in H9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0007471119274
[10] B="Diphtheria" | M="DPT vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I8   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9764930118
    G,I:K  entered values: G=5.348041666e-06, I=3.130924888e-06, J=2.196109531e-06, K=1.112685586e-06  fmt 0.00%
    H  =G10*F10   <- as written in H10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=5.222325314e-06
[11] B="Tetanus" | M="DPT vaccine (3 doses)"
    F  =1-'Deaths before vaccine administe'!I9   <- as written in F11  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.1511927346
    G,I:K  entered values: G=0.0002605469167, I=3.067422887e-05, J=0.0001606828209, K=0.0003936631526  fmt 0.00%
    H  =G11*F11   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=3.939280081e-05
[12] B="H influenzae type B meningitis" | M="HiB vaccine (3 doses)"
    E  entered values: E=0.11  fmt 0%
    F  =1-'Deaths before vaccine administe'!I10   <- as written in F12  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.884377378
    G  =0.0009600552021*$E$12   <- as written in G12  (pattern 2 of 6 in this row)  fmt 0.00%
        values: G=0.0001056060722
    H  =G12*F12   <- as written in H12  (pattern 3 of 6 in this row)  fmt 0.00%
        values: H=9.339562126e-05
    I  =0.0001998247837*$E$12   <- as written in I12  (pattern 4 of 6 in this row)  fmt 0.00%
        values: I=2.198072621e-05
    J  =0.0004275678316*$E$12   <- as written in J12  (pattern 5 of 6 in this row)  fmt 0.00%
        values: J=4.703246148e-05
    K  =0.0008249708644*$E$12   <- as written in K12  (pattern 6 of 6 in this row)  fmt 0.00%
        values: K=9.074679508e-05
[13] B="Measles" | M="Measles vaccine (2 doses)"
    F  =1-'Deaths before vaccine administe'!I11   <- as written in F13  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.7924092546
    G,I:K  entered values: G=0.002686336697, I=0.0004329899324, J=7.24e-05, K=6.85e-06  fmt 0.00%
    H  =G13*F13   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.00212867806
[14] B="Tuberculosis" | M="BCG vaccine"
    F  =1-'Deaths before vaccine administe'!I12   <- as written in F14  (pattern 1 of 2 in this row)  fmt 0%
        values: F=1
    G,I:K  entered values: G=0.0002709379832, I=6.863224309e-05, J=1.497166833e-05, K=6.762377086e-07  fmt 0.00%
    H  =G14*F14   <- as written in H14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.0002709379832
[15] B="Diarrhea"
    G,I:K  entered values: G=0.004978472627, I=0.000646937958, J=0.001663591762, K=0.009895158049  fmt 0.00%
    H  =G15*F15   <- as written in H15  fmt 0.00%
        values: H=0
[16] C="Of which rotavirus"
    E  =0.33*E23   <- as written in E16  fmt 0%
        values: E=0.33
[17] D="Diarrhea (rotavirus)" [note] | M="Rotavirus vaccine (2 doses)"
    F  =1-'Deaths before vaccine administe'!I13   <- as written in F17  (pattern 1 of 3 in this row)  fmt 0%
        values: F=0.9410365689
    G,I:K  =G15*$E$16   <- as written in G17  (pattern 2 of 3 in this row)  fmt 0.00%
        values: G=0.001642895967, I=0.0002134895261, J=0.0005489852813, K=0.003265402156
    H  =G17*F17   <- as written in H17  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.001546025184
[19] B="Total"
    H:K  =sum(H5:H14,H17)   <- as written in H19  fmt 0.00%
        values: H=0.007535264656, I=0.00118522687, J=0.001506724954, K=0.008492954913
[21] B="Percentage from different age groups"
    H:K  =H19/sum($H$19:$K$19)   <- as written in H21  fmt 0.0%
        values: H=0.402521136, I=0.06331282151, J=0.0804867072, K=0.4536793352
[23] D="% of vaccinated infants in years 2021-2023 covered by rotavirus" [note]
    E  entered values: E=1  fmt 0%
[25] B="https://docs.google.com/spreadsheets/d/1sOf6a3tNsA8R_AjgB8hxHExftVNxzkLBAgrlocUQ1Eg/edit#gid=1034772521"
[27] B="Excluded"
[28] B="- Typhoid"
[29] B="- Hepatitis B"
[30] B="- Polio"
```
