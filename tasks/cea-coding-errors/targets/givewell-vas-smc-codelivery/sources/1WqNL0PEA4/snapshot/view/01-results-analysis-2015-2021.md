# Results Analysis (2015-2021)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Coverage"
[3] A="2015-2017 average coverage"
[5] A="Received at least 1 cycle"
    B  =sumproduct({I11,I38,F67},{I16,I47,F56})/sum({I16,I47,F56})   <- as written in B5  fmt 0%
        values: B=0.9174114965
[6] A="Received at least 3 cycles"
    B  =sumproduct({I13,I40,F69},{I16,I47,F56})/sum({I16,I47,F56})   <- as written in B6  fmt 0%
        values: B=0.7165037604
[7] A="Received all 4 cycles"
    B  =sumproduct({I14,I41,F70},{I16,I47,F56})/sum({I16,I47,F56})   <- as written in B7  fmt 0%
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
[19] A="Sources"
[20] A="Received X cycles" | B="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that around 84% of eligible children received at least 3 cycles of SMC, 69% received all 4 cycles with the remainder each receiving two cycles or less." Pg. 37, ACCESS-SMC multi-country cost analysis, August 2016" | C="ACCESS-SMC private coverage information. "However, coverage surveys conducted by LSHTM indicate that 82% of children received an SMC card (were reached), and around 60% of eligible children received at least 3 cycles and only 22.7% of the children (3 to 59 months) received the full four cycles, with the remainder each receiving three cycles or less." Pg. 41, ACCESS-SMC multi-country cost analysis,…" | E="ACCESS-SMC private coverage information" | F="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that the reach of the SMC Programme in Mali has been good, with 86% of children having received an SMC card and at least one cycle of SMC; around 56% of eligible children received at least 3 cycles of SMC, 38% received all 4 cycles. Coverage of the first cycle appears to be highest at around …" | H="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that fewer than 50% of the children received the full four cycles, with the remainder each receiving three cycles or less. This presumably shows that more children were reached than the coverage rate indicates but that many of them received less than the recommended four cycles...According to…" | I="See Pg. 1, ACCESS-SMC, Nigeria coverage summary report 2015." | J="ACCESS-SMC private coverage information. "Coverage surveys that were later conducted by the LSHTM indicate that the reach of the SMC Programme in the Gambia has been excellent, with around 95% of children having received an SMC card and at least one SMC cycle, over 84% of eligible children received at least 3 cycles of SMC and only 56% of the children received the full four cycles, with the remain…"
[21] A="ACCESS-SMC's 2015 target population" | B:C="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2016" | E:F="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2016" | H:J="Source: Table 1, Pg. 16, ACCESS-SMC multi-country cost analysis, August 2016"
[23] A="2015 ACCESS-SMC administrative coverage estimates"
[24] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia"
[25] A="Administrative coverage (% who received 4 cycles of those targeted)"
    B:H  entered values: B=1.0473, C=0.9621, D=0.9583, E=0.8496, F=0.6997, G=0.9941, H=0.8491  fmt 0.00%
[26] A="Average number of children treated"
    B:H  entered values: B=680433, C=265354, D=201283, E=687838, F=416973, G=787467, H=77208  fmt #,##0
[27] A="Population of children eligible for SMC, 2015" | C="-"
    B,D:H  entered values: B=2433851, D=426279, E=2982007, F=3840600, G=11198591, H=93835  fmt #,##0
[28] A="Population targeted as % of children eligible" | C="-"
    B,D:H  =B16/B27   <- as written in B28  fmt #%
        values: B=0.2669403345, D=0.4927453616, E=0.2715077463, F=0.1551583086, G=0.07073505944, H=0.9689881174
