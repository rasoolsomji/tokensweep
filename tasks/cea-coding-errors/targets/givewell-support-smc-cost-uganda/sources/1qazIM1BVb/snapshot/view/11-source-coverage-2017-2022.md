# Source Coverage, 2017-2022

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Coverage" | C="Source for data in this sheet:" | E="GiveWell's summary of Malaria Consortium SMC Coverage Surveys, 2023, sheet "Results: Analysis (2015-2022)""
[3] A="2015-2017 average coverage"
[5] A="Received at least 1 cycle"
    B  =sumproduct({I11,I44,F73},{I16,I53,F62})/sum({I16,I53,F62})   <- as written in B5  fmt 0%
        values: B=0.9174114965
[6] A="Received at least 3 cycles"
    B  =sumproduct({I13,I46,F75},{I16,I53,F62})/sum({I16,I53,F62})   <- as written in B6  fmt 0%
        values: B=0.7165037604
[7] A="Received all 4 cycles"
    B  =sumproduct({I14,I47,F76},{I16,I53,F62})/sum({I16,I53,F62})   <- as written in B7  fmt 0%
        values: B=0.5567350213
[9] A="2015 ACCESS-SMC coverage survey results"
[10] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Overall"
[11] A="Received at least 1 cycle (either using proxy of having an SMC card or directly measured)"
    B:H  entered values: B=0.958, C=0.96, D=0.942, E=0.872, F=0.82, G=0.773, H=0.937  fmt 0%
    I  =SUMPRODUCT(B11:H11,$B$16:$H$16)/SUM($B$16:$H$16)   <- as written in I11  fmt 0%
        values: I=0.8694524839
[12] A="Received at least 2 cycles (interpolated, not using explicit data)"
    B:H  =AVERAGE(B11,B13)   <- as written in B12  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8985, C=0.7825, D=0.829, E=0.717, F=0.725, G=0.6935, H=0.89
    I  =SUMPRODUCT(B12:H12,$B$16:$H$16)/SUM($B$16:$H$16)   <- as written in I12  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7641292049
[13] A="Received at least 3 cycles"
    B:H  entered values: B=0.839, C=0.605, D=0.716, E=0.562, F=0.63, G=0.614, H=0.843  fmt 0%
    I  =SUMPRODUCT(B13:H13,$B$16:$H$16)/SUM($B$16:$H$16)   <- as written in I13  fmt 0%
        values: I=0.6588059259
[14] A="Received all 4 cycles"
    B:H  entered values: B=0.692, C=0.227, D=0.536, E=0.377, F=0.45, G=0.424, H=0.555  fmt 0%
    I  =SUMPRODUCT(B14:H14,$B$16:$H$16)/SUM($B$16:$H$16)   <- as written in I14  fmt 0%
        values: I=0.4627982845
[16] A="ACCESS-SMC's 2015 target population (subset of 3-59 month olds) for SMC"
    B:H  entered values: B=649693, C=275000, D=210047, E=809638, F=595901, G=792133, H=90925  fmt #,##0
    I  =SUM(B16:H16)   <- as written in I16  fmt #,##0
        values: I=3423337
[17] A="Children 6-7yrs old who received SMC at least once" | F="-"
    B:E,G:H  entered values: B=0.819, C=0.85, D=0.819, E=0.165, G=0.613, H=0.3  fmt 0%
[18] A="Person-months of coverage (3-59 month olds only)"
    B:I  =B16*SUMPRODUCT(B19:B23, $J19:$J23)   <- as written in B18  fmt #,##0
        values: B=2200835.038, C=707987.5, D=634972.081, E=2046764.864, F=1564240.125, G=1983897.099, H=293233.125, I=9431929.831
[19] A="received 0 cycles"
    B:I  =1-B11   <- as written in B19  fmt 0%
        values: B=0.042, C=0.04, D=0.058, E=0.128, F=0.18, G=0.227, H=0.063, I=0.1305475161
    J  entered values: J=0
[20] A="received 1 cycle"
    B:I  =B11-B12   <- as written in B20  fmt 0%
        values: B=0.0595, C=0.1775, D=0.113, E=0.155, F=0.095, G=0.0795, H=0.047, I=0.105323279
    J  entered values: J=1
[21] A="received 2 cycles"
    B:I  =B12-B13   <- as written in B21  fmt 0%
        values: B=0.0595, C=0.1775, D=0.113, E=0.155, F=0.095, G=0.0795, H=0.047, I=0.105323279
    J  entered values: J=2
[22] A="received 3 cycles"
    B:I  =B13-B14   <- as written in B22  fmt 0%
        values: B=0.147, C=0.378, D=0.18, E=0.185, F=0.18, G=0.19, H=0.288, I=0.1960076414
    J  entered values: J=3
[23] A="received 4 cycles"
    B:I  =B14   <- as written in B23  fmt 0%
        values: B=0.692, C=0.227, D=0.536, E=0.377, F=0.45, G=0.424, H=0.555, I=0.4627982845
    J  entered values: J=4
[25] A="Sources"
[26] A="Received X cycles" | B="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that around 84% of eligible children received at least 3 cycles of SMC, 69% received all 4 cycles with the remainder each receiving two cycles or less." Pg. 37, ACCESS-SMC multi-country cost analysis, August 2016" | C="ACCESS-SMC private coverage information. "However, coverage surveys conducted by LSHTM indicate that 82% of children received an SMC card (were reached), and around 60% of eligible children received at least 3 cycles and only 22.7% of the children (3 to 59 months) received the full four cycles, with the remainder each receiving three cycles or less." Pg. 41, ACCESS-SMC multi-country cost analysis,…" | D="ACCESS-SMC private coverage information" | E="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that the reach of the SMC Programme in Mali has been good, with 86% of children having received an SMC card and at least one cycle of SMC; around 56% of eligible children received at least 3 cycles of SMC, 38% received all 4 cycles. Coverage of the first cycle appears to be highest at around …" | F="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that fewer than 50% of the children received the full four cycles, with the remainder each receiving three cycles or less. This presumably shows that more children were reached than the coverage rate indicates but that many of them received less than the recommended four cycles...According to…" | G="See Pg. 1, ACCESS-SMC, Nigeria coverage summary report 2015." | H="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that the reach of the SMC Programme in the Gambia has been excellent, with around 95% of children having received an SMC card and at least one SMC cycle, over 84% of eligible children received at least 3 cycles of SMC and only 56% of the children received the full four cycles, with the remain…"
[27] A="ACCESS-SMC's 2015 target population" | B:H="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2016"
[29] A="2015 ACCESS-SMC administrative coverage estimates"
[30] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia"
[31] A="Administrative coverage (% who received 4 cycles of those targeted)"
    B:H  entered values: B=1.0473, C=0.9621, D=0.9583, E=0.8496, F=0.6997, G=0.9941, H=0.8491  fmt 0.00%
[32] A="Average number of children treated"
    B:H  entered values: B=680433, C=265354, D=201283, E=687838, F=416973, G=787467, H=77208  fmt #,##0
[33] A="Population of children eligible for SMC, 2015" | C="-"
    B,D:H  entered values: B=2433851, D=426279, E=2982007, F=3840600, G=11198591, H=93835  fmt #,##0
[34] A="Population targeted as % of children eligible" | C="-"
    B,D:H  =B16/B33   <- as written in B34  fmt #%
        values: B=0.2669403345, D=0.4927453616, E=0.2715077463, F=0.1551583086, G=0.07073505944, H=0.9689881174
