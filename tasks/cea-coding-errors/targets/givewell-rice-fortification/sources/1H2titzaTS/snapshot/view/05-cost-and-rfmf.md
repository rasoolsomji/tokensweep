# Cost and RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Rough costs and RFMF calcs"
[2] A="India - Rajasthan, Madhya Pradesh, Jharkhand, Haryana, Uttarakhand - costs and RFMF"
[4] A="EvAc cost per child/year, long term" | C="Calc"
    B  =B42/B41   <- as written in B4  fmt "$"#,##0.00
        values: B=0.3381955908
[5] A="Government cost per child/year, long term" | C="Calc"
    B  =B43/B41   <- as written in B5  fmt "$"#,##0.00
        values: B=0.4737484091
[7] A="India - Rajasthan, Madhya Pradesh, Jharkhand, Haryana, Uttarakhand - additional children reached"
    B  entered values: B=2022
    C:K  =B7+1   <- as written in C7
        values: C=2023, D=2024, E=2025, F=2026, G=2027, H=2028, I=2029, J=2030, K=2031
[8] B="Y1" | C="Y2" | D="Y3" | E="Y4" | F="Y5" | G="Y6" | H="Y7" | I="Y8" | J="Y9" | K="Y10"
[9] A="Target population, accounting for projected population decline"
    B  ='Source Targeted children'!K14   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=58609199
    C:K  =B9*(1+'Source Population decline'!D4)   <- as written in C9  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=58059615.85, D=57490527.67, E=56885871.47, F=56235321.06, G=55538876.45, H=54794242.92, I=54006009.88, J=53182208.84, K=52333165.98
[11] A="With IFA, cumulative percentage point increase in coverage relative to baseline, Scenario 1: linear increase until year 5, constant levels after that"
    B  ='Coverage increase guess'!$B$3   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.07
    C:F  =B11+'Coverage increase guess'!$B$3   <- as written in C11  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14, D=0.21, E=0.28, F=0.35
    G:K  =F11   <- as written in G11  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.35, H=0.35, I=0.35, J=0.35, K=0.35
[12] A="With IFA, cumulative percentage point increase in coverage relative to baseline, Scenario 2: linear increase until year 5, constant levels in years 6 and 7, and linear decline thereafter to reach counterfactual coverage in year 10"
    B  ='Coverage increase guess'!$B$3   <- as written in B12  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.07
    C:F  =B12+'Coverage increase guess'!$B$3   <- as written in C12  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.14, D=0.21, E=0.28, F=0.35
    G:H  =F12   <- as written in G12  (pattern 3 of 6 in this row)  fmt 0%
        values: G=0.35, H=0.35
    I  =$H$12-($H$12-$K$12)/3*1   <- as written in I12  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.3
    J  =$H$12-($H$12-$K$12)/3*2   <- as written in J12  (pattern 5 of 6 in this row)  fmt 0%
        values: J=0.25
    K  =K13   <- as written in K12  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.2
[13] A="With IFA, cumulative percentage point increase in coverage relative to baseline, Scenario 3: linear increase until year 5, same as counterfactual thereafter"
    B  ='Coverage increase guess'!$B$3   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.07
    C:F  =B13+'Coverage increase guess'!$B$3   <- as written in C13  (pattern 2 of 3 in this row)  fmt 0%
        values: C=0.14, D=0.21, E=0.28, F=0.35
    G:K  =G20   <- as written in G13  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.12, H=0.14, I=0.16, J=0.18, K=0.2
[15] A="With IFA, Scenario 1 - additional children treated compared to baseline"
    B:K  =B$11*B$9   <- as written in B15  fmt #,##0
        values: B=4102643.93, C=8128346.219, D=12073010.81, E=15928044.01, F=19682362.37, G=19438606.76, H=19177985.02, I=18902103.46, J=18613773.09, K=18316608.09
[16] A="With IFA, Scenario 2 - additional children treated compared to baseline"
    B:K  =B$12*B$9   <- as written in B16  fmt #,##0
        values: B=4102643.93, C=8128346.219, D=12073010.81, E=15928044.01, F=19682362.37, G=19438606.76, H=19177985.02, I=16201802.97, J=13295552.21, K=10466633.2
[17] A="With IFA, Scenario 3 - additional children treated compared to baseline"
    B:K  =B$13*B$9   <- as written in B17  fmt #,##0
        values: B=4102643.93, C=8128346.219, D=12073010.81, E=15928044.01, F=19682362.37, G=6664665.174, H=7671194.008, I=8640961.582, J=9572797.591, K=10466633.2
[20] A="Without IFA, cumulative percentage point increase in coverage relative to baseline, linear increase from year 1 to 10"
    B  ='Coverage increase guess'!$C$3   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.02
    C:K  =B20+'Coverage increase guess'!$C$3   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.04, D=0.06, E=0.08, F=0.1, G=0.12, H=0.14, I=0.16, J=0.18, K=0.2
[21] A="Without IFA - additional children treated compared to baseline"
    B:K  =B20*B9   <- as written in B21  fmt #,##0
        values: B=1172183.98, C=2322384.634, D=3449431.66, E=4550869.718, F=5623532.106, G=6664665.174, H=7671194.008, I=8640961.582, J=9572797.591, K=10466633.2
[23] A="Number of additional children treated/year with IFA; Scenario 1"
    B:K  =B15-B$21   <- as written in B23  fmt #,##0
        values: B=2930459.95, C=5805961.585, D=8623579.15, E=11377174.29, F=14058830.27, G=12773941.58, H=11506791.01, I=10261141.88, J=9040975.503, K=7849974.898
