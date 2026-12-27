# Spending opportunities

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="From GiveWell's room for more funding analysis for Deworm the World [2019]:" | E="https://docs.google.com/spreadsheets/d/1iBilfyOvTpGlh3WX8a-0y0X9Fgzk5czXo0vawYr2k2k/edit#gid=750535934"
[2] A="Label" | B="Country" | C="Description" | D="Year" | E="Country-year tag" | F="Priority level" | G="Line item cost" | H="% of national state-level total" | I="Allocation of national costs" | J="% of total annual funding (excluding reserves)" | K="Allocation of global team support" | L="Total cost" | M="Estimated allocation of available / expected funding" | N="Funding gap" | O="In millions USD"
[3] A="Haryana" | B="India" | C="Prevalence survey" | Q="National costs"
    D,F  entered values: D=2020, F=1
    E  =B3&D3   <- as written in E3  (pattern 1 of 7 in this row)
        values: E=India2020
    G,K,M  entered values: G=90000, K=517.5097341, M=102202.7837  fmt "$"#,##0
    H  =G3/sumif(E$3:E$28,E3,G$3:G$28)   <- as written in H3  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.2222379987
    I  =iferror(index(R$4:R$9,match(E3,Q$4:Q$9,0))*H3,0)   <- as written in I3  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=11685.27397
    J  =G3/sumif(D$3:D$26,D3,G$3:G$26)   <- as written in J3  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.1017319492
    L  =G3+I3+K3   <- as written in L3  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=102202.7837
    N  =L3-M3   <- as written in N3  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N3/10^6   <- as written in O3  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[4] A="Haryana" | B="India" | C="Program extension" | Q="India2020"
    D,F  entered values: D=2022, F=2
    E  =B4&D4   <- as written in E4  (pattern 1 of 7 in this row)
        values: E=India2022
    G,K,M,R  entered values: G=93310.51177, K=17684.19129, M=97017.87317, R=52580  fmt "$"#,##0
    H  =G4/sumif(E$3:E$28,E4,G$3:G$28)   <- as written in H4  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.07868975353
    I  =iferror(index(R$4:R$9,match(E4,Q$4:Q$9,0))*H4,0)   <- as written in I4  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=118053.1617
    J  =G4/sumif(D$3:D$26,D4,G$3:G$26)   <- as written in J4  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.01237574864
    L  =G4+I4+K4   <- as written in L4  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=229047.8648
    N  =L4-M4   <- as written in N4  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=132029.9916
    O  =N4/10^6   <- as written in O4  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0.1320299916
    P  EMPTY (no value, no formula)
[5] A="Rajasthan" | B="India" | C="Program extension" | Q="India2021"
    D,F  entered values: D=2020, F=1
    E  =B5&D5   <- as written in E5  (pattern 1 of 7 in this row)
        values: E=India2020
    G,K,M,R  entered values: G=136803.0001, K=786.6320466, M=155351.6381, R=352723.1004  fmt "$"#,##0
    H  =G5/sumif(E$3:E$28,E5,G$3:G$28)   <- as written in H5  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.3378091662
    I  =iferror(index(R$4:R$9,match(E5,Q$4:Q$9,0))*H5,0)   <- as written in I5  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=17762.00596
    J  =G5/sumif(D$3:D$26,D5,G$3:G$26)   <- as written in J5  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.1546359539
    L  =G5+I5+K5   <- as written in L5  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=155351.6381
    N  =L5-M5   <- as written in N5  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N5/10^6   <- as written in O5  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
    P  EMPTY (no value, no formula)
[6] A="Rajasthan" | B="India" | C="Program extension" | Q="India2022"
    D,F  entered values: D=2021, F=1
    E  =B6&D6   <- as written in E6  (pattern 1 of 7 in this row)
        values: E=India2021
    G,K,M,R  entered values: G=61004.64402, K=18910.00454, M=103672.5276, R=1500235.5  fmt "$"#,##0
    H  =G6/sumif(E$3:E$28,E6,G$3:G$28)   <- as written in H6  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.06735560852
    I  =iferror(index(R$4:R$9,match(E6,Q$4:Q$9,0))*H6,0)   <- as written in I6  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=23757.87906
    J  =G6/sumif(D$3:D$26,D6,G$3:G$26)   <- as written in J6  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.0274425906
    L  =G6+I6+K6   <- as written in L6  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=103672.5276
    N  =L6-M6   <- as written in N6  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N6/10^6   <- as written in O6  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
    P  EMPTY (no value, no formula)
