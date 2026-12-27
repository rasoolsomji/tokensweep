# Effects

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Effects"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall"
    G:P  =Results!G2   <- as written in G2
        values: G=Senegal, H=Cuba, I=Germany, J=Trinidad and Tobago, K=Japan, L=Kuwait, M=Jordan, N=Uruguay, O=Algeria, P=Costa Rica
[3] A="Current SSB consumption (g/day/person)" | B="SSB consumption in 2018 where 8oz = 248g" | C="Data input" | D="https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-41269-8/MediaObjects/41467_2023_41269_MOESM5_ESM.pdf" | E="g/day/person"
    F  =AVERAGE(G3:P3)   <- as written in F3  (pattern 1 of 11 in this row)  fmt #,##0.0
        values: F=296.8914286
    G  =(18.8*248)/7   <- as written in G3  (pattern 2 of 11 in this row)  fmt 0
        values: G=666.0571429
    H  =(9.5*248)/7   <- as written in H3  (pattern 3 of 11 in this row)  fmt 0
        values: H=336.5714286
    I  =(2.7*248)/7   <- as written in I3  (pattern 4 of 11 in this row)  fmt 0
        values: I=95.65714286
    J  =(11.1*248)/7   <- as written in J3  (pattern 5 of 11 in this row)  fmt 0
        values: J=393.2571429
    K  =(1.9*248)/7   <- as written in K3  (pattern 6 of 11 in this row)  fmt 0
        values: K=67.31428571
    L  =(9.9*248)/7   <- as written in L3  (pattern 7 of 11 in this row)  fmt 0
        values: L=350.7428571
    M  =(7.1*248)/7   <- as written in M3  (pattern 8 of 11 in this row)  fmt 0
        values: M=251.5428571
    N  =(10.9*248)/7   <- as written in N3  (pattern 9 of 11 in this row)  fmt 0
        values: N=386.1714286
    O  =(5.8*248)/7   <- as written in O3  (pattern 10 of 11 in this row)  fmt 0
        values: O=205.4857143
    P  =(6.1*248)/7   <- as written in P3  (pattern 11 of 11 in this row)  fmt 0
        values: P=216.1142857
[4] A="Expected reduction in SSB consumption (%)" | C="Calculation" | D="See reach tab" | E="% reduction"
    F  =AVERAGE(G4:P4)   <- as written in F4  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=-0.1080873238
    G:P  =Reach!G20   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=-0.1025757889, H=-0.09913107953, I=-0.1266887542, J=-0.09683460665, K=-0.1335781728, L=-0.1071687346, M=-0.100279316, N=-0.08420400578, O=-0.1094652075, P=-0.1209475719
[5] A="Expected reduction in SSB consumption (g)" | C="Calculation" | E="g/day/person"
    F  =AVERAGE(G5:P5)   <- as written in F5  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: F=30.48397597
    G:P  =ABS(G3*G4)   <- as written in G5  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: G=68.32133686, H=33.36468905, I=12.11868425, J=38.08090074, K=8.99171929, L=37.58866818, M=25.22454565, N=32.5171812, O=22.49353636, P=26.13849812
[6] A="Expected SSB consumption (g/day/person)" | C="Calculation" | E="g/day/person"
    F  =AVERAGE(G6:P6)   <- as written in F6  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=266.4074526
    G:P  =G3-G5   <- as written in G6  (pattern 2 of 2 in this row)  fmt 0
        values: G=597.735806, H=303.2067395, I=83.5384586, J=355.1762421, K=58.32256642, L=313.154189, M=226.3183115, N=353.6542474, O=182.9921779, P=189.9757876
[8] A="Ischemic heart disease"
[9] A="Mean relative risk of ischemic heart disease at current SSB consumption" | B="Using data from IHME's burden of proof risk curve" | C="Data input" | D="http://ihmeuw.org/7bxx" | E="RR"
    F  =AVERAGE(G9:P9)   <- as written in F9  fmt #,##0.000
        values: F=1.043010633
    G:P  entered values: G=1.118391716, H=1.046264194, I=1.011199723, J=1.056500405, K=1.007676336, L=1.048844412, M=1.032840721, N=1.055071516, O=1.025851209, P=1.027466093  fmt #,##0.000
