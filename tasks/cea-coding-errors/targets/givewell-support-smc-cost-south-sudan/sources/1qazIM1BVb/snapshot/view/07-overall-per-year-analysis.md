# Overall Per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis, all countries"
[2] K="Overall (2015-2023)" | L="Overall (2018-2023)" | M="Notes"
    B:J  entered values: B=2015, C=2016, D=2017, E=2018, F=2019, G=2020, H=2021, I=2022, J=2023
[3] A="Costs"
[4] A="Costs covered by governments" | M="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2015 ACCESS-SMC costs'!I40   <- as written in B4  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: B=1230320
    C  ='Source 2016 ACCESS-SMC costs'!I42   <- as written in C4  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: C=2844294
    D  ='Source 2017 ACCESS-SMC and Give'!B24   <- as written in D4  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: D=2049985.177
    E  ='Source 2018 costs'!C73   <- as written in E4  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: E=1910770.605
    F  ='Source 2019 costs'!C50   <- as written in F4  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: F=2590464.74
    G  =sum('Source 2020 costs'!B63:C63,'Source 2020 costs'!E63)   <- as written in G4  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: G=3550220.76
    H  =sum('Source 2021 costs'!B92:C92,'Source 2021 costs'!E92,'Source 2021 costs'!F92)   <- as written in H4  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: H=5724907.67
    I  =SUM('Source 2022 costs'!B86,'Source 2022 costs'!C86,'Source 2022 costs'!E86,'Source 2022 costs'!G86)   <- as written in I4  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: I=7219045.269
    J  ='Source 2023 costs'!B97+'Source 2023 costs'!C97+'Source 2023 costs'!E97+'Source 2023 costs'!G97   <- as written in J4  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: J=6356462.033
    K  =sum(B4:J4)   <- as written in K4  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: K=33476470.25
    L  =sum(E4:J4)   <- as written in L4  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: L=27351871.08
[5] A="Costs covered by Malaria Consortium" | M="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B  ='Source 2015 ACCESS-SMC costs'!I24-'Source 2015 ACCESS-SMC costs'!I40   <- as written in B5  (pattern 1 of 11 in this row)  fmt "$"#,##0
        values: B=17343668.92
    C  ='Source 2016 ACCESS-SMC costs'!I24-'Source 2016 ACCESS-SMC costs'!I42   <- as written in C5  (pattern 2 of 11 in this row)  fmt "$"#,##0
        values: C=23519468.42
    D  ='Source 2017 ACCESS-SMC and Give'!B26-'Source 2017 ACCESS-SMC and Give'!B24   <- as written in D5  (pattern 3 of 11 in this row)  fmt "$"#,##0
        values: D=20664600.67
    E  ='Source 2018 costs'!C74-'Source 2018 costs'!C73   <- as written in E5  (pattern 4 of 11 in this row)  fmt "$"#,##0
        values: E=15665012.76
    F  ='Source 2019 costs'!C51-'Source 2019 costs'!C50   <- as written in F5  (pattern 5 of 11 in this row)  fmt "$"#,##0
        values: F=23295216
    G  =sum('Source 2020 costs'!B61:C61,'Source 2020 costs'!E61)   <- as written in G5  (pattern 6 of 11 in this row)  fmt "$"#,##0
        values: G=30683777.97
    H  =sum('Source 2021 costs'!B90:C90,'Source 2021 costs'!E90,'Source 2021 costs'!F90)   <- as written in H5  (pattern 7 of 11 in this row)  fmt "$"#,##0
        values: H=47463490.56
    I  =sum('Source 2022 costs'!B84,'Source 2022 costs'!C84,'Source 2022 costs'!E84,'Source 2022 costs'!G84)   <- as written in I5  (pattern 8 of 11 in this row)  fmt "$"#,##0
        values: I=60758711.84
    J  ='Source 2023 costs'!B95+'Source 2023 costs'!C95+'Source 2023 costs'!E95+'Source 2023 costs'!G95   <- as written in J5  (pattern 9 of 11 in this row)  fmt "$"#,##0
        values: J=53914500.8
    K  =sum(B5:J5)   <- as written in K5  (pattern 10 of 11 in this row)  fmt "$"#,##0
        values: K=293308448
    L  =sum(E5:J5)   <- as written in L5  (pattern 11 of 11 in this row)  fmt "$"#,##0
        values: L=231780709.9