[36] A="2016 ACCESS-SMC coverage survey results"
[37] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Overall"
[38] A="Received 0 SMC cycles"
    B:E,G:H  entered values: B=0.007, C=0.105, D=0.033, E=0.086, G=0.104, H=0.194  fmt 0.0%
    F  =average(2.5%,11%,6.2%,13.4%)   <- as written in F38  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.08275
    I  =SUMPRODUCT(B38:H38,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I38  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.07319371552
    J  entered values: J=0
[39] A="Received 1 SMC cycle"
    B:E,G:H  entered values: B=0.007, C=0.227, D=0.032, E=0.05, G=0.188, H=0.061  fmt 0.0%
    F  =average(3%,4.9%,4.8%,10%)   <- as written in F39  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.05675
    I  =SUMPRODUCT(B39:H39,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I39  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.09143363434
    J  entered values: J=1
[40] A="Received 2 SMC cycles"
    B:E,G:H  entered values: B=0.023, C=0.282, D=0.11, E=0.096, G=0.207, H=0.104  fmt 0.0%
    F  =average(11.3%,12.9%,14.3%,21%)   <- as written in F40  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.14875
    I  =SUMPRODUCT(B40:H40,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I40  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1343555105
    J  entered values: J=2
[41] A="Received 3 SMC cycles"
    B:E,G:H  entered values: B=0.051, C=0.233, D=0.095, E=0.199, G=0.203, H=0.208  fmt 0.0%
    F  =average(19%,24.2%,22.5%,25.1%)   <- as written in F41  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.227
    I  =SUMPRODUCT(B41:H41,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I41  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1699225232
    J  entered values: J=3
[42] A="Received 4 SMC cycles"
    B:E,G:H  entered values: B=0.912, C=0.152, D=0.73, E=0.569, G=0.298, H=0.433  fmt 0.0%
    F  =average(64.2%,47%,52.1%,30.5%)   <- as written in F42  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.4845
    I  =SUMPRODUCT(B42:H42,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I42  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.5309695606
    J  entered values: J=4
[44] A="Received at least 1 cycle (either using proxy of having an SMC card or directly measured)"
    B:H  =SUM(B39:B42)   <- as written in B44  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.993, C=0.894, D=0.967, E=0.914, F=0.917, G=0.896, H=0.806
    I  =SUMPRODUCT(B44:H44,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.9266812286
[45] A="Received at least 2 cycles"
    B:H  =SUM(B40:B42)   <- as written in B45  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.986, C=0.667, D=0.935, E=0.864, F=0.86025, G=0.708, H=0.745
    I  =SUMPRODUCT(B45:H45,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I45  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.8352475943
[46] A="Received at least 3 cycles"
    B:H  =SUM(B41:B42)   <- as written in B46  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.963, C=0.385, D=0.825, E=0.768, F=0.7115, G=0.501, H=0.641
    I  =SUMPRODUCT(B46:H46,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I46  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7008920838
[47] A="Received all 4 cycles"
    B:H  =B42   <- as written in B47  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.912, C=0.152, D=0.73, E=0.569, F=0.4845, G=0.298, H=0.433
    I  =SUMPRODUCT(B47:H47,$B$53:$H$53)/SUM($B$53:$H$53)   <- as written in I47  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: I=0.5309695606
[49] A="Children 6-7yrs old who received SMC at least once"
    B:E,H  entered values: B=0.81, C=0.57, D=0.79, E=0.53, H=0.15  fmt 0%
    F  =average(80%,26%,41%,25%)   <- as written in F49  fmt 0%
        values: F=0.43
    G  entered values: G=0.628  fmt 0.0%
[50] A="Card available" [note]
    B  =94.1%*71.4%   <- as written in B50  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.671874
    C  =73.2%*59.7%   <- as written in C50  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.437004
    D  =93.9%*42.6%   <- as written in D50  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.400014
    E  =77.9%*33.2%   <- as written in E50  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.258628
    F  =average(95.9%*71.1%,86.6%*44.1%,83%*37.1%,80.4%*23.4%)   <- as written in F50  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.38995525
    G  =62%*66.7%   <- as written in G50  (pattern 6 of 7 in this row)  fmt 0%
        values: G=0.41354
    H  =75.1%*66.1%   <- as written in H50  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.496411
[51] A="Slept under a bednet last night"
    B:E,G:H  entered values: B=0.968, C=0.971, D=0.835, E=0.967, G=0.341, H=0.613  fmt 0%
    F  =average(98.1%,92.7%,91.8%,91.4%)   <- as written in F51  fmt 0%
        values: F=0.935
[53] A="ACCESS-SMC's 2016 target population for SMC"
    B:H  entered values: B=1462033, C=591072, D=438124, E=1479395, F=1119970, G=1783883, H=90925  fmt #,##0
    I  =sum(B53:H53)   <- as written in I53  fmt #,##0
        values: I=6965402
[54] A="Person-months of coverage"
    B:H  =B53*SUMPRODUCT((B38:B42), $J38:$J42)   <- as written in B54  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5634675.182, C=1240069.056, D=1514594.668, E=4608315.425, F=3329950.803, G=4286670.849, H=238678.125
    I  =SUM(B54:H54)   <- as written in I54  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=20852954.11
[55] A="Sources"
[56] A="All data" | B="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Burkina_Faso.pdf" | C="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Chad.pdf" | D="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Guinea.pdf" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Mali.pdf" | F="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Niger.pdf" | G="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Nigeria.pdf" | H="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_The_Gambia.pdf"
[58] A="2017 ACCESS-SMC coverage survey results"
[60] A="2017 post-round survey"
[61] B="Burkina Faso" | C="Chad" | D="Guinea Bissau" | E="Nigeria" | F="Overall (weighted by target population where appropriate)"
[62] A="Target population for SMC"
    B  =importrange(B83,"'RECAP'!B3")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=1737814
    C  =importrange(C83,"'RECAP'!B4")   <- Google-only formula recovered from the export wrapper, as in C62; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=634405.892
    D  =importrange(E83,"'RECAP'!B6")   <- Google-only formula recovered from the export wrapper, as in D62; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=43784
    E  =importrange(D83,"'RECAP'!B5")   <- Google-only formula recovered from the export wrapper, as in E62; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=2107860.528
    F  =SUM(B62:E62)   <- as written in F62  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=4523864.42
[64] A="Received 0 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.003, C=0.037, E=0.114  fmt 0.0%
    F  =SUMPRODUCT({B64,C64,E64},{$B$62,$C$62,$E$62})/SUM({$B$62,$C$62,$E$62})   <- as written in F64  fmt 0.0%
        values: F=0.06003967228
    H  entered values: H=0
    G  EMPTY (no value, no formula)
[65] A="Received 1 SMC cycle" | D="No results"
    B:C,E  entered values: B=0.008, C=0.031, E=0.119  fmt 0.0%
    F  =SUMPRODUCT({B65,C65,E65},{$B$62,$C$62,$E$62})/SUM({$B$62,$C$62,$E$62})   <- as written in F65  fmt 0.0%
        values: F=0.0634820072
    H  entered values: H=1
    G  EMPTY (no value, no formula)
[66] A="Received 2 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.026, C=0.065, E=0.154  fmt 0.0%
    F  =SUMPRODUCT({B66,C66,E66},{$B$62,$C$62,$E$62})/SUM({$B$62,$C$62,$E$62})   <- as written in F66  fmt 0.0%
        values: F=0.09174613618
    H  entered values: H=2
    G  EMPTY (no value, no formula)
[67] A="Received 3 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.057, C=0.173, E=0.149  fmt 0.0%
    F  =SUMPRODUCT({B67,C67,E67},{$B$62,$C$62,$E$62})/SUM({$B$62,$C$62,$E$62})   <- as written in F67  fmt 0.0%
        values: F=0.1167119308
    H  entered values: H=3
    G  EMPTY (no value, no formula)
[68] A="Received 4 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.905, C=0.693, E=0.464  fmt 0.0%
    F  =SUMPRODUCT({B68,C68,E68},{$B$62,$C$62,$E$62})/SUM({$B$62,$C$62,$E$62})   <- as written in F68  fmt 0.0%
        values: F=0.6674907497
    H  entered values: H=4
    G  EMPTY (no value, no formula)
[69] A="Check sum to ~100%" | D="-"
    B:C,E:F  =if(abs(SUM(B64:B68)-100%)<0.5, "PASS", "FAIL")   <- as written in B69  fmt 0.0%
        values: B=PASS, C=PASS, E=PASS, F=PASS
[71] A="Person-months of coverage"
    B:C,E  =B62*SUMPRODUCT(B64:B68, $H64:$H68)   <- as written in B71  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6692321.714, C=2189969.139, E=5754459.242
    D  =D62*SUMPRODUCT(F64:F68, $H64:$H68)   <- as written in D71  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=143045.5273
    F  =SUM(B71:E71)   <- as written in F71  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=14779795.62
[73] A="Received at least 1 cycle (either using proxy of having an SMC card or directly measured)" | D="-"
    B:C,E:F  =SUM(B65:B68)   <- as written in B73  fmt 0.0%
        values: B=0.996, C=0.962, E=0.886, F=0.9394308239
[74] A="Received at least 2 cycles" | D="-"
    B:C,E:F  =SUM(B66:B68)   <- as written in B74  fmt 0.0%
        values: B=0.988, C=0.931, E=0.767, F=0.8759488167
[75] A="Received at least 3 cycles" | D="-"
    B:C,E:F  =SUM(B67:B68)   <- as written in B75  fmt 0.0%
        values: B=0.962, C=0.866, E=0.613, F=0.7842026805
[76] A="Received all 4 cycles" | D="-"
    B:C,E:F  =B68   <- as written in B76  fmt 0.0%
        values: B=0.905, C=0.693, E=0.464, F=0.6674907497
[78] A="Average % of children 6-7yrs old who received SMC per round" | D="-"
    B  =(0.065+0.073+0.089+0.081)/4   <- as written in B78  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.077
    C  =(0.58+0.568+0.565+0.53)/4   <- as written in C78  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.56075
    E  =(0.554+0.532+0.434+0.425)/4   <- as written in E78  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.48625
[79] A="Card available" | D="-"
    B:C,E  entered values: B=0.879, C=0.44, E=0.295  fmt 0.0%
[80] A="Slept under a bednet last night" | D="-"
    B:C,E  entered values: B=0.953, C=0.891, E=0.668  fmt 0.0%
[82] A="Sources"
[83] A="Target population for SMC" | B:E="https://docs.google.com/spreadsheets/d/1i80mUD4ojT1ggeO9uy95tvGHmcIooD5mIoEygfTjhPQ/edit?usp=sharing"
[84] A="SMC cycles" | B="Table 28, p32, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 32, p27, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | D="-" | E="Table 31, p37, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[85] A="Average % of children 6-7yrs old who received SMC per round" | B="Table 30, p33, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 34, p28, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | D="-" | E="Table 33, p37, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[86] A="Card available" | B="Table 31, p33, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 28, p25, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | D="-" | E="Table 34, p38, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[87] A="Slept under a bednet last night" | B="Table 33, p34, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 37, p30, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | D="-" | E="Table 36, p38, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[89] A="2017 post-cycle surveys"
[90] B="Burkina Faso" | C="Chad" | D="Guinea Bissau" | E="Nigeria" | F="Overall (weighted by target population)"
[91] A="Cycle 1 coverage" | D="No results"
    B:C,E  entered values: B=0.946, C=0.78, E=0.725  fmt 0.0%
    F  =SUMPRoDUCT({B91,C91,E91},{$B$62,$C$62,$E$62})/SUM($B$62,$C$62,$E$62)   <- as written in F91  fmt 0.0%
        values: F=0.8185137718
[92] A="Cycle 2 coverage" | D="No results"
    B,E  entered values: B=0.958, E=0.73  fmt 0.0%
    C  =AVERAGE(C91, C93, C94)   <- as written in C92  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.8466666667
    F  =SUMPRoDUCT({B92,C92,E92},{$B$62,$C$62,$E$62})/SUM($B$62,$C$62,$E$62)   <- as written in F92  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8349614223
[93] A="Cycle 3 coverage" | D="No results"
    B:C,E  entered values: B=0.948, C=0.93, E=0.601  fmt 0.0%
    F  =SUMPRoDUCT({B93,C93,E93},{$B$62,$C$62,$E$62})/SUM($B$62,$C$62,$E$62)   <- as written in F93  fmt 0.0%
        values: F=0.7821889342
[94] A="Cycle 4 coverage" | D="No results"
    B:C,E  entered values: B=0.959, C=0.83, E=0.601  fmt 0.0%
    F  =SUMPRoDUCT({B94,C94,E94},{$B$62,$C$62,$E$62})/SUM($B$62,$C$62,$E$62)   <- as written in F94  fmt 0.0%
        values: F=0.77229522
[95] A="Person-months of coverage"
    B:C,E  =average(B91:B94)*4*B62   <- as written in B95  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6622809.154, C=2148521.288, E=5600585.423
    D  =average(F91:F94)*4*D62   <- as written in D95  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=140457.2921
    F  =SUM(B95:E95)   <- as written in F95  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=14512373.16
[96] A="Difference in person-months of coverage between post-cycle and post-round"
    B:E  =ABS(B71-B95)/((B95+B71)/2)   <- as written in B96  fmt 0.0%
        values: B=0.01044113808, C=0.01910703841, D=0.01825897341, E=0.02710228327
[98] A="Sources"
[99] A="All data" | B="Table 4, p16, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 28, p25, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | D="-" | E="Table 4, p18, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[101] A="Comparing 2017 post-cycle and post-round surveys"
[103] A="Person-months of coverage (post-round survey)"
    B  =F71   <- as written in B103  fmt #,##0
        values: B=14779795.62
[104] A="Person-months of coverage (post-cycle surveys)"
    B  =F95   <- as written in B104  fmt #,##0
        values: B=14512373.16
[105] A="Difference"
    B  =ABS(B103-B104)/((B104+B103)/2)   <- as written in B105  fmt 0.0%
        values: B=0.01825897341
[107] A="2018 coverage survey results"
[109] A="2018 post-round surveys"
[110] B="Burkina Faso" | C="Chad" [note] | D="Nigeria" | E="Overall (weighted by target population where appropriate)"
[111] A="Target population for SMC"
    B:E  entered values: B=892245, C=742015, D=2302493, E=3936753  fmt #,##0
[113] A="Received 0 SMC cycles"
    B,D  entered values: B=0.06072210066, D=0.020345094  fmt 0.0%
    C  =1-sum(C114:C117)   <- as written in C113  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.06389824945
    E  =sumproduct(B113:D113,$B$111:$D$111)/sum($B$111:$D$111)   <- as written in E113  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.03770541022
    G  entered values: G=0
    F  EMPTY (no value, no formula)
[114] A="Received 1 SMC cycle"
    B,D  entered values: B=0.03227571116, D=0.1382951326  fmt 0.0%
    C  =B114   <- as written in C114  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.03227571116
    E  =sumproduct(B114:D114,$B$111:$D$111)/sum($B$111:$D$111)   <- as written in E114  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.09428340527
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[115] A="Received 2 SMC cycles"
    B,D  entered values: B=0.02625820569, D=0.235513778  fmt 0.0%
    C  =B115   <- as written in C115  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.02625820569
    E  =sumproduct(B115:D115,$B$111:$D$111)/sum($B$111:$D$111)   <- as written in E115  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1486457394
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[116] A="Received 3 SMC cycles"
    B,D  entered values: B=0.05306345733, D=0.2407932011  fmt 0.0%
    C  =B116   <- as written in C116  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.05306345733
    E  =sumproduct(B116:D116,$B$111:$D$111)/sum($B$111:$D$111)   <- as written in E116  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1628611563
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[117] A="Received 4 SMC cycles"
    B,D  entered values: B=0.8276805252, D=0.3650527942  fmt 0.0%
    C  =(C125-(C111*sumproduct(C114:C116,G114:G116)))/(C111*G117)   <- as written in C117  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.8245043764
    E  =sumproduct(B117:D117,$B$111:$D$111)/sum($B$111:$D$111)   <- as written in E117  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.5565042888
    G  entered values: G=4
    F  EMPTY (no value, no formula)
[119] A="Cycle 1 coverage"
    B:D  entered values: B=0.8709, C=0.886, D=0.822  fmt 0.0%
    E  =SUMPRODUCT({B119,C119,D119},{$B$111,$C$111,$D$111})/$E$111   <- as written in E119  fmt 0.0%
        values: E=0.8451459125
[120] A="Cycle 2 coverage"
    B:D  entered values: B=0.8796, C=0.901, D=0.757  fmt 0.0%
    E  =SUMPRODUCT({B120,C120,D120},{$B$111,$C$111,$D$111})/$E$111   <- as written in E120  fmt 0.0%
        values: E=0.8119283628
[121] A="Cycle 3 coverage"
    B:D  entered values: B=0.8922, C=0.899, D=0.664  fmt 0.0%
    E  =SUMPRODUCT({B121,C121,D121},{$B$111,$C$111,$D$111})/$E$111   <- as written in E121  fmt 0.0%
        values: E=0.7600141096
[122] A="Cycle 4 coverage"
    B:D  entered values: B=0.9119, C=0.856, D=0.569  fmt 0.0%
    E  =SUMPRODUCT({B122,C122,D122},{$B$111,$C$111,$D$111})/$E$111   <- as written in E122  fmt 0.0%
        values: E=0.7008114485
[123] A="Average coverage across cycles"
    B:E  =sum(B119:B122)/4   <- as written in B123  fmt 0.0%
        values: B=0.88865, C=0.8855, D=0.703, E=0.7794749584
[125] A="Person-months of coverage"
    B  =B111*SUMPRODUCT(B113:B117,G113:G117)   <- as written in B125  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=3171667.402
    C  =AVERAGE(C119:C122)*4*C111   <- as written in C125  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=2628217.13
    D  =D111*SUMPRODUCT(D113:D117,G113:G117)   <- as written in D125  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=6428361.219
    E  =SUM(B125:D125)   <- as written in E125  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=12228245.75
[127] A="Received at least 1 cycle"
    B:E  =SUM(B114:B117)   <- as written in B127  fmt 0.0%
        values: B=0.9392778993, C=0.9361017505, D=0.979654906, E=0.9622945898
[128] A="Received at least 2 cycles"
    B:E  =SUM(B115:B117)   <- as written in B128  fmt 0.0%
        values: B=0.9070021882, C=0.9038260394, D=0.8413597734, E=0.8680111845
[129] A="Received at least 3 cycles"
    B:E  =SUM(B116:B117)   <- as written in B129  fmt 0.0%
        values: B=0.8807439825, C=0.8775678337, D=0.6058459954, E=0.7193654451
[130] A="Received all 4 cycles"
    B:E  =B117   <- as written in B130  fmt 0.0%
        values: B=0.8276805252, C=0.8245043764, D=0.3650527942, E=0.5565042888
[132] A="Average % of children 5+ years old who received SMC per cycle"
    B  =(0.1879+0.1913+0.193+0.1896)/4   <- as written in B132  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.19045
    C  =(0.817+0.859+0.854+0.82)/4   <- as written in C132  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.8375
    D  =(0.832+0.743+0.641+0.557)/4   <- as written in D132  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.69325
[133] A="Card available"
    B:D  entered values: B=0.8118, C=0.701, D=0.373  fmt 0.0%
[135] A="Sources"
[136] A="Coverage by cycle" | B="Table 3, pg. 11, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Burkina_Faso.pdf" | C="Table 10, pg. 20, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Chad.pdf" | D="Table 5, pg. 21, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Nigeria.pdf"
[137] A="Average % of children 5+ years old who received SMC per cycle" | B="Table 5, pg. 13, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Burkina_Faso.pdf" | C="Table 11, pg. 21, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Chad.pdf" | D="Table 6, pg. 22, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Nigeria.pdf"
[138] A="Card available" | B="Pg. 7, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Burkina_Faso.pdf" | C="Table 12, pg. 22, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Chad.pdf" | D="Table 7, pg. 24, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Nigeria.pdf"
[140] A="2018 post-cycle surveys"
[141] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Overall (weighted by target population)"
[142] A="Cycle 1 coverage"
    B:D  entered values: B=0.942, C=0.93, D=0.9643476824  fmt 0.0%
    E  =SUMPRODUCT({B142,C142,D142},{$B$111,$C$111,$D$111})/$E$111   <- as written in E142  fmt 0.0%
        values: E=0.9528087051
[143] A="Cycle 2 coverage"
    B:D  entered values: B=0.96, C=0.982, D=0.9701574868  fmt 0.0%
    E  =SUMPRODUCT({B143,C143,D143},{$B$111,$C$111,$D$111})/$E$111   <- as written in E143  fmt 0.0%
        values: E=0.9700874686
[144] A="Cycle 3 coverage"
    B:D  entered values: B=0.935, C=0.964, D=0.9727698309  fmt 0.0%
    E  =SUMPRODUCT({B144,C144,D144},{$B$111,$C$111,$D$111})/$E$111   <- as written in E144  fmt 0.0%
        values: E=0.9625565184
[145] A="Cycle 4 coverage" [note]
    B:D  =B122   <- as written in B145  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.9119, C=0.856, D=0.569
    E  =SUMPRODUCT({B145,C145,D145},{$B$111,$C$111,$D$111})/$E$111   <- as written in E145  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.7008114485
[146] A="Person-months of coverage"
    B:D  =AVERAGE(B142:B145)*4*B111   <- as written in B146  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3344937.281, C=2769199.98, D=8004098.854
    E  =SUM(B146:D146)   <- as written in E146  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=14118236.11
[147] A="Difference in person-months of coverage between post-cycle and post-round"
    B:D  =ABS(B125-B146)/((B146+B125)/2)   <- as written in B147  fmt 0.0%
        values: B=0.05317796227, C=0.05224085785, D=0.2183602279
[149] A="Comparing 2018 post-cycle and post-round surveys"
[151] A="Person-months of coverage (post-round survey)"
    B  =E125   <- as written in B151  fmt #,##0
        values: B=12228245.75
[152] A="Person-months of coverage (post-cycle surveys)"
    B  =E146   <- as written in B152  fmt #,##0
        values: B=14118236.11
[153] A="Difference"
    B  =ABS(B151-B152)/((B152+B151)/2)   <- as written in B153  fmt 0.0%
        values: B=0.1434719348
[155] A="Average coverage measured by 2017 and 2018 surveys (weighted by target population)" [note]
[157] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F64,E113},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111)   <- as written in B157  fmt 0.0%
        values: B=0.04959340718
[158] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F65,E114},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111)   <- as written in B158  fmt 0.0%
        values: B=0.07788855301
[159] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F66,E115},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111)   <- as written in B159  fmt 0.0%
        values: B=0.1183594327
[160] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F67,E116},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111)   <- as written in B160  fmt 0.0%
        values: B=0.1382970202
