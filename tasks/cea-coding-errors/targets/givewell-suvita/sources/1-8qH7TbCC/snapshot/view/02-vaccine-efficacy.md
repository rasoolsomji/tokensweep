# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="India" | C="Bihar" | D="Maharashtra"
[2] A="Vaccine efficacy" [note]
[3] A="PCV (3 doses)"
    B:D  entered values: B=0.58, C=0.58, D=0.58
[4] A="DTP (3 doses)"
    B:D  entered values: B=0.84, C=0.84, D=0.84
[5] A="HiB (3 doses)"
    B:D  entered values: B=0.82, C=0.82, D=0.82
[6] A="Measles"
    B:D  entered values: B=0.85, C=0.85, D=0.85
[7] A="BCG"
    B:D  entered values: B=0.85, C=0.85, D=0.85
[8] A="Rotavirus"
    B:D  entered values: B=0.46, C=0.46, D=0.46
[9] A="Relative risk"
[10] A="PCV (3 doses)"
    B:D  =1-B3   <- as written in B10
        values: B=0.42, C=0.42, D=0.42
[11] A="DTP (3 doses)"
    B:D  =1-B4   <- as written in B11
        values: B=0.16, C=0.16, D=0.16
[12] A="HiB (3 doses)"
    B:D  =1-B5   <- as written in B12
        values: B=0.18, C=0.18, D=0.18
[13] A="Measles"
    B:D  =1-B6   <- as written in B13
        values: B=0.15, C=0.15, D=0.15
[14] A="BCG"
    B:D  =1-B7   <- as written in B14
        values: B=0.15, C=0.15, D=0.15
[15] A="Rotavirus"
    B:D  =1-B8   <- as written in B15
        values: B=0.54, C=0.54, D=0.54
[16] A="Probability of death from diseases prevented by vaccine"
[17] A="PCV (3 doses)"
    B:D  =FILTER('Probability of death'!$A12:$D12,'Probability of death'!$A$1:$D$1=B$1)+FILTER('Probability of death'!$A32:$D32,'Probability of death'!$A$1:$D$1=B$1)   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  fmt 0.00%
        values: B=0.001489254702, C=0.001946530416, D=0.0005288063543
[18] A="DTP (3 doses)"
    B:D  =FILTER('Probability of death'!$A46:$D46,'Probability of death'!$A$1:$D$1=B$1)+FILTER('Probability of death'!$A53:$D53,'Probability of death'!$A$1:$D$1=B$1)+FILTER('Probability of death'!$A60:$D60,'Probability of death'!$A$1:$D$1=B$1)   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  fmt 0.00%
        values: B=0.0006438859744, C=0.0006902209066, D=0.0004860894593
[19] A="HiB (3 doses)"
    B:D  =FILTER('Probability of death'!$A18:$D18,'Probability of death'!$A$1:$D$1=B$1)+FILTER('Probability of death'!$A39:$D39,'Probability of death'!$A$1:$D$1=B$1)   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  fmt 0.00%
        values: B=8.428844347e-05, C=0.0001095870243, D=2.99099156e-05
[20] A="Measles"
    B:D  =FILTER('Probability of death'!$A67:$D67,'Probability of death'!$A$1:$D$1=B$1)   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  fmt 0.00%
        values: B=0.000131667561, C=0.0002299598323, D=7.530065468e-05
[21] A="BCG"
    B:D  =FILTER('Probability of death'!$A74:$D74,'Probability of death'!$A$1:$D$1=B$1)   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  fmt 0.00%
        values: B=0.0002131895141, C=0.0002431095397, D=8.108497569e-05
[22] A="Rotavirus"
    B:D  =FILTER('Probability of death'!$A87:$D87,'Probability of death'!$A$1:$D$1=B$1)   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  fmt 0.00%
        values: B=7.339625139e-05, C=6.785240096e-05, D=3.758447267e-05
[23] A="Probability of death from diseases prevented by vaccine among unvaccinated"
[24] A="PCV (3 doses)"
    B:D  =B17/(('Baseline vaccination coverage'!B52*B10)+(1-'Baseline vaccination coverage'!B52))   <- as written in B24  fmt 0.00%
        values: B=0.002356777388, C=0.003045638728, D=0.0008186951692
[25] A="DTP (3 doses)"
    B:D  =B18/(('Baseline vaccination coverage'!B53*B11)+(1-'Baseline vaccination coverage'!B53))   <- as written in B25  fmt 0.00%
        values: B=0.002735400715, C=0.002756667547, D=0.00183781734
[26] A="HiB (3 doses)"
    B:D  =B19/(('Baseline vaccination coverage'!B54*B12)+(1-'Baseline vaccination coverage'!B54))   <- as written in B26  fmt 0.00%
        values: B=0.0003007669842, C=0.0003722918444, D=9.72235897e-05