[30] A="2016 ACCESS-SMC coverage survey results"
[31] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Overall"
[32] A="Received 0 SMC cycles"
    B:E,G:H  entered values: B=0.007, C=0.105, D=0.033, E=0.086, G=0.104, H=0.194  fmt 0.0%
    F  =average(2.5%,11%,6.2%,13.4%)   <- as written in F32  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.08275
    I  =SUMPRODUCT(B32:H32,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I32  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.07319371552
[33] A="Received 1 SMC cycle"
    B:E,G:H  entered values: B=0.007, C=0.227, D=0.032, E=0.05, G=0.188, H=0.061  fmt 0.0%
    F  =average(3%,4.9%,4.8%,10%)   <- as written in F33  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.05675
    I  =SUMPRODUCT(B33:H33,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I33  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.09143363434
[34] A="Received 2 SMC cycles"
    B:E,G:H  entered values: B=0.023, C=0.282, D=0.11, E=0.096, G=0.207, H=0.104  fmt 0.0%
    F  =average(11.3%,12.9%,14.3%,21%)   <- as written in F34  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.14875
    I  =SUMPRODUCT(B34:H34,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1343555105
[35] A="Received 3 SMC cycles"
    B:E,G:H  entered values: B=0.051, C=0.233, D=0.095, E=0.199, G=0.203, H=0.208  fmt 0.0%
    F  =average(19%,24.2%,22.5%,25.1%)   <- as written in F35  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.227
    I  =SUMPRODUCT(B35:H35,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I35  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1699225232
[36] A="Received 4 SMC cycles"
    B:E,G:H  entered values: B=0.912, C=0.152, D=0.73, E=0.569, G=0.298, H=0.433  fmt 0.0%
    F  =average(64.2%,47%,52.1%,30.5%)   <- as written in F36  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.4845
    I  =SUMPRODUCT(B36:H36,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I36  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.5309695606
[38] A="Received at least 1 cycle (either using proxy of having an SMC card or directly measured)"
    B:H  =SUM(B33:B36)   <- as written in B38  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.993, C=0.894, D=0.967, E=0.914, F=0.917, G=0.896, H=0.806
    I  =SUMPRODUCT(B38:H38,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I38  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.9266812286
[39] A="Received at least 2 cycles"
    B:H  =SUM(B34:B36)   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.986, C=0.667, D=0.935, E=0.864, F=0.86025, G=0.708, H=0.745
    I  =SUMPRODUCT(B39:H39,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I39  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.8352475943
[40] A="Received at least 3 cycles"
    B:H  =SUM(B35:B36)   <- as written in B40  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.963, C=0.385, D=0.825, E=0.768, F=0.7115, G=0.501, H=0.641
    I  =SUMPRODUCT(B40:H40,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I40  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7008920838
[41] A="Received all 4 cycles"
    B:H  =B36   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.912, C=0.152, D=0.73, E=0.569, F=0.4845, G=0.298, H=0.433
    I  =SUMPRODUCT(B41:H41,$B$47:$H$47)/SUM($B$47:$H$47)   <- as written in I41  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.5309695606
[43] A="Children 6-7yrs old who received SMC at least once"
    B:E,H  entered values: B=0.81, C=0.57, D=0.79, E=0.53, H=0.15  fmt 0%
    F  =average(80%,26%,41%,25%)   <- as written in F43  fmt 0%
        values: F=0.43
    G  entered values: G=0.628  fmt 0.0%
[44] A="Card available" [note]
    B  =94.1%*71.4%   <- as written in B44  (pattern 1 of 7 in this row)  fmt 0%
        values: B=0.671874
    C  =73.2%*59.7%   <- as written in C44  (pattern 2 of 7 in this row)  fmt 0%
        values: C=0.437004
    D  =93.9%*42.6%   <- as written in D44  (pattern 3 of 7 in this row)  fmt 0%
        values: D=0.400014
    E  =77.9%*33.2%   <- as written in E44  (pattern 4 of 7 in this row)  fmt 0%
        values: E=0.258628
    F  =average(95.9%*71.1%,86.6%*44.1%,83%*37.1%,80.4%*23.4%)   <- as written in F44  (pattern 5 of 7 in this row)  fmt 0%
        values: F=0.38995525
    G  =62%*66.7%   <- as written in G44  (pattern 6 of 7 in this row)  fmt 0%
        values: G=0.41354
    H  =75.1%*66.1%   <- as written in H44  (pattern 7 of 7 in this row)  fmt 0%
        values: H=0.496411
[45] A="Slept under a bednet last night"
    B:E,G:H  entered values: B=0.968, C=0.971, D=0.835, E=0.967, G=0.341, H=0.613  fmt 0%
    F  =average(98.1%,92.7%,91.8%,91.4%)   <- as written in F45  fmt 0%
        values: F=0.935
[47] A="ACCESS-SMC's 2016 target population for SMC"
    B:H  entered values: B=1462033, C=591072, D=438124, E=1479395, F=1119970, G=1783883, H=90925  fmt #,##0
    I  =sum(B47:H47)   <- as written in I47  fmt #,##0
        values: I=6965402
[49] A="Sources"
[50] A="All data" | B="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Burkina_Faso.pdf" | C="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Chad.pdf" | E="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Guinea.pdf" | F="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Mali.pdf" | H="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Niger.pdf" | I="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_Nigeria.pdf" | J="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Coverage_survey_summary_2016_The_Gambia.pdf"
[52] A="2017 ACCESS-SMC coverage survey results"
[54] A="2017 post-round survey"
[55] B="Burkina Faso" | C="Chad" | D="Guinea Bissau" | E="Nigeria" | F="Overall (weighted by target population where appropriate)"
[56] A="Target population for SMC"
    B  =importrange(B77,"'RECAP'!B3")   <- Google-only formula recovered from the export wrapper, as in B56; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=1737814
    C  =importrange(C77,"'RECAP'!B4")   <- Google-only formula recovered from the export wrapper, as in C56; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=634405.892
    D  =importrange(F77,"'RECAP'!B6")   <- Google-only formula recovered from the export wrapper, as in D56; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=43784
    E  =importrange(E77,"'RECAP'!B5")   <- Google-only formula recovered from the export wrapper, as in E56; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=2107860.528
    F  =SUM(B56:E56)   <- as written in F56  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=4523864.42
[58] A="Received 0 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.003, C=0.037, E=0.114  fmt 0.0%
    F  =SUMPRODUCT({B58,C58,E58},{$B$56,$C$56,$E$56})/SUM({$B$56,$C$56,$E$56})   <- as written in F58  fmt 0.0%
        values: F=0.06003967228
    H  entered values: H=0
    G  EMPTY (no value, no formula)
[59] A="Received 1 SMC cycle" | D="No results"
    B:C,E  entered values: B=0.008, C=0.031, E=0.119  fmt 0.0%
    F  =SUMPRODUCT({B59,C59,E59},{$B$56,$C$56,$E$56})/SUM({$B$56,$C$56,$E$56})   <- as written in F59  fmt 0.0%
        values: F=0.0634820072
    H  entered values: H=1
    G  EMPTY (no value, no formula)
[60] A="Received 2 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.026, C=0.065, E=0.154  fmt 0.0%
    F  =SUMPRODUCT({B60,C60,E60},{$B$56,$C$56,$E$56})/SUM({$B$56,$C$56,$E$56})   <- as written in F60  fmt 0.0%
        values: F=0.09174613618
    H  entered values: H=2
    G  EMPTY (no value, no formula)
[61] A="Received 3 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.057, C=0.173, E=0.149  fmt 0.0%
    F  =SUMPRODUCT({B61,C61,E61},{$B$56,$C$56,$E$56})/SUM({$B$56,$C$56,$E$56})   <- as written in F61  fmt 0.0%
        values: F=0.1167119308
    H  entered values: H=3
    G  EMPTY (no value, no formula)
[62] A="Received 4 SMC cycles" | D="No results"
    B:C,E  entered values: B=0.905, C=0.693, E=0.464  fmt 0.0%
    F  =SUMPRODUCT({B62,C62,E62},{$B$56,$C$56,$E$56})/SUM({$B$56,$C$56,$E$56})   <- as written in F62  fmt 0.0%
        values: F=0.6674907497
    H  entered values: H=4
    G  EMPTY (no value, no formula)
[63] A="Check sum to ~100%" | D="-"
    B:C,E:F  =if(abs(SUM(B58:B62)-100%)<0.5, "PASS", "FAIL")   <- as written in B63  fmt 0.0%
        values: B=PASS, C=PASS, E=PASS, F=PASS
[65] A="Person-months of coverage"
    B:C,E  =B56*SUMPRODUCT(B58:B62, $H58:$H62)   <- as written in B65  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6692321.714, C=2189969.139, E=5754459.242
    D  =D56*SUMPRODUCT(F58:F62, $H58:$H62)   <- as written in D65  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=143045.5273
    F  =SUM(B65:E65)   <- as written in F65  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=14779795.62
[67] A="Received at least 1 cycle (either using proxy of having an SMC card or directly measured)" | D="-"
    B:C,E:F  =SUM(B59:B62)   <- as written in B67  fmt 0.0%
        values: B=0.996, C=0.962, E=0.886, F=0.9394308239
[68] A="Received at least 2 cycles" | D="-"
    B:C,E:F  =SUM(B60:B62)   <- as written in B68  fmt 0.0%
        values: B=0.988, C=0.931, E=0.767, F=0.8759488167
[69] A="Received at least 3 cycles" | D="-"
    B:C,E:F  =SUM(B61:B62)   <- as written in B69  fmt 0.0%
        values: B=0.962, C=0.866, E=0.613, F=0.7842026805
[70] A="Received all 4 cycles" | D="-"
    B:C,E:F  =B62   <- as written in B70  fmt 0.0%
        values: B=0.905, C=0.693, E=0.464, F=0.6674907497
[72] A="Average % of children 6-7yrs old who received SMC per round" | D="-"
    B  =(0.065+0.073+0.089+0.081)/4   <- as written in B72  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.077
    C  =(0.58+0.568+0.565+0.53)/4   <- as written in C72  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.56075
    E  =(0.554+0.532+0.434+0.425)/4   <- as written in E72  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.48625
[73] A="Card available" | D="-"
    B:C,E  entered values: B=0.879, C=0.44, E=0.295  fmt 0.0%
[74] A="Slept under a bednet last night" | D="-"
    B:C,E  entered values: B=0.953, C=0.891, E=0.668  fmt 0.0%
[76] A="Sources"
[77] A="Target population for SMC" | B:C="https://docs.google.com/spreadsheets/d/1i80mUD4ojT1ggeO9uy95tvGHmcIooD5mIoEygfTjhPQ/edit?usp=sharing" | E:F="https://docs.google.com/spreadsheets/d/1i80mUD4ojT1ggeO9uy95tvGHmcIooD5mIoEygfTjhPQ/edit?usp=sharing"
[78] A="SMC cycles" | B="Table 28, p32, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 32, p27, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | E="-" | F="Table 31, p37, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[79] A="Average % of children 6-7yrs old who received SMC per round" | B="Table 30, p33, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 34, p28, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | E="-" | F="Table 33, p37, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[80] A="Card available" | B="Table 31, p33, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 28, p25, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | E="-" | F="Table 34, p38, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[81] A="Slept under a bednet last night" | B="Table 33, p34, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 37, p30, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | E="-" | F="Table 36, p38, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[83] A="2017 post-cycle surveys"
[84] B="Burkina Faso" | C="Chad" | D="Guinea Bissau" | E="Nigeria" | F="Overall (weighted by target population)"
[85] A="Cycle 1 coverage" | D="No results"
    B:C,E  entered values: B=0.946, C=0.78, E=0.725  fmt 0.0%
    F  =SUMPRoDUCT({B85,C85,E85},{$B$56,$C$56,$E$56})/SUM($B$56,$C$56,$E$56)   <- as written in F85  fmt 0.0%
        values: F=0.8185137718
[86] A="Cycle 2 coverage" | D="No results"
    B,E  entered values: B=0.958, E=0.73  fmt 0.0%
    C  =AVERAGE(C85, C87, C88)   <- as written in C86  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.8466666667
    F  =SUMPRoDUCT({B86,C86,E86},{$B$56,$C$56,$E$56})/SUM($B$56,$C$56,$E$56)   <- as written in F86  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8349614223
[87] A="Cycle 3 coverage" | D="No results"
    B:C,E  entered values: B=0.948, C=0.93, E=0.601  fmt 0.0%
    F  =SUMPRoDUCT({B87,C87,E87},{$B$56,$C$56,$E$56})/SUM($B$56,$C$56,$E$56)   <- as written in F87  fmt 0.0%
        values: F=0.7821889342
[88] A="Cycle 4 coverage" | D="No results"
    B:C,E  entered values: B=0.959, C=0.83, E=0.601  fmt 0.0%
    F  =SUMPRoDUCT({B88,C88,E88},{$B$56,$C$56,$E$56})/SUM($B$56,$C$56,$E$56)   <- as written in F88  fmt 0.0%
        values: F=0.77229522
[89] A="Person-months of coverage"
    B:C,E  =average(B85:B88)*4*B56   <- as written in B89  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6622809.154, C=2148521.288, E=5600585.423
    D  =average(F85:F88)*4*D56   <- as written in D89  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=140457.2921
    F  =SUM(B89:E89)   <- as written in F89  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=14512373.16
[90] A="Difference in person-months of coverage between post-cycle and post-round"
    B:E  =(B65-B89)/B89   <- as written in B90  fmt 0.00%
        values: B=0.01049593283, C=0.01929133858, D=0.01842720432, E=0.02747459541
[92] A="Sources"
[93] A="All data" | B="Table 4, p16, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Burkina_Faso_Coverage_surveys_2017.pdf" | C="Table 28, p25, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Chad_Coverage_surveys_2017.pdf" | D="-" | E="Table 4, p18, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/SMC_in_Nigeria_Coverage_surveys_2017.pdf"
[95] A="Comparing 2017 post-cycle and post-round surveys"
[97] A="Person-months of coverage (post-round survey)"
    B  =F65   <- as written in B97  fmt #,##0
        values: B=14779795.62
[98] A="Person-months of coverage (post-cycle surveys)"
    B  =F89   <- as written in B98  fmt #,##0
        values: B=14512373.16
[99] A="Difference"
    B  =(B97-B98)/B98   <- as written in B99  fmt 0.00%
        values: B=0.01842720432
[101] A="2018 coverage survey results"
[103] A="2018 post-round surveys"
[104] B="Burkina Faso" | C="Chad" [note] | D="Nigeria" | E="Overall (weighted by target population where appropriate)"
[105] A="Target population for SMC"
    B  ='Source 2018 target population f'!B5   <- as written in B105  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=892245
    C  ='Source 2018 target population f'!B6   <- as written in C105  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=742015
    D  ='Source 2018 target population f'!B7   <- as written in D105  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=2302493
    E  =SUM(B105:D105)   <- as written in E105  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=3936753
[107] A="Received 0 SMC cycles"
    B  ='Source 2018 SMC cycles received'!F5   <- as written in B107  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.06072210066
    C  =1-sum(C108:C111)   <- as written in C107  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.06389824945
    D  ='Source 2018 SMC cycles received'!C35   <- as written in D107  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.020345094
    E  =sumproduct(B107:D107,$B$105:$D$105)/sum($B$105:$D$105)   <- as written in E107  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.03770541022
    H  entered values: H=0
    F:G  EMPTY (no value, no formula)
[108] A="Received 1 SMC cycle"
    B  ='Source 2018 SMC cycles received'!F6   <- as written in B108  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.03227571116
    C  =B108   <- as written in C108  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.03227571116
    D  ='Source 2018 SMC cycles received'!C36   <- as written in D108  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.1382951326
    E  =sumproduct(B108:D108,$B$105:$D$105)/sum($B$105:$D$105)   <- as written in E108  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.09428340527
    H  entered values: H=1
    F:G  EMPTY (no value, no formula)
[109] A="Received 2 SMC cycles"
    B  ='Source 2018 SMC cycles received'!F7   <- as written in B109  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.02625820569
    C  =B109   <- as written in C109  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.02625820569
    D  ='Source 2018 SMC cycles received'!C37   <- as written in D109  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.235513778
    E  =sumproduct(B109:D109,$B$105:$D$105)/sum($B$105:$D$105)   <- as written in E109  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.1486457394
    H  entered values: H=2
    F:G  EMPTY (no value, no formula)
[110] A="Received 3 SMC cycles"
    B  ='Source 2018 SMC cycles received'!F8   <- as written in B110  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.05306345733
    C  =B110   <- as written in C110  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.05306345733
    D  ='Source 2018 SMC cycles received'!C38   <- as written in D110  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.2407932011
    E  =sumproduct(B110:D110,$B$105:$D$105)/sum($B$105:$D$105)   <- as written in E110  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.1628611563
    H  entered values: H=3
    F:G  EMPTY (no value, no formula)
[111] A="Received 4 SMC cycles"
    B  ='Source 2018 SMC cycles received'!F9   <- as written in B111  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.8276805252
    C  =(C119-(C105*sumproduct(C108:C110,H108:H110)))/(C105*H111)   <- as written in C111  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.8245043764
    D  ='Source 2018 SMC cycles received'!C39   <- as written in D111  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.3650527942
    E  =sumproduct(B111:D111,$B$105:$D$105)/sum($B$105:$D$105)   <- as written in E111  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.5565042888
    H  entered values: H=4
    F:G  EMPTY (no value, no formula)
[113] A="Cycle 1 coverage"
    B:D  entered values: B=0.8709, C=0.886, D=0.822  fmt 0.0%
    E  =SUMPRODUCT({B113,C113,D113},{$B$105,$C$105,$D$105})/$E$105   <- as written in E113  fmt 0.0%
        values: E=0.8451459125
[114] A="Cycle 2 coverage"
    B:D  entered values: B=0.8796, C=0.901, D=0.757  fmt 0.0%
    E  =SUMPRODUCT({B114,C114,D114},{$B$105,$C$105,$D$105})/$E$105   <- as written in E114  fmt 0.0%
        values: E=0.8119283628
[115] A="Cycle 3 coverage"
    B:D  entered values: B=0.8922, C=0.899, D=0.664  fmt 0.0%
    E  =SUMPRODUCT({B115,C115,D115},{$B$105,$C$105,$D$105})/$E$105   <- as written in E115  fmt 0.0%
        values: E=0.7600141096
[116] A="Cycle 4 coverage"
    B:D  entered values: B=0.9119, C=0.856, D=0.569  fmt 0.0%
    E  =SUMPRODUCT({B116,C116,D116},{$B$105,$C$105,$D$105})/$E$105   <- as written in E116  fmt 0.0%
        values: E=0.7008114485
[117] A="Average coverage across cycles"
    B:E  =sum(B113:B116)/4   <- as written in B117  fmt 0.0%
        values: B=0.88865, C=0.8855, D=0.703, E=0.7794749584
[119] A="Person-months of coverage"
    B  =B105*SUMPRODUCT(B107:B111,H107:H111)   <- as written in B119  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=3171667.402
    C  =AVERAGE(C113:C116)*4*C105   <- as written in C119  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=2628217.13
    D  =D105*SUMPRODUCT(D107:D111,H107:H111)   <- as written in D119  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=6428361.219
    E  =SUM(B119:D119)   <- as written in E119  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=12228245.75
[121] A="Received at least 1 cycle"
    B:E  =SUM(B108:B111)   <- as written in B121  fmt 0.0%
        values: B=0.9392778993, C=0.9361017505, D=0.979654906, E=0.9622945898
[122] A="Received at least 2 cycles"
    B:E  =SUM(B109:B111)   <- as written in B122  fmt 0.0%
        values: B=0.9070021882, C=0.9038260394, D=0.8413597734, E=0.8680111845
[123] A="Received at least 3 cycles"
    B:E  =SUM(B110:B111)   <- as written in B123  fmt 0.0%
        values: B=0.8807439825, C=0.8775678337, D=0.6058459954, E=0.7193654451
[124] A="Received all 4 cycles"
    B:E  =B111   <- as written in B124  fmt 0.0%
        values: B=0.8276805252, C=0.8245043764, D=0.3650527942, E=0.5565042888
[126] A="Average % of children 5+ years old who received SMC per cycle"
    B  =(0.1879+0.1913+0.193+0.1896)/4   <- as written in B126  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.19045
    C  =(0.817+0.859+0.854+0.82)/4   <- as written in C126  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.8375
    D  =(0.832+0.743+0.641+0.557)/4   <- as written in D126  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.69325
[127] A="Card available"
    B:D  entered values: B=0.8118, C=0.701, D=0.373  fmt 0.0%
[129] A="Sources"
[130] A="Coverage by cycle" | B="Table 3, pg. 11, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Burkina_Faso.pdf" | C="Table 10, pg. 20, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Chad.pdf" | E="Table 5, pg. 21, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Nigeria.pdf"
[131] A="Average % of children 5+ years old who received SMC per cycle" | B="Table 5, pg. 13, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Burkina_Faso.pdf" | C="Table 11, pg. 21, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Chad.pdf" | E="Table 6, pg. 22, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Nigeria.pdf"
[132] A="Card available" | B="Pg. 7, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Burkina_Faso.pdf" | C="Table 12, pg. 22, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Chad.pdf" | E="Table 7, pg. 24, files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_2018_end-of-round_survey_report_Nigeria.pdf"
[134] A="2018 post-cycle surveys"
[135] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Overall (weighted by target population)"
[136] A="Cycle 1 coverage"
    B  ='Source 2018 post-cycle coverage'!D5   <- as written in B136  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.942
    C  ='Source 2018 post-cycle coverage'!D10   <- as written in C136  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.93
    D  ='Source 2018 post-cycle coverage'!D35   <- as written in D136  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9643476824
    E  =SUMPRODUCT({B136,C136,D136},{$B$105,$C$105,$D$105})/$E$105   <- as written in E136  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9528087051
[137] A="Cycle 2 coverage"
    B  ='Source 2018 post-cycle coverage'!D6   <- as written in B137  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.96
    C  ='Source 2018 post-cycle coverage'!D11   <- as written in C137  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.982
    D  ='Source 2018 post-cycle coverage'!D36   <- as written in D137  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9701574868
    E  =SUMPRODUCT({B137,C137,D137},{$B$105,$C$105,$D$105})/$E$105   <- as written in E137  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9700874686
[138] A="Cycle 3 coverage"
    B  ='Source 2018 post-cycle coverage'!D7   <- as written in B138  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.935
    C  ='Source 2018 post-cycle coverage'!D12   <- as written in C138  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.964
    D  ='Source 2018 post-cycle coverage'!D37   <- as written in D138  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9727698309
    E  =SUMPRODUCT({B138,C138,D138},{$B$105,$C$105,$D$105})/$E$105   <- as written in E138  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9625565184
[139] A="Cycle 4 coverage" [note]
    B:D  =B116   <- as written in B139  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.9119, C=0.856, D=0.569
    E  =SUMPRODUCT({B139,C139,D139},{$B$105,$C$105,$D$105})/$E$105   <- as written in E139  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.7008114485
[140] A="Person-months of coverage"
    B:D  =AVERAGE(B136:B139)*4*B105   <- as written in B140  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3344937.281, C=2769199.98, D=8004098.854
    E  =SUM(B140:D140)   <- as written in E140  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=14118236.11
[141] A="Difference in person-months of coverage between post-cycle and post-round"
    B:D  =ABS(B119-B140)/B140   <- as written in B141  fmt 0.0%
        values: B=0.05180063614, C=0.05091103966, D=0.1968663386
[143] A="Comparing 2018 post-cycle and post-round surveys"
[145] A="Person-months of coverage (post-round survey)"
    B  =E119   <- as written in B145  fmt #,##0
        values: B=12228245.75
[146] A="Person-months of coverage (post-cycle surveys)"
    B  =E140   <- as written in B146  fmt #,##0
        values: B=14118236.11
[147] A="Difference"
    B  =ABS(B145-B146)/B146   <- as written in B147  fmt 0.0%
        values: B=0.1338687318
[149] A="Average coverage measured by 2017 and 2018 surveys (weighted by target population)"
[151] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F58,E107},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105)   <- as written in B151  fmt 0.0%
        values: B=0.04959340718
[152] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F59,E108},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105)   <- as written in B152  fmt 0.0%
        values: B=0.07788855301
[153] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F60,E109},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105)   <- as written in B153  fmt 0.0%
        values: B=0.1183594327
[154] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F61,E110},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105)   <- as written in B154  fmt 0.0%
        values: B=0.1382970202
