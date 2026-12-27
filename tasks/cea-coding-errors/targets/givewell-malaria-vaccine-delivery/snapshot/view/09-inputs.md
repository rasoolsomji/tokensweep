# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Inputs" | F="unit" | G="type" | H="Overall" | O="Source" | P="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="Vaccination coverage"
[7] C="Vaccination coverage rates"
[8] E="Coverage of the 1st dose of the pentavalent vaccine, based on most recent estimates of "card-only" coverage" [note] | F="%" | G="input" | H="-" | O="Most recent DHS estimates, "vaccination card" only reported coverage"
    I:M  =INDEX('DHS Vaccination coverage'!$I:$I,MATCH(I$2&"Pentavalent 1 vaccination received"&"12-23"&"Vaccination card",'DHS Vaccination coverage'!$B:$B&'DHS Vaccination coverage'!$E:$E&'DHS Vaccination coverage'!$F:$F&'DHS Vaccination coverage'!$H:$H,0))/100   <- as written in I8  fmt 0%
        values: I=0.851, J=0.179, K=0.614, L=0.475, M=0.688
[9] E="Coverage of the 2nd dose of the pentavalent vaccine, based on most recent estimates of "card-only" coverage" [note] | F="%" | G="input" | H="-" | O="Most recent DHS estimates, "vaccination card" only reported coverage"
    I:M  =INDEX('DHS Vaccination coverage'!$I:$I,MATCH(I$2&"Pentavalent 2 vaccination received"&"12-23"&"Vaccination card",'DHS Vaccination coverage'!$B:$B&'DHS Vaccination coverage'!$E:$E&'DHS Vaccination coverage'!$F:$F&'DHS Vaccination coverage'!$H:$H,0))/100   <- as written in I9  fmt 0%
        values: I=0.838, J=0.162, K=0.545, L=0.45, M=0.667
[10] E="Coverage of the 3rd dose of the pentavalent vaccine, based on most recent estimates of "card-only" coverage" [note] | F="%" | G="input" | H="-" | O="Most recent DHS estimates, "vaccination card" only reported coverage"
    I:M  =INDEX('DHS Vaccination coverage'!$I:$I,MATCH(I$2&"Pentavalent 3 vaccination received"&"12-23"&"Vaccination card",'DHS Vaccination coverage'!$B:$B&'DHS Vaccination coverage'!$E:$E&'DHS Vaccination coverage'!$F:$F&'DHS Vaccination coverage'!$H:$H,0))/100   <- as written in I10  fmt 0%
        values: I=0.814, J=0.144, K=0.454, L=0.423, M=0.62
[12] C="Adjustments to dropout rates for malaria vaccines"
[13] E="Adjustment for dropout between the 1st and 2nd dose" | F="%" | G="input" | H="-" | O="GW guesstimate"
    I:M  entered values: I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2  fmt 0%
[14] E="Adjustment for dropout between the 2nd and 3rd dose" | F="%" | G="input" | H="-" | O="GW guesstimate"
    I:M  entered values: I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2  fmt 0%
[15] E="Dropout between malaria vaccine doses 3 and 4, relative to dropout between doses 2 and 3" | F="%" | G="input" | H="-" | O="GW guesstimate"
    I:M  entered values: I=-0.4, J=-0.4, K=-0.4, L=-0.4, M=-0.4  fmt 0%
[17] A="Costs"
[19] C="GiveWell costs"
[20] E="Grant size" | F="$" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=1000000  fmt "$"#,##0
[22] C="Factors influencing cost per child"
[23] E="Vaccine used" | F="char" | G="input" | I:M="R21"
[24] E="Costs per dose of vaccine" | F="$" | G="input" | H="-" | O="GW analysis" | P="Gavi and UNICEF announcement, GSK announcement"
    I:M  =IF(I23="RTS,S",5,2.99)   <- as written in I24  fmt "$"#,##0.00
        values: I=2.99, J=2.99, K=2.99, L=2.99, M=2.99
[25] E="Cost per dose paid by countries with Gavi accelerated transition status" | F="%" | G="input" | H="-" | O="GW analysis" | P="GW supplemental analysis"
    I:M  entered values: I=0, J=0, K=0, L=0.35, M=0  fmt 0%
[26] E="Cost per dose paid by countries with Gavi initial self-financing status" | F="$" | G="input" | H="-" | O="GW analysis" | P="GW supplemental analysis"
    I:K,M  =MIN(0.2,I24)   <- as written in I26  fmt "$"#,##0.00
        values: I=0.2, J=0.2, K=0.2, M=0.2
    L  entered values: L=0  fmt "$"#,##0.00