[161] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F68,E117},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111)   <- as written in B161  fmt 0.0%
        values: B=0.6155797445
[163] A="Received at least 1 cycle"
    B  =SUM(B158:B161)   <- as written in B163  fmt 0.0%
        values: B=0.9501247505
[164] A="Received at least 2 cycles"
    B  =SUM(B159:B161)   <- as written in B164  fmt 0.0%
        values: B=0.8722361975
[165] A="Received at least 3 cycles"
    B  =SUM(B160:B161)   <- as written in B165  fmt 0.0%
        values: B=0.7538767648
[166] A="Received all 4 cycles"
    B  =B161   <- as written in B166  fmt 0.0%
        values: B=0.6155797445
[168] A="2019 coverage survey results"
[170] A="2019 post-round surveys"
[171] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Overall (weighted by target population where appropriate)"
[172] A="Target population for SMC"
    B:D  entered values: B=1323841, C=982616, D=3872293  fmt #,##0
    E  =SUM(B172:D172)   <- as written in E172  fmt #,##0
        values: E=6178750
[174] A="Cycle 1 coverage"
    B:E  entered values: B=0.872, C=0.625, D=0.694, E=0.7211645873  fmt 0.0%
[175] A="Cycle 2 coverage"
    B:E  entered values: B=0.887, C=0.686, D=0.737, E=0.7610279561  fmt 0.0%
