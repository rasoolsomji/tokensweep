# Malaria mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for the effect size of vaccination campaigns" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="Malaria mortality in children under 5"
[7] C="Malaria mortalities for children under 5"
[8]
    E:M  =Inputs!E35   <- as written in E8
        values: E=Probability of a child dying from malari…, F=%, G=input, H=-, I=0.011445, J=0.019551, K=0.006733, L=0.01580131402, M=0.01255788315
[9]
    E:M  =Inputs!E37   <- as written in E9
        values: E=Annual number of malaria deaths among pe…, F=#, G=input, H=-, I=11130.09, J=60666.62, K=8054.409, L=132641.6, M=20070.72
[10]
    E:M  =Inputs!E39   <- as written in E10
        values: E=Annual number of deaths from any cause a…, F=#, G=input, H=-, I=54443.46, J=210436.0118, K=73743.44072, L=717728.9236, M=86140.02637
[11] E="Share of deaths occurring before age 5 that are due to malaria, GBD" | F="%" | G="calc"
    H  =Inputs!H42   <- as written in H11  (pattern 1 of 2 in this row)  fmt 0
        values: H=-
    I:M  =I9/I10   <- as written in I11  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.204433921, J=0.2882901053, K=0.1092220396, L=0.1848073773, M=0.2330010896
[12]
    E:M  =Inputs!E44   <- as written in E12
        values: E=Share of deaths occurring before age 5 t…, F=%, G=input, H=-, I=0.1599, J=0.2459, K=0.1388, L=0.1928, M=0.1499
[13] E="Weight put on IHME" | F="%" | G="input"
    H:M  =Inputs!H48   <- as written in H13  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-
[14] E="Weight put on IGME" | F="%" | G="input"
    H:M  =Inputs!H49   <- as written in H14  fmt 0%
        values: H=0.5, I=-, J=-, K=-, L=-, M=-
[15] E="Adjustment for differences between the estimated share of deaths among people under age 5 that are caused by malaria in GBD and other sources" | F="%" | G="calc" | H="-"
    I:M  =(I11*$H13+I12*$H14)/I11-1   <- as written in I15  fmt 0%
        values: I=-0.1089200872, J=-0.07351987558, K=0.1354028937, L=0.02162419811, M=-0.1783276845
[16]
    E:M  =Inputs!E36   <- as written in E16
        values: E=Probability of a child dying from any ca…, F=%, G=input, H=-, I=0.05598862479, J=0.067817, K=0.061637, L=0.085552, M=0.053866
[17]
    E:M  =Inputs!E43   <- as written in E17
        values: E=Probability of a child dying from any ca…, F=per 1k, G=input, H=-, I=74.89041, J=89.67813, K=59.41833, L=115.6494, M=48.71047
[18] E="Adjustment for differences between all-cause mortality estimates for people under age 5 in GBD 2021 and other sources" | F="%" | G="calc" | H="-"
    I:M  =(I16*$H13+I17/1000*$H14)/I16-1   <- as written in I18  fmt 0%
        values: I=0.1688002276, J=0.1611773597, K=-0.01799787465, L=0.1759012063, M=-0.04785514053
[19] E="Estimated probability of a child dying from malaria before the age of 5 (adjusted for different sources)" | F="%" | G="calc" | H="-"
    I:M  =I8*(1+I15)*(1+I18)   <- as written in I19  fmt 0.0%
        values: I=0.01191990346, J=0.02103311722, K=0.007507079913, L=0.01898257878, M=0.009824673335
[21] C="Adjustment for indirect deaths and SMC"
[22]
    E:M  =Inputs!E41   <- as written in E22
        values: E=Annual malaria mortality rate among peop…, F=per 100k, G=input, H=-, I=251.2437594, J=415.3476038, K=143.925897, L=342.0140443, M=267.3715065
[23]
    E:M  =Inputs!E125   <- as written in E23
        values: E=National population under 5 years, F=#, G=input, H=-, I=4044957.311, J=13629465.15, K=5105036.17, L=33521637.83, M=7089749.816
[24]
    E:M  =Inputs!E116   <- as written in E24
        values: E=Indirect malaria deaths per direct malar…, F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-
[25]
    E:M  =Inputs!E117   <- as written in E25
        values: E=Share of deaths in children 1 to 59 mont…, F=%, G=input, H=0.85, I=-, J=-, K=-, L=-, M=-
[26]
    E:M  =Inputs!E38   <- as written in E26
        values: E=Annual number of malaria deaths among pe…, F=#, G=input, H=-, I=756.4445, J=2307.926, K=345.6816, L=5238.85, M=949.5908