[27] A="Measles"
    B:D  =B20/(('Baseline vaccination coverage'!B55*B13)+(1-'Baseline vaccination coverage'!B55))   <- as written in B27  fmt 0.00%
        values: B=0.0005727166638, C=0.0009386115605, D=0.0002904985997
[28] A="BCG"
    B:D  =B21/(('Baseline vaccination coverage'!B56*B14)+(1-'Baseline vaccination coverage'!B56))   <- as written in B28  fmt 0.00%
        values: B=0.0009205074012, C=0.0009855792149, D=0.0003108525588
[29] A="Rotavirus"
    B:D  =B22/(('Baseline vaccination coverage'!B57*B15)+(1-'Baseline vaccination coverage'!B57))   <- as written in B29  fmt 0.00%
        values: B=7.339625139e-05, C=6.785240096e-05, D=3.758447267e-05
[30] A="Percent of all vaccine-preventable deaths from diseases targeted by vaccine"
[31] A="PCV (3 doses)"
    B  =B24/SUM(B$24:B$29)   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.3386385861
    C:D  =$B31   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: C=0.3386385861, D=0.3386385861
[32] A="DTP (3 doses)"
    B  =B25/SUM(B$24:B$29)   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.3930418865
    C:D  =$B32   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: C=0.3930418865, D=0.3930418865
[33] A="HiB (3 doses)"
    B  =B26/SUM(B$24:B$29)   <- as written in B33  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.04321634566
    C:D  =$B33   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: C=0.04321634566, D=0.04321634566
[34] A="Measles"
    B  =B27/SUM(B$24:B$29)   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.08229201546
    C:D  =$B34   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: C=0.08229201546, D=0.08229201546
[35] A="BCG"
    B  =B28/SUM(B$24:B$29)   <- as written in B35  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.1322650694
    C:D  =$B35   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: C=0.1322650694, D=0.1322650694
[36] A="Rotavirus"
    B  =B29/SUM(B$24:B$29)   <- as written in B36  (pattern 1 of 2 in this row)  fmt 0.0000%
        values: B=0.01054609694
    C:D  =$B36   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0.00000%
        values: C=0.01054609694, D=0.01054609694
[37] A="Probability of death from diseases prevented by disease among unvaccinated x vaccine efficacy"
[38] A="PCV (3 doses)"
    B:D  =B3*B24   <- as written in B38  fmt 0.00%
        values: B=0.001366930885, C=0.001766470462, D=0.0004748431982
[39] A="DTP (3 doses)"
    B:D  =B4*B25   <- as written in B39  fmt 0.00%
        values: B=0.002297736601, C=0.002315600739, D=0.001543766566
[40] A="HiB (3 doses)"
    B:D  =B5*B26   <- as written in B40  fmt 0.00%
        values: B=0.000246628927, C=0.0003052793124, D=7.972334355e-05
[41] A="Measles"
    B:D  =B6*B27   <- as written in B41  fmt 0.00%
        values: B=0.0004868091643, C=0.0007978198264, D=0.0002469238098
[42] A="BCG"
    B:D  =B7*B28   <- as written in B42  fmt 0.00%
        values: B=0.000782431291, C=0.0008377423327, D=0.000264224675
[43] A="Rotavirus"
    B:D  =B8*B29   <- as written in B43  fmt 0.00%
        values: B=3.376227564e-05, C=3.121210444e-05, D=1.728885743e-05
[44] A="Percent of all vaccine-preventable deaths from diseases targeted by vaccine, accounting for vaccine efficacy"
[45] A="PCV (3 doses)"
    B:D  =B38/SUM(B$24:B$29)   <- as written in B45  fmt 0%
        values: B=0.1964103799, C=0.2163031776, D=0.1399614333
[46] A="DTP (3 doses)"
    B:D  =B39/SUM(B$24:B$29)   <- as written in B46  fmt 0%
        values: B=0.3301551846, C=0.2835438285, D=0.455029749
[47] A="HiB (3 doses)"
    B:D  =B40/SUM(B$24:B$29)   <- as written in B47  fmt 0%
        values: B=0.03543740344, C=0.03738125643, D=0.02349869067
[48] A="Measles"
    B:D  =B41/SUM(B$24:B$29)   <- as written in B48  fmt 0%
        values: B=0.06994821314, C=0.09769252714, D=0.07278152128
[49] A="BCG"
    B:D  =B42/SUM(B$24:B$29)   <- as written in B49  fmt 0%
        values: B=0.112425309, C=0.1025810125, D=0.07788100233
[50] A="Rotavirus"
    B:D  =B43/SUM(B$24:B$29)   <- as written in B50  fmt 0%
        values: B=0.004851204591, C=0.003821902213, D=0.005095941725
```