[7] A="Rajasthan" | B="India" | C="Program extension" | Q="Nigeria2020"
    D,F  entered values: D=2022, F=2
    E  =B7&D7   <- as written in E7  (pattern 1 of 7 in this row)
        values: E=India2022
    G,K,M,R  entered values: G=61004.64402, K=11561.58909, M=63428.44664, R=328233.4683  fmt "$"#,##0
    H  =G7/sumif(E$3:E$28,E7,G$3:G$28)   <- as written in H7  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.0514458694
    I  =iferror(index(R$4:R$9,match(E7,Q$4:Q$9,0))*H7,0)   <- as written in I7  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=77180.9196
    J  =G7/sumif(D$3:D$26,D7,G$3:G$26)   <- as written in J7  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.008091029896
    L  =G7+I7+K7   <- as written in L7  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=149747.1527
    N  =L7-M7   <- as written in N7  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=86318.70607
    O  =N7/10^6   <- as written in O7  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0.08631870607
    P  EMPTY (no value, no formula)
[8] A="Karnataka" | B="India" | C="Prevalence survey" | Q="Nigeria2021"
    D,F  entered values: D=2020, F=1
    E  =B8&D8   <- as written in E8  (pattern 1 of 7 in this row)
        values: E=India2020
    G,K,M,R  entered values: G=130000, K=747.5140604, M=147626.2431, R=485794.9481  fmt "$"#,##0
    H  =G8/sumif(E$3:E$28,E8,G$3:G$28)   <- as written in H8  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.3210104426
    I  =iferror(index(R$4:R$9,match(E8,Q$4:Q$9,0))*H8,0)   <- as written in I8  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=16878.72907
    J  =G8/sumif(D$3:D$26,D8,G$3:G$26)   <- as written in J8  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.1469461488
    L  =G8+I8+K8   <- as written in L8  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=147626.2431
    N  =L8-M8   <- as written in N8  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N8/10^6   <- as written in O8  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
    P  EMPTY (no value, no formula)
[9] A="Karnataka" | B="India" | C="Program extension" | Q="Nigeria2022"
    D,F  entered values: D=2022, F=2
    E  =B9&D9   <- as written in E9  (pattern 1 of 7 in this row)
        values: E=India2022
    G,K,M,R  entered values: G=84016.29934, K=15922.75383, M=87354.38826, R=485794.9481  fmt "$"#,##0
    H  =G9/sumif(E$3:E$28,E9,G$3:G$28)   <- as written in H9  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.07085184469
    I  =iferror(index(R$4:R$9,match(E9,Q$4:Q$9,0))*H9,0)   <- as written in I9  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=106294.4526
    J  =G9/sumif(D$3:D$26,D9,G$3:G$26)   <- as written in J9  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.01114305969
    L  =G9+I9+K9   <- as written in L9  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=206233.5058
    N  =L9-M9   <- as written in N9  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=118879.1176
    O  =N9/10^6   <- as written in O9  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0.1188791176
    P  EMPTY (no value, no formula)