[155] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F62,E111},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105)   <- as written in B155  fmt 0.0%
        values: B=0.6155797445
[157] A="Received at least 1 cycle"
    B  =SUM(B152:B155)   <- as written in B157  fmt 0.0%
        values: B=0.9501247505
[158] A="Received at least 2 cycles"
    B  =SUM(B153:B155)   <- as written in B158  fmt 0.0%
        values: B=0.8722361975
[159] A="Received at least 3 cycles"
    B  =SUM(B154:B155)   <- as written in B159  fmt 0.0%
        values: B=0.7538767648
[160] A="Received all 4 cycles"
    B  =B155   <- as written in B160  fmt 0.0%
        values: B=0.6155797445
[162] A="2019 coverage survey results"
[164] A="2019 post-round surveys"
[165] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Overall (weighted by target population where appropriate)"
[166] A="Target population for SMC"
    B:D  entered values: B=1323841, C=982616, D=3872293  fmt #,##0
    E  =SUM(B166:D166)   <- as written in E166  fmt #,##0
        values: E=6178750
[168] A="Cycle 1 coverage"
    B  ='Source 2019 post-round coverage'!D6   <- as written in B168  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.872
    C  ='Source 2019 post-round coverage'!D13   <- as written in C168  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.625
    D  ='Source 2019 post-round coverage'!D46   <- as written in D168  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.694
    E  =SUMPRODUCT(B168:D168,$B$166:$D$166)/$E$166   <- as written in E168  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.7211645873