[24] A="Number of additional children treated/year with IFA; Scenario 2"
    B:K  =B16-B$21   <- as written in B24  fmt #,##0
        values: B=2930459.95, C=5805961.585, D=8623579.15, E=11377174.29, F=14058830.27, G=12773941.58, H=11506791.01, I=7560841.384, J=3722754.619, K=0
[25] A="Number of additional children treated/year with IFA; Scenario 3"
    B:K  =B17-B$21   <- as written in B25  fmt #,##0
        values: B=2930459.95, C=5805961.585, D=8623579.15, E=11377174.29, F=14058830.27, G=0, H=0, I=0, J=0, K=0
[26] A="Number of additional children treated/year with IFA; average weighted by scenario probabilities and probability of failure"
    B:K  =($B$35*B23+$B$36*B24+$B$37*B25)*(1-$B$34)   <- as written in B26  fmt #,##0
        values: B=2637413.955, C=5225365.427, D=7761221.235, E=10239456.86, F=12652947.24, G=9197237.94, H=8284889.529, I=5929859.885, J=3637663.085, K=1412995.482
[28] A="IFA Budget" [note]
    B,I:K  entered values: B=2696669, I=0, J=0, K=0  fmt "$"#,##0
    C:F  =B28   <- as written in C28  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=2696669, D=2696669, E=2696669, F=2696669
    G  =F28*0.7   <- as written in G28  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=1887668.3
    H  =F28*0.6   <- as written in H28  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: H=1618001.4
[29] A="Government budget" [note]
    B:F  =$B$32/3   <- as written in B29  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1382073.871, C=1382073.871, D=1382073.871, E=1382073.871, F=1382073.871
    G:K  =$F$29+($F$28-G28)   <- as written in G29  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=2191074.571, H=2460741.471, I=4078742.871, J=4078742.871, K=4078742.871
[31] A="Government costs, all states aside from Uttarakhand, 3 years" | C="Using the "marginal cost scenario" from Evidence Action, IFA CEA, 2022" [note]
    B  entered values: B=3946618  fmt "$"#,##0
[32] A="Government costs, all states, 3 years" [note] | C="Calc"
    B  =B31*(RFMF!E8/sum(RFMF!E3:E6))   <- as written in B32  fmt "$"#,##0
        values: B=4146221.614
[34] A="Probability the program fails to scale at all" [note] | C="We think there's some chance the program fails completely, and there is no increase in coverage"
    B  entered values: B=0.1  fmt 0%
[35] A="Assuming the program does not fail, probability of scenario 1" [note]
    B  entered values: B=0.2  fmt 0%
[36] A="Assuming the program does not fail, probability of scenario 2" [note]
    B  entered values: B=0.6  fmt 0%
[37] A="Assuming the program does not fail, probability of scenario 3" [note]
    B  entered values: B=0.2  fmt 0%
[39] A="Overall skeptical adjustment" | C="We sense-checked EvAc’s guess of the yearly increase in coverage due to IFA and found no red flags (see "Coverage increase guess" tab). However, our prior is that charities are likely to generate overestimates when determining their impact, so we apply a 25% discount for our best guess."
    B  entered values: B=0.75  fmt #,##0.00
[41] A="Total additional children treated, best guess"
    B  =sum(B26:K26)*B39   <- as written in B41  fmt #,##0
        values: B=50234287.98
[42] A="Total IFA budget, 10 years"
    B  =sum(B28:K28)   <- as written in B42  fmt "$"#,##0
        values: B=16989014.7
[43] A="Total government budget, 10 years"
    B  =sum(B29:K29)   <- as written in B43  fmt "$"#,##0
        values: B=23798414.01
[50] A="Increase in coverage"
[51] B="Y1" | C="Y2" | D="Y3" | E="Y4" | F="Y5" | G="Y6" | H="Y7" | I="Y8" | J="Y9" | K="Y10"
[52] A="Scenario 1, difference in coverage with and without IFA"
    B:K  =B11-B20   <- as written in B52  fmt 0%
        values: B=0.05, C=0.1, D=0.15, E=0.2, F=0.25, G=0.23, H=0.21, I=0.19, J=0.17, K=0.15
[53] A="Scenario 2, difference in coverage with and without IFA"
    B:K  =B12-B20   <- as written in B53  fmt 0%
        values: B=0.05, C=0.1, D=0.15, E=0.2, F=0.25, G=0.23, H=0.21, I=0.14, J=0.07, K=0
[54] A="Scenario 3, difference in coverage with and without IFA"
    B:K  =B13-B20   <- as written in B54  fmt 0%
        values: B=0.05, C=0.1, D=0.15, E=0.2, F=0.25, G=0, H=0, I=0, J=0, K=0
[55] A="Difference in coverage with and without IFA, weighted by probabilities of scenarios, with skeptical adjustment"
    B:K  =SUMPRODUCT(B52:B54,$B$35:$B$37)*$B$39   <- as written in B55  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.0375, C=0.075, D=0.1125, E=0.15, F=0.1875, G=0.138, H=0.126, I=0.0915, J=0.057, K=0.0225
    L  =average(B55:K55)   <- as written in L55  (pattern 2 of 2 in this row)  fmt 0%
        values: L=0.09975
[56] A="Check"
    B:K  =B55*B9   <- as written in B56  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2197844.963, C=4354471.189, D=6467684.363, E=8532880.72, F=10544122.7, G=7664364.95, H=6904074.607, I=4941549.904, J=3031385.904, K=1177496.235
    L  =sum(B56:K56)   <- as written in L56  (pattern 2 of 2 in this row)  fmt #,##0
        values: L=55815875.53
```
