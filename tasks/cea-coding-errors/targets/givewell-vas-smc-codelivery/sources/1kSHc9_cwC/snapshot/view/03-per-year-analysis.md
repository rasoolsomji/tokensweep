# Per-year analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Per-year analysis, all countries"
[2] I="Overall (2015-2021)" | J="Overall (2018-2021)" | K="Notes"
    B:H  entered values: B=2015, C=2016, D=2017, E=2018, F=2019, G=2020, H=2021
[3] A="Costs"
[4] A="Costs covered by governments" | K="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", and "2021 costs" sheets."
    B  ='Source 2015 ACCESS-SMC costs'!I40   <- as written in B4  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: B=1230320
    C  ='Source 2016 ACCESS-SMC costs'!I42   <- as written in C4  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=2844294
    D  ='Source 2017 ACCESS-SMC and Give'!B24   <- as written in D4  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=2049985.177
    E  ='Source 2018 costs'!C73   <- as written in E4  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=1910770.605
    F  ='Source 2019 costs'!C50   <- as written in F4  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=2590464.74
    G  =sum('Source 2020 costs'!B63:C63,'Source 2020 costs'!E63)   <- as written in G4  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=3550220.76
    H  =sum('Source 2021 costs'!B90:C90,'Source 2021 costs'!E90)   <- as written in H4  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: H=5373287.617
    I  =sum(B4:H4)   <- as written in I4  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: I=19549342.9
    J  =sum(E4:H4)   <- as written in J4  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: J=13424743.72
[5] A="Costs covered by Malaria Consortium" | K="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", and "2021 costs" sheets."
    B  ='Source 2015 ACCESS-SMC costs'!I24-'Source 2015 ACCESS-SMC costs'!I40   <- as written in B5  (pattern 1 of 9 in this row)  fmt "$"#,##0
        values: B=17343668.92
    C  ='Source 2016 ACCESS-SMC costs'!I24-'Source 2016 ACCESS-SMC costs'!I42   <- as written in C5  (pattern 2 of 9 in this row)  fmt "$"#,##0
        values: C=23519468.42
    D  ='Source 2017 ACCESS-SMC and Give'!B26-'Source 2017 ACCESS-SMC and Give'!B24   <- as written in D5  (pattern 3 of 9 in this row)  fmt "$"#,##0
        values: D=20664600.67
    E  ='Source 2018 costs'!C74-'Source 2018 costs'!C73   <- as written in E5  (pattern 4 of 9 in this row)  fmt "$"#,##0
        values: E=15665012.76
    F  ='Source 2019 costs'!C51-'Source 2019 costs'!C50   <- as written in F5  (pattern 5 of 9 in this row)  fmt "$"#,##0
        values: F=23295216
    G  =sum('Source 2020 costs'!B61:C61,'Source 2020 costs'!E61)   <- as written in G5  (pattern 6 of 9 in this row)  fmt "$"#,##0
        values: G=30683777.97
    H  =sum('Source 2021 costs'!B88:C88,'Source 2021 costs'!E88)   <- as written in H5  (pattern 7 of 9 in this row)  fmt "$"#,##0
        values: H=46020175.55
    I  =sum(B5:H5)   <- as written in I5  (pattern 8 of 9 in this row)  fmt "$"#,##0
        values: I=177191920.3
    J  =sum(E5:H5)   <- as written in J5  (pattern 9 of 9 in this row)  fmt "$"#,##0
        values: J=115664182.3
[6] A="Costs covered by other philanthropic actors" | K="See "2018 costs", "2019 costs", "2020 costs", and "2021 costs" sheets."
    E  ='Source 2018 costs'!C83   <- as written in E6  (pattern 1 of 6 in this row)  fmt "$"#,##0
        values: E=567094
    F  ='Source 2019 costs'!E59   <- as written in F6  (pattern 2 of 6 in this row)  fmt "$"#,##0
        values: F=1085893
    G  ='Source 2020 costs'!E62   <- as written in G6  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: G=261333
    H  =sum('Source 2021 costs'!B89:C89,'Source 2021 costs'!E89)   <- as written in H6  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: H=1323074.656
    I  =sum(B6:H6)   <- as written in I6  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: I=3237394.656
    J  =sum(E6:H6)   <- as written in J6  (pattern 6 of 6 in this row)  fmt "$"#,##0
        values: J=3237394.656
