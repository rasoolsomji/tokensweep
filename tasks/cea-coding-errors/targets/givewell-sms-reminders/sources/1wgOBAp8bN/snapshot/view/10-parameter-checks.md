# Parameter checks

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Current value" | C="Lower 20%" | D="Upper 20%" | E="CE lower 20%" | F="CE upper 20%" | G="Gap" | H="Is it sensitive? (Yes/No)" | I="Can we resolve with more work? (Yes/No)" | J="High priority for more work? (Yes/No)" | K="Notes"
[2] A="Effect of mCCTs and ZM"
[3] A="Effect of mCCTs, non high risk"
    B:D  entered values: B=0.01720117542, C=0.008600587709, D=0.02580176313  fmt 0.000
    E  entered values: E=7.4
    F  entered values: F=8  fmt 0.0
    G  =F3-E3   <- as written in G3  (pattern 1 of 2 in this row)  fmt 0.0
        values: G=0.6
    H  =if(abs(G3)>3,"Yes","No")   <- as written in H3  (pattern 2 of 2 in this row)
        values: H=No
[4] A="Effect of mCCTs, high risk" | I="No" | K="Could review adjustments in depth but seems challenging to refine. Part of rationale for funding evaluation."
    B:D  entered values: B=0.1596258239, C=0.07981291197, D=0.2394387359  fmt 0.000
    E  entered values: E=5.1
    F  entered values: F=10  fmt 0.0
    G  =F4-E4   <- as written in G4  (pattern 1 of 3 in this row)  fmt 0.0
        values: G=4.9
    H  =if(abs(G4)>3,"Yes","No")   <- as written in H4  (pattern 2 of 3 in this row)
        values: H=Yes
    J  =if(and(H4="Yes",I4="Yes"),"Yes","No")   <- as written in J4  (pattern 3 of 3 in this row)
        values: J=No
[5] A="Effect of ZM, non high risk"
    B:D  entered values: B=0.01042659867, C=0.005213299333, D=0.015639898  fmt 0.000
    E:F  entered values: E=7.5, F=7.9  fmt 0.0
    G  =F5-E5   <- as written in G5  (pattern 1 of 2 in this row)  fmt 0.0
        values: G=0.4
    H  =if(abs(G5)>3,"Yes","No")   <- as written in H5  (pattern 2 of 2 in this row)
        values: H=No
[6] A="Effect of ZM, high risk"
    B:D  entered values: B=0.03695539274, C=0.01847769637, D=0.05543308911  fmt 0.000
    E:F  entered values: E=7, F=8.2  fmt 0.0
    G  =F6-E6   <- as written in G6  (pattern 1 of 2 in this row)  fmt 0.0
        values: G=1.2
    H  =if(abs(G6)>3,"Yes","No")   <- as written in H6  (pattern 2 of 2 in this row)
        values: H=No
[7] A="Baseline coverage"
[8] A="Baseline coverage, non high risk"
    E:F  entered values: E=8.7, F=6.8
    G  =F8-E8   <- as written in G8  (pattern 1 of 2 in this row)
        values: G=-1.9
    H  =if(abs(G8)>3,"Yes","No")   <- as written in H8  (pattern 2 of 2 in this row)
        values: H=No
[9] A="BCG"
    B:D  entered values: B=0.9052399, C=0.8, D=0.99576389  fmt 0%
[10] A="PCV1"
    B:D  entered values: B=0.9344643, C=0.8, D=1  fmt 0%
[11] A="PCV2"
    B:D  entered values: B=0.8095674, C=0.7, D=0.9  fmt 0%
[12] A="PCV3"
    B:D  entered values: B=0.6631541, C=0.59683869, D=0.85  fmt 0%
[13] A="DTP1"
    B:D  entered values: B=0.9344643, C=0.8, D=1  fmt 0%
[14] A="DTP2"
    B:D  entered values: B=0.8095674, C=0.7, D=0.9  fmt 0%
[15] A="DTP3"
    B:D  entered values: B=0.6631541, C=0.59683869, D=0.85  fmt 0%
[16] A="HiB1"
    B:D  entered values: B=0.9344643, C=0.8, D=1  fmt 0%
[17] A="HiB2"
    B:D  entered values: B=0.8095674, C=0.7, D=0.9  fmt 0%
