# Summary of program indicators f

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="]" | B="Number of people reached (2021 estimates)" | G="Number of people reached (estimates using 2023 data)"
[2] A="Indicator" | B="Kenya" | C="Uganda" | D="Malawi" | E="Total" | F="Source" | G="Kenya" | H="Uganda" | I="Malawi" | J="Total" | K="Source"
[3] A="Number of Dispensers installed" | F=""The average number of dispensers present in 2019 is 18,003 dispensers in Kenya, 5,302 dispensers in Uganda, and 3,728 dispensers in Malawi. These figures vary slightly from the figures we previously reported because they provide a monthly average of the number of dispensers present in 2019 rather than a snapshot of the number of dispensers present in December 2019" Evidence Action staff, email to…" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B,G:I  entered values: B=18003, G=18910, H=17903, I=15945  fmt #,##0
    C  =SUM(5302, 12000)   <- as written in C3  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=17302
    D  =SUM(3728, 12000)   <- as written in D3  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=15728
    E,J  =SUM(B3:D3)   <- as written in E3  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=51033, J=52758
[4] A="Avg. no. of housholds per water point" [note] | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916682" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=23.06, C=44.85, D=39.43, G=21.1, H=37.79, I=34.97  fmt 0.0
    E  EMPTY (no value, no formula)
[5] A="Avg. no. of people per household using a water point (including <5 children)" | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916680" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B,G:I  entered values: B=5.18, G=4.96, H=6.53, I=4.73  fmt 0.0
    C:D  entered values: C=5.8, D=4.6
    E  EMPTY (no value, no formula)
[6] A="People served per dispenser" | F="Calc" | K="Calc"
    B:D,G:I  =B4*B5   <- as written in B6  fmt 0
        values: B=119.4508, C=260.13, D=181.378, G=104.656, H=246.7687, I=165.4081
    E  EMPTY (no value, no formula)
[7] A="Avg. no. of children <5 per household using a water point" | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916681" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D  entered values: B=0.65, C=0.79, D=0.63
    G:I  entered values: G=0.588, H=0.952, I=0.57  fmt 0.00
    E  EMPTY (no value, no formula)
[8] A="Chlorination rates" [note] | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916682" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=0.45, C=0.56, D=0.6, G=0.517, H=0.564, I=0.597  fmt 0%
    E  EMPTY (no value, no formula)
[9] A="% of population chlorinating water that uses dispenser" | F="Water quality CEA (ILC and DSW) (public)" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=0.44, C=0.55, D=0.6, G=0.501, H=0.534, I=0.554  fmt 0%
    E  EMPTY (no value, no formula)
[10] A="Adjustment to account for new data on chlorination rates" | B:E="n/a" | K="[August 2024 lookback update] Water quality cost-effectiveness analysis (internal)"
    G:I  entered values: G=-0.37, H=-0.25, I=-0.25  fmt 0%
[11] A="Adjustment to account for possible overestimation in the number of people reached." [note] | F="Water quality CEA (ILC and DSW) (public)" | G:I="n/a"
    B:D  entered values: B=-0.1, C=-0.1, D=-0.1  fmt 0%
[12] A="Totals"
[13] A="Number of households using water points where dispensers are installed" | F="Calc" | K="Calc"
    B:D  =B3*B4*(1+B11)   <- as written in B13  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=373634.262, C=698395.23, D=558139.536
    E,J  =SUM(B13:D13)   <- as written in E13  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=1630169.028, J=1633152.02
    G:I  =G3*G4   <- as written in G13  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=399001, H=676554.37, I=557596.65
[14] A="Number of people using water points where dispensers are installed" | F="Calc" | K="Calc"
    B:D  =SUM(B3*B4*B5)*(1+B11)   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=1935425.477, C=4050692.334, D=2567441.866
    E,J  =SUM(B14:D14)   <- as written in E14  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=8553559.677, J=9034377.151
    G:I  =SUM(G3*G4*G5)   <- as written in G14  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=1979044.96, H=4417900.036, I=2637432.155