[27]
    E:M  =Inputs!E40   <- as written in E27
        values: E=Annual number of death from any cause am…, F=#, G=input, H=-, I=20310.94452, J=58775.46063, K=26475.18854, L=242182.408, M=32455.60084
[28] E="Share of deaths occurring between 1-59 months of age that are due to malaria, GBD" | F="%" | G="calc" | H="-"
    I:M  =(I9-I26)/(I10-I27)   <- as written in I28  fmt 0%
        values: I=0.3039226777, J=0.3847981137, K=0.1630846719, L=0.2679080717, M=0.3561764704
[29]
    E:M  =Inputs!E45   <- as written in E29
        values: E=Share of deaths occurring between 1-59 m…, F=%, G=input, H=-, I=0.2366, J=0.3262, K=0.2446, L=0.2939, M=0.2705
[30] E="Share of deaths occurring between 1-59 months of age that are due to malaria, best guess" | F="%" | G="calc" | H="-"
    I:M  =(I28*$H13+I29*$H14)   <- as written in I30  fmt 0%
        values: I=0.2702613389, J=0.3554990569, K=0.203842336, L=0.2809040358, M=0.3133382352
[31] E="Share of deaths occurring between 1-59 months of age that are due to causes other than malaria, best guess" | F="%" | G="calc" | H="-"
    I:M  =1-I30   <- as written in I31  fmt 0%
        values: I=0.7297386611, J=0.6445009431, K=0.796157664, L=0.7190959642, M=0.6866617648
[32] E="Adjusted indirect deaths estimates" | F="#" | G="calc" | H="-"
    I:M  =$H$24*(1+(I31/$H$25-1))   <- as written in I32  fmt #,##0.00
        values: I=0.643887054, J=0.5686773028, K=0.7024920565, L=0.634496439, M=0.6058780278
[33] E="Annual estimated malaria-attributable mortality in children under 5 (including indirect deaths, before SMC adjustments)" | F="%" | G="calc" | H="-"
    I:M  =I22*(1+$H24)/100000   <- as written in I33  fmt 0.00%
        values: I=0.004396765789, J=0.007268583066, K=0.002518703198, L=0.005985245775, M=0.004679001364
[34]
    E:M  =Inputs!E77   <- as written in E34
        values: E=Proportion of children vaccinated that a…, F=%, G=input, H=-, I=1, J=0, K=0.08, L=0.75, M=0.04
[35]
    E:M  =Inputs!E78   <- as written in E35
        values: E=Malaria-attributable deaths averted by S…, F=per 1k, G=input, H=-, I=1.1, J=-, K=0.9, L=2.5, M=0.9
[36]
    E:M  =Inputs!E79   <- as written in E36
        values: E=Proportion of deaths averted by SMC that…, F=%, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-
[37] E="Malaria-attributable mortality reduction among children targeted with seasonal malaria chemoprevention (SMC) that is not already accounted for in our mortality estimates" | F="ppt" | G="calc" | H="-"
    I:M  =If(I35="-",0, I34*I35/1000*$H$36)   <- as written in I37  fmt 0.00%
        values: I=0.00055, J=0, K=3.6e-05, L=0.0009375, M=1.8e-05
[38] E="Share of annual under-5 mortality averted by SMC that is not accounted for in our mortality estimates" [note] | F="%" | G="calc" | H="-"
    I:M  =I37/I33   <- as written in I38  fmt 0%
        values: I=0.1250919486, J=0, K=0.01429306955, L=0.1566351718, M=0.003846974728
[39] E="Estimated probability of a child dying from malaria before the age of 5 (including indirect deaths, after SMC adjustments)" | G="calc" | H="-"
    I:M  =I19*(1+I32)*(1-I38)   <- as written in I39  fmt 0.0%
        values: I=0.01714380139, J=0.03299417358, K=0.01259806786, L=0.02616704461, M=0.01571653244
[41] A="Mortality breakdown by age"
[43] C="Malaria transmission intensity"
[44] E="Malaria transmission intensity" | F="char" | G="input" | H="-"
    I:M  =Inputs!I86   <- as written in I44  fmt #,##0
        values: I=Medium, J=Medium, K=Medium, L=Medium, M=Medium
[46] C="Age distribution of malaria mortality (Carneiro et al 2010)"
[47] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E52   <- as written in E47
        values: E=Share of u5 malaria mortality for childr…, H=0.212
[48] E="Share of u5 malaria mortality for children aged 6-11 months (high transmission settings)" | F="%" | G="input"
    H  =Inputs!H53   <- as written in H48  fmt 0%
        values: H=0.2403
[49] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E54   <- as written in E49
        values: E=Share of u5 malaria mortality for childr…, H=0.1755