[18] A="HiB3"
    B:D  entered values: B=0.6631541, C=0.59683869, D=0.85  fmt 0%
[19] A="Rota1"
    B:D  entered values: B=0.9344643, C=0.8, D=1  fmt 0%
[20] A="Rota2"
    B:D  entered values: B=0.8095674, C=0.7, D=0.9  fmt 0%
[21] A="MCV1"
    B:D  entered values: B=0.4257558, C=0.3, D=0.6  fmt 0%
[22] A="MCV2"
    B:D  entered values: B=0.0937123, C=0.05, D=0.5  fmt 0%
[23] A="Baseline coverage, high risk" | I="Yes" | K="Dig in more on coverage estimates and best guess on the future / how this would change CE."
    E:F  entered values: E=10.3, F=5.5
    G  =F23-E23   <- as written in G23  (pattern 1 of 3 in this row)
        values: G=-4.8
    H  =if(abs(G23)>3,"Yes","No")   <- as written in H23  (pattern 2 of 3 in this row)
        values: H=Yes
    J  =if(and(H23="Yes",I23="Yes"),"Yes","No")   <- as written in J23  (pattern 3 of 3 in this row)
        values: J=Yes
[24] A="BCG"
    B:D  entered values: B=0.679409, C=0.5, D=0.8  fmt 0%
[25] A="PCV1"
    B:D  entered values: B=0.67083, C=0.5, D=0.804996  fmt 0%
[26] A="PCV2"
    B:D  entered values: B=0.5537927, C=0.4, D=0.7  fmt 0%
[27] A="PCV3"
    B:D  entered values: B=0.4427086, C=0.3, D=0.6  fmt 0%
[28] A="DTP1"
    B:D  entered values: B=0.67083, C=0.5, D=0.804996  fmt 0%
[29] A="DTP2"
    B:D  entered values: B=0.5537927, C=0.4, D=0.7  fmt 0%
[30] A="DTP3"
    B:D  entered values: B=0.4427086, C=0.3, D=0.6  fmt 0%
[31] A="HiB1"
    B:D  entered values: B=0.67083, C=0.5, D=0.804996  fmt 0%
[32] A="HiB2"
    B:D  entered values: B=0.5537927, C=0.4, D=0.7  fmt 0%
[33] A="HiB3"
    B:D  entered values: B=0.4427086, C=0.3, D=0.6  fmt 0%
[34] A="Rota1"
    B:D  entered values: B=0.67083, C=0.5, D=0.804996  fmt 0%
[35] A="Rota2"
    B:D  entered values: B=0.5537927, C=0.4, D=0.7  fmt 0%
[36] A="MCV1"
    B:D  entered values: B=0.2752467, C=0.25, D=0.45  fmt 0%
[37] A="MCV2"
    B:D  entered values: B=0.0508397, C=0.04575573, D=0.4  fmt 0%
[38] A="Costs"
[39] A="Percent of RI paid for by government"
    B:D  entered values: B=0.32, C=0, D=0.6  fmt 0%
    E:F  entered values: E=7.2, F=8.1
    G  =F39-E39   <- as written in G39  (pattern 1 of 2 in this row)
        values: G=0.9
    H  =if(abs(G39)>3,"Yes","No")   <- as written in H39  (pattern 2 of 2 in this row)
        values: H=No
[40] A="Costs per routine immunization"
    B:D  entered values: B=31.83, C=10, D=50  fmt "$"#,##0
    E:F  entered values: E=8.9, F=6.7
    G  =F40-E40   <- as written in G40  (pattern 1 of 2 in this row)
        values: G=-2.2
    H  =if(abs(G40)>3,"Yes","No")   <- as written in H40  (pattern 2 of 2 in this row)
        values: H=No
[41] A="Non-incentive costs"
    B:D  entered values: B=4862536.667, C=4362536.667, D=5362536.667  fmt "$"#,##0
    E:F  entered values: E=8.1, F=7.3
    G  =F41-E41   <- as written in G41  (pattern 1 of 2 in this row)
        values: G=-0.8
    H  =if(abs(G41)>3,"Yes","No")   <- as written in H41  (pattern 2 of 2 in this row)
        values: H=No