[169] A="Cycle 2 coverage"
    B  ='Source 2019 post-round coverage'!D7   <- as written in B169  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.887
    C  ='Source 2019 post-round coverage'!D14   <- as written in C169  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.686
    D  ='Source 2019 post-round coverage'!D47   <- as written in D169  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.737
    E  =SUMPRODUCT(B169:D169,$B$166:$D$166)/$E$166   <- as written in E169  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.7610279561
[170] A="Cycle 3 coverage"
    B  ='Source 2019 post-round coverage'!D8   <- as written in B170  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.9
    C  ='Source 2019 post-round coverage'!D15   <- as written in C170  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.721
    D  ='Source 2019 post-round coverage'!D48   <- as written in D170  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.673
    E  =SUMPRODUCT(B170:D170,$B$166:$D$166)/$E$166   <- as written in E170  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.7292698725
[171] A="Cycle 4 coverage"
    B  ='Source 2019 post-round coverage'!D9   <- as written in B171  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.893
    C  ='Source 2019 post-round coverage'!D16   <- as written in C171  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.71
    D  ='Source 2019 post-round coverage'!D49   <- as written in D171  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.625
    E  =SUMPRODUCT(B171:D171,$B$166:$D$166)/$E$166   <- as written in E171  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.6959385795
[172] A="Average coverage across cycles"
    B:D  =AVERAGE(B168:B171)   <- as written in B172  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.888, C=0.6855, D=0.68225
    E  =SUMPRODUCT(B172:D172,$B$166:$D$166)/$E$166   <- as written in E172  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.7268502489
[174] A="Received 0 SMC cycles"
    B  ='Source 2019 SMC cycles received'!E6   <- as written in B174  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.073
    C  ='Source 2019 SMC cycles received'!E19   <- as written in C174  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.015
    D  ='Source 2019 SMC cycles received'!E58   <- as written in D174  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.147
    E  =sumproduct(B174:D174,$B$166:$D$166)/$E$166   <- as written in E174  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.1101528147
    H  entered values: H=0
    F:G  EMPTY (no value, no formula)
[175] A="Received 1 SMC cycle"
    B  ='Source 2019 SMC cycles received'!E7   <- as written in B175  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.005
    C  ='Source 2019 SMC cycles received'!E20   <- as written in C175  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.2
    D  ='Source 2019 SMC cycles received'!E59   <- as written in D175  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.225
    E  =sumproduct(B175:D175,$B$166:$D$166)/$E$166   <- as written in E175  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.173887652
    H  entered values: H=1
    F:G  EMPTY (no value, no formula)
[176] A="Received 2 SMC cycles"
    B  ='Source 2019 SMC cycles received'!E8   <- as written in B176  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.02
    C  ='Source 2019 SMC cycles received'!E21   <- as written in C176  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.108
    D  ='Source 2019 SMC cycles received'!E60   <- as written in D176  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.121
    E  =sumproduct(B176:D176,$B$166:$D$166)/$E$166   <- as written in E176  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.09729262407
    H  entered values: H=2
    F:G  EMPTY (no value, no formula)
[177] A="Received 3 SMC cycles"
    B  ='Source 2019 SMC cycles received'!E9   <- as written in B177  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.066
    C  ='Source 2019 SMC cycles received'!E22   <- as written in C177  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.205
    D  ='Source 2019 SMC cycles received'!E61   <- as written in D177  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.138
    E  =sumproduct(B177:D177,$B$166:$D$166)/$E$166   <- as written in E177  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.1332286013
    H  entered values: H=3
    F:G  EMPTY (no value, no formula)
[178] A="Received 4 SMC cycles"
    B  ='Source 2019 SMC cycles received'!E10   <- as written in B178  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.835
    C  ='Source 2019 SMC cycles received'!E23   <- as written in C178  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.472
    D  ='Source 2019 SMC cycles received'!E62   <- as written in D178  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.369
    E  =sumproduct(B178:D178,$B$166:$D$166)/$E$166   <- as written in E178  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.4852240508
    H  entered values: H=4
    F:G  EMPTY (no value, no formula)