[27] E="Vaccine wastage" | F="%" | G="input" | O="GW analysis" [note] | P="GW supplemental calculations"
    H  entered values: H=0.1  fmt 0%
[28] E="Injection supplies costs" [note] | F="$" | G="input" | H="-" | O="GW analysis" [note] | P="GW supplemental calculations"
    I:M  =IF(I23="RTS,S", 0.04+0.04,0.04)   <- as written in I28
        values: I=0.04, J=0.04, K=0.04, L=0.04, M=0.04
[29] E="Recurring direct delivery costs per dose (excluding vaccine costs)" [note] | F="$" | G="input" | I:M="-" | O="GW analysis" [note] | P="GW supplemental calculations"
    H  entered values: H=0.5  fmt "$"#,##0.00
[30] E="Other costs of introduction, per dose" | F="$" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=1.38  fmt "$"#,##0.00
[32] A="Malaria burden data"
[34] C="Mortality rates"
[35] E="Probability of a child dying from malaria before the age of 5, GBD" | F="%" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$R:$R,MATCH(I2&"Malaria",'GBD estimates'!$L:$L&'GBD estimates'!$O:$O,0))   <- as written in I35  fmt 0.0%
        values: I=0.011445, J=0.019551, K=0.006733, L=0.01580131402, M=0.01255788315
[36] E="Probability of a child dying from any causes before the age of 5, GBD" | F="%" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$R:$R,MATCH(I2&"All causes",'GBD estimates'!$L:$L&'GBD estimates'!$O:$O,0))   <- as written in I36  fmt 0.0%
        values: I=0.05598862479, J=0.067817, K=0.061637, L=0.085552, M=0.053866
[37] E="Annual number of malaria deaths among people under age 5, GBD" | F="#" | G="input" | H="-" | O="GBD2023"
    I  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"<5 years",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I37  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=11130.09
    J:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(J2&"Malaria"&"<5 years",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in J37  (pattern 2 of 2 in this row)  fmt #,##0
        values: J=60666.62, K=8054.409, L=132641.6, M=20070.72
[38] E="Annual number of malaria deaths among people under 28 days of age, GBD" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"<28 days",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I38  fmt #,##0
        values: I=756.4445, J=2307.926, K=345.6816, L=5238.85, M=949.5908
[39] E="Annual number of deaths from any cause among people under age 5, GBD" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"All causes"&"<5 years",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I39  fmt #,##0
        values: I=54443.46, J=210436.0118, K=73743.44072, L=717728.9236, M=86140.02637
[40] E="Annual number of death from any cause among people under 28 days of age, GBD" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"All causes"&"<28 days",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I40  fmt #,##0
        values: I=20310.94452, J=58775.46063, K=26475.18854, L=242182.408, M=32455.60084
[41] E="Annual malaria mortality rate among people under age 5, GBD" | F="per 100k" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$BQ:$BQ,MATCH(I$2&"<5 years",'GBD estimates'!$BK:$BK&'GBD estimates'!$BM:$BM,0))   <- as written in I41  fmt #,##0
        values: I=251.2437594, J=415.3476038, K=143.925897, L=342.0140443, M=267.3715065
[42] E="Annual malaria mortality rate among people aged 5-14 years, GBD" | F="per 100k" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$BQ:$BQ,MATCH(I$2&"5-14 years",'GBD estimates'!$BK:$BK&'GBD estimates'!$BM:$BM,0))   <- as written in I42  fmt #,##0
        values: I=12.73562292, J=16.74186957, K=18.78690086, L=21.52891771, M=10.55200915
[43] E="Probability of a child dying from any causes before the age of 5, IGME" | F="per 1k" | G="input" | H="-" | O="IGME2024"
    I:M  =INDEX('IGME Estimates'!$W:$W,MATCH(I$2,'IGME Estimates'!$O:$O,0))   <- as written in I43  fmt #,##0.0
        values: I=74.89041, J=89.67813, K=59.41833, L=115.6494, M=48.71047
[44] E="Share of deaths occurring before age 5 that are due to malaria, IGME" | F="%" | G="input" | H="-" | O="IGME2024"
    I:M  =INDEX('IGME Estimates'!$J:$J,MATCH(I$2&"%"&"Under 5 years",'IGME Estimates'!$B:$B&'IGME Estimates'!$H:$H&'IGME Estimates'!$F:$F,0))/100   <- as written in I44  fmt 0%
        values: I=0.1599, J=0.2459, K=0.1388, L=0.1928, M=0.1499