[42] A="Percent eligible, non high risk"
    B,E:F  entered values: B=0.95, E=7.7, F=7.7
    C:D  entered values: C=0.85, D=1  fmt 0%
    G  =F42-E42   <- as written in G42  (pattern 1 of 2 in this row)
        values: G=0
    H  =if(abs(G42)>3,"Yes","No")   <- as written in H42  (pattern 2 of 2 in this row)
        values: H=No
[43] A="Percent eligible, high risk"
    B,E:F  entered values: B=0.85, E=7.4, F=8.1
    C:D  entered values: C=0.8, D=0.95  fmt 0%
    G  =F43-E43   <- as written in G43  (pattern 1 of 2 in this row)
        values: G=0.7
    H  =if(abs(G43)>3,"Yes","No")   <- as written in H43  (pattern 2 of 2 in this row)
        values: H=No
[44] A="Vaccine efficacy"
[45] A="Overall" | I="No" | K="Reviewed meta-analyses. Could potentially dig deeper but seems unlikely to change bottom line."
    B:D  entered values: B=0.8316215273, C=0.7, D=0.95  fmt 0.00
    E:F  entered values: E=5.2, F=11.7
    G  =F45-E45   <- as written in G45  (pattern 1 of 3 in this row)
        values: G=6.5
    H  =if(abs(G45)>3,"Yes","No")   <- as written in H45  (pattern 2 of 3 in this row)
        values: H=Yes
    J  =if(and(H45="Yes",I45="Yes"),"Yes","No")   <- as written in J45  (pattern 3 of 3 in this row)
        values: J=No
[46] A="PCV vaccine (3 doses)"
    B:D  entered values: B=0.58, C=0.464, D=0.696  fmt 0.00
    E:F  entered values: E=7, F=8.6
    G  =F46-E46   <- as written in G46  (pattern 1 of 2 in this row)
        values: G=1.6
    H  =if(abs(G46)>3,"Yes","No")   <- as written in H46  (pattern 2 of 2 in this row)
        values: H=No
[47] A="DTP vaccine (3 doses)"
    B:D  entered values: B=0.84, C=0.756, D=0.924  fmt 0.00
    E:F  entered values: E=7.2, F=8.4
    G  =F47-E47   <- as written in G47  (pattern 1 of 2 in this row)
        values: G=1.2
    H  =if(abs(G47)>3,"Yes","No")   <- as written in H47  (pattern 2 of 2 in this row)
        values: H=No
[48] A="HiB vaccine (3 doses)"
    B:D  entered values: B=0.82, C=0.738, D=0.902  fmt 0.00
    E:F  entered values: E=7.7, F=7.7
    G  =F48-E48   <- as written in G48  (pattern 1 of 2 in this row)
        values: G=0
    H  =if(abs(G48)>3,"Yes","No")   <- as written in H48  (pattern 2 of 2 in this row)
        values: H=No
[49] A="Measles vaccine (2 doses)"
    B:D  entered values: B=0.9, C=0.8, D=0.95  fmt 0.00
    E:F  entered values: E=7.7, F=7.6
    G  =F49-E49   <- as written in G49  (pattern 1 of 2 in this row)
        values: G=-0.1
    H  =if(abs(G49)>3,"Yes","No")   <- as written in H49  (pattern 2 of 2 in this row)
        values: H=No
[50] A="BCG vaccine"
    B:D  entered values: B=0.85, C=0.75, D=0.95  fmt 0.00
    E:F  entered values: E=7, F=8.8
    G  =F50-E50   <- as written in G50  (pattern 1 of 2 in this row)
        values: G=1.8
    H  =if(abs(G50)>3,"Yes","No")   <- as written in H50  (pattern 2 of 2 in this row)
        values: H=No
[51] A="Rotavirus vaccine (2 doses)"
    B:D  entered values: B=0.5, C=0.4, D=0.6  fmt 0.00
    E:F  entered values: E=7.3, F=8.2
    G  =F51-E51   <- as written in G51  (pattern 1 of 2 in this row)
        values: G=0.9
    H  =if(abs(G51)>3,"Yes","No")   <- as written in H51  (pattern 2 of 2 in this row)
        values: H=No