[7] A="Total costs" | K="See "2015 ACCESS-SMC costs", "2016 ACCESS-SMC costs", "2017 ACCESS-SMC and GiveWell costs", "2018 costs", "2019 costs", "2020 costs", and "2021 costs" sheets."
    B:H  =sum(B4:B6)   <- as written in B7  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=18573988.92, C=26363762.42, D=22714585.85, E=18142877.36, F=26971573.74, G=34495331.73, H=52716537.83
    I  =sum(B7:H7)   <- as written in I7  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: I=199978657.8
    J  =sum(E7:H7)   <- as written in J7  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: J=132326320.7
[8] A="Fraction of costs covered by governments" | K="Calculation"
    B:J  =B4/B7   <- as written in B8  fmt #%
        values: B=0.066238868, C=0.107886498, D=0.09024972723, E=0.1053179475, F=0.09604425624, G=0.1029188757, H=0.1019279308, I=0.09775714624, J=0.1014518023
[10] A="Outputs"
[11] A="Total target population" | K="Source sheet: "Coverage""
    B  ='Source Coverage'!I16   <- as written in B11  (pattern 1 of 9 in this row)  fmt #,##0
        values: B=3423337
    C  ='Source Coverage'!I53   <- as written in C11  (pattern 2 of 9 in this row)  fmt #,##0
        values: C=6965402
    D  ='Source Coverage'!F62   <- as written in D11  (pattern 3 of 9 in this row)  fmt #,##0
        values: D=4523864.42
    E  ='Source Coverage'!E111   <- as written in E11  (pattern 4 of 9 in this row)  fmt #,##0
        values: E=3936753
    F  ='Source Coverage'!E172   <- as written in F11  (pattern 5 of 9 in this row)  fmt #,##0
        values: F=6178750
    G  =sum('Source Coverage'!B226:D226)   <- as written in G11  (pattern 6 of 9 in this row)  fmt #,##0
        values: G=6902651
    H  ='Source Coverage'!B280+'Source Coverage'!C280+'Source Coverage'!D280+'Source Coverage'!E280   <- as written in H11  (pattern 7 of 9 in this row)  fmt #,##0
        values: H=11144123
    I  =sum(B11:H11)   <- as written in I11  (pattern 8 of 9 in this row)  fmt #,##0
        values: I=43074880.42
    J  =sum(E11:H11)   <- as written in J11  (pattern 9 of 9 in this row)  fmt #,##0
        values: J=28162277
[12] A="Coverage rate: % of targeted children who received at least 1 cycle of treatment" | H="-" [note] | I:J="-" | K="Source sheet: "Coverage""
    B  ='Source Coverage'!I11   <- as written in B12  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.8694524839
    C  ='Source Coverage'!I44   <- as written in C12  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.9266812286
    D  ='Source Coverage'!F73   <- as written in D12  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.9394308239
    E  ='Source Coverage'!E127   <- as written in E12  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.9622945898
    F  ='Source Coverage'!E188   <- as written in F12  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.8896329282
    G  ='Source Coverage'!F242   <- as written in G12  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.9605316327
[13] A="Coverage rate: % of targeted children who received at least 2 cycles of treatment" | H:J="-" | K="Source sheet: "Coverage""
    B  ='Source Coverage'!I12   <- as written in B13  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.7641292049
    C  ='Source Coverage'!I45   <- as written in C13  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.8352475943
    D  ='Source Coverage'!F74   <- as written in D13  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.8759488167
    E  ='Source Coverage'!E128   <- as written in E13  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.8680111845
    F  ='Source Coverage'!E189   <- as written in F13  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.7157452761
    G  ='Source Coverage'!F243   <- as written in G13  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.9226581967
[14] A="Coverage rate: % of targeted children who received at least 3 cycles of treatment" | H:J="-" | K="Source sheet: "Coverage""
    B  ='Source Coverage'!I13   <- as written in B14  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.6588059259
    C  ='Source Coverage'!I46   <- as written in C14  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.7008920838
    D  ='Source Coverage'!F75   <- as written in D14  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.7842026805
    E  ='Source Coverage'!E129   <- as written in E14  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.7193654451
    F  ='Source Coverage'!E190   <- as written in F14  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.6184526521
    G  ='Source Coverage'!F244   <- as written in G14  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.8282043052