[45] E="Share of deaths occurring between 1-59 months of age that are due to malaria, IGME" | F="%" | G="input" | H="-" | O="IGME2024"
    I:M  =INDEX('IGME Estimates'!$J:$J,MATCH(I$2&"%"&"1 to 59 months",'IGME Estimates'!$B:$B&'IGME Estimates'!$H:$H&'IGME Estimates'!$F:$F,0))/100   <- as written in I45  fmt 0%
        values: I=0.2366, J=0.3262, K=0.2446, L=0.2939, M=0.2705
[47] C="Adjustment for other sources"
[48] E="Weight on IHME mortality estimates" | F="%" | G="input" | I:M="-" | O="GW analysis"
    H  entered values: H=0.5  fmt 0%
[49] E="Weight on IGME mortality estimates" | F="%" | G="input" | I:M="-" | O="GW analysis"
    H  entered values: H=0.5  fmt 0%
[51] C="Age distribution of malaria mortality (Carneiro et al 2010)"
[52] E="Share of u5 malaria mortality for children under 6 months (high transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.212  fmt 0%
[53] E="Share of u5 malaria mortality for children aged 6-11 months (high transmission settings)" | F="%" | G="input"
    H  entered values: H=0.2403  fmt 0%
[54] E="Share of u5 malaria mortality for children aged 12-18 months (high transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.1755  fmt 0%
[55] E="Share of u5 malaria mortality for children aged 19-30 months (high transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.2008  fmt 0%
[56] E="Share of u5 malaria mortality for children aged 31-42 months (high transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.0985  fmt 0%
[57] E="Share of u5 malaria mortality for children aged 43-54 months (high transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.0545  fmt 0%
[58] E="Share of u5 malaria mortality for children aged 55-59 months (high transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.0184  fmt 0%
[59] E="Share of u5 malaria mortality for children under 6 months (medium transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.0757  fmt 0%
[60] E="Share of u5 malaria mortality for children aged 6-11 months (medium transmission settings)" | F="%" | G="input"
    H  entered values: H=0.1618  fmt 0%
[61] E="Share of u5 malaria mortality for children aged 12-18 months (medium transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.1613  fmt 0%
[62] E="Share of u5 malaria mortality for children aged 19-30 months (medium transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.2562  fmt 0%
[63] E="Share of u5 malaria mortality for children aged 31-42 months (medium transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.1763  fmt 0%
[64] E="Share of u5 malaria mortality for children aged 43-54 months (medium transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.1219  fmt 0%
[65] E="Share of u5 malaria mortality for children aged 55-59 months (medium transmission settings)" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="Repetitive savings analysis"
    H  entered values: H=0.0468  fmt 0%
[67] C="Malaria mortalities (from GBD)"
[68] E="Number of malaria deaths for children under 1 month" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"<28 days",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I68  fmt #,##0
        values: I=756.4445, J=2307.926, K=345.6816, L=5238.85, M=949.5908
[69] E="Number of malaria deaths for children aged 1-5 months" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"1-5 months",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I69  fmt #,##0
        values: I=1717.994, J=10650.16, K=1621.068, L=13908.27, M=3641.554
[70] E="Number of malaria deaths for children aged 6-11 months" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"6-11 months",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I70  fmt #,##0
        values: I=1976.45, J=15293.35, K=2232.292, L=22636.51, M=5032.922
[71] E="Number of malaria deaths for children aged 12-23 months" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"12-23 months",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I71  fmt #,##0
        values: I=2354.476, J=9573.344, K=1343.785, L=24876.9, M=4255.276
[72] E="Number of malaria deaths for children aged 2-4 years" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"2-4 years",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I72  fmt #,##0
        values: I=4324.723, J=22841.83, K=2511.582, L=65981.07, M=6191.373
[73] E="Number of malaria deaths for children under 5" | F="#" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"<5 years",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I73  fmt #,##0
        values: I=11130.09, J=60666.62, K=8054.409, L=132641.6, M=20070.72
[74] E="Number of malaria deaths in entire population" | F="#" | G="input" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$AU:$AU,MATCH(I$2&"Malaria"&"All Ages",'GBD estimates'!$AO:$AO&'GBD estimates'!$AR:$AR&'GBD estimates'!$AQ:$AQ,0))   <- as written in I74  fmt #,##0
        values: I=21127.63948, J=74976.96572, K=16272.51954, L=216719.3997, M=25386.14511