[180] A="Person-months of coverage"
    B:D  =B166*SUMPRODUCT(B174:B178,$H$174:$H$178)   <- as written in B180  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4743322.303, C=2868256.104, D=9126994.601
    E  =SUM(B180:D180)   <- as written in E180  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=16738573.01
[182] A="Received at least 1 cycle"
    B:E  =SUM(B175:B178)   <- as written in B182  fmt 0.0%
        values: B=0.926, C=0.985, D=0.853, E=0.8896329282
[183] A="Received at least 2 cycles"
    B:E  =sum(B176:B178)   <- as written in B183  fmt 0.0%
        values: B=0.921, C=0.785, D=0.628, E=0.7157452761
[184] A="Received at least 3 cycles"
    B:E  =SUM(B177:B178)   <- as written in B184  fmt 0.0%
        values: B=0.901, C=0.677, D=0.507, E=0.6184526521
[185] A="Received all 4 cycles"
    B:E  =B178   <- as written in B185  fmt 0.0%
        values: B=0.835, C=0.472, D=0.369, E=0.4852240508
[187] A="2019 post-cycle surveys"
[188] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Overall (weighted by target population)"
[189] A="Cycle 1 coverage"
    B  ='Source 2019 post-cycle coverage'!D6   <- as written in B189  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.93
    C  ='Source 2019 post-cycle coverage'!D13   <- as written in C189  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.944
    D  ='Source 2019 post-cycle coverage'!D44   <- as written in D189  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9567969671
    E  =SUMPRODUCT({B189,C189,D189},{$B$166,$C$166,$D$166})/$E$166   <- as written in E189  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9490204057
[190] A="Cycle 2 coverage"
    B  ='Source 2019 post-cycle coverage'!D7   <- as written in B190  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.94
    C  =C169   <- as written in C190  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.686
    D  ='Source 2019 post-cycle coverage'!D45   <- as written in D190  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9800993161
    E  =SUMPRODUCT({B190,C190,D190},{$B$166,$C$166,$D$166})/$E$166   <- as written in E190  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9247366922
[191] A="Cycle 3 coverage"
    B  ='Source 2019 post-cycle coverage'!D8   <- as written in B191  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.947
    C  ='Source 2019 post-cycle coverage'!D15   <- as written in C191  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.983
    D  ='Source 2019 post-cycle coverage'!D46   <- as written in D191  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9801298347
    E  =SUMPRODUCT({B191,C191,D191},{$B$166,$C$166,$D$166})/$E$166   <- as written in E191  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9734879794
[192] A="Cycle 4 coverage" [note]
    B:D  =B171   <- as written in B192  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.893, C=0.71, D=0.625
    E  =SUMPRODUCT({B192,C192,D192},{$B$166,$C$166,$D$166})/$E$166   <- as written in E192  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.6959385795
[194] A="Person-months of coverage"
    B:D  =AVERAGE(B189:B192)*4*B166   <- as written in B194  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=4911450.11, C=3265232.968, D=13715762.94
    E  =sum(B194:D194)   <- as written in E194  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=21892446.02
[195] A="Difference in person-months of coverage between post-cycle and post-round"
    B:D  =abs((B180-B194)/B194)   <- as written in B195  fmt 0.0%
        values: B=0.03423180593, C=0.1215768884, D=0.3345616544
[197] A="Comparing 2019 post-cycle and post-round surveys"
[199] A="Person-months of coverage (post-round surveys)"
    B  =E180   <- as written in B199  fmt #,##0
        values: B=16738573.01
[200] A="Person-months of coverage (post-cycle surveys)"
    B  =E194   <- as written in B200  fmt #,##0
        values: B=21892446.02
[201] A="Difference"
    B  =abs((B199-B200)/B200)   <- as written in B201  fmt 0.0%
        values: B=0.23541787
[203] A="Average coverage measured by 2017-19 surveys (weighted by target population)"
[205] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({$F$58,$E$107,$E$174},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105),($B$166+$C$166+$D$166)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105,$B$166,$C$166,$D$166)   <- as written in B205  fmt 0.0%
        values: B=0.07523002811
[206] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F59,E108,E175},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105),($B$166+$C$166+$D$166)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105,$B$166,$C$166,$D$166)   <- as written in B206  fmt 0.0%
        values: B=0.1185278626
[207] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F60,E109,E176},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105),($B$166+$C$166+$D$166)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105,$B$166,$C$166,$D$166)   <- as written in B207  fmt 0.0%
        values: B=0.1094412182
[208] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F61,E110,E177},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105),($B$166+$C$166+$D$166)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105,$B$166,$C$166,$D$166)   <- as written in B208  fmt 0.0%
        values: B=0.1361514058
[209] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F62,E111,E178},{($B$56+$C$56+$E$56),($B$105+$C$105+$D$105),($B$166+$C$166+$D$166)})/SUM($B$56,$C$56,$E$56,$B$105,$C$105,$D$105,$B$166,$C$166,$D$166)   <- as written in B209  fmt 0.0%
        values: B=0.5603962538
[211] A="Received at least 1 cycle"
    B  =SUM(B206:B209)   <- as written in B211  fmt 0.0%
        values: B=0.9245167404
[212] A="Received at least 2 cycles"
    B  =SUM(B207:B209)   <- as written in B212  fmt 0.0%
        values: B=0.8059888778
[213] A="Received at least 3 cycles"
    B  =SUM(B208:B209)   <- as written in B213  fmt 0.0%
        values: B=0.6965476596
[214] A="Received all 4 cycles"
    B  =B209   <- as written in B214  fmt 0.0%
        values: B=0.5603962538
[216] A="2020 coverage survey results"
[218] A="2020 post-round surveys"
[219] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo" | F="Overall (weighted by target population where appropriate)"
[220] A="Target population for SMC"
    B:C,E  entered values: B=1624300, C=964894, E=183301  fmt #,##0
    D  =3906184+407273   <- as written in D220  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=4313457
    F  =SUM(B220:E220)   <- as written in F220  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=7085952
[222] A="Cycle 1 coverage"
    B  ='Source 2020 post-round coverage'!D7   <- as written in B222  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.942
    C  ='Source 2020 post-round coverage'!D12   <- as written in C222  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.887
    D  ='Source 2020 post-round coverage'!D17   <- as written in D222  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.789
    E  ='Source 2020 post-round coverage'!D22   <- as written in E222  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.786
    F  =SUMPRODUCT(B222:E222,$B$220:$E$220)/$F$220   <- as written in F222  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.8373389683
[223] A="Cycle 2 coverage"
    B  ='Source 2020 post-round coverage'!D8   <- as written in B223  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.959
    C  ='Source 2020 post-round coverage'!D13   <- as written in C223  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.92
    D  ='Source 2020 post-round coverage'!D18   <- as written in D223  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.797
    E  ='Source 2020 post-round coverage'!D23   <- as written in E223  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.798
    F  =SUMPRODUCT(B223:E223,$B$220:$E$220)/$F$220   <- as written in F223  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.8509097447
[224] A="Cycle 3 coverage"
    B  ='Source 2020 post-round coverage'!D9   <- as written in B224  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.982
    C  ='Source 2020 post-round coverage'!D14   <- as written in C224  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.975
    D  ='Source 2020 post-round coverage'!D19   <- as written in D224  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.744
    E  ='Source 2020 post-round coverage'!D24   <- as written in E224  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.881
    F  =SUMPRODUCT(B224:E224,$B$220:$E$220)/$F$220   <- as written in F224  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.8335555249
[225] A="Cycle 4 coverage"
    B  ='Source 2020 post-round coverage'!D10   <- as written in B225  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.987
    C  ='Source 2020 post-round coverage'!D15   <- as written in C225  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.971
    D  ='Source 2020 post-round coverage'!D20   <- as written in D225  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.854
    E  ='Source 2020 post-round coverage'!D25   <- as written in E225  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.955
    F  =SUMPRODUCT(B225:E225,$B$220:$E$220)/$F$220   <- as written in F225  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.9030319295
[226] A="Average coverage across cycles"
    B:E  =AVERAGE(B222:B225)   <- as written in B226  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.9675, C=0.93825, D=0.796, E=0.855
    F  =SUMPRODUCT(B226:E226,$B$220:$E$220)/$F$220   <- as written in F226  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.8562090418
[228] A="Received 0 SMC cycles"
    B  ='Source 2020 SMC cycles received'!D6   <- as written in B228  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0
    C  ='Source 2020 SMC cycles received'!D12   <- as written in C228  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.015
    D  ='Source 2020 SMC cycles received'!D18   <- as written in D228  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.06
    E  ='Source 2020 SMC cycles received'!D24   <- as written in E228  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.027
    F  =SUMPRODUCT(B228:E228,$B$220:$E$220)/$F$220   <- as written in F228  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.0392650073
    G  entered values: G=0