[52] A="Adjustment for coverage in trials"
    B:D  entered values: B=0.95, C=0.9, D=1  fmt 0.00
    E:F  entered values: E=6.8, F=8.8
    G  =F52-E52   <- as written in G52  (pattern 1 of 2 in this row)
        values: G=2
    H  =if(abs(G52)>3,"Yes","No")   <- as written in H52  (pattern 2 of 2 in this row)
        values: H=No
[53] A="Indirect deaths" | I="No" | K="Challenging evidence base to assess and unlikely to narrow uncertainty. Consistent with other CEAs (SMC)."
    B:D  entered values: B=0.5, C=0, D=1  fmt 0.00
    E:F  entered values: E=5.2, F=10.1
    G  =F53-E53   <- as written in G53  (pattern 1 of 3 in this row)
        values: G=4.9
    H  =if(abs(G53)>3,"Yes","No")   <- as written in H53  (pattern 2 of 3 in this row)
        values: H=Yes
    J  =if(and(H53="Yes",I53="Yes"),"Yes","No")   <- as written in J53  (pattern 3 of 3 in this row)
        values: J=No
[54] A="Deaths due to vaccine-preventable diseases"
[55] A="Adjustment for higher/lower child mortality in Sindh/targeted area among unvaccinated"
    B,E:F  entered values: B=1.2, E=7.2, F=8.2
    C:D  entered values: C=1.1, D=1.3  fmt 0.00
    G  =F55-E55   <- as written in G55  (pattern 1 of 2 in this row)
        values: G=1
    H  =if(abs(G55)>3,"Yes","No")   <- as written in H55  (pattern 2 of 2 in this row)
        values: H=No
[56] A="Probability of death, under 5"
    B  entered values: B=0.0056  fmt 0.00%
    C  =B56*0.8   <- as written in C56  (pattern 1 of 4 in this row)  fmt 0.0%
        values: C=0.00448
    D  =B56*1.2   <- as written in D56  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.00672
    E:F  entered values: E=6.3, F=9.1
    G  =F56-E56   <- as written in G56  (pattern 3 of 4 in this row)
        values: G=2.8
    H  =if(abs(G56)>3,"Yes","No")   <- as written in H56  (pattern 4 of 4 in this row)
        values: H=No
[57] A="Probability of death, 5-14"
    B  entered values: B=0.0012  fmt 0.00%
    C  =B57*0.8   <- as written in C57  (pattern 1 of 4 in this row)  fmt 0.0%
        values: C=0.00096
    D  =B57*1.2   <- as written in D57  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.00144
    E:F  entered values: E=7.6, F=7.7
    G  =F57-E57   <- as written in G57  (pattern 3 of 4 in this row)
        values: G=0.1
    H  =if(abs(G57)>3,"Yes","No")   <- as written in H57  (pattern 4 of 4 in this row)
        values: H=No
[58] A="Probability of death, 15-49"
    B  entered values: B=0.0103  fmt 0.00%
    C  =B58*0.8   <- as written in C58  (pattern 1 of 4 in this row)  fmt 0.0%
        values: C=0.00824
    D  =B58*1.2   <- as written in D58  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.01236
    E:F  entered values: E=7.4, F=8
    G  =F58-E58   <- as written in G58  (pattern 3 of 4 in this row)
        values: G=0.6
    H  =if(abs(G58)>3,"Yes","No")   <- as written in H58  (pattern 4 of 4 in this row)
        values: H=No
[59] A="Probability of death, 50-74"
    B  entered values: B=0.0321  fmt 0.00%
    C  =B59*0.8   <- as written in C59  (pattern 1 of 4 in this row)  fmt 0.0%
        values: C=0.02568
    D  =B59*1.2   <- as written in D59  (pattern 2 of 4 in this row)  fmt 0.0%
        values: D=0.03852
    E:F  entered values: E=7.7, F=7.7
    G  =F59-E59   <- as written in G59  (pattern 3 of 4 in this row)
        values: G=0
    H  =if(abs(G59)>3,"Yes","No")   <- as written in H59  (pattern 4 of 4 in this row)
        values: H=No
[62] A="All parameter checks done with this spreadsheet: https://docs.google.com/spreadsheets/d/1T6WhssCD1ZTjZThKkAf2nukKl9T7Q4Va-8615ij_8R4/edit#gid=0"
[63] A="Checks are based on model as of August 24, 2021"
```