[76] C="Adjusting for deaths averted by seasonal malaria chemoprevention (SMC)" [note]
[77] E="Proportion of children vaccinated that are already covered by SMC" | F="%" | G="input" | H="-" | O="GW guesstimate"
    I:M  entered values: I=1, J=0, K=0.08, L=0.75, M=0.04  fmt 0%
[78] E="Malaria-attributable deaths averted by SMC per year among children under age 5 living in areas where SMC is implemented" | F="per 1k" | G="input" | H="-" | J="-" | O="GW Analysis" | P="Internal burden analysis (unpublished)"
    I,K  entered values: I=1.1, K=0.9  fmt 0.0
    L:M  entered values: L=2.5, M=0.9  fmt #,##0.0
[79] E="Proportion of deaths averted by SMC that are already captured by the mortality estimates" | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[81] C="Malaria incidence among people under age 15"
[82] E="Malaria incidence among people under 5 years" | F="per 100k" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$CM:$CM,MATCH(I$2&"Under 5",'GBD estimates'!$CI:$CI&'GBD estimates'!$CH:$CH,0))   <- as written in I82  fmt #,##0
        values: I=71846.825, J=83147.275, K=80222.017, L=79093.6, M=62958.34
[83] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-" | O="GBD2023"
    I:M  =INDEX('GBD estimates'!$CM:$CM,MATCH(I$2&"5 to 14",'GBD estimates'!$CI:$CI&'GBD estimates'!$CH:$CH,0))   <- as written in I83  fmt #,##0
        values: I=31151.56, J=34122.312, K=33848.31, L=33024.86, M=26301.768
[85] C="Malaria transmission intensity"
[86] E="Malaria transmission intensity" | F="char" | G="input" | H="-" | I:M="Medium" | O="GW guesstimate"
[88] A="Outcomes"
[90] C="Mortality reduction among people under age 5"
[91] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-12 months after primary series" | F="%" | G="input" | I:M="-" | O="RTS,S Clinical Partnership 2011"
    H  entered values: H=0.551  fmt 0%
[92] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-6 months after primary series" | F="%" | G="input" | O="WHO RTS,S full evidence report" [note]
    H  entered values: H=0.676  fmt 0%
[93] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-6 months after primary series, high transmission" | F="%" | G="input" | O="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note]
    H  entered values: H=0.62  fmt 0%
[94] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-6 months after primary series, low/moderate transmission" | F="%" | G="input" | O="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note]
    H  entered values: H=0.746  fmt 0%
[95] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 6-18 months after primary series, high transmission" | F="%" | G="input" | O="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note]
    H  entered values: H=0.279  fmt 0%
[96] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 6-18 months after primary series, low/moderate transmission" | F="%" | G="input" | O="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note]
    H  entered values: H=0.446  fmt 0%
[97] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, over 18 months after primary series, high transmission" | F="%" | G="input" | O="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note]
    H  entered values: H=0.05  fmt 0%
[98] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, over 18 months after primary series, low/moderate transmission" | F="%" | G="input" | O="Case-control studies of the effectiveness of the RTS,S/AS01 malaria vaccine against hospital admission with severe malaria, and associations with safety signals" [note]
    H  entered values: H=0.248  fmt 0%
[99] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-18 months after primary series" | F="%" | G="input" | I:M="-" | O="RTS,S Clinical Partnership 2015"
    H  entered values: H=0.451  fmt 0%
[100] E="Efficacy of RTS,S malaria vaccine, 19-30 months after primary series, three dose group" [note] | F="%" | G="input" | I:M="-" | O="RTS,S Clinical Partnership 2015"
    H  entered values: H=0.161  fmt 0%
[101] E="Efficacy of RTS,S malaria vaccine, 31-46 months after primary series, three dose group" [note] | F="%" | G="input" | I:M="-" | O="RTS,S Clinical Partnership 2015"
    H  entered values: H=0.029  fmt 0%
[102] E="Efficacy of RTS,S malaria vaccine, 19-30 months after primary series, four dose group" | F="%" | G="input" | I:M="-" | O="RTS,S Clinical Partnership 2015"
    H  entered values: H=0.374  fmt 0%