[229] A="Received 1 SMC cycle"
    B  ='Source 2020 SMC cycles received'!D7   <- as written in B229  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.016
    C  ='Source 2020 SMC cycles received'!D13   <- as written in C229  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.01
    D  ='Source 2020 SMC cycles received'!D19   <- as written in D229  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.052
    E  ='Source 2020 SMC cycles received'!D25   <- as written in E229  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.046
    F  =SUMPRODUCT(B229:E229,$B$220:$E$220)/$F$220   <- as written in F229  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.03787343606
    G  entered values: G=1
[230] A="Received 2 SMC cycles"
    B  ='Source 2020 SMC cycles received'!D8   <- as written in B230  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.02
    C  ='Source 2020 SMC cycles received'!D14   <- as written in C230  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.043
    D  ='Source 2020 SMC cycles received'!D20   <- as written in D230  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.133
    E  ='Source 2020 SMC cycles received'!D26   <- as written in E230  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.118
    F  =SUMPRODUCT(B230:E230,$B$220:$E$220)/$F$220   <- as written in F230  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.09445389145
    G  entered values: G=2
[231] A="Received 3 SMC cycles"
    B  ='Source 2020 SMC cycles received'!D9   <- as written in B231  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.043
    C  ='Source 2020 SMC cycles received'!D15   <- as written in C231  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.113
    D  ='Source 2020 SMC cycles received'!D21   <- as written in D231  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.153
    E  ='Source 2020 SMC cycles received'!D27   <- as written in E231  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.164
    F  =SUMPRODUCT(B231:E231,$B$220:$E$220)/$F$220   <- as written in F231  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.1226226493
    G  entered values: G=3
[232] A="Received 4 SMC cycles"
    B  ='Source 2020 SMC cycles received'!D10   <- as written in B232  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.92
    C  ='Source 2020 SMC cycles received'!D16   <- as written in C232  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.819
    D  ='Source 2020 SMC cycles received'!D22   <- as written in D232  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.602
    E  ='Source 2020 SMC cycles received'!D28   <- as written in E232  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.646
    F  =SUMPRODUCT(B232:E232,$B$220:$E$220)/$F$220   <- as written in F232  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.7055816559
    G  entered values: G=4
[234] A="Person-months of coverage"
    B:E  =B220*SUMPRODUCT(B228:B232,$G$228:$G$232)   <- as written in B234  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=6277919.5, C=3580721.634, D=13738360.55, E=615524.758
    F  =SUM(B234:E234)   <- as written in F234  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=24212526.44
[236] A="Received at least 1 cycle"
    B:F  =SUM(B229:B232)   <- as written in B236  fmt 0.0%
        values: B=0.999, C=0.985, D=0.94, E=0.974, F=0.9605316327
[237] A="Received at least 2 cycles"
    B:F  =SUM(B230:B232)   <- as written in B237  fmt 0.0%
        values: B=0.983, C=0.975, D=0.888, E=0.928, F=0.9226581967
[238] A="Received at least 3 cycles"
    B:F  =SUM(B231:B232)   <- as written in B238  fmt 0.0%
        values: B=0.963, C=0.932, D=0.755, E=0.81, F=0.8282043052
[239] A="Received all 4 cycles"
    B:F  =B232   <- as written in B239  fmt 0.0%
        values: B=0.92, C=0.819, D=0.602, E=0.646, F=0.7055816559
[241] A="2020 post-cycle surveys"
[242] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo" | F="Overall (weighted by target population where appropriate)"
[243] A="Cycle 1 coverage" [note]
    B:C,E  =B222   <- as written in B243  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.942, C=0.887, E=0.786
    D  ='Results post-cycle coverage (20'!D25   <- as written in D243  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.9364584191
    F  =SUMPRODUCT(B243:E243,$B$220:$E$220)/$F$220   <- as written in F243  (pattern 3 of 3 in this row)  fmt 0.0%
        values: F=0.9271018611
[244] A="Cycle 2 coverage"
    B,E  =B223   <- as written in B244  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.959, E=0.798
    C  ='Results post-cycle coverage (20'!E24   <- as written in C244  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.942
    D  ='Results post-cycle coverage (20'!E25   <- as written in D244  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9514715888
    F  =SUMPRODUCT(B244:E244,$B$220:$E$220)/$F$220   <- as written in F244  (pattern 4 of 4 in this row)  fmt 0.0%
        values: F=0.9479375292
[245] A="Cycle 3 coverage"
    B  ='Results post-cycle coverage (20'!F23   <- as written in B245  (pattern 1 of 5 in this row)  fmt 0.0%
        values: B=0.978
    C  ='Results post-cycle coverage (20'!F24   <- as written in C245  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.946
    D  ='Results post-cycle coverage (20'!F25   <- as written in D245  (pattern 3 of 5 in this row)  fmt 0.0%
        values: D=0.9531300791
    E  =E224   <- as written in E245  (pattern 4 of 5 in this row)  fmt 0.0%
        values: E=0.881
    F  =SUMPRODUCT(B245:E245,$B$220:$E$220)/$F$220   <- as written in F245  (pattern 5 of 5 in this row)  fmt 0.0%
        values: F=0.9559941863
[246] A="Cycle 4 coverage" [note]
    B:E  =B225   <- as written in B246  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.987, C=0.971, D=0.854, E=0.955
    F  =SUMPRODUCT(B246:E246,$B$220:$E$220)/$F$220   <- as written in F246  (pattern 2 of 2 in this row)  fmt 0.0%
        values: F=0.9030319295
[248] A="Person-months of coverage"
    B:D  =AVERAGE(B243:B246)*4*B220   <- as written in B248  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=6279543.8, C=3614492.924, D=15938482.8
    E  =E234   <- as written in E248  (pattern 2 of 3 in this row)  fmt #,##0
        values: E=615524.758
    F  =SUM(B248:E248)   <- as written in F248  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=26448044.28
[249] A="Difference in person-months of coverage between post-cycle and post-round"
    B:E  =abs((B234-B248)/B248)   <- as written in B249  fmt 0.0%
        values: B=0.0002586652871, C=0.009343299519, D=0.1380383742, E=0
[251] A="Comparing 2020 post-cycle and post-round surveys"
[253] A="Person-months of coverage (post-round surveys)"
    B  =F234   <- as written in B253  fmt #,##0
        values: B=24212526.44
[254] A="Person-months of coverage (post-cycle surveys)"
    B  =F248   <- as written in B254  fmt #,##0
        values: B=26448044.28
[255] A="Difference"
    B  =abs((B253-B254)/B254)   <- as written in B255  fmt 0.0%
        values: B=0.08452488278
[257] A="Average coverage measured by 2017-20 surveys (weighted by target population)"
[259] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F58,E107,E174,F228},{($F$56-$D$56),($E$105),($E$166),($F$220)})/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220)   <- as written in B259  fmt 0.0%
        values: B=0.06347595229
[260] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F59,E108,E175,F229},{($F$56-$D$56),($E$105),($E$166),($F$220)})/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220)   <- as written in B260  fmt 0.0%
        values: B=0.09216841046
[261] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F60,E109,E176,F230},{($F$56-$D$56),($E$105),($E$166),($F$220)})/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220)   <- as written in B261  fmt 0.0%
        values: B=0.1045430652
[262] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F61,E110,E177,F231},{($F$56-$D$56),($E$105),($E$166),($F$220)})/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220)   <- as written in B262  fmt 0.0%
        values: B=0.1317299423
[263] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F62,E111,E178,F232},{($F$56-$D$56),($E$105),($E$166),($F$220)})/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220)   <- as written in B263  fmt 0.0%
        values: B=0.6078456973
[265] A="Received at least 1 cycle"
    B  =SUM(B260:B263)   <- as written in B265  fmt 0.0%
        values: B=0.9362871152
[266] A="Received at least 2 cycles"
    B  =SUM(B261:B263)   <- as written in B266  fmt 0.0%
        values: B=0.8441187048
[267] A="Received at least 3 cycles"
    B  =SUM(B262:B263)   <- as written in B267  fmt 0.0%
        values: B=0.7395756396
[268] A="Received all 4 cycles"
    B  =B263   <- as written in B268  fmt 0.0%
        values: B=0.6078456973