[176] A="Cycle 3 coverage"
    B:E  entered values: B=0.9, C=0.721, D=0.673, E=0.7292698725  fmt 0.0%
[177] A="Cycle 4 coverage"
    B:E  entered values: B=0.893, C=0.71, D=0.625, E=0.6959385795  fmt 0.0%
[178] A="Average coverage across cycles"
    B:D  =AVERAGE(B174:B177)   <- as written in B178  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.888, C=0.6855, D=0.68225
    E  =SUMPRODUCT(B178:D178,$B$172:$D$172)/$E$172   <- as written in E178  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.7268502489
[180] A="Received 0 SMC cycles"
    B:E  entered values: B=0.073, C=0.015, D=0.147, E=0.1101528147  fmt 0.0%
    G  entered values: G=0
    F  EMPTY (no value, no formula)
[181] A="Received 1 SMC cycle"
    B:E  entered values: B=0.005, C=0.2, D=0.225, E=0.173887652  fmt 0.0%
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[182] A="Received 2 SMC cycles"
    B:E  entered values: B=0.02, C=0.108, D=0.121, E=0.09729262407  fmt 0.0%
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[183] A="Received 3 SMC cycles"
    B:E  entered values: B=0.066, C=0.205, D=0.138, E=0.1332286013  fmt 0.0%
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[184] A="Received 4 SMC cycles"
    B:E  entered values: B=0.835, C=0.472, D=0.369, E=0.4852240508  fmt 0.0%
    G  entered values: G=4
    F  EMPTY (no value, no formula)