[10] A="Mean relative risk of ischemic heart disease at expected SSB consumption" | B="Using data from IHME's burden of proof risk curve" | C="Data input" | D="http://ihmeuw.org/7bxx" | E="RR"
    F  =AVERAGE(G10:P10)   <- as written in F10  fmt #,##0.000
        values: F=1.037624449
    G:P  entered values: G=1.102969434, H=1.040723752, I=1.009747355, J=1.049408096, K=1.006533011, L=1.04236066, M=1.028867165, N=1.049219763, O=1.022759344, P=1.023655912  fmt #,##0.000
[11] A="Total DALYs due to ischemic heart disease" | B="GBD 2023" | C="Data input" | D="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2023-permalink/49a377844822eaa9fc880465411c6ae5" | E="DALYs"
    F  =AVERAGE(G11:P11)   <- as written in F11  fmt #,##0.00
        values: F=729602.818
    G:P  entered values: G=142924.03, H=373146.52, I=2661178.06, J=50787.65, K=2207253.17, L=90397.74, M=190071.49, N=67984.68, O=1434257.51, P=78027.33  fmt #,##0.00
[12] A="DALYs averted due to reduced SSB consumption" | C="Calculation" | E="DALYs"
    F  =AVERAGE(G12:P12)   <- as written in F12  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=1689.364531
    G:P  =G11*(1-G10/G9)   <- as written in G12  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=1970.878954, H=1975.97955, I=3822.20225, J=340.9385415, K=2504.383243, L=558.821233, M=731.2450934, N=377.0640654, O=4322.781469, P=289.3509112
[14] A="Type 2 diabetes"
[15] A="Mean relative risk of Type 2 diabetes at current SSB consumption" | B="Using data from IHME's burden of proof risk curve" | C="Data input" | D="http://ihmeuw.org/7by1" | E="RR"
    F  =AVERAGE(G15:P15)   <- as written in F15  fmt #,##0.000
        values: F=1.125276819
    G:P  entered values: G=1.211000856, H=1.14482933, I=1.056588751, J=1.157413606, K=1.040924128, L=1.148288542, M=1.122143334, N=1.15582136, O=1.105815444, P=1.109942834  fmt #,##0.000
[16] A="Mean relative risk of Type 2 diabetes at expected SSB consumption" | B="Using data from IHME's burden of proof risk curve" | C="Data input" | D="http://ihmeuw.org/7by1" | E="RR"
    F  =AVERAGE(G16:P16)   <- as written in F16  fmt #,##0.000
        values: F=1.116766283
    G:P  entered values: G=1.197957428, H=1.136544671, I=1.050342631, J=1.149015283, K=1.035452667, L=1.139127838, M=1.113344984, N=1.148773569, O=1.097267338, P=1.099836417  fmt #,##0.000
[17] A="Total DALYs due to Type 2 diabetes" | B="GBD 2023" | C="Data input" | D="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2023-permalink/bca36d6553352f933f03c1a62b170c87" | E="DALYs"
    F  =AVERAGE(G17:P17)   <- as written in F17  fmt #,##0.00
        values: F=339004.538
    G:P  entered values: G=124510.19, H=126568.19, I=821970.37, J=72793.68, K=1372511.66, L=81218.81, M=148523.06, N=30229.14, O=539241.66, P=72478.62  fmt #,##0.00
[18] A="DALYs averted due to reduced SSB consumption" | C="Calculation" | E="DALYs"
    F  =AVERAGE(G18:P18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=2168.388777
    G:P  =G17*(1-G16/G15)   <- as written in G18  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=1341.072296, H=915.9219343, I=4859.152213, J=528.1991104, K=7214.400952, L=647.9394773, M=1164.519563, N=184.326634, O=4168.412455, P=659.9431384
[20] A="Timing of effect"
[21] A="Number of years that impact spread over [Suggest: 1-40; Min: 1]" [note] | B="Default of 30 years" | C="Subjective estimation" | E="Years"
    F  entered values: F=30
[22] A="Delay on impact starting from intervention date for Ischemic heart disease" | B="Based on CEARCH's analysis, it would take 2.5-3 years for the tax to get instituted. We expect the results for obesity, CVDs, and oral caries to start showing up immediately (year 4 onwards), and for diabetes 3 years after (so year 7 onwards)" | C="Data input" | D="Section 4.7, CEARCH's report on diabetes"
    F  entered values: F=4
[23] A="Delay on impact starting from intervention date for Type 2 Diabetes" | B="Based on CEARCH's analysis, it would take 2.5-3 years for the tax to get instituted. We expect the results for obesity, CVDs, and oral caries to start showing up immediately (year 4 onwards), and for diabetes 3 years after (so year 7 onwards)" | C="Data input" | D="Section 4.7, CEARCH's report on diabetes"
    F  entered values: F=7
[24] C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted) through Ischemic heart disease, per Country"   <- as written in A24  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G24:P24)   <- as written in F24  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=41352.48364
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$21,-G12)*((1-'Assumptions & Guidance'!$B$10)^F22)   <- as written in G24  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=45891.58499, H=48679.69983, I=94162.74484, J=8399.270052, K=61697.31084, L=13766.96934, M=18014.75711, N=9289.248726, O=106494.8796, P=7128.371091
    B,D  EMPTY (no value, no formula)
