# Per-country analysis (2023)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Per-country analysis, 2023"
[3] A="Costs"
[4] E="Overall" | F="Burkina Faso" | G="Chad" | H="Mozambique" | I="Nigeria" | J="South Sudan" | K="Togo" | L="Uganda" | M="Notes"
[5] B="Total spending by Malaria Consortium (including research and overheads)" | M="See "2023 country costs" sheet"
    F:L  ='Source 2023 country costs'!B95   <- as written in F5  fmt "$"#,##0
        values: F=9940583.62, G=4957352.465, H=8979452.364, I=37532751.01, J=1342354.454, K=1483813.714, L=2134759.097
[6] B="Total spending by other philanthropic actors" | M="See "2023 country costs" sheet"
    F:L  ='Source 2023 country costs'!B96   <- as written in F6  fmt "$"#,##0
        values: F=0, G=0, H=0, I=627248, J=0, K=1300000, L=0
[7] B="Total spending by governments" | M="See "2023 country costs" sheet"
    F:L  ='Source 2023 country costs'!B97   <- as written in F7  fmt "$"#,##0
        values: F=1171984.186, G=584466.5583, H=1058667.838, I=4425071.237, J=158262.1557, K=174940.0513, L=251685.8164
[8] B="Total spending" | M="Calculation"
    F:L  =sum(F5:F7)   <- as written in F8  fmt "$"#,##0
        values: F=11112567.81, G=5541819.024, H=10038120.2, I=42585070.24, J=1500616.609, K=2958753.765, L=2386444.914
[9] B="Total reported target population" | M="See "2023 Coverage" sheet"
    F  ='Source 2023 Coverage'!D10   <- as written in F9  (pattern 1 of 7 in this row)  fmt #,##0
        values: F=2183049
    G  ='Source 2023 Coverage'!D13   <- as written in G9  (pattern 2 of 7 in this row)  fmt #,##0
        values: G=1364199
    H  ='Source 2023 Coverage'!D16   <- as written in H9  (pattern 3 of 7 in this row)  fmt #,##0
        values: H=1294464
    I  ='Source 2023 Coverage'!D60   <- as written in I9  (pattern 4 of 7 in this row)  fmt #,##0
        values: I=11499413
    J  ='Source 2023 Coverage'!D19   <- as written in J9  (pattern 5 of 7 in this row)  fmt #,##0
        values: J=61986
    K  ='Source 2023 Coverage'!D22   <- as written in K9  (pattern 6 of 7 in this row)  fmt #,##0
        values: K=513148
    L  ='Source 2023 Coverage'!D25   <- as written in L9  (pattern 7 of 7 in this row)  fmt #,##0
        values: L=153995
[10] B="Cost per child targeted covered by Malaria Consortium" | M="Calculation"
    F:L  =F5/F$9   <- as written in F10  fmt "$"#,##0.00
        values: F=4.553532065, G=3.633892464, H=6.936811193, I=3.263884079, J=21.6557683, K=2.891590172, L=13.86252214
[11] B="Cost per child targeted covered by other philanthropic actors" | M="Calculation"
    F:L  =F6/F$9   <- as written in F11  fmt "$"#,##0.00
        values: F=0, G=0, H=0, I=0.05454608857, J=0, K=2.533382182, L=0
[12] B="Cost per child targeted covered by governments" | M="Calculation"
    F:L  =F7/F9   <- as written in F12  fmt "$"#,##0.00
        values: F=0.5368565646, G=0.4284320384, H=0.8178426271, I=0.3848084452, J=2.553191941, K=0.3409153914, L=1.634376547
[13] B="Overall cost per child targeted per round" | M="Calculation"
    F:L  =sum(F10:F12)   <- as written in F13  fmt "$"#,##0.00
        values: F=5.090388629, G=4.062324502, H=7.75465382, I=3.703238613, J=24.20896024, K=5.765887746, L=15.49689869
[14] B="Overall cost per child targeted per cycle" | M="Calculation"
    F:L  =F13/Summary!B13   <- as written in F14  fmt "$"#,##0.00
        values: F=1.180441626, G=1.015581126, H=1.938663455, I=0.8127184832, J=6.05224006, K=1.441471936, L=3.099379738
[15] A="Coverage"
[17] B="Total person-months of coverage"
    F  ='Coverage Analysis'!B23+'Coverage Analysis'!C23   <- as written in F17  (pattern 1 of 4 in this row)  fmt #,##0
        values: F=8480763.011
    G:H  ='Coverage Analysis'!D23   <- as written in G17  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=5123249.345, H=4213480.32
    I  ='Coverage Analysis'!F23+'Coverage Analysis'!G23   <- as written in I17  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=48922277.25
    J:L  ='Coverage Analysis'!H23   <- as written in J17  (pattern 4 of 4 in this row)  fmt #,##0
        values: J=221352.006, K=1918147.224, L=730321.2875
[18] B="Adjustment for dose adherence" | M="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    E  entered values: E=0.939  fmt 0%
[19] B="Adjustment for self-report bias" | M="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are somewhat overstated so, we apply a 15% discount. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consorti…" [note]
    E  entered values: E=0.85  fmt 0%
[20] B="Adjusted total person-months of coverage"
    F:L  =$E$18*$E$19*F17   <- as written in F20  fmt #,##0
        values: F=6768920.997, G=4089121.464, H=3362989.317, I=39047315.58, J=176672.1036, K=1530969.207, L=582905.9356
[22] A="Cost per output"
[24] B="Cost per SMC cycle administered (total costs / total person-months of coverage)" | M="Calculation"
    F:L  =F8/F20   <- as written in F24  fmt "$"#,##0.00
        values: F=1.641704462, G=1.355259087, H=2.984880193, I=1.090601738, J=8.493794883, K=1.932601748, L=4.094048058
[25] B="Cost per: equivalent child treated with 4 cycles" | M="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    F:L  =F24*4   <- as written in F25  fmt "$"#,##0.00
        values: F=6.56681785, G=5.421036349, H=11.93952077, I=4.362406952, J=33.97517953, K=7.730406991, L=16.37619223
[26] B="Cost per: equivalent child treated with 5 cycles" | M="Calculation. Assumes cost per cycle is the same regardless of whether a child receives 4 or 5 cycles. This is a simplification."
    F:L  =F24*5   <- as written in F26  fmt "$"#,##0.00
        values: F=8.208522312, G=6.776295436, H=14.92440096, I=5.45300869, J=42.46897442, K=9.663008739, L=20.47024029
```