[50] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E55   <- as written in E50
        values: E=Share of u5 malaria mortality for childr…, H=0.2008
[51] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E56   <- as written in E51
        values: E=Share of u5 malaria mortality for childr…, H=0.0985
[52] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E57   <- as written in E52
        values: E=Share of u5 malaria mortality for childr…, H=0.0545
[53] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E58   <- as written in E53
        values: E=Share of u5 malaria mortality for childr…, H=0.0184
[54]
    E:M  =Inputs!E59   <- as written in E54
        values: E=Share of u5 malaria mortality for childr…, F=%, G=input, H=0.0757, I=-, J=-, K=-, L=-, M=-
[55] E="Share of u5 malaria mortality for children aged 6-11 months (medium transmission settings)" | F="%" | G="input"
    H  =Inputs!H60   <- as written in H55  fmt 0%
        values: H=0.1618
[56]
    E:M  =Inputs!E61   <- as written in E56
        values: E=Share of u5 malaria mortality for childr…, F=%, G=input, H=0.1613, I=-, J=-, K=-, L=-, M=-
[57]
    E:M  =Inputs!E62   <- as written in E57
        values: E=Share of u5 malaria mortality for childr…, F=%, G=input, H=0.2562, I=-, J=-, K=-, L=-, M=-
[58]
    E:M  =Inputs!E63   <- as written in E58
        values: E=Share of u5 malaria mortality for childr…, F=%, G=input, H=0.1763, I=-, J=-, K=-, L=-, M=-
[59]
    E:M  =Inputs!E64   <- as written in E59
        values: E=Share of u5 malaria mortality for childr…, F=%, G=input, H=0.1219, I=-, J=-, K=-, L=-, M=-
[60]
    E:M  =Inputs!E65   <- as written in E60
        values: E=Share of u5 malaria mortality for childr…, F=%, G=input, H=0.0468, I=-, J=-, K=-, L=-, M=-
[62] C="Age distribution of annual malaria deaths (GBD)"
[63] E="Number of malaria deaths for children under 1 month" | F="#" | G="input" | H="-"
    I:M  =Inputs!I68   <- as written in I63  fmt #,##0
        values: I=756.4445, J=2307.926, K=345.6816, L=5238.85, M=949.5908
[64] E="Number of malaria deaths for children aged 1-5 months" | F="#" | G="input" | H="-"
    I:M  =Inputs!I69   <- as written in I64  fmt #,##0
        values: I=1717.994, J=10650.16, K=1621.068, L=13908.27, M=3641.554
[65] E="Number of malaria deaths for children aged 6-11 months" | F="#" | G="input" | H="-"
    I:M  =Inputs!I70   <- as written in I65  fmt #,##0
        values: I=1976.45, J=15293.35, K=2232.292, L=22636.51, M=5032.922
[66] E="Number of malaria deaths for children aged 12-23 months" | F="#" | G="input" | H="-"
    I:M  =Inputs!I71   <- as written in I66  fmt #,##0
        values: I=2354.476, J=9573.344, K=1343.785, L=24876.9, M=4255.276
[67] E="Number of malaria deaths for children aged 24-59 months" | F="#" | G="input" | H="-"
    I:M  =Inputs!I72   <- as written in I67  fmt #,##0
        values: I=4324.723, J=22841.83, K=2511.582, L=65981.07, M=6191.373
[68] E="Total number of malaria deaths for children under 5" | F="#" | G="calc" | H="-"
    I:M  =sum(I63:I67)   <- as written in I68  fmt #,##0
        values: I=11130.0875, J=60666.61, K=8054.4086, L=132641.6, M=20070.7158
[70] C="Implied share of malaria deaths among u5 malaria deaths (GBD)"
[71] E="Share of u5 malaria mortality for children under 6 months" | F="#" | G="calc" | H="-"
    I:M  =sum(I63:I64)/I68   <- as written in I71  fmt 0%
        values: I=0.2223197706, J=0.2135950237, K=0.2441829931, L=0.1443522997, M=0.2287484336
[72] E="Share of u5 malaria mortality for children aged 6-11 months" | F="#" | G="calc" | H="-"
    I:M  =I65/I68   <- as written in I72  fmt 0%
        values: I=0.1775772203, J=0.2520884223, K=0.2771515714, L=0.170659205, M=0.2507594672
[73] E="Share of u5 malaria mortality for children aged 12-18 months" [note] | F="#" | G="calc" | H="-"
    I:M  =(I66/2)/I68   <- as written in I73  fmt 0%
        values: I=0.1057707767, J=0.07890126051, K=0.08341922211, L=0.09377487907, M=0.1060070812