[186] A="Person-months of coverage"
    B:D  =B172*SUMPRODUCT(B180:B184,$G$180:$G$184)   <- as written in B186  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4743322.303, C=2868256.104, D=9126994.601
    E  =SUM(B186:D186)   <- as written in E186  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=16738573.01
[188] A="Received at least 1 cycle"
    B:E  =SUM(B181:B184)   <- as written in B188  fmt 0.0%
        values: B=0.926, C=0.985, D=0.853, E=0.8896329282
[189] A="Received at least 2 cycles"
    B:E  =sum(B182:B184)   <- as written in B189  fmt 0.0%
        values: B=0.921, C=0.785, D=0.628, E=0.7157452761
[190] A="Received at least 3 cycles"
    B:E  =SUM(B183:B184)   <- as written in B190  fmt 0.0%
        values: B=0.901, C=0.677, D=0.507, E=0.6184526521
[191] A="Received all 4 cycles"
    B:E  =B184   <- as written in B191  fmt 0.0%
        values: B=0.835, C=0.472, D=0.369, E=0.4852240508
[193] A="2019 post-cycle surveys"
[194] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Overall (weighted by target population)"
[195] A="Cycle 1 coverage"
    B:D  entered values: B=0.93, C=0.944, D=0.9569014602  fmt 0.0%
    E  =SUMPRODUCT({B195,C195,D195},{$B$172,$C$172,$D$172})/$E$172   <- as written in E195  fmt 0.0%
        values: E=0.9490858928
[196] A="Cycle 2 coverage"
    B:D  entered values: B=0.94, C=0.686, D=0.9794723573  fmt 0.0%
    E  =SUMPRODUCT({B196,C196,D196},{$B$172,$C$172,$D$172})/$E$172   <- as written in E196  fmt 0.0%
        values: E=0.92434377
[197] A="Cycle 3 coverage"
    B:D  entered values: B=0.947, C=0.983, D=0.9808612866  fmt 0.0%
    E  =SUMPRODUCT({B197,C197,D197},{$B$172,$C$172,$D$172})/$E$172   <- as written in E197  fmt 0.0%
        values: E=0.9739463887
[198] A="Cycle 4 coverage" [note]
    B:C  =B177   <- as written in B198  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.893, C=0.71
    D  entered values: D=0.625  fmt 0.0%
    E  =SUMPRODUCT({B198,C198,D198},{$B$172,$C$172,$D$172})/$E$172   <- as written in E198  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.6959385795
[200] A="Person-months of coverage"
    B:D  =AVERAGE(B195:B198)*4*B172   <- as written in B200  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4911450.11, C=3265232.968, D=13716572.2
    E  =sum(B200:D200)   <- as written in E200  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=21893255.28
[201] A="Difference in person-months of coverage between post-cycle and post-round"
    B:D  =Abs(B200-B186)/((B200+B186)/2)   <- as written in B201  fmt 0.0%
        values: B=0.03482791718, C=0.1294456905, D=0.4018267057
[203] A="Comparing 2019 post-cycle and post-round surveys"
[205] A="Person-months of coverage (post-round surveys)"
    B  =E186   <- as written in B205  fmt #,##0
        values: B=16738573.01
[206] A="Person-months of coverage (post-cycle surveys)"
    B  =E200   <- as written in B206  fmt #,##0
        values: B=21893255.28
[207] A="Difference"
    B  =abs((B205-B206)/((B206+B205)/2))   <- as written in B207  fmt 0.0%
        values: B=0.2668619373
[209] A="Average coverage measured by 2017-19 surveys (weighted by target population)"
[211] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F64,E113,E180},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111),($B$172+$C$172+$D$172)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111,$B$172,$C$172,$D$172)   <- as written in B211  fmt 0.0%
        values: B=0.07523002811
[212] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F65,E114,E181},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111),($B$172+$C$172+$D$172)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111,$B$172,$C$172,$D$172)   <- as written in B212  fmt 0.0%
        values: B=0.1185278626
[213] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F66,E115,E182},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111),($B$172+$C$172+$D$172)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111,$B$172,$C$172,$D$172)   <- as written in B213  fmt 0.0%
        values: B=0.1094412182
[214] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F67,E116,E183},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111),($B$172+$C$172+$D$172)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111,$B$172,$C$172,$D$172)   <- as written in B214  fmt 0.0%
        values: B=0.1361514058
[215] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F68,E117,E184},{($B$62+$C$62+$E$62),($B$111+$C$111+$D$111),($B$172+$C$172+$D$172)})/SUM($B$62,$C$62,$E$62,$B$111,$C$111,$D$111,$B$172,$C$172,$D$172)   <- as written in B215  fmt 0.0%
        values: B=0.5603962538
[217] A="Received at least 1 cycle"
    B  =SUM(B212:B215)   <- as written in B217  fmt 0.0%
        values: B=0.9245167404
[218] A="Received at least 2 cycles"
    B  =SUM(B213:B215)   <- as written in B218  fmt 0.0%
        values: B=0.8059888778
[219] A="Received at least 3 cycles"
    B  =SUM(B214:B215)   <- as written in B219  fmt 0.0%
        values: B=0.6965476596
[220] A="Received all 4 cycles"
    B  =B215   <- as written in B220  fmt 0.0%
        values: B=0.5603962538
[222] A="2020 coverage survey results"
[224] A="2020 post-round surveys"
[225] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo" | F="Overall (weighted by target population where appropriate)" | G="Overall (weighted by target population where appropriate, excluding Togo)" [note]
[226] A="Target population for SMC"
    B:C,E  entered values: B=1624300, C=964894, E=183301  fmt #,##0
    D  =3906184+407273   <- as written in D226  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=4313457
    F  =SUM(B226:E226)   <- as written in F226  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=7085952