[6] A="Costs covered by other philanthropic actors" | M="See "2018 costs", "2019 costs", "2020 costs","2021 costs," and "2022 costs" sheets."
    E  ='Source 2018 costs'!C83   <- as written in E6  (pattern 1 of 8 in this row)  fmt "$"#,##0
        values: E=567094
    F  ='Source 2019 costs'!E59   <- as written in F6  (pattern 2 of 8 in this row)  fmt "$"#,##0
        values: F=1085893
    G  ='Source 2020 costs'!E62   <- as written in G6  (pattern 3 of 8 in this row)  fmt "$"#,##0
        values: G=261333
    H  =sum('Source 2021 costs'!B91:C91,'Source 2021 costs'!E91,'Source 2021 costs'!F91)   <- as written in H6  (pattern 4 of 8 in this row)  fmt "$"#,##0
        values: H=2780647.043
    I  ='Source 2022 costs'!E85+'Source 2022 costs'!G85   <- as written in I6  (pattern 5 of 8 in this row)  fmt "$"#,##0
        values: I=1962909
    J  ='Source 2023 costs'!B96+'Source 2023 costs'!C96+'Source 2023 costs'!E96+'Source 2023 costs'!G96   <- as written in J6  (pattern 6 of 8 in this row)  fmt "$"#,##0
        values: J=1927248
    K  =sum(B6:J6)   <- as written in K6  (pattern 7 of 8 in this row)  fmt "$"#,##0
        values: K=8585124.043
    L  =sum(E6:J6)   <- as written in L6  (pattern 8 of 8 in this row)  fmt "$"#,##0
        values: L=8585124.043
[7] A="Total costs" | M="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", "2021 costs," and "2022 costs" sheets."
    B:J  =sum(B4:B6)   <- as written in B7  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=18573988.92, C=26363762.42, D=22714585.85, E=18142877.36, F=26971573.74, G=34495331.73, H=55969045.28, I=69940666.11, J=62198210.84
    K  =sum(B7:J7)   <- as written in K7  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: K=335370042.2
    L  =sum(E7:J7)   <- as written in L7  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: L=267717705.1
[8] A="Fraction of costs covered by governments" | M="Calculation"
    B:J  =B4/B7   <- as written in B8  (pattern 1 of 3 in this row)  fmt #%
        values: B=0.066238868, C=0.107886498, D=0.09024972723, E=0.1053179475, F=0.09604425624, G=0.1029188757, H=0.1022870346, I=0.1032167074, J=0.102196863
    K  =$K$4/$K$7   <- as written in K8  (pattern 2 of 3 in this row)  fmt #%
        values: K=0.09981950096
    L  =$L$4/$L$7   <- as written in L8  (pattern 3 of 3 in this row)  fmt #%
        values: L=0.1021668368
