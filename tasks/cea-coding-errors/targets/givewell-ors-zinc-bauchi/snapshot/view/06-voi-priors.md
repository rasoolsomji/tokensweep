# VOI_Priors

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Question 1: What is the true effect of ORS/zinc provision on reduction in non-ORS/zinc use?"
[2]
    B  entered values: B=0  fmt 0%
    C:AO  =B3   <- as written in C2  fmt 0.00%
        values: C=0.025, D=0.05, E=0.075, F=0.1, G=0.125, H=0.15, I=0.175, J=0.2, K=0.225, L=0.25, M=0.275, N=0.3, O=0.325, P=0.35, Q=0.375, R=0.4, S=0.425, T=0.45, U=0.475, V=0.5, W=0.525, X=0.55, Y=0.575, Z=0.6, AA=0.625, AB=0.65, AC=0.675, AD=0.7, AE=0.725, AF=0.75, AG=0.775, AH=0.8, AI=0.825, AJ=0.85, AK=0.875, AL=0.9, AM=0.925, AN=0.95, AO=0.975
[3]
    B  entered values: B=0.025  fmt 0.00%
    C:AO  =C2+0.025   <- as written in C3  fmt 0.00%
        values: C=0.05, D=0.075, E=0.1, F=0.125, G=0.15, H=0.175, I=0.2, J=0.225, K=0.25, L=0.275, M=0.3, N=0.325, O=0.35, P=0.375, Q=0.4, R=0.425, S=0.45, T=0.475, U=0.5, V=0.525, W=0.55, X=0.575, Y=0.6, Z=0.625, AA=0.65, AB=0.675, AC=0.7, AD=0.725, AE=0.75, AF=0.775, AG=0.8, AH=0.825, AI=0.85, AJ=0.875, AK=0.9, AL=0.925, AM=0.95, AN=0.975, AO=1
[4] B="0-2.5%" | C="2.5-5%" | D="5-7.5%" | E="7.5-10%" | F="10-12.5%" | G="12.5-15%" | H="15-17.5%" | I="17.5-20%" | J="20-22.5%" | K="22.5-25%" | L="25-27.5%" | M="27.5-30%" | N="30-32.5%" | O="32.5-35%" | P="35-37.5%" | Q="37.5-40%" | R="40-42.5%" | S="42.5-45%" | T="45-47.5%" | U="47-5-50%" | V="50-52.5%" | W="52.5-55%" | X="55-57.5%" | Y="57.5-60%" | Z="60-62.5%" | AA="62.5-65%" | AB="65-67.5%" | AC="67.5-70%" | AD="70-72.5%" | AE="72.5-75%" | AF="75-77.5%" | AG="77.5-80%" | AH="80-82.5%" | AI="82.5-85%" | AJ="85-87.5%" | AK="87.5-90%" | AL="90-92.5%" | AM="92.5-95%" | AN="95-97.5%" | AO="97-5-100%" | AP="Check"
[5] A="Researcher assigned probabilities"
    B:AO  entered values: B=0.01, C=0.02, D=0.03, E=0.04, F=0.045, G=0.05, H=0.055, I=0.06, J=0.065, K=0.07, L=0.07, M=0.075, N=0.08, O=0.075, P=0.065, Q=0.05, R=0.04, S=0.03, T=0.02, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0  fmt 0.00%
    AP  =SUM(B5:AO5)=1   <- as written in AP5  fmt 0%
        values: AP=TRUE
[6] N="Current best-guess"
[8] A="Probability"
    B:AO  =B5   <- as written in B8  fmt 0.0%
        values: B=0.01, C=0.02, D=0.03, E=0.04, F=0.045, G=0.05, H=0.055, I=0.06, J=0.065, K=0.07, L=0.07, M=0.075, N=0.08, O=0.075, P=0.065, Q=0.05, R=0.04, S=0.03, T=0.02, U=0.01, V=0.01, W=0.01, X=0.01, Y=0.01, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0, AL=0, AM=0, AN=0, AO=0
[9] A="Midpoint - question 1"
    B:AO  =AVERAGE(B2,B3)   <- as written in B9  fmt 0.0%
        values: B=0.0125, C=0.0375, D=0.0625, E=0.0875, F=0.1125, G=0.1375, H=0.1625, I=0.1875, J=0.2125, K=0.2375, L=0.2625, M=0.2875, N=0.3125, O=0.3375, P=0.3625, Q=0.3875, R=0.4125, S=0.4375, T=0.4625, U=0.4875, V=0.5125, W=0.5375, X=0.5625, Y=0.5875, Z=0.6125, AA=0.6375, AB=0.6625, AC=0.6875, AD=0.7125, AE=0.7375, AF=0.7625, AG=0.7875, AH=0.8125, AI=0.8375, AJ=0.8625, AK=0.8875, AL=0.9125, AM=0.9375, AN=0.9625, AO=0.9875