[15] A="Number of people with chlorinated water (without adjustment for new data on chlorination rates)" | F="Calc" | K="Calc"
    B:D  =SUM(B3*B4*B5*B8)*(1+B11)   <- as written in B15  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=870941.4647, C=2268387.707, D=1540465.119
    E,J  =SUM(B15:D15)   <- as written in E15  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=4679794.291, J=5089408.861
    G:I  =SUM(G3*G4*G5*G8)   <- as written in G15  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=1023166.244, H=2491695.62, I=1574546.996
[16] A="Overall chlorination rates" | F="Calc" | K="Calc"
    B:E,G:J  =B15/B14   <- as written in B16  fmt 0.0%
        values: B=0.45, C=0.56, D=0.6, E=0.547116577, G=0.517, H=0.564, I=0.597, J=0.5633381002
[17] A="Number of children <5 with chlorinated water (without adjustment for new data on chlorination rates)" | F="Calc" | K="Calc"
    B:D  =SUM(B3*B4*B7*B8)*(1+B11)   <- as written in B17  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=109288.0216, C=308970.0498, D=210976.7446
    E,J  =SUM(B17:D17)   <- as written in E17  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=629234.816, J=674300.2568
    G:I  =SUM(G3*G4*G7*G8)   <- as written in G17  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=121294.708, H=363260.9848, I=189744.564
[18] A="Number of people with chlorinated water (with adjustment for new data on chlorination rates)" | B:F="n/a" | K="Calc"
    G:I  =sum(G15*(1+G$10))   <- as written in G18  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=644594.7339, H=1868771.715, I=1180910.247
    J  =SUM(G18:I18)   <- as written in J18  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=3694276.696
[19] A="Number of children <5 drinking with chlorinated water (with adjustment for new data on chlorination rates)" | B:F="n/a" | K="Calc"
    G:I  =sum(G17*(1+G$10))   <- as written in G19  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=76415.66604, H=272445.7386, I=142308.423
    J  =SUM(G19:I19)   <- as written in J19  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=491169.8276
[20] A="Baseline water treatment rates" | F="Water quality CEA (ILC and DSW) (public)" | G="n/a" [note] | J="n/a" | K=""Baseline water treatment and diarrhea rates" tab"
    B:D  entered values: B=0.224, C=0.172, D=0.079  fmt 0.00%
    E  =AVERAGE.WEIGHTED(B20:D20, $B$3:$D$3)   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: E=0.1616822056
    H  ='Baseline water treatment and di'!B23   <- as written in H20  (pattern 2 of 3 in this row)  fmt 0.0%
        values: H=0.07553644917
    I  ='Baseline water treatment and di'!B24   <- as written in I20  (pattern 3 of 3 in this row)  fmt 0.0%
        values: I=0.07051808796
[21] A="Total: Number of additional people reached (Malawi & Uganda expansion only)"
[22] A="Total: Number of additional children <5 reached (Malawi & Uganda expansion only)"
[25] A="Totals"
[26] A="People using water points where dispensers are installed as a % of expectations"
    B  =sum(J14/E14)   <- as written in B26  fmt 0%
        values: B=1.056212559
[27] A="People drinking chlorinated water as a % of expectations (pre-adjustment)"
    B  =J15/E15   <- as written in B27  fmt 0%
        values: B=1.087528328
[28] A="Children <5 drinking treated water from dispensers in 2023 as a % of expectations (pre-adjustment)"
    B  =J17/E17   <- as written in B28  fmt 0%
        values: B=1.071619433
[29] A="Dispensers installed as a % of expectations"
    B  =sum(J3/E3)   <- as written in B29  fmt 0%
        values: B=1.033801658
[30] A="Baseline water treatment rates as a % of expectations (Uganda)"
    B  =H20/C20   <- as written in B30  fmt 0%
        values: B=0.4391654021
[31] A="Baseline water treatment rates as a % of expectations (Malawi)"
    B  =I20/D20   <- as written in B31  fmt 0%
        values: B=0.8926340248
[32] A="People drinking chlorinated water in 2023 as a % of expectations (with adjustment for new data on chlorination rates)"
    B  =J18/E15   <- as written in B32  fmt 0%
        values: B=0.7894100609
[33] A="Children <5 drinking treated water from dispensers in 2023 as a % of expectations (with adjustment for new data on chlorination rates)"
    B  =J19/E17   <- as written in B33  fmt 0%
        values: B=0.7805827255
```