[228] A="Cycle 1 coverage"
    B:E  entered values: B=0.942, C=0.887, D=0.789, E=0.786  fmt 0.0%
    F  =SUMPRODUCT(B228:E228,$B$226:$E$226)/$F$226   <- as written in F228  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.8373389683
    G  =AVERAGE.WEIGHTED(B228:D228,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G228; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.8387022828
[229] A="Cycle 2 coverage"
    B:E  entered values: B=0.959, C=0.92, D=0.797, E=0.798  fmt 0.0%
    F  =SUMPRODUCT(B229:E229,$B$226:$E$226)/$F$226   <- as written in F229  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.8509097447
    G  =AVERAGE.WEIGHTED(B229:D229,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G229; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.8523147714
[230] A="Cycle 3 coverage"
    B:E  entered values: B=0.982, C=0.975, D=0.744, E=0.881  fmt 0.0%
    F  =SUMPRODUCT(B230:E230,$B$226:$E$226)/$F$226   <- as written in F230  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.8335555249
    G  =AVERAGE.WEIGHTED(B230:D230,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G230; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.8322956293
[231] A="Cycle 4 coverage"
    B:E  entered values: B=0.987, C=0.971, D=0.854, E=0.955  fmt 0.0%
    F  =SUMPRODUCT(B231:E231,$B$226:$E$226)/$F$226   <- as written in F231  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.9030319295
    G  =AVERAGE.WEIGHTED(B231:D231,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G231; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.9016519091
[232] A="Average coverage across cycles"
    B:E  =AVERAGE(B228:B231)   <- as written in B232  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.9675, C=0.93825, D=0.796, E=0.855
    F  =SUMPRODUCT(B232:E232,$B$226:$E$226)/$F$226   <- as written in F232  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.8562090418
    G  =AVERAGE.WEIGHTED(B232:D232,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G232; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.8562411481
[234] A="Received 0 SMC cycles"
    B:E  entered values: B=0, C=0.015, D=0.06, E=0.027  fmt 0.0%
    F  =SUMPRODUCT(B234:E234,$B$226:$E$226)/$F$226   <- as written in F234  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.0392650073
    G  =AVERAGE.WEIGHTED(B234:D234,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G234; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.03959070653
    H  entered values: H=0
[235] A="Received 1 SMC cycle"
    B:E  entered values: B=0.016, C=0.01, D=0.052, E=0.046  fmt 0.0%
    F  =SUMPRODUCT(B235:E235,$B$226:$E$226)/$F$226   <- as written in F235  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.03787343606
    G  =AVERAGE.WEIGHTED(B235:D235,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G235; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.03765763386
    H  entered values: H=1
[236] A="Received 2 SMC cycles"
    B:E  entered values: B=0.02, C=0.043, D=0.133, E=0.118  fmt 0.0%
    F  =SUMPRODUCT(B236:E236,$B$226:$E$226)/$F$226   <- as written in F236  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.09445389145
    G  =AVERAGE.WEIGHTED(B236:D236,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G236; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.09382862077
    H  entered values: H=2
[237] A="Received 3 SMC cycles"
    B:E  entered values: B=0.043, C=0.113, D=0.153, E=0.164  fmt 0.0%
    F  =SUMPRODUCT(B237:E237,$B$226:$E$226)/$F$226   <- as written in F237  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.1226226493
    G  =AVERAGE.WEIGHTED(B237:D237,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G237; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.1215238671
    H  entered values: H=3
[238] A="Received 4 SMC cycles"
    B:E  entered values: B=0.92, C=0.819, D=0.602, E=0.646  fmt 0.0%
    F  =SUMPRODUCT(B238:E238,$B$226:$E$226)/$F$226   <- as written in F238  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.7055816559
    G  =AVERAGE.WEIGHTED(B238:D238,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G238; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.7071638563
    H  entered values: H=4
[240] A="Person-months of coverage"
    B:E  =B226*SUMPRODUCT(B234:B238,$H$234:$H$238)   <- as written in B240  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6277919.5, C=3580721.634, D=13738360.55, E=615524.758
    F  =SUM(B240:E240)   <- as written in F240  (pattern 2 of 3 in this row)  fmt #,##0
        values: F=24212526.44
    G  =sum(B240:D240)   <- as written in G240  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=23597001.68
[242] A="Received at least 1 cycle"
    B:G  =SUM(B235:B238)   <- as written in B242  fmt 0.0%
        values: B=0.999, C=0.985, D=0.94, E=0.974, F=0.9605316327, G=0.9601739781
[243] A="Received at least 2 cycles"
    B:G  =SUM(B236:B238)   <- as written in B243  fmt 0.0%
        values: B=0.983, C=0.975, D=0.888, E=0.928, F=0.9226581967, G=0.9225163442
[244] A="Received at least 3 cycles"
    B:G  =SUM(B237:B238)   <- as written in B244  fmt 0.0%
        values: B=0.963, C=0.932, D=0.755, E=0.81, F=0.8282043052, G=0.8286877235
[245] A="Received all 4 cycles"
    B:G  =B238   <- as written in B245  fmt 0.0%
        values: B=0.92, C=0.819, D=0.602, E=0.646, F=0.7055816559, G=0.7071638563
[247] A="2020 post-cycle surveys"
[248] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo" | F="Overall (weighted by target population where appropriate)" | G="Overall (weighted by target population where appropriate, excluding Togo)"
[249] A="Cycle 1 coverage" [note]
    B:C,E  =B228   <- as written in B249  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.942, C=0.887, E=0.786
    D  entered values: D=0.9364584191  fmt 0.0%
    F  =SUMPRODUCT(B249:E249,$B$226:$E$226)/$F$226   <- as written in F249  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.9271018611
    G  =AVERAGE.WEIGHTED(B249:D249,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G249; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.9308488436
[250] A="Cycle 2 coverage"
    B,E  =B229   <- as written in B250  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.959, E=0.798
    C:D  entered values: C=0.942, D=0.9514715888  fmt 0.0%
    F  =SUMPRODUCT(B250:E250,$B$226:$E$226)/$F$226   <- as written in F250  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.9479375292
    G  =AVERAGE.WEIGHTED(B250:D250,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G250; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.9519191442
[251] A="Cycle 3 coverage"
    B:D  entered values: B=0.978, C=0.946, D=0.9531300791  fmt 0.0%
    E  =E230   <- as written in E251  (pattern 1 of 3 in this row)  fmt 0.0%
        values: E=0.881
    F  =SUMPRODUCT(B251:E251,$B$226:$E$226)/$F$226   <- as written in F251  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.9559941863
    G  =AVERAGE.WEIGHTED(B251:D251,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G251; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.9579856689
[252] A="Cycle 4 coverage" [note]
    B:E  =B231   <- as written in B252  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.987, C=0.971, D=0.854, E=0.955
    F  =SUMPRODUCT(B252:E252,$B$226:$E$226)/$F$226   <- as written in F252  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.9030319295
    G  =AVERAGE.WEIGHTED(B252:D252,$B$226:$D$226)   <- Google-only formula recovered from the export wrapper, as in G252; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.9016519091
[254] A="Person-months of coverage"
    B:D  =AVERAGE(B249:B252)*4*B226   <- as written in B254  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=6279543.8, C=3614492.924, D=15938482.8
    E  =E240   <- as written in E254  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=615524.758
    F  =SUM(B254:E254)   <- as written in F254  (pattern 3 of 4 in this row)  fmt #,##0
        values: F=26448044.28
    G  =sum(B254:D254)   <- as written in G254  (pattern 4 of 4 in this row)  fmt #,##0
        values: G=25832519.52
[255] A="Difference in person-months of coverage between post-cycle and post-round"
    B:G  =abs((B240-B254)/((B254+B240)/2))   <- as written in B255  fmt 0.00%
        values: B=0.0002586987453, C=0.009387153011, D=0.1482719861, E=0, F=0.08825474371, G=0.09045274112
[257] A="Comparing 2020 post-cycle and post-round surveys"
[259] A="Person-months of coverage (post-round surveys)"
    B  =F240   <- as written in B259  fmt #,##0
        values: B=24212526.44
[260] A="Person-months of coverage (post-cycle surveys)"
    B  =F254   <- as written in B260  fmt #,##0
        values: B=26448044.28
[261] A="Difference"
    B  =abs((B259-B260)/((B260+B259)/2))   <- as written in B261  fmt 0.0%
        values: B=0.08825474371
[263] A="Average coverage measured by 2017-20 surveys (weighted by target population)"
[265] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F64,E113,E180,F234},{($F$62-$D$62),($E$111),($E$172),($F$226)})/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226)   <- as written in B265  fmt 0.0%
        values: B=0.06347595229
[266] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F65,E114,E181,F235},{($F$62-$D$62),($E$111),($E$172),($F$226)})/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226)   <- as written in B266  fmt 0.0%
        values: B=0.09216841046
[267] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F66,E115,E182,F236},{($F$62-$D$62),($E$111),($E$172),($F$226)})/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226)   <- as written in B267  fmt 0.0%
        values: B=0.1045430652
[268] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F67,E116,E183,F237},{($F$62-$D$62),($E$111),($E$172),($F$226)})/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226)   <- as written in B268  fmt 0.0%
        values: B=0.1317299423
[269] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F68,E117,E184,F238},{($F$62-$D$62),($E$111),($E$172),($F$226)})/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226)   <- as written in B269  fmt 0.0%
        values: B=0.6078456973
[271] A="Received at least 1 cycle"
    B  =SUM(B266:B269)   <- as written in B271  fmt 0.0%
        values: B=0.9362871152
[272] A="Received at least 2 cycles"
    B  =SUM(B267:B269)   <- as written in B272  fmt 0.0%
        values: B=0.8441187048
[273] A="Received at least 3 cycles"
    B  =SUM(B268:B269)   <- as written in B273  fmt 0.0%
        values: B=0.7395756396
[274] A="Received all 4 cycles"
    B  =B269   <- as written in B274  fmt 0.0%
        values: B=0.6078456973
[276] A="2021 coverage survey results" [note]
[278] A="2021 post-round surveys"
[279] B="Burkina Faso" | C="Chad" | D="Nigeria - 4 cycles" [note] | E="Nigeria - 5 cycles" [note] | F="Togo" | G="Overall (weighted by target population where appropriate)" [note]
[280] A="Target population for SMC"
    B  =2021753   <- as written in B280  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2021753
    C:F,H  entered values: C=1080566, D=6274713, E=1767091, F=489389, H=7844668  fmt #,##0
    G  =sum(B280:F280)   <- as written in G280  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=11633512