[10] A="Outputs"
[11] A="Total target population" | M="Source sheet: "2023 Coverage Analysis" and "Source: Coverage, 2017-2022""
    B  ='Source Coverage, 2017-2022'!I16   <- as written in B11  (pattern 1 of 11 in this row)  fmt #,##0
        values: B=3423337
    C  ='Source Coverage, 2017-2022'!I53   <- as written in C11  (pattern 2 of 11 in this row)  fmt #,##0
        values: C=6965402
    D  ='Source Coverage, 2017-2022'!F62   <- as written in D11  (pattern 3 of 11 in this row)  fmt #,##0
        values: D=4523864.42
    E  ='Source Coverage, 2017-2022'!E111   <- as written in E11  (pattern 4 of 11 in this row)  fmt #,##0
        values: E=3936753
    F  ='Source Coverage, 2017-2022'!E172   <- as written in F11  (pattern 5 of 11 in this row)  fmt #,##0
        values: F=6178750
    G  =sum('Source Coverage, 2017-2022'!B226:D226)   <- as written in G11  (pattern 6 of 11 in this row)  fmt #,##0
        values: G=6902651
    H  ='Source Coverage, 2017-2022'!B280+'Source Coverage, 2017-2022'!C280+'Source Coverage, 2017-2022'!D280+'Source Coverage, 2017-2022'!E280+'Source Coverage, 2017-2022'!F280   <- as written in H11  (pattern 7 of 11 in this row)  fmt #,##0
        values: H=11633512
    I  =sum('Source Coverage, 2017-2022'!B340:G340)   <- as written in I11  (pattern 8 of 11 in this row)  fmt #,##0
        values: I=14530264
    J  ='2023 Coverage Analysis'!B2+'2023 Coverage Analysis'!C2+'2023 Coverage Analysis'!D2+'2023 Coverage Analysis'!F2+'2023 Coverage Analysis'!G2+'2023 Coverage Analysis'!I2   <- as written in J11  (pattern 9 of 11 in this row)  fmt #,##0
        values: J=15559809
    K  =sum(B11:J11)   <- as written in K11  (pattern 10 of 11 in this row)  fmt #,##0
        values: K=73654342.42
    L  =sum($E$11:$J$11)   <- as written in L11  (pattern 11 of 11 in this row)  fmt #,##0
        values: L=58741739
[12] A="Coverage rate: % of targeted children who received at least 1 cycle of treatment" | H:J="-" [note] | K:L="-" | M="Source sheet: "Source: Coverage, 2017-2022""
    B  ='Source Coverage, 2017-2022'!I11   <- as written in B12  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.8694524839
    C  ='Source Coverage, 2017-2022'!I44   <- as written in C12  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.9266812286
    D  ='Source Coverage, 2017-2022'!F73   <- as written in D12  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.9394308239
    E  ='Source Coverage, 2017-2022'!E127   <- as written in E12  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.9622945898
    F  ='Source Coverage, 2017-2022'!E188   <- as written in F12  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.8896329282
    G  ='Source Coverage, 2017-2022'!F242   <- as written in G12  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.9605316327
[13] A="Coverage rate: % of targeted children who received at least 2 cycles of treatment" | H:L="-" | M="Source sheet: "Source: Coverage, 2017-2022""
    B  ='Source Coverage, 2017-2022'!I12   <- as written in B13  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.7641292049
    C  ='Source Coverage, 2017-2022'!I45   <- as written in C13  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.8352475943
    D  ='Source Coverage, 2017-2022'!F74   <- as written in D13  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.8759488167
    E  ='Source Coverage, 2017-2022'!E128   <- as written in E13  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.8680111845
    F  ='Source Coverage, 2017-2022'!E189   <- as written in F13  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.7157452761
    G  ='Source Coverage, 2017-2022'!F243   <- as written in G13  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.9226581967
[14] A="Coverage rate: % of targeted children who received at least 3 cycles of treatment" | H:L="-" | M="Source sheet: "Source: Coverage, 2017-2022""
    B  ='Source Coverage, 2017-2022'!I13   <- as written in B14  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.6588059259
    C  ='Source Coverage, 2017-2022'!I46   <- as written in C14  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.7008920838
    D  ='Source Coverage, 2017-2022'!F75   <- as written in D14  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.7842026805
    E  ='Source Coverage, 2017-2022'!E129   <- as written in E14  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.7193654451
    F  ='Source Coverage, 2017-2022'!E190   <- as written in F14  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.6184526521
    G  ='Source Coverage, 2017-2022'!F244   <- as written in G14  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.8282043052