[25] C="Calculation" | E="DALYs"
    A  ="Value of impact in year of intervention (discounted) through Diabetes, per Country"   <- as written in A25  (pattern 1 of 3 in this row)
        values: A=Value of impact in year of intervention …
    F  =AVERAGE(G25:P25)   <- as written in F25  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=53109.35207
    G:P  =FV(-'Assumptions & Guidance'!$B$10, $F$21,-G18)*((1-'Assumptions & Guidance'!$B$10)^F23)   <- as written in G25  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=29933.39946, H=22564.406, I=119708.7647, J=13012.57097, K=177732.0381, L=15962.46239, M=28688.79021, N=4541.021294, O=102691.8862, P=16258.18135
    B,D  EMPTY (no value, no formula)
[26] B="If impact is spread across many years -> =FV(-discount rate, number of years that impact spread over, -impact per year) To add delay -> Above * (1-discount rate)^delay on impact starting from intervention date and/or delay in reaching scale" | C="Calculation" | E="DALYs"
    A  ="Total value of impact in year of intervention (discounted), per Country"   <- as written in A26  (pattern 1 of 3 in this row)
        values: A=Total value of impact in year of interve…
    F  =AVERAGE(G26:P26)   <- as written in F26  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=94461.83571
    G:P  =SUM(G24:G25)   <- as written in G26  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=75824.98446, H=71244.10583, I=213871.5096, J=21411.84102, K=239429.349, L=29729.43173, M=46703.54731, N=13830.27002, O=209186.7658, P=23386.55244
    D  EMPTY (no value, no formula)
[28] A="Costs/Disbenefits to beneficiaries"
[29] B="Using CEARCH's assumption that substitution could offset benefits by 30%" | C="Data input" | E="%"
    A  ="Health disbenefits per year (%)"   <- as written in A29
        values: A=Health disbenefits per year (%)
    F  entered values: F=0.3  fmt 0%
[30] C="Calculation" | E="DALYs"
    A  ="Health disbenefits per year (DALYs)"   <- as written in A30  (pattern 1 of 3 in this row)
        values: A=Health disbenefits per year (DALYs)
    F  =AVERAGE(G30:P30)   <- as written in F30  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=28338.55071
    G:P  =G26*$F$29   <- as written in G30  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: G=22747.49534, H=21373.23175, I=64161.45288, J=6423.552307, K=71828.80469, L=8918.829518, M=14011.06419, N=4149.081006, O=62756.02973, P=7015.965733
    B,D  EMPTY (no value, no formula)
[31] A="Cost per beneficiary per year [Optional, delete if a DALY/$ CEA]" [note] | B="Assume 0 for now but there will be increased costs for people who continue to consume the same level of SSBs" | C="Subjective estimation"
    F  entered values: F=0
[33] A="Total impact"
[34] A="Total net DALYs" | B="= Sum off all Benefits - Disbenefits" | C="Calculation"
    E  ='Assumptions & Guidance'!B7   <- as written in E34  (pattern 1 of 3 in this row)
        values: E=DALY
    F  =AVERAGE(G34:P34)   <- as written in F34  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=66123.285
    G:P  =G26-G30   <- as written in G34  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=53077.48912, H=49870.87408, I=149710.0567, J=14988.28872, K=167600.5443, L=20810.60221, M=32692.48312, N=9681.189014, O=146430.736, P=16370.58671
```