[10] A="Madhya Pradesh" | B="India" | C="Prevalence survey"
    D,F  entered values: D=2020, F=1
    E  =B10&D10   <- as written in E10  (pattern 1 of 7 in this row)
        values: E=India2020
    G,K,M  entered values: G=48168.2493, K=276.9726432, M=54699.21294  fmt "$"#,##0
    H  =G10/sumif(E$3:E$28,E10,G$3:G$28)   <- as written in H10  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.1189423925
    I  =iferror(index(R$4:R$9,match(E10,Q$4:Q$9,0))*H10,0)   <- as written in I10  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=6253.990998
    J  =G10/sumif(D$3:D$26,D10,G$3:G$26)   <- as written in J10  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.05444722101
    L  =G10+I10+K10   <- as written in L10  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=54699.21294
    N  =L10-M10   <- as written in N10  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N10/10^6   <- as written in O10  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[11] A="Madhya Pradesh" | B="India" | C="Program extension" | Q="Global team costs"
    D,F  entered values: D=2021, F=1
    E  =B11&D11   <- as written in E11  (pattern 1 of 7 in this row)
        values: E=India2021
    G,K,M  entered values: G=131631, K=40802.51345, M=223696.3874  fmt "$"#,##0
    H  =G11/sumif(E$3:E$28,E11,G$3:G$28)   <- as written in H11  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.1453346093
    I  =iferror(index(R$4:R$9,match(E11,Q$4:Q$9,0))*H11,0)   <- as written in I11  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=51262.87399
    J  =G11/sumif(D$3:D$26,D11,G$3:G$26)   <- as written in J11  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.05921345336
    L  =G11+I11+K11   <- as written in L11  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=223696.3874
    N  =L11-M11   <- as written in N11  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N11/10^6   <- as written in O11  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[12] A="Madhya Pradesh" | B="India" | C="General program"
    D,F,Q  entered values: D=2022, F=2, Q=2020
    E  =B12&D12   <- as written in E12  (pattern 1 of 7 in this row)
        values: E=India2022
    G,K,M,R  entered values: G=131631, K=24946.68328, M=136860.8897, R=5086.993203  fmt "$"#,##0
    H  =G12/sumif(E$3:E$28,E12,G$3:G$28)   <- as written in H12  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.1110058315
    I  =iferror(index(R$4:R$9,match(E12,Q$4:Q$9,0))*H12,0)   <- as written in I12  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=166534.8891
    J  =G12/sumif(D$3:D$26,D12,G$3:G$26)   <- as written in J12  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.01745818492
    L  =G12+I12+K12   <- as written in L12  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=323112.5724
    N  =L12-M12   <- as written in N12  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=186251.6827
    O  =N12/10^6   <- as written in O12  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0.1862516827
    P  EMPTY (no value, no formula)
[13] A="Uttarakhand" | B="India" | C="Prevalence survey"
    D,F,Q  entered values: D=2021, F=1, Q=2021
    E  =B13&D13   <- as written in E13  (pattern 1 of 7 in this row)
        values: E=India2021
    G,K,M,R  entered values: G=60000, K=18598.58853, M=101965.2152, R=689075.0519  fmt "$"#,##0
    H  =G13/sumif(E$3:E$28,E13,G$3:G$28)   <- as written in H13  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.06624637478
    I  =iferror(index(R$4:R$9,match(E13,Q$4:Q$9,0))*H13,0)   <- as written in I13  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=23366.6267
    J  =G13/sumif(D$3:D$26,D13,G$3:G$26)   <- as written in J13  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.02699065723
    L  =G13+I13+K13   <- as written in L13  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=101965.2152
    N  =L13-M13   <- as written in N13  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N13/10^6   <- as written in O13  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
    P  EMPTY (no value, no formula)
[14] A="Uttarakhand" | B="India" | C="Program extension"
    D,F,Q  entered values: D=2022, F=2, Q=2022
    E  =B14&D14   <- as written in E14  (pattern 1 of 7 in this row)
        values: E=India2022
    G,K,M,R  entered values: G=70519.11234, K=13364.7694, M=73320.93852, R=1428939.113  fmt "$"#,##0
    H  =G14/sumif(E$3:E$28,E14,G$3:G$28)   <- as written in H14  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.05946952239
    I  =iferror(index(R$4:R$9,match(E14,Q$4:Q$9,0))*H14,0)   <- as written in I14  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=89218.28866
    J  =G14/sumif(D$3:D$26,D14,G$3:G$26)   <- as written in J14  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.009352931328
    L  =G14+I14+K14   <- as written in L14  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=173102.1704
    N  =L14-M14   <- as written in N14  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=99781.23188
    O  =N14/10^6   <- as written in O14  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0.09978123188
    P  EMPTY (no value, no formula)