[15] A="Coverage rate: % of targeted children who received all 4 cycles of treatment" | H:L="-" | M="Source sheet: "Source: Coverage, 2017-2022""
    B  ='Source Coverage, 2017-2022'!I14   <- as written in B15  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.4627982845
    C  ='Source Coverage, 2017-2022'!I47   <- as written in C15  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.5309695606
    D  ='Source Coverage, 2017-2022'!F76   <- as written in D15  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.6674907497
    E  ='Source Coverage, 2017-2022'!E130   <- as written in E15  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.5565042888
    F  ='Source Coverage, 2017-2022'!E191   <- as written in F15  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.4852240508
    G  ='Source Coverage, 2017-2022'!F245   <- as written in G15  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.7055816559
[16] A="% of kids who got exactly 1 cycle" | H:L="-" | M="Calculation"
    B:G  =B12-B13   <- as written in B16  fmt 0%
        values: B=0.105323279, C=0.09143363434, D=0.0634820072, E=0.09428340527, F=0.173887652, G=0.03787343606
    P  entered values: P=1
    N:O  EMPTY (no value, no formula)
[17] A="% of kids who got exactly 2 cycles" | H:L="-" | M="Calculation"
    B:G  =B13-B14   <- as written in B17  fmt 0%
        values: B=0.105323279, C=0.1343555105, D=0.09174613618, E=0.1486457394, F=0.09729262407, G=0.09445389145
    P  entered values: P=2
    N:O  EMPTY (no value, no formula)
[18] A="% of kids who got exactly 3 cycles" | H:L="-" | M="Calculation"
    B:G  =B14-B15   <- as written in B18  fmt 0%
        values: B=0.1960076414, C=0.1699225232, D=0.1167119308, E=0.1628611563, F=0.1332286013, G=0.1226226493
    P  entered values: P=3
    N:O  EMPTY (no value, no formula)
[19] A="% of kids who got all 4 cycles" | K:L="-" | M="Calculation"
    B:J  =B15   <- as written in B19  fmt 0%
        values: B=0.4627982845, C=0.5309695606, D=0.6674907497, E=0.5565042888, F=0.4852240508, G=0.7055816559, H=-, I=-, J=-
    P  entered values: P=4
    N:O  EMPTY (no value, no formula)
[20] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because antimalarial drugs may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the spec…" | M="Internal GiveWell analysis. We estimate that the coverage estimates we receive from Malaria Consortium are overstated by roughly 15%. This is because Malaria Consortium's estimates come from surveys that rely on the caretaker's report several weeks after the SMC cycle has taken place. For methodology of coverage surveys, see https://www.givewell.org/charities/malaria-consortium#Methodology. See sh…"
    B:J  entered values: B=0.85, C=0.85, D=0.85, E=0.85, F=0.85, G=0.85, H=0.85, I=0.85, J=0.85  fmt 0%
[21] A="Overall adjustment for lack of adherence to antimalarial drugs regimen" | M="See sheet "Calc: Adherence adjustment" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third doses are supposed to be given by a child's caretaker. We calculate adherence to the anti-malarial drugs regimen to adjust for children who don't take the doses after day 1."
    B:J  ='Calc Adherence adjustment'!$B$42   <- as written in B21  fmt 0.0%
        values: B=0.938700566, C=0.938700566, D=0.938700566, E=0.938700566, F=0.938700566, G=0.938700566, H=0.938700566, I=0.938700566, J=0.938700566