[10] A="Implied CEA bottom-line"
    B:AO  =VOI_Priors_CEA!B159   <- as written in B10  fmt 0.0
        values: B=0.714552856, C=1.550225732, D=2.385898608, E=3.221571484, F=4.05724436, G=4.892917236, H=5.728590113, I=6.564262989, J=7.399935865, K=8.235608741, L=9.071281617, M=9.906954493, N=10.74262737, O=11.57830025, P=12.41397312, Q=13.249646, R=14.08531887, S=14.92099175, T=15.75666463, U=16.5923375, V=17.42801038, W=18.26368325, X=19.09935613, Y=19.93502901, Z=20.77070188, AA=21.60637476, AB=22.44204763, AC=23.27772051, AD=24.11339339, AE=24.94906626, AF=25.78473914, AG=26.62041202, AH=27.45608489, AI=28.29175777, AJ=29.12743064, AK=29.96310352, AL=30.7987764, AM=31.63444927, AN=32.47012215, AO=33.30579502
[11] A="Program over 8x bar?"
    B:AO  =IF(B$10>=8,1,0)   <- as written in B11
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1
[12] A="Program over 10x bar?"
    B:AO  =IF(B$10>=10,1,0)   <- as written in B12
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1
[13] A="Program over 12x bar?"
    B:AO  =IF(B$10>=12,1,0)   <- as written in B13
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1
[16] A="Probability 10% or higher"
    B  =sum(F5:AO5)   <- as written in B16  fmt 0%
        values: B=0.9
[17] A="Probability 20% or higher"
    B  =sum(J5:AO5)   <- as written in B17  fmt 0%
        values: B=0.69
[18] A="Probability 30% or higher"
    B  =sum(N5:AO5)   <- as written in B18  fmt 0%
        values: B=0.41
[34] A="Bauchi forecasts"
[35] A="Implied CEA bottom-line"
    B:AO  =VOI_Priors_Bauchi!B159   <- as written in B35  fmt 0.0
        values: B=1.119689459, C=2.76563554, D=4.411581622, E=6.057527703, F=7.703473785, G=9.349419867, H=10.99536595, I=12.64131203, J=14.28725811, K=15.93320419, L=17.57915027, M=19.22509636, N=20.87104244, O=22.51698852, P=24.1629346, Q=25.80888068, R=27.45482676, S=29.10077285, T=30.74671893, U=32.39266501, V=34.03861109, W=35.68455717, X=37.33050325, Y=38.97644933, Z=40.62239542, AA=42.2683415, AB=43.91428758, AC=45.56023366, AD=47.20617974, AE=48.85212582, AF=50.49807191, AG=52.14401799, AH=53.78996407, AI=55.43591015, AJ=57.08185623, AK=58.72780231, AL=60.3737484, AM=62.01969448, AN=63.66564056, AO=65.31158664
[36] A="Program over 8x bar?"
    B:AO  =IF(B$35>=8,1,0)   <- as written in B36
        values: B=0, C=0, D=0, E=0, F=0, G=1, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1
[37] A="Program over 10x bar?"
    B:AO  =IF(B$35>=10,1,0)   <- as written in B37
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=1, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1
[38] A="Program over 12x bar?"
    B:AO  =IF(B$35>=12,1,0)   <- as written in B38
        values: B=0, C=0, D=0, E=0, F=0, G=0, H=0, I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1, AL=1, AM=1, AN=1, AO=1
[40] B="8x bar for future opportunities" | C="10x bar for future opportunities" | D="12x bar for future opportunities"
[41] A="Probability the trial/study fails"
    B:D  =VOI!B33   <- as written in B41  fmt 0%
        values: B=0.1, C=0.1, D=0.1
[42] A="Probability that we conclude program is above bar after the trial (assuming no failure)"
    B  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$36:$AO$36,1)   <- as written in B42  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.855
    C  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$37:$AO$37,1)   <- as written in C42  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.805
    D  =SUMIFS(VOI_Priors!$B$8:$AO$8,VOI_Priors!$B$38:$AO$38,1)   <- as written in D42  (pattern 3 of 3 in this row)  fmt 0%
        values: D=0.75
[43] A="Probability that we conclude program is above bar after the trial"
    B:D  =B42*(1-B41)   <- as written in B43  fmt 0%
        values: B=0.7695, C=0.7245, D=0.675
```