[15] A="Coverage rate: % of targeted children who received all 4 cycles of treatment" | H:J="-" | K="Source sheet: "Coverage""
    B  ='Source Coverage'!I14   <- as written in B15  (pattern 1 of 6 in this row)  fmt 0%
        values: B=0.4627982845
    C  ='Source Coverage'!I47   <- as written in C15  (pattern 2 of 6 in this row)  fmt 0%
        values: C=0.5309695606
    D  ='Source Coverage'!F76   <- as written in D15  (pattern 3 of 6 in this row)  fmt 0%
        values: D=0.6674907497
    E  ='Source Coverage'!E130   <- as written in E15  (pattern 4 of 6 in this row)  fmt 0%
        values: E=0.5565042888
    F  ='Source Coverage'!E191   <- as written in F15  (pattern 5 of 6 in this row)  fmt 0%
        values: F=0.4852240508
    G  ='Source Coverage'!F245   <- as written in G15  (pattern 6 of 6 in this row)  fmt 0%
        values: G=0.7055816559
[16] A="% of kids who got exactly 1 cycle" | H:J="-" | K="Calculation"
    B:G  =B12-B13   <- as written in B16  fmt 0%
        values: B=0.105323279, C=0.09143363434, D=0.0634820072, E=0.09428340527, F=0.173887652, G=0.03787343606
    N  entered values: N=1
    L:M  EMPTY (no value, no formula)
[17] A="% of kids who got exactly 2 cycles" | H:J="-" | K="Calculation"
    B:G  =B13-B14   <- as written in B17  fmt 0%
        values: B=0.105323279, C=0.1343555105, D=0.09174613618, E=0.1486457394, F=0.09729262407, G=0.09445389145
    N  entered values: N=2
    L:M  EMPTY (no value, no formula)
[18] A="% of kids who got exactly 3 cycles" | H:J="-" | K="Calculation"
    B:G  =B14-B15   <- as written in B18  fmt 0%
        values: B=0.1960076414, C=0.1699225232, D=0.1167119308, E=0.1628611563, F=0.1332286013, G=0.1226226493
    N  entered values: N=3
    L:M  EMPTY (no value, no formula)
[19] A="% of kids who got all 4 cycles" | I:J="-" | K="Calculation"
    B:H  =B15   <- as written in B19  fmt 0%
        values: B=0.4627982845, C=0.5309695606, D=0.6674907497, E=0.5565042888, F=0.4852240508, G=0.7055816559, H=-
    N  entered values: N=4
    L:M  EMPTY (no value, no formula)
[20] A="Adjustment to get from coverage survey figures to actual coverage (surveys may overestimate coverage due to unreliability of SMC cards and recall; they may underestimate coverage because antimalarial drugs may have been given to some children who were 5 years old or older (which would have some effect though less than for <5 year olds) and some children who migrated or who were outside of the spec…" | K="Arbitrary assumption, based on one's view of how reliable the coverage surveys are and one's prior about whether kids are likely to be reached with anti-malarial drugs. For methodology of coverage surveys, see GiveWell, Malaria Consortium – Seasonal Malaria Chemoprevention – November 2016 Version, Coverage Surveys. See sheet "Coverage" for other comparisons."
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
    I  =sumproduct(B20:H20,$B$11:$H$11)/sum($B$11:$H$11)   <- as written in I20  (pattern 1 of 2 in this row)  fmt 0%
        values: I=1
    J  =sumproduct(E20:H20,$E$11:$H$11)/sum($E$11:$H$11)   <- as written in J20  (pattern 2 of 2 in this row)  fmt 0%
        values: J=1
[21] A="Overall adjustment for lack of adherence to antimalarial drugs regimen" | K="See sheet "Adherence" for more information. The first dose is supposed to be directly observed by a community caregiver, and the second and third treatments are supposed to be given by a child's caretaker. It's possible that the first dose of SMC may not always be directly observed."
    B  ='Calc Adherence adjustment'!$B32   <- as written in B21  (pattern 1 of 9 in this row)  fmt 0.0%
        values: B=0.938177322
    C  ='Calc Adherence adjustment'!$B33   <- as written in C21  (pattern 2 of 9 in this row)  fmt 0.0%
        values: C=0.9382441616
    D  ='Calc Adherence adjustment'!$B34   <- as written in D21  (pattern 3 of 9 in this row)  fmt 0.0%
        values: D=0.9383896318
    E  ='Calc Adherence adjustment'!$B35   <- as written in E21  (pattern 4 of 9 in this row)  fmt 0.0%
        values: E=0.9369860961
    F  ='Calc Adherence adjustment'!$B36   <- as written in F21  (pattern 5 of 9 in this row)  fmt 0.0%
        values: F=0.9371496266
    G  ='Calc Adherence adjustment'!$B37   <- as written in G21  (pattern 6 of 9 in this row)  fmt 0.0%
        values: G=0.9374406544
    H  ='Calc Adherence adjustment'!B38   <- as written in H21  (pattern 7 of 9 in this row)  fmt 0.0%
        values: H=0.9374517248
    I  =sumproduct(B21:H21,$B$11:$H$11)/sum($B$11:$H$11)   <- as written in I21  (pattern 8 of 9 in this row)  fmt 0%
        values: I=0.9376483707
    J  =sumproduct(E21:H21,$E$11:$H$11)/sum($E$11:$H$11)   <- as written in J21  (pattern 9 of 9 in this row)  fmt 0%
        values: J=0.9373176422