[23] A="Total person-months of coverage (with adjustments)" | M="Calculation"
    B:G  =B11*SUMPRODUCT(B16:B19, $P16:$P19)*B20*B21   <- as written in B23  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=7525694.19, C=16638477.85, D=11792732.14, E=9756862.026, F=13355631.76, G=18819315.5
    H  =(SUM('Source Coverage, 2017-2022'!C295:'Source Coverage, 2017-2022'!E295)+'Calc Burkina Faso 2021 coverage'!B28)*H21*H20   <- as written in H23  (pattern 2 of 6 in this row)  fmt #,##0
        values: H=33409938.85
    I  =sum('Source Coverage, 2017-2022'!B355:G355)*I20*I21   <- as written in I23  (pattern 3 of 6 in this row)  fmt #,##0
        values: I=47240667.42
    J  =sum('2023 Coverage Analysis'!B17,'2023 Coverage Analysis'!C17,'2023 Coverage Analysis'!D17,'2023 Coverage Analysis'!F17,'2023 Coverage Analysis'!G17,'2023 Coverage Analysis'!I17)*J20*J21   <- as written in J23  (pattern 4 of 6 in this row)  fmt #,##0
        values: J=51321328.63
    K  =sum(B23:J23)   <- as written in K23  (pattern 5 of 6 in this row)  fmt #,##0
        values: K=209860648.4
    L  =sum(E23:J23)   <- as written in L23  (pattern 6 of 6 in this row)  fmt #,##0
        values: L=173903744.2
[24] A="Cost per output"
[25] A="Cost per SMC cycle administered" | M="Calculation"
    B:L  =B7/B23   <- as written in B25  fmt "$"#,##0.00
        values: B=2.468076492, C=1.584505665, D=1.926151258, E=1.859499224, F=2.01949067, G=1.832974836, H=1.675221422, I=1.480518162, J=1.211936879, K=1.598060641, L=1.53945912
[26] A="Cost per: equivalent child treated with 4 cycles" | M="Calculation"
    B:L  =B25*4   <- as written in B26  fmt "$"#,##0.00
        values: B=9.872305968, C=6.338022662, D=7.704605033, E=7.437996895, F=8.077962681, G=7.331899342, H=6.700885688, I=5.922072649, J=4.847747516, K=6.392242564, L=6.157836482
[27] A="Cost per: equivalent child treated with 5 cycles" | M="Calculation. Assumes same cost per cycle as 4 cycles (this is a simplification)."
    B:L  =B25*5   <- as written in B27  fmt "$"#,##0.00
        values: B=12.34038246, C=7.922528327, D=9.630756292, E=9.297496119, F=10.09745335, G=9.164874178, H=8.37610711, I=7.402590811, J=6.059684395, K=7.990303205, L=7.697295602
[31] A="Additional notes"
[32] A="- Our calculations above rely on post-round survey results, rather than post-cycle survey results. See this link for a discussion of the methodology of post-round and post-cycle surveys and why we rely on post-round results: https://www.givewell.org/charities/malaria-consortium#Results"
[33] A="- We exclude information on spending and SMC cycles delivered in Togo and Mozambique in 2020:"
[34] A="- We exclude Mozambique because its SMC program is currently focused on research, so we have not yet seen information on SMC coverage." [note]
[35] A="- We exclude Togo because of the unusual circumstances of the program in 2020. We guess that data from 2020 is not highly informative for estimating cost per SMC cycle in upcoming years." [note]
[36] A="- We exclude information on spending and SMC cycles delivered in Mozambique and Uganda in 2021, because Malaria Consortium was operating at a small scale and doing implementation research in these countries in 2021, so we don't expect this data to provide a good indication of the cost per output that it might achieve in future program years. We exclude information from Togo in 2021, because we do …"
[37] A="- In 2021, SMC was delivered in 5 cycles in certain regions of Burkina Faso and Nigeria and in all of Uganda. SMC was delivered in 4 cycles in Chad, Togo, and Mozambique. Because of this, rather than use the coverage rate of children who received 1-4 cycles, we calculate the total expected person-months of coverage." [note]
[38] A="- For Burkina Faso, we are using coverage data from the average of 2017-2020, because there was no nationally representative post-round survey in Burkina Faso in 2021. (See tab "Calc: Burkina Faso 2021 coverage")"
```