[15] A="CIFF and Dubai Cares supported states/national level activities" | B="India" | C="Fill gaps due to restrictions in what funding can cover"
    D,F  entered values: D=2021, F=1
    E  =B15&D15   <- as written in E15  (pattern 1 of 7 in this row)
        values: E=India2021
    G,K,M  entered values: G=653074.294, K=202437.6679, M=1109847.683  fmt "$"#,##0
    H  =G15/sumif(E$3:E$28,E15,G$3:G$28)   <- as written in H15  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.7210634074
    I  =iferror(index(R$4:R$9,match(E15,Q$4:Q$9,0))*H15,0)   <- as written in I15  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=254335.7206
    J  =G15/sumif(D$3:D$26,D15,G$3:G$26)   <- as written in J15  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.2937817403
    L  =G15+I15+K15   <- as written in L15  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=1109847.683
    N  =L15-M15   <- as written in N15  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N15/10^6   <- as written in O15  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[16] A="CIFF and Dubai Cares supported states/national level activities" | B="India" | C="Fill gaps due to restrictions in what funding can cover"
    D,F  entered values: D=2022, F=2
    E  =B16&D16   <- as written in E16  (pattern 1 of 7 in this row)
        values: E=India2022
    G,K,M  entered values: G=745321, K=141253.1009, M=774933.6798  fmt "$"#,##0
    H  =G16/sumif(E$3:E$28,E16,G$3:G$28)   <- as written in H16  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.6285371785
    I  =iferror(index(R$4:R$9,match(E16,Q$4:Q$9,0))*H16,0)   <- as written in I16  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=942953.7882
    J  =G16/sumif(D$3:D$26,D16,G$3:G$26)   <- as written in J16  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.09885172826
    L  =G16+I16+K16   <- as written in L16  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=1829527.889
    N  =L16-M16   <- as written in N16  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=1054594.209
    O  =N16/10^6   <- as written in O16  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=1.054594209