[74] E="Share of u5 malaria mortality for children aged 19-30 months" [note] | F="#" | G="calc" | H="-"
    I:M  =SUM(I66/2,I67/6)/I68   <- as written in I74  fmt 0%
        values: I=0.1705310193, J=0.1416535993, K=0.1353903873, L=0.1766813353, M=0.1574200707
[75] E="Share of u5 malaria mortality for children aged 31-42 months" [note] | F="#" | G="calc" | H="-"
    I:M  =I67/(3*I68)   <- as written in I75  fmt 0%
        values: I=0.1295204852, J=0.1255046777, K=0.1039423304, L=0.1658129124, M=0.1028259789
[76] E="Share of u5 malaria mortality for children aged 43-54 months" [note] | F="#" | G="calc" | H="-"
    I:M  =I67/(3*I68)   <- as written in I76  fmt 0%
        values: I=0.1295204852, J=0.1255046777, K=0.1039423304, L=0.1658129124, M=0.1028259789
[77] E="Share of u5 malaria mortality for children aged 55-59 months" [note] | F="#" | G="calc" | H="-"
    I:M  =I67/(6*I68)   <- as written in I77  fmt 0%
        values: I=0.0647602426, J=0.06275233883, K=0.05197116521, L=0.08290645619, M=0.05141298947
[79] C="Final estimated age distribution of malaria deaths for children under 5" [note]
[80] E="Share of u5 malaria mortality for children under 6 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I71,$H47),Average($H54,I71))   <- as written in I80  fmt 0%
        values: I=0.1490098853, J=0.1446475118, K=0.1599414966, L=0.1100261499, M=0.1522242168
[81] E="Share of u5 malaria mortality for children aged 6-11 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I72,$H48),Average($H55,I72))   <- as written in I81  fmt 0%
        values: I=0.1696886102, J=0.2069442111, K=0.2194757857, L=0.1662296025, M=0.2062797336
[82] E="Share of u5 malaria mortality for children aged 12-18 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I73,$H49),Average($H56,I73))   <- as written in I82  fmt 0%
        values: I=0.1335353884, J=0.1201006303, K=0.1223596111, L=0.1275374395, M=0.1336535406
[83] E="Share of u5 malaria mortality for children aged 19-30 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I74,$H50),Average($H57,I74))   <- as written in I83  fmt 0%
        values: I=0.2133655097, J=0.1989267997, K=0.1957951937, L=0.2164406676, M=0.2068100353
[84] E="Share of u5 malaria mortality for children aged 31-42 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I75,$H51),Average($H58,I75))   <- as written in I84  fmt 0%
        values: I=0.1529102426, J=0.1509023388, K=0.1401211652, L=0.1710564562, M=0.1395629895
[85] E="Share of u5 malaria mortality for children aged 43-54 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I76,$H52),Average($H59,I76))   <- as written in I85  fmt 0%
        values: I=0.1257102426, J=0.1237023388, K=0.1129211652, L=0.1438564562, M=0.1123629895
[86] E="Share of u5 malaria mortality for children aged 55-59 months" | F="%" | G="calc" | H="-"
    I:M  =IF(I$44="High",average(I77,$H53),Average($H60,I77))   <- as written in I86  fmt 0%
        values: I=0.0557801213, J=0.05477616942, K=0.0493855826, L=0.0648532281, M=0.04910649473
[88] A="Malaria mortality in children over 5"
[90] E="Number of malaria deaths among children under 5 (without correcting for indirect deaths and SMC)" | F="#" | G="input" | H="-"
    I:M  =Inputs!I73   <- as written in I90  fmt #,##0
        values: I=11130.09, J=60666.62, K=8054.409, L=132641.6, M=20070.72
[91] E="Total malaria mortalities per year (without correcting for indirect deaths and SMC)" | F="#" | G="input" | H="-"
    I:M  =Inputs!I74   <- as written in I91  fmt #,##0
        values: I=21127.63948, J=74976.96572, K=16272.51954, L=216719.3997, M=25386.14511
[92] E="Malaria mortalities per year among people over age 5" | F="#" | G="calc" | H="-"
    I:M  =I91-I90   <- as written in I92  fmt #,##0
        values: I=9997.54948, J=14310.34572, K=8218.11054, L=84077.7997, M=5315.42511
[93] E="Malaria mortalities among people over age 5 per malaria mortality among childre under age 5" | F="#" | G="calc" | H="-"
    I:M  =I92/I90   <- as written in I93  fmt #,##0.0
        values: I=0.8982451606, J=0.235885001, K=1.020324463, L=0.6338720258, M=0.2648347996
```