[281] A="Cycle 1 coverage" | B="N/A" [note]
    C:G  entered values: C=0.886, D=0.803, E=0.837, F=0.809, G=0.8188872487  fmt 0.0%
[282] A="Cycle 2 coverage" | B="N/A" [note]
    C:G  entered values: C=0.903, D=0.81, E=0.803, F=0.857, G=0.8215612849  fmt 0.0%
[283] A="Cycle 3 coverage" | B="N/A" [note]
    C:G  entered values: C=0.9, D=0.868, E=0.81, F=0.874, G=0.8612398605  fmt 0.0%
[284] A="Cycle 4 coverage" | B="N/A" [note]
    C:G  entered values: C=0.952, D=0.9667954727, E=0.868, F=0.954, G=0.9463174271  fmt 0.0%
[285] A="Cycle 5 coverage" | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5"
    E,G  entered values: E=0.9624458157, G=0.9624458157  fmt 0.0%
[286] A="Average coverage across cycles" | B="N/A" [note]
    C:D,F  =AVERAGE(C281:C284)   <- as written in C286  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.91025, D=0.8619488682, F=0.8735
    E,G  =AVERAGE(E281:E285)   <- as written in E286  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.8560891631, G=0.8820903274
[288] A="Received 0 SMC cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.035, D=0.013, E=0.028, F=0.021, G=0.01652947556  fmt 0.0%
    H  entered values: H=0
[289] A="Received 1 SMC cycle (%)" | B="N/A" [note]
    C:G  entered values: C=0.023, D=0.024, E=0.016, F=0.032, G=0.02436133409  fmt 0.0%
    H  entered values: H=1
[290] A="Received 2 SMC cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.045, D=0.12, E=0.11, F=0.077, G=0.1069865523  fmt 0.0%
    H  entered values: H=2
[291] A="Received 3 SMC cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.063, D=0.066, E=0.081, F=0.167, G=0.07188764126  fmt 0.0%
    H  entered values: H=3
[292] A="Received 4 SMC cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.835, D=0.778, E=0.107, F=0.702, G=0.781110227  fmt 0.0%
    H  entered values: H=4
[293] A="Received 5 SMC cycles (%)" | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5" | G="Not calculated"
    E  entered values: E=0.658  fmt 0.0%
    H  entered values: H=5
[295] A="Person-months of coverage" | B="N/A" [note]
    C:D,F  =C280*SUMPRODUCT(C288:C292,$H$288:$H$292)   <- as written in C295  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=3935421.372, D=22425824.26, F=1710414.555
    E  =E280*SUMPRODUCT(E288:E293,$H$288:$H$293)   <- as written in E295  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=7416480.927
    G  =sum(C295:F295)   <- as written in G295  (pattern 3 of 3 in this row)  fmt #,##0
        values: G=35488141.12
[297] A="Received at least 1 cycle (%)" | B="N/A" [note]
    C:G  entered values: C=0.966, D=0.988, E=0.972, F=0.978, G=0.9843457546  fmt 0.0%
[298] A="Received at least 2 cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.943, D=0.964, E=0.956, F=0.946, G=0.9599844205  fmt 0.0%
[299] A="Received at least 3 cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.898, D=0.844, E=0.846, F=0.869, G=0.8529978682  fmt 0.0%
[300] A="Received at least 4 cycles (%)" | B="N/A" [note]
    C:G  entered values: C=0.835, D=0.778, E=0.765, F=0.702, G=0.781110227  fmt 0.0%
[301] A="Received 5 cycles (%)" | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5" | G="Not calculated"
    E  entered values: E=0.658  fmt 0.0%
[303] A="2021 post-cycle surveys"
[304] B="Burkina Faso" | C="Chad" | D="Nigeria - 4 cycles" [note] | E="Nigeria - 5 cycles" [note] | F="Togo"
[305] A="Cycle 1 coverage" | C="No survey" [note] | F="N/A" [note]
    B,D:E  entered values: B=0.989, D=0.9154864984, E=0.8731619894  fmt 0.0%
[306] A="Cycle 2 coverage" | F="N/A" [note]
    B:E  entered values: B=0.99, C=0.932, D=0.9361264303, E=0.8926222594  fmt 0.0%
[307] A="Cycle 3 coverage" | F="N/A" [note]
    B:E  entered values: B=0.989, C=0.947, D=0.9414222102, E=0.9150961139  fmt 0.0%
[308] A="Cycle 4 coverage" [note]
    B:F  entered values: B=0.991, C=0.952, D=0.9667954727, E=0.9296087904, F=0.954  fmt 0.0%
[309] A="Cycle 5 coverage" [note] | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5"
    E  entered values: E=0.9624458157  fmt 0.0%
[310] A="Person-months of coverage" | F="Not calculated"
    B  =AVERAGE(B305:B308)*5*B280   <- as written in B310  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=10005150.16
    C  =AVERAGE(C306:C308)*4*C280   <- as written in C310  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=4078776.461
    D  =AVERAGE(D305:D308)*4*D280   <- as written in D310  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=23591858.02
    E  =AVERAGE(E305:E309)*5*E280   <- as written in E310  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=8080792.227
[311] A="Difference in person-months of coverage between post-cycle and post-round" | B="Not calculated" [note] | F="Not calculated" [note]
    C:E  =abs((C295-C310)/((C310+C295)/2))   <- as written in C311  fmt 0.0%
        values: C=0.0357752809, D=0.05067763942, E=0.08573266964
[313] A="Comparing 2021 post-cycle and post-round surveys"
[315] A="Person-months of coverage Chad and Nigeria (post-round surveys)" [note]
    B  =Sum(C295:E295)   <- as written in B315  fmt #,##0
        values: B=33777726.56
[316] A="Person-months of coverage Chad and Nigeria (post-cycle surveys)" [note]
    B  =Sum(C310:E310)   <- as written in B316  fmt #,##0
        values: B=35751426.7
[317] A="Difference"
    B  =abs((B315-B316)/((B316+B315)/2))   <- as written in B317  fmt 0.0%
        values: B=0.05677331166
[319] A="Average coverage measured by 2017-21 surveys (weighted by target population)"
[321] A="Four-cycle areas only"
[322] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F64,E113,E180,F234,G288},{($F$62-$D$62),($E$111),($E$172),($F$226),($H$280)}/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226,$H$280))   <- as written in B322  fmt 0.0%
        values: B=0.05100297978
[323] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F65,E114,E181,F235,G289},{($F$62-$D$62),($E$111),($E$172),($F$226),($H$280)}/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226,$H$280))   <- as written in B323  fmt 0.0%
        values: B=0.07415309049
[324] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F66,E115,E182,F236,G290},{($F$62-$D$62),($E$111),($E$172),($F$226),($H$280)}/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226,$H$280))   <- as written in B324  fmt 0.0%
        values: B=0.1051922629
[325] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F67,E116,E183,F237,G291},{($F$62-$D$62),($E$111),($E$172),($F$226),($H$280)}/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226,$H$280))   <- as written in B325  fmt 0.0%
        values: B=0.1158307433
[326] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F68,E117,E184,F238,G292},{($F$62-$D$62),($E$111),($E$172),($F$226),($H$280)}/SUM($B$62,$C$62,$E$62,$E$111,$E$172,$F$226,$H$280))   <- as written in B326  fmt 0.0%
        values: B=0.6538794759
[328] A="Received at least 1 cycle"
    B  =SUM(B323:B326)   <- as written in B328  fmt 0.0%
        values: B=0.9490555726
[329] A="Received at least 2 cycles"
    B  =SUM(B324:B326)   <- as written in B329  fmt 0.0%
        values: B=0.8749024821
[330] A="Received at least 3 cycles"
    B  =SUM(B325:B326)   <- as written in B330  fmt 0.0%
        values: B=0.7697102192
[331] A="Received all 4 cycles"
    B  =B326   <- as written in B331  fmt 0.0%
        values: B=0.6538794759