[17] A="National School-Based Deworming" | B="Kenya" | C="Program extension"
    D,F  entered values: D=2022, F=1
    E  =B17&D17   <- as written in E17  (pattern 1 of 7 in this row)
        values: E=Kenya2022
    G,K,M  entered values: G=2319127.682, K=439520.6583, M=2758648.34  fmt "$"#,##0
    H  =G17/sumif(E$3:E$28,E17,G$3:G$28)   <- as written in H17  (pattern 2 of 7 in this row)  fmt 0%
        values: H=1
    I  =iferror(index(R$4:R$9,match(E17,Q$4:Q$9,0))*H17,0)   <- as written in I17  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=0
    J  =G17/sumif(D$3:D$26,D17,G$3:G$26)   <- as written in J17  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.3075852947
    L  =G17+I17+K17   <- as written in L17  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=2758648.34
    N  =L17-M17   <- as written in N17  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N17/10^6   <- as written in O17  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[18] A="Ogun state" | B="Nigeria" | C="Program extension"
    D,F  entered values: D=2022, F=1
    E  =B18&D18   <- as written in E18  (pattern 1 of 7 in this row)
        values: E=Nigeria2022
    G,K,M  entered values: G=523677.2821, K=99247.22366, M=723707.4905  fmt "$"#,##0
    H  =G18/sumif(E$3:E$28,E18,G$3:G$28)   <- as written in H18  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.2074599276
    I  =iferror(index(R$4:R$9,match(E18,Q$4:Q$9,0))*H18,0)   <- as written in I18  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=100782.9847
    J  =G18/sumif(D$3:D$26,D18,G$3:G$26)   <- as written in J18  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.06945518024
    L  =G18+I18+K18   <- as written in L18  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=723707.4905
    N  =L18-M18   <- as written in N18  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N18/10^6   <- as written in O18  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[19] A="Oyo state" | B="Nigeria" | C="Program extension"
    D,F  entered values: D=2021, F=1
    E  =B19&D19   <- as written in E19  (pattern 1 of 7 in this row)
        values: E=Nigeria2021
    G,K,M  entered values: G=572297.6042, K=177398.7943, M=960751.7305  fmt "$"#,##0
    H  =G19/sumif(E$3:E$28,E19,G$3:G$28)   <- as written in H19  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.4344535341
    I  =iferror(index(R$4:R$9,match(E19,Q$4:Q$9,0))*H19,0)   <- as written in I19  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=211055.332
    J  =G19/sumif(D$3:D$26,D19,G$3:G$26)   <- as written in J19  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.2574448078
    L  =G19+I19+K19   <- as written in L19  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=960751.7305
    N  =L19-M19   <- as written in N19  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N19/10^6   <- as written in O19  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[20] A="Oyo state" | B="Nigeria" | C="Program extension"
    D,F  entered values: D=2022, F=1
    E  =B20&D20   <- as written in E20  (pattern 1 of 7 in this row)
        values: E=Nigeria2022
    G,K,M  entered values: G=780072.5164, K=147839.202, M=1078038.599  fmt "$"#,##0
    H  =G20/sumif(E$3:E$28,E20,G$3:G$28)   <- as written in H20  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.309033432
    I  =iferror(index(R$4:R$9,match(E20,Q$4:Q$9,0))*H20,0)   <- as written in I20  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=150126.8801
    J  =G20/sumif(D$3:D$26,D20,G$3:G$26)   <- as written in J20  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.1034608127
    L  =G20+I20+K20   <- as written in L20  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=1078038.599
    N  =L20-M20   <- as written in N20  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N20/10^6   <- as written in O20  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[21] A="Rivers state" | B="Nigeria" | C="Program extension"
    D,F  entered values: D=2021, F=1
    E  =B21&D21   <- as written in E21  (pattern 1 of 7 in this row)
        values: E=Nigeria2021
    G,K,M  entered values: G=251047.0789, K=77818.68873, M=421448.4104  fmt "$"#,##0
    H  =G21/sumif(E$3:E$28,E21,G$3:G$28)   <- as written in H21  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.1905796737
    I  =iferror(index(R$4:R$9,match(E21,Q$4:Q$9,0))*H21,0)   <- as written in I21  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=92582.64269
    J  =G21/sumif(D$3:D$26,D21,G$3:G$26)   <- as written in J21  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.1129320943
    L  =G21+I21+K21   <- as written in L21  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=421448.4104
    N  =L21-M21   <- as written in N21  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N21/10^6   <- as written in O21  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[22] A="Rivers state" | B="Nigeria" | C="Program extension"
    D,F  entered values: D=2022, F=1
    E  =B22&D22   <- as written in E22  (pattern 1 of 7 in this row)
        values: E=Nigeria2022
    G,K,M  entered values: G=665280.8581, K=126083.9077, M=919399.7081  fmt "$"#,##0
    H  =G22/sumif(E$3:E$28,E22,G$3:G$28)   <- as written in H22  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.2635575828
    I  =iferror(index(R$4:R$9,match(E22,Q$4:Q$9,0))*H22,0)   <- as written in I22  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=128034.9422
    J  =G22/sumif(D$3:D$26,D22,G$3:G$26)   <- as written in J22  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.08823602529
    L  =G22+I22+K22   <- as written in L22  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=919399.7081
    N  =L22-M22   <- as written in N22  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N22/10^6   <- as written in O22  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[23] A="Lagos state (expansion)" | B="Nigeria" | C="New program"
    D,F  entered values: D=2020, F=1
    E  =B23&D23   <- as written in E23  (pattern 1 of 7 in this row)
        values: E=Nigeria2020
    G,K,M  entered values: G=479706.58, K=2758.364718, M=810698.413  fmt "$"#,##0
    H  =G23/sumif(E$3:E$28,E23,G$3:G$28)   <- as written in H23  (pattern 2 of 7 in this row)  fmt 0%
        values: H=1
    I  =iferror(index(R$4:R$9,match(E23,Q$4:Q$9,0))*H23,0)   <- as written in I23  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=328233.4683
    J  =G23/sumif(D$3:D$26,D23,G$3:G$26)   <- as written in J23  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.542238727
    L  =G23+I23+K23   <- as written in L23  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=810698.413
    N  =L23-M23   <- as written in N23  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N23/10^6   <- as written in O23  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[24] A="Lagos state (expansion)" | B="Nigeria" | C="New program"
    D,F  entered values: D=2021, F=1
    E  =B24&D24   <- as written in E24  (pattern 1 of 7 in this row)
        values: E=Nigeria2021
    G,K,M  entered values: G=493936.8195, K=153108.7944, M=829202.5873  fmt "$"#,##0
    H  =G24/sumif(E$3:E$28,E24,G$3:G$28)   <- as written in H24  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.3749667922
    I  =iferror(index(R$4:R$9,match(E24,Q$4:Q$9,0))*H24,0)   <- as written in I24  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=182156.9734
    J  =G24/sumif(D$3:D$26,D24,G$3:G$26)   <- as written in J24  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.2221946565
    L  =G24+I24+K24   <- as written in L24  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=829202.5873
    N  =L24-M24   <- as written in N24  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=0
    O  =N24/10^6   <- as written in O24  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[25] A="Lagos state (expansion)" | B="Nigeria" | C="New program"
    D,F  entered values: D=2022, F=1
    E  =B25&D25   <- as written in E25  (pattern 1 of 7 in this row)
        values: E=Nigeria2022
    G,K,M  entered values: G=555202.7616, K=105221.9268, M=767274.8294  fmt "$"#,##0
    H  =G25/sumif(E$3:E$28,E25,G$3:G$28)   <- as written in H25  (pattern 2 of 7 in this row)  fmt 0%
        values: H=0.2199490576
    I  =iferror(index(R$4:R$9,match(E25,Q$4:Q$9,0))*H25,0)   <- as written in I25  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=106850.141
    J  =G25/sumif(D$3:D$26,D25,G$3:G$26)   <- as written in J25  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.07363639629
    L  =G25+I25+K25   <- as written in L25  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=767274.8294
    N  =L25-M25   <- as written in N25  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=-1.164153218e-10
    O  =N25/10^6   <- as written in O25  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=0