[270] A="2021 coverage survey results" [note]
[272] A="2021 post-round surveys"
[273] B="Burkina Faso" | C="Chad" | D="Nigeria - 4 cycles" [note] | E="Nigeria - 5 cycles" [note] | F="Togo" | G="Overall (weighted by target population where appropriate)" [note]
[274] A="Target population for SMC"
    B:C,F  entered values: B=2021753, C=1080566, F=489389  fmt #,##0
    D  ='Calculation Nigeria 2021 post-c'!B13   <- as written in D274  (pattern 1 of 4 in this row)  fmt #,##0
        values: D=6274713
    E  ='Calculation Nigeria 2021 post-c'!B8   <- as written in E274  (pattern 2 of 4 in this row)  fmt #,##0
        values: E=1767091
    G  =SUM(C274:F274)   <- as written in G274  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=9611759
    H  =C274+D274+F274   <- as written in H274  (pattern 4 of 4 in this row)  fmt #,##0
        values: H=7844668
[275] A="Cycle 1 coverage" | B="N/A" [note]
    C  ='Source 2021 post-round coverage'!C7   <- as written in C275  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.886
    D  ='Source 2021 post-round coverage'!C14   <- as written in D275  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.803
    E  ='Source 2021 post-round coverage'!C12   <- as written in E275  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.837
    F  ='Source 2021 post-round coverage'!C19   <- as written in F275  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.809
    G  =AVERAGE.WEIGHTED(C275,C274,D275,D274,E275,E274,F275,F274)   <- Google-only formula recovered from the export wrapper, as in G275; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.8188872487
[276] A="Cycle 2 coverage" | B="N/A" [note]
    C  ='Source 2021 post-round coverage'!C8   <- as written in C276  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.903
    D  ='Source 2021 post-round coverage'!C15   <- as written in D276  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.81
    E  ='Source 2021 post-round coverage'!C14   <- as written in E276  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.803
    F  ='Source 2021 post-round coverage'!C20   <- as written in F276  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.857
    G  =AVERAGE.WEIGHTED(C276,C274,D276,D274,E276,E274,F276,F274)   <- Google-only formula recovered from the export wrapper, as in G276; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.8215612849
[277] A="Cycle 3 coverage" | B="N/A" [note]
    C  ='Source 2021 post-round coverage'!C9   <- as written in C277  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.9
    D  ='Source 2021 post-round coverage'!C16   <- as written in D277  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.868
    E  ='Source 2021 post-round coverage'!C15   <- as written in E277  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.81
    F  ='Source 2021 post-round coverage'!C21   <- as written in F277  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.874
    G  =AVERAGE.WEIGHTED(C277,C274,D277,D274,E277,E274,F277,F274)   <- Google-only formula recovered from the export wrapper, as in G277; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.8612398605
[278] A="Cycle 4 coverage" | B="N/A" [note]
    C  ='Source 2021 post-round coverage'!C10   <- as written in C278  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.952
    D  ='Calculation Nigeria 2021 post-c'!G13   <- as written in D278  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.9667954727
    E  ='Source 2021 post-round coverage'!C16   <- as written in E278  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.868
    F  ='Source 2021 post-round coverage'!C22   <- as written in F278  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.954
    G  =AVERAGE.WEIGHTED(C278,C274,D278,D274,E278,E274,F278,F274)   <- Google-only formula recovered from the export wrapper, as in G278; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.9463174271
[279] A="Cycle 5 coverage" | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5"
    E  ='Calculation Nigeria 2021 post-c'!G8   <- as written in E279  (pattern 1 of 2 in this row)  fmt 0.0%
        values: E=0.9624458157
    G  =AVERAGE.WEIGHTED(E279,E274)   <- Google-only formula recovered from the export wrapper, as in G279; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: G=0.9624458157
[280] A="Average coverage across cycles" | B="N/A" [note]
    C:D,F  =AVERAGE(C275:C278)   <- as written in C280  (pattern 1 of 2 in this row)  fmt 0.0%
        values: C=0.91025, D=0.8619488682, F=0.8735
    E,G  =AVERAGE(E275:E279)   <- as written in E280  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.8560891631, G=0.8820903274
[282] A="Received 0 SMC cycles (%)" | B="N/A" [note]
    C  ='Source 2021 SMC cycles received'!C12   <- as written in C282  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.035
    D  ='Source 2021 SMC cycles received'!C25   <- as written in D282  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.013
    E  ='Source 2021 SMC cycles received'!C18   <- as written in E282  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.028
    F  ='Source 2021 SMC cycles received'!C34   <- as written in F282  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.021
    G  =AVERAGE.WEIGHTED(C282,C$274,D282,D$274,F282,F$274)   <- Google-only formula recovered from the export wrapper, as in G282; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.01652947556
    H  entered values: H=0
[283] A="Received 1 SMC cycle (%)" | B="N/A" [note]
    C  ='Source 2021 SMC cycles received'!C13   <- as written in C283  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.023
    D  ='Source 2021 SMC cycles received'!C26   <- as written in D283  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.024
    E  ='Source 2021 SMC cycles received'!C19   <- as written in E283  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.016
    F  ='Source 2021 SMC cycles received'!C35   <- as written in F283  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.032
    G  =AVERAGE.WEIGHTED(C283,C$274,D283,D$274,F283,F$274)   <- Google-only formula recovered from the export wrapper, as in G283; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.02436133409
    H  entered values: H=1
[284] A="Received 2 SMC cycles (%)" | B="N/A" [note]
    C  ='Source 2021 SMC cycles received'!C14   <- as written in C284  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.045
    D  ='Source 2021 SMC cycles received'!C27   <- as written in D284  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.12
    E  ='Source 2021 SMC cycles received'!C20   <- as written in E284  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.11
    F  ='Source 2021 SMC cycles received'!C36   <- as written in F284  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.077
    G  =AVERAGE.WEIGHTED(C284,C$274,D284,D$274,F284,F$274)   <- Google-only formula recovered from the export wrapper, as in G284; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.1069865523
    H  entered values: H=2
[285] A="Received 3 SMC cycles (%)" | B="N/A" [note]
    C  ='Source 2021 SMC cycles received'!C15   <- as written in C285  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.063
    D  ='Source 2021 SMC cycles received'!C28   <- as written in D285  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.066
    E  ='Source 2021 SMC cycles received'!C21   <- as written in E285  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.081
    F  ='Source 2021 SMC cycles received'!C37   <- as written in F285  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.167
    G  =AVERAGE.WEIGHTED(C285,C$274,D285,D$274,F285,F$274)   <- Google-only formula recovered from the export wrapper, as in G285; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.07188764126
    H  entered values: H=3
[286] A="Received 4 SMC cycles (%)" | B="N/A" [note]
    C  ='Source 2021 SMC cycles received'!C16   <- as written in C286  (pattern 1 of 5 in this row)  fmt 0.0%
        values: C=0.835
    D  ='Source 2021 SMC cycles received'!C29   <- as written in D286  (pattern 2 of 5 in this row)  fmt 0.0%
        values: D=0.778
    E  ='Source 2021 SMC cycles received'!C22   <- as written in E286  (pattern 3 of 5 in this row)  fmt 0.0%
        values: E=0.107
    F  ='Source 2021 SMC cycles received'!C38   <- as written in F286  (pattern 4 of 5 in this row)  fmt 0.0%
        values: F=0.702
    G  =AVERAGE.WEIGHTED(C286,C$274,D286,D$274,F286,F$274)   <- Google-only formula recovered from the export wrapper, as in G286; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0.0%
        values: G=0.781110227
    H  entered values: H=4
[287] A="Received 5 SMC cycles (%)" | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5" | G="Not calculated"
    E  ='Source 2021 SMC cycles received'!C23   <- as written in E287  fmt 0.0%
        values: E=0.658
    H  entered values: H=5
[289] A="Person-months of coverage" | B="N/A" [note]
    C,F  =C274*SUMPRODUCT(C282:C286,$H$282:$H$286)   <- as written in C289  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=3935421.372, F=1710414.555
    D  =D274*SUMPRODUCT(D282:D286,H282:H286)   <- as written in D289  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=22425824.26
    E  =E274*SUMPRODUCT(E282:E287,$H$282:$H$287)   <- as written in E289  (pattern 3 of 4 in this row)  fmt #,##0
        values: E=7416480.927
    G  =sum(C289:F289)   <- as written in G289  (pattern 4 of 4 in this row)  fmt #,##0
        values: G=35488141.12