[23] A="Total person-months of coverage (with adjustments)" | K="Calculation"
    B:G  =B11*SUMPRODUCT(B16:B19, $N16:$N19)*B20*B21   <- as written in B23  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=8848822.67, C=19565162.44, D=13869206.97, E=11457696.25, F=15686547.44, G=22110654.66
    H  =(SUM('Source Coverage'!C295:'Source Coverage'!E295)+'Calc Burkina Faso 2021 coverage'!B28)*H21*H20   <- as written in H23  (pattern 2 of 4 in this row)  fmt #,##0
        values: H=39253518.22
    I  =sum(B23:H23)   <- as written in I23  (pattern 3 of 4 in this row)  fmt #,##0
        values: I=130791608.7
    J  =sum(E23:H23)   <- as written in J23  (pattern 4 of 4 in this row)  fmt #,##0
        values: J=88508416.57
[24] A="Cost per output"
[25] A="Cost per SMC cycle administered" | K="Calculation"
    B:J  =B7/B23   <- as written in B25  fmt "$"#,##0.00
        values: B=2.099035048, C=1.347484974, D=1.637771063, E=1.583466429, F=1.719407909, G=1.560122586, H=1.342976126, I=1.528986912, J=1.495070478
[26] A="Cost per: equivalent child treated with 4 cycles" | K="Calculation"
    B:J  =B25*4   <- as written in B26  fmt "$"#,##0.00
        values: B=8.396140191, C=5.389939898, D=6.551084253, E=6.333865717, F=6.877631636, G=6.240490345, H=5.371904504, I=6.115947649, J=5.980281912
[27] A="Cost per: equivalent child treated with 5 cycles" | K="Calculation. Assumes same cost per cycle as 4 cycles (this is a simplification)."
    B:J  =B25*5   <- as written in B27  fmt "$"#,##0.00
        values: B=10.49517524, C=6.737424872, D=8.188855316, E=7.917332146, F=8.597039545, G=7.800612932, H=6.71488063, I=7.644934561, J=7.47535239
[31] A="Additional notes"
[32] A="- Our calculations above rely on post-round survey results, rather than post-cycle survey results. See this link for a discussion of the methodology of post-round and post-cycle surveys and why we rely on post-round results: https://www.givewell.org/charities/malaria-consortium#Results"
[33] A="- We exclude information on spending and SMC cycles delivered in Togo and Mozambique in 2020:"
[34] A="- We exclude Mozambique because its SMC program is currently focused on research, so we have not yet seen information on SMC coverage." [note]
[35] A="- We exclude Togo because of the unusual circumstances of the program in 2020. We guess that data from 2020 is not highly informative for estimating cost per SMC cycle in upcoming years." [note]
[36] A="- We exclude information on spending and SMC cycles delivered in Mozambique and Uganda in 2021, because Malaria Consortium was operating at a small scale and doing implementation research in these countries in 2021, so we don't expect this data to provide a good indication of the cost per output that it might achieve in future program years. We exclude information from Togo in 2021, because we do …"
[37] A="- In 2021, SMC was delivered in 5 cycles in certain regions of Burkina Faso and Nigeria and in all of Uganda. SMC was delivered in 4 cycles in Chad, Togo, and Mozambique. Because of this, rather than use the coverage rate of children who received 1-4 cycles, we calculate the total expected person-months of coverage." [note]
[38] A="- For Burkina Faso, we are using coverage data from the average of 2017-2020, because there was no nationally representative post-round survey in Burkina Faso in 2021. (See tab "Calc: Burkina Faso 2021 coverage")"
```