[26] A="Program implementation" | B="Pakistan" | C="Program extension"
    D,F  entered values: D=2022, F=3
    E  =B26&D26   <- as written in E26  (pattern 1 of 7 in this row)
        values: E=Pakistan2022
    G,K,M  entered values: G=1510623.578, K=286293.107, M=0  fmt "$"#,##0
    H  =G26/sumif(E$3:E$28,E26,G$3:G$28)   <- as written in H26  (pattern 2 of 7 in this row)  fmt 0%
        values: H=1
    I  =iferror(index(R$4:R$9,match(E26,Q$4:Q$9,0))*H26,0)   <- as written in I26  (pattern 3 of 7 in this row)  fmt "$"#,##0
        values: I=0
    J  =G26/sumif(D$3:D$26,D26,G$3:G$26)   <- as written in J26  (pattern 4 of 7 in this row)  fmt 0%
        values: J=0.200353608
    L  =G26+I26+K26   <- as written in L26  (pattern 5 of 7 in this row)  fmt "$"#,##0
        values: L=1796916.685
    N  =L26-M26   <- as written in N26  (pattern 6 of 7 in this row)  fmt "$"#,##0
        values: N=1796916.685
    O  =N26/10^6   <- as written in O26  (pattern 7 of 7 in this row)  fmt "$"#,##0.00
        values: O=1.796916685
[27] A="DtW general reserves (75% by 2020)" | B="N/A" | C="Reserves"
    D,F  entered values: D=2020, F=3
    E  =B27&D27   <- as written in E27  (pattern 1 of 6 in this row)
        values: E=N/A2020
    G,K,M  entered values: G=2195000.107, K=0, M=0  fmt "$"#,##0
    H  =G27/sumif(E$3:E$28,E27,G$3:G$28)   <- as written in H27  (pattern 2 of 6 in this row)  fmt 0%
        values: H=1
    I  =iferror(index(R$4:R$9,match(E27,Q$4:Q$9,0))*H27,0)   <- as written in I27  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: I=0
    J  entered values: J=0  fmt 0%
    L  =G27+I27+K27   <- as written in L27  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: L=2195000.107
    N  =L27-M27   <- as written in N27  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: N=2195000.107
    O  =N27/10^6   <- as written in O27  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: O=2.195000107
[28] A="DtW general reserves (100% by 2021)" | B="N/A" | C="Reserves"
    D,F  entered values: D=2021, F=3
    E  =B28&D28   <- as written in E28  (pattern 1 of 6 in this row)
        values: E=N/A2021
    G,K,M  entered values: G=4500000, K=0, M=0  fmt "$"#,##0
    H  =G28/sumif(E$3:E$28,E28,G$3:G$28)   <- as written in H28  (pattern 2 of 6 in this row)  fmt 0%
        values: H=1
    I  =iferror(index(R$4:R$9,match(E28,Q$4:Q$9,0))*H28,0)   <- as written in I28  (pattern 3 of 6 in this row)  fmt "$"#,##0
        values: I=0
    J  entered values: J=0  fmt 0%
    L  =G28+I28+K28   <- as written in L28  (pattern 4 of 6 in this row)  fmt "$"#,##0
        values: L=4500000
    N  =L28-M28   <- as written in N28  (pattern 5 of 6 in this row)  fmt "$"#,##0
        values: N=4500000
    O  =N28/10^6   <- as written in O28  (pattern 6 of 6 in this row)  fmt "$"#,##0.00
        values: O=4.5