[103] E="Efficacy of RTS,S malaria vaccine, 31-46 months after primary series, four dose group" | F="%" | G="input" | I:M="-" | O="RTS,S Clinical Partnership 2015"
    H  entered values: H=0.123  fmt 0%
[104] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 0-12 months after primary series, standard sites" [note] | F="%" | G="input" | I:M="-" | O="Datoo et al 2024"
    H  entered values: H=0.67  fmt 0%
[105] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 1–3 months after primary series, standard sites" | F="%" | G="input" | I:M="-" | O="Datoo et al 2024"
    H  entered values: H=0.79  fmt 0%
[106] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 4–6 months after primary series, standard sites" | F="%" | G="input" | I:M="-" | O="Datoo et al 2024"
    H  entered values: H=0.68  fmt 0%
[107] E="Efficacy of R21 vaccine against multiple episodes of clinical malaria, 10–12 months after primary series, standard sites" | F="%" | G="input" | I:M="-" | O="Datoo et al 2024"
    H  entered values: H=0.63  fmt 0%
[108] E="Partial efficacy from receiving 2 doses (relative to receiving 3), 0-6 months after receiving the second dose" | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.4  fmt 0%
[109] E="Weight on the 6–18 month window for months 7–12 after primary series" | F="%" | G="input" | O="GW guesstimate"
    H  entered values: H=0.8  fmt 0%
[110] E="Weight on the 18+ month window for months 13–24" | F="%" | G="input" | O="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[111] E="Weight on the 18+ month window for months 25–36" | F="%" | G="input" | O="GW guesstimate"
    H  entered values: H=1  fmt 0%
[112] E="Share of the year-2 dose-4 increment left in months 37–48" | F="%" | G="input" | O="GW guesstimate"
    H  entered values: H=0.5  fmt 0%
[113] E="Internal validity adjustment" | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[114] E="External validity adjustment" | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=-0.15  fmt 0%
[115] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=1  fmt 0%
[116] E="Indirect malaria deaths per direct malaria death based on Price et al. 2018" | F="#" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0.75  fmt 0.00
[117] E="Share of deaths in children 1 to 59 months of age due to causes other than malaria in Price et al. 2018 study contexts" | F="%" | G="input" | I:M="-" | O="GW calculation"
    H  entered values: H=0.85  fmt 0%
[119] C="Mortality reduction among people over age 5" [note]
[120] E="Reduction in malaria incidence among the SMC-eligible population found in Cisse et al. 2016" [note] | F="%" | G="input" | I:M="-" | O="Cisse et al. 2016"
    H  entered values: H=0.6  fmt 0%
[121] E="Reduction in malaria incidence among the population too old to be eligible for SMC found in Cisse et al. 2016" [note] | F="%" | G="input" | I:M="-" | O="Cisse et al. 2016"
    H  entered values: H=0.26  fmt 0%
[122] E="Adjustment for differences in program coverage and transmission intensity in the populations studied by the Cisse et al. 2016 trial and the populations targeted by grantee programs" [note] | F="%" | G="input" | I:M="-" | O="GW analysis" | P="GW's malaria vaccines indirect effects analysis"
    H  entered values: H=-0.69  fmt 0%
[124] C="Population estimates" [note]
[125] E="National population under 5 years" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="under 5")   <- Google-only formula recovered from the export wrapper, as in I125; the stored result is all the export keeps  fmt #,##0
        values: I=4044957.311, J=13629465.15, K=5105036.17, L=33521637.83, M=7089749.816
[126] E="National population age 5 to 14" | F="#" | G="input" | H="-" | O="GBD 2019"
    I:M  =FILTER('GBD estimates'!$H$4:$H$2400,'GBD estimates'!$B$4:$B$2400=I$2,'GBD estimates'!$D$4:$D$2400="5-14 years")   <- Google-only formula recovered from the export wrapper, as in I126; the stored result is all the export keeps  fmt #,##0
        values: I=6348445.622, J=24065680.16, K=8658112.544, L=60226436.53, M=11987722.12
[128] C="Long-term income increases for people under age 15"
[129] E="Increase in annual income per malaria case averted among people under age 15" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's analysis of malaria income effect size"
    H  entered values: H=0.00645  fmt 0.0%
[130] E="Average number of years between getting vaccinated and the beginning of long-term benefits" [note] | F="#" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=15  fmt 0.0
[131] E="Discount rate for future benefits" | F="%" | G="input" | I:M="-" | O="GW analysis" | P="GW's moral weights and discount rate"
    H  entered values: H=0.04  fmt 0.0%