[333] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo"
[334] A="Average coverage across cycles (from post-round surveys)"
    B  =AVERAGE.WEIGHTED(B123,B111,B178,B172,B232,B226)   <- Google-only formula recovered from the export wrapper, as in B334; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.9217757218
    C:D  =AVERAGE.WEIGHTED(C123,C111,C178,C172,C232,C226,C286,C280)   <- Google-only formula recovered from the export wrapper, as in C334; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.8539673306, D=0.7816352927
    E  =AVERAGE.WEIGHTED(E232,E226,F286,F280)   <- Google-only formula recovered from the export wrapper, as in E334; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.8684589432
[336] A="2022 coverage survey results"
[338] A="2022 post-round surveys"
[339] B="Burkina Faso - 4 cycles" [note] | C="Burkina Faso - 5 cycles" [note] | D="Chad" | E="Nigeria - 4 cycles" [note] | F="Nigeria - 5 cycles" [note] | G="Togo" | H="Overall (weighted by target population where appropriate)" | I="Total for four-cycle areas only (weighted by target population where appropriate)" | J="Total for four-cycle areas only, excluding Burkina Faso (weighted by target population where appropriate)"
[340] A="Target population for SMC (mean per cycle)"
    B:J  entered values: B=1470989, C=636993, D=1200706, E=4649430, F=6070450, G=501696, H=14530264, I=7822821, J=6351832  fmt #,##0
[341] A="Cycle 1 coverage"
    B:H  entered values: B=0.803, C=0.772, D=0.856, E=0.91, F=0.91, G=0.886, H=0.888  fmt 0.0%
[342] A="Cycle 2 coverage"
    B:H  entered values: B=0.93, C=0.83, D=0.868, E=0.913, F=0.913, G=0.893, H=0.907  fmt 0.0%
[343] A="Cycle 3 coverage"
    B:H  entered values: B=0.961, C=0.914, D=0.89, E=0.91, F=0.91, G=0.909, H=0.914  fmt 0.0%
[344] A="Cycle 4 coverage"
    B:H  entered values: B=0.987, C=0.921, D=0.942, E=0.961, F=0.961, G=0.973, H=0.961  fmt 0.0%
[345] A="Cycle 5 coverage" | B="No cycle 5" | D:E="No cycle 5" | G="No cycle 5"
    C,F,H  entered values: C=0.924, F=0.924, H=0.924  fmt 0.0%
[346] A="Average coverage across cycles"
    B:H  entered values: B=0.92, C=0.872, D=0.889, E=0.924, F=0.924, G=0.915, H=0.919  fmt 0.0%
[348] A="Received 0 SMC cycles (%)"
    B:H  entered values: B=0.003, C=0.001, D=0.025, E=0.025, F=0.032, G=0.003, H=0.019  fmt 0.0%
    I  entered values: I=0
[349] A="Received 1 SMC cycle (%)" | B:C="N/A" [note]
    D:H  entered values: D=0.05, E=0.013, F=0.02, G=0.041, H=0.022  fmt 0.0%
    I  entered values: I=1
[350] A="Received 2 SMC cycles (%)" | B:C="N/A" [note]
    D:H  entered values: D=0.067, E=0.019, F=0.039, G=0.063, H=0.032  fmt 0.0%
    I  entered values: I=2
[351] A="Received 3 SMC cycles (%)" | B:C="N/A" [note]
    D:H  entered values: D=0.061, E=0.044, F=0.038, G=0.081, H=0.05  fmt 0.0%
    I  entered values: I=3
[352] A="Received 4 SMC cycles (%)" | C="N/A" [note]
    B,D:H  entered values: B=0.774, D=0.798, E=0.899, F=0.064, G=0.812, H=0.854  fmt 0.0%
    I  entered values: I=4
[353] A="Received 5 SMC cycles (%)" | B="No cycle 5" | D:E="No cycle 5" | G="No cycle 5" | H="Not calculated"
    C,F  entered values: C=0.646, F=0.807  fmt 0.0%
    I  entered values: I=5
[355] A="Person-months of coverage"
    B:H  entered values: B=5414711, C=2777926, D=4273313, E=17570196, F=27335236, G=1835204, H=59206586  fmt #,##0
[357] A="Received at least 1 cycle (%)" | B:C="N/A" [note]
    D:H  entered values: D=0.976, E=0.975, F=0.968, G=0.997, H=0.977  fmt 0.0%
[358] A="Received at least 2 cycles (%)" | B:C="N/A" [note]
    D:H  entered values: D=0.926, E=0.962, F=0.948, G=0.956, H=0.955  fmt 0.0%
[359] A="Received at least 3 cycles (%)" | B:C="N/A" [note]
    D:H  entered values: D=0.859, E=0.943, F=0.909, G=0.893, H=0.923  fmt 0.0%
[360] A="Received at least 4 cycles (%)" | C="N/A" [note]
    B,D:H  entered values: B=0.774, D=0.798, E=0.899, F=0.871, G=0.812, H=0.854  fmt 0.0%
[361] A="Received 5 cycles (%)" | B="No cycle 5" | D:E="No cycle 5" | G="No cycle 5" | H="Not calculated"
    C,F  entered values: C=0.646, F=0.807  fmt 0.0%
[363] A="2022 post-cycle surveys"
[364] B="Burkina Faso - 4 cycles" [note] | C="Burkina Faso - 5 cycles" [note] | D="Chad" | E="Nigeria - 4 cycles" [note] | F="Nigeria - 5 cycles" [note] | G="Togo"
[365] A="Cycle 1 coverage"
    B,D:G  entered values: B=0.961, D=0.953, E=0.948, F=0.936, G=0.995  fmt 0.0%
    C  entered values: C=1  fmt 0%
[366] A="Cycle 2 coverage"
    B:G  entered values: B=0.968, C=0.961, D=0.954, E=0.97, F=0.94, G=0.997  fmt 0.0%
[367] A="Cycle 3 coverage" | D="No survey" [note]
    B:C,E:G  entered values: B=0.964, C=0.968, E=0.945, F=0.939, G=0.999  fmt 0.0%
[368] A="Cycle 4 coverage" [note]
    B:G  entered values: B=0.954, C=0.964, D=0.942, E=0.957, F=0.932, G=0.973  fmt 0.0%
[369] A="Cycle 5 coverage" [note] | B="No cycle 5" | D:E="No cycle 5" | G="No cycle 5"
    C,F  entered values: C=0.954, F=0.936  fmt 0.0%
[370] A="Person-months of coverage"
    B:G  entered values: B=5658895, C=3087505, D=4561082, E=17760565, F=28425297, G=1988723  fmt #,##0
[371] A="Difference in person-months of coverage between post-cycle and post-round"
    B:G  entered values: B=0.044, C=0.106, D=0.065, E=0.011, F=0.039, G=0.08  fmt 0.0%
[372] A="Average coverage across cycles"
[373] A="Comparing 2022 post-cycle and post-round surveys"
[375] A="Person-months of coverage (post-round surveys)"
    B  entered values: B=59206586  fmt #,##0
[376] A="Person-months of coverage (post-cycle surveys)"
    B  entered values: B=61482066  fmt #,##0
[377] A="Difference"
    B  entered values: B=0.038  fmt 0.0%
[379] A="Average coverage measured by 2017-22 surveys (weighted by target population)"
[381] A="Four-cycle areas only"
[382] A="Received 0 SMC cycles"
    B  entered values: B=0.044  fmt 0.0%
[383] A="Received 1 SMC cycle"
    B  entered values: B=0.065  fmt 0.0%
[384] A="Received 2 SMC cycles"
    B  entered values: B=0.092  fmt 0.0%
[385] A="Received 3 SMC cycles"
    B  entered values: B=0.104  fmt 0.0%
[386] A="Received 4 SMC cycles"
    B  entered values: B=0.696  fmt 0.0%
[388] A="Received at least 1 cycle"
    B  entered values: B=0.957  fmt 0.0%
[389] A="Received at least 2 cycles"
    B  entered values: B=0.892  fmt 0.0%
[390] A="Received at least 3 cycles"
    B  entered values: B=0.8  fmt 0.0%
[391] A="Received all 4 cycles"
    B  entered values: B=0.696  fmt 0.0%
[393] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo"
[394] A="Average coverage across cycles (from post-round surveys)"
    B:E  entered values: B=0.921, C=0.862, D=0.812, E=0.888  fmt 0.0%
```