[29] A="Totals" | D="All" | F="All"
    L  =sum(L3:L28)   <- as written in L29  fmt "$"#,##0
        values: L=22670919.75
[30]
    D  entered values: D=2020
    L  =sumif(D$3:D$28,D30,L$3:L$28)   <- as written in L30  fmt "$"#,##0
        values: L=3465578.398
[31]
    D  entered values: D=2021
    L  =sumif(D$3:D$28,D31,L$3:L$28)   <- as written in L31  fmt "$"#,##0
        values: L=8250584.541
[32]
    D  entered values: D=2022
    L  =sumif(D$3:D$28,D32,L$3:L$28)   <- as written in L32  fmt "$"#,##0
        values: L=10954756.81
[33] D="All"
    F  entered values: F=1
    L  =sumif(F$3:F$28,F33,L$3:L$28)   <- as written in L33  fmt "$"#,##0
        values: L=11268231.8
[34] D="All"
    F  entered values: F=2
    L  =sumif(F$3:F$28,F34,L$3:L$28)   <- as written in L34  fmt "$"#,##0
        values: L=2910771.155
[35] D="All"
    F  entered values: F=3
    L  =sumif(F$3:F$28,F35,L$3:L$28)   <- as written in L35  fmt "$"#,##0
        values: L=8491916.792
[36]
    D,F  entered values: D=2020, F=1
    L  =sumifs(L$3:L$28,D$3:D$28,D36,F$3:F$28,F36)   <- as written in L36  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: L=1270578.291
    M  entered values: M=1270578.291  fmt "$"#,##0
    P  =D36&F36   <- as written in P36  (pattern 2 of 2 in this row)
        values: P=20201
    E,G:K,N:O  EMPTY (no value, no formula)
[37]
    D,F  entered values: D=2021, F=1
    L  =sumifs(L$3:L$28,D$3:D$28,D37,F$3:F$28,F37)   <- as written in L37  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: L=3750584.541
    M  entered values: M=3750584.541  fmt "$"#,##0
    P  =D37&F37   <- as written in P37  (pattern 2 of 2 in this row)
        values: P=20211
    E,G:K,N:O  EMPTY (no value, no formula)
[38]
    D,F  entered values: D=2022, F=1
    L  =sumifs(L$3:L$28,D$3:D$28,D38,F$3:F$28,F38)   <- as written in L38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: L=6247068.967
    M  entered values: M=6247068.967  fmt "$"#,##0
    P  =D38&F38   <- as written in P38  (pattern 2 of 2 in this row)
        values: P=20221
    E,G:K,N:O  EMPTY (no value, no formula)
[39]
    D,F  entered values: D=2020, F=2
    L  =sumifs(L$3:L$28,D$3:D$28,D39,F$3:F$28,F39)   <- as written in L39  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: L=0
    M  entered values: M=0  fmt "$"#,##0
    P  =D39&F39   <- as written in P39  (pattern 2 of 2 in this row)
        values: P=20202
    E,G:K,N:O  EMPTY (no value, no formula)
[40]
    D,F  entered values: D=2021, F=2
    L  =sumifs(L$3:L$28,D$3:D$28,D40,F$3:F$28,F40)   <- as written in L40  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: L=0
    M  entered values: M=0  fmt "$"#,##0
    P  =D40&F40   <- as written in P40  (pattern 2 of 2 in this row)
        values: P=20212
    E,G:K,N:O  EMPTY (no value, no formula)
[41]
    D,F  entered values: D=2022, F=2
    L  =sumifs(L$3:L$28,D$3:D$28,D41,F$3:F$28,F41)   <- as written in L41  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: L=2910771.155
    M  entered values: M=1232916.216  fmt "$"#,##0
    P  =D41&F41   <- as written in P41  (pattern 2 of 2 in this row)
        values: P=20222
    E,G:K,N:O  EMPTY (no value, no formula)
```