[291] A="Received at least 1 cycle (%)" | B="N/A" [note]
    C:D,F  =SUM(C283:C286)   <- as written in C291  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.966, D=0.988, F=0.978
    E  =SUM(E283:E287)   <- as written in E291  (pattern 2 of 3 in this row)  fmt 0.0%
        values: E=0.972
    G  =AVERAGE.WEIGHTED(C291,C$274,D291,D$274,F291,F$274)   <- Google-only formula recovered from the export wrapper, as in G291; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.9843457546
[292] A="Received at least 2 cycles (%)" | B="N/A" [note]
    C:D,F  =SUM(C284:C286)   <- as written in C292  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.943, D=0.964, F=0.946
    E  =SUM(E284:E287)   <- as written in E292  (pattern 2 of 3 in this row)  fmt 0.0%
        values: E=0.956
    G  =AVERAGE.WEIGHTED(C292,C$274,D292,D$274,F292,F$274)   <- Google-only formula recovered from the export wrapper, as in G292; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.9599844205
[293] A="Received at least 3 cycles (%)" | B="N/A" [note]
    C:D,F  =SUM(C285:C286)   <- as written in C293  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.898, D=0.844, F=0.869
    E  =SUM(E285:E287)   <- as written in E293  (pattern 2 of 3 in this row)  fmt 0.0%
        values: E=0.846
    G  =AVERAGE.WEIGHTED(C293,C$274,D293,D$274,F293,F$274)   <- Google-only formula recovered from the export wrapper, as in G293; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.8529978682
[294] A="Received at least 4 cycles (%)" | B="N/A" [note]
    C:D,F  =C286   <- as written in C294  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.835, D=0.778, F=0.702
    E  =SUM(E286:E287)   <- as written in E294  (pattern 2 of 3 in this row)  fmt 0.0%
        values: E=0.765
    G  =AVERAGE.WEIGHTED(C294,C$274,D294,D$274,F294,F$274)   <- Google-only formula recovered from the export wrapper, as in G294; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: G=0.781110227
[295] A="Received 5 cycles (%)" | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5" | G="Not calculated"
    E  =E287   <- as written in E295  fmt 0.0%
        values: E=0.658
[297] A="2021 post-cycle surveys"
[298] B="Burkina Faso" | C="Chad" | D="Nigeria - 4 cycles" [note] | E="Nigeria - 5 cycles" [note] | F="Togo"
[299] A="Cycle 1 coverage" | C="No survey" [note] | F="N/A" [note]
    B  ='Results post-cycle coverage (20'!D36   <- as written in B299  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.989
    D  ='Results post-cycle coverage (20'!E39   <- as written in D299  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=0.9154864984
    E  ='Results post-cycle coverage (20'!D40   <- as written in E299  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.8731619894
[300] A="Cycle 2 coverage" | F="N/A" [note]
    B  ='Results post-cycle coverage (20'!E36   <- as written in B300  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.99
    C  ='Results post-cycle coverage (20'!E37   <- as written in C300  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.932
    D  ='Results post-cycle coverage (20'!F39   <- as written in D300  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9361264303
    E  ='Results post-cycle coverage (20'!E40   <- as written in E300  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.8926222594
[301] A="Cycle 3 coverage" | F="N/A" [note]
    B  ='Results post-cycle coverage (20'!F36   <- as written in B301  (pattern 1 of 4 in this row)  fmt 0.0%
        values: B=0.989
    C  ='Results post-cycle coverage (20'!F$37   <- as written in C301  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.947
    D  ='Results post-cycle coverage (20'!G39   <- as written in D301  (pattern 3 of 4 in this row)  fmt 0.0%
        values: D=0.9414222102
    E  ='Results post-cycle coverage (20'!F40   <- as written in E301  (pattern 4 of 4 in this row)  fmt 0.0%
        values: E=0.9150961139
[302] A="Cycle 4 coverage" [note]
    B  ='Results post-cycle coverage (20'!G36   <- as written in B302  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.991
    C:D,F  =C278   <- as written in C302  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.952, D=0.9667954727, F=0.954
    E  ='Results post-cycle coverage (20'!G40   <- as written in E302  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.9296087904
[303] A="Cycle 5 coverage" [note] | B="N/A" [note] | C:D="No cycle 5" | F="No cycle 5"
    E  =E279   <- as written in E303  fmt 0.0%
        values: E=0.9624458157
[304] A="Person-months of coverage" | F="Not calculated"
    B  =AVERAGE(B299:B302)*5*B274   <- as written in B304  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=10005150.16
    C  =AVERAGE(C300:C302)*4*C274   <- as written in C304  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=4078776.461
    D  =AVERAGE(D299:D302)*4*D274   <- as written in D304  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=23591858.02
    E  =AVERAGE(E299:E303)*5*E274   <- as written in E304  (pattern 4 of 4 in this row)  fmt #,##0
        values: E=8080792.227
[305] A="Difference in person-months of coverage between post-cycle and post-round" | B="Not calculated" [note] | F="Not calculated" [note]
    C:E  =abs((C289-C304)/C304)   <- as written in C305  fmt 0.0%
        values: C=0.03514659131, D=0.04942526163, E=0.08220868464
[306] A="Average coverage across cycles"
[307] A="Comparing 2021 post-cycle and post-round surveys"
[309] A="Person-months of coverage Chad and Nigeria (post-round surveys)" [note]
    B  =Sum(C289:E289)   <- as written in B309  fmt #,##0
        values: B=33777726.56
[310] A="Person-months of coverage Chad and Nigeria (post-cycle surveys)" [note]
    B  =Sum(C304:E304)   <- as written in B310  fmt #,##0
        values: B=35751426.7
[311] A="Difference"
    B  =abs((B309-B310)/B310)   <- as written in B311  fmt 0.0%
        values: B=0.05520619248
[313] A="Average coverage measured by 2017-21 surveys (weighted by target population)"
[315] A="Four-cycle areas only"
[316] A="Received 0 SMC cycles"
    B  =SUMPRODUCT({F58,E107,E174,F228,G282},{($F$56-$D$56),($E$105),($E$166),($F$220),($H$274)}/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220,$H$274))   <- as written in B316  fmt 0.0%
        values: B=0.05100297978
[317] A="Received 1 SMC cycle"
    B  =SUMPRODUCT({F59,E108,E175,F229,G283},{($F$56-$D$56),($E$105),($E$166),($F$220),($H$274)}/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220,$H$274))   <- as written in B317  fmt 0.0%
        values: B=0.07415309049
[318] A="Received 2 SMC cycles"
    B  =SUMPRODUCT({F60,E109,E176,F230,G284},{($F$56-$D$56),($E$105),($E$166),($F$220),($H$274)}/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220,$H$274))   <- as written in B318  fmt 0.0%
        values: B=0.1051922629
[319] A="Received 3 SMC cycles"
    B  =SUMPRODUCT({F61,E110,E177,F231,G285},{($F$56-$D$56),($E$105),($E$166),($F$220),($H$274)}/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220,$H$274))   <- as written in B319  fmt 0.0%
        values: B=0.1158307433
[320] A="Received 4 SMC cycles"
    B  =SUMPRODUCT({F62,E111,E178,F232,G286},{($F$56-$D$56),($E$105),($E$166),($F$220),($H$274)}/SUM($B$56,$C$56,$E$56,$E$105,$E$166,$F$220,$H$274))   <- as written in B320  fmt 0.0%
        values: B=0.6538794759
[322] A="Received at least 1 cycle"
    B  =SUM(B317:B320)   <- as written in B322  fmt 0.0%
        values: B=0.9490555726
[323] A="Received at least 2 cycles"
    B  =SUM(B318:B320)   <- as written in B323  fmt 0.0%
        values: B=0.8749024821
[324] A="Received at least 3 cycles"
    B  =SUM(B319:B320)   <- as written in B324  fmt 0.0%
        values: B=0.7697102192
[325] A="Received all 4 cycles"
    B  =B320   <- as written in B325  fmt 0.0%
        values: B=0.6538794759
[327] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Togo"
[328] A="Average coverage across cycles (from post-round surveys)"
    B  =AVERAGE.WEIGHTED(B117,B105,B172,B166,B226,B220)   <- Google-only formula recovered from the export wrapper, as in B328; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.9217757218
    C:D  =AVERAGE.WEIGHTED(C117,C105,C172,C166,C226,C220,C280,C274)   <- Google-only formula recovered from the export wrapper, as in C328; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.8539673306, D=0.7816352927
    E  =AVERAGE.WEIGHTED(E226,E220,F280,F274)   <- Google-only formula recovered from the export wrapper, as in E328; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.8684589432
```