[132] E="Expected number of years the long-term benefits of gettiong vaccinated will last" [note] | F="#" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=40  fmt 0
[133] E="Multiplier for resource sharing within households" [note] | F="#" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis on estimating multiplier for benefits experienced by other household members"
    H  entered values: H=2  fmt #,##0
[135] A="Value of outcomes"
[137] C="Value of outcomes"
[138] E="Value assigned to averting a malaria-attributable death of a person under age 5" | F="UoV" | G="input" | I:M="-" | O="GW value judgment" | P="GW's moral weights and discount rate"
    H  entered values: H=116.25262  fmt 0
[139] E="Value assigned to averting a malaria-attributable death of a person age 5 or older" | F="UoV" | G="input" | I:M="-" | O="GW value judgment" | P="GW's moral weights and discount rate"
    H  entered values: H=73.1914  fmt 0
[140] E="Value assigned to increasing ln(consumption) by one unit for one person for one year" | F="UoV" | G="input" | I:M="-" | O="GW value judgment" | P="GW's moral weights and discount rate"
    H  =1/ln(2)   <- as written in H140  fmt 0.0
        values: H=1.442695041
[142] A="Summary of outcomes and initial cost-effectiveness (before final adjustments)"
[144] C="Cost-effectiveness benchmark"
[145] E="Value generated per dollar donated, our benchmark" | F="UoV" | G="input" | I:M="-" | O="GW analysis" | P="GiveWell, Cost-effectiveness benchmark - November 2025 (public)"
    H  entered values: H=0.00333  fmt 0.000
[147] A="Adjustments"
[149] C="Supplemental grantee-level adjustments" [note]
[150] D="Risk of wastage"
[151] E="Double treatment" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[152] E="Ineffective goods" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[153] E="Goods purchased and left in storage until they expire / cash doesn't receive recipients or is taken back from them inappropriately" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[154] D="Quality of monitoring and evaluation"
[155] E="Misappropriation without monitoring results" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[156] E="False monitoring results" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[157] D="Confidence in funds being used for intended purpose"
[158] E="Change of priorities" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[159] E="Non-funding bottlenecks" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[160] E="Within-org fungibility" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[161] D="Total grantee-level adjustements" | F="%" | G="calc"
    H  =sum(H151:H160)   <- as written in H161  fmt 0%
        values: H=0
[163] C="Supplemental intervention-level adjustments" [note]
[164] E="Malaria morbidity" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[165] E="Short-term anemia effects" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.09  fmt 0%
[166] E="Investment of income increases" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.05  fmt 0%
[167] E="Drug resistance" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[168] E="Subnational adjustments" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[169] E="Treatment costs averted from prevention" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0.2  fmt 0%
[170] E="Serious adverse events due to side effects of treatment" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=-0.03  fmt 0%
[171] E="Rebound effects / decreased immunity development" | F="%" | G="input" | I:M="-" | O="GW guesstimate" | P="GW's supplemental intervention-level adjustments"
    H  entered values: H=0  fmt 0%
[172] E="Total supplemental intervention-level adjustments" | F="%" | G="calc" | I:M="-"
    H  =SUM(H164:H171)   <- as written in H172  fmt 0%
        values: H=0.4
[174] A="Leverage and funging adjustment"
[176] C="Probability of scenarios in the absence of philanthropic funding"
[177] E="Scenario 1: Domestic governments would replace the grantee's costs" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[178] E="Scenario 2: Other actor(s) would replace the grantee's costs" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[179] E="Scenario 3: Other actors' upstream costs would stay the same (downstream costs would shrink in proportion to the total size of the program)" [note] | F="%" | G="input" | I:M="-" | O="GW guesstimate"
    H  entered values: H=0  fmt 0%
[181] C="Counterfactual value of spending from non-philanthropic actors"
[182] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input" | I:M="-" | O="GW analysis" | P="GW's analysis of the counterfactual value of other actors' spending"
    H  entered values: H=0.0051  fmt 0.000
[183] E="Counterfactual value per dollar spent by the Global Fund" [note] | F="UoV" | G="input" | I:M="-" | O="GW analysis"
    H  =H184   <- as written in H183  fmt 0.000
        values: H=0.01665
[184] E="Counterfactual value per dollar spent by Gavi" [note] | F="UoV" | G="input" | I:M="-" | O="GW analysis"
    H  =H145*5   <- as written in H184  fmt 0.000
        values: H=0.01665
```
