# Effect on malaria mortality

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for the effect size of vaccination campaigns" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xcash" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="Malaria mortality among the vaccine-eligible population"
[7] C="Malaria mortalities per year"
[8]
    E:M  =Inputs!E24   <- as written in E8
        values: E=Annual malaria mortality rate among peop…, F=per 100k, G=input, H=-, I=405.3286161, J=323.4018915, K=175.4866986, L=285.2966994, M=245.2239618
[9]
    E:M  =Inputs!E27   <- as written in E9
        values: E=Malaria mortalities per year among peopl…, F=#, G=input, H=-, I=683.0121005, J=3092.749079, K=356.2081539, L=4224.06604, M=1000.24333
[10]
    E:M  =Inputs!E28   <- as written in E10
        values: E=Malaria mortalities per year among peopl…, F=#, G=input, H=-, I=5135.61437, J=17514.10972, K=4677.58005, L=22863.38504, M=7448.549928
[11]
    E:M  =Inputs!E29   <- as written in E11
        values: E=Malaria mortalities per year among peopl…, F=#, G=input, H=-, I=10576.74302, J=23471.0893, K=3924.87123, L=68548.67523, M=8936.972122
[12] E="Annual malaria deaths among people under age 5" | F="#" | G="calc" | H="-"
    I:M  =SUM(I9:I11)   <- as written in I12  fmt #,##0
        values: I=16395.36949, J=44077.9481, K=8958.659434, L=95636.12631, M=17385.76538
[13]
    E:M  =Inputs!E30   <- as written in E13
        values: E=Total malaria mortalities per year, F=#, G=input, H=-, I=26304.7468, J=57160.15456, K=20527.64862, L=191106.0925, M=22586.59252
[14] E="Share of children under 12 months that are 5 months and older" | F="#" | G="calc" | I:M="-"
    H  =7/12   <- as written in H14  fmt 0%
        values: H=0.5833333333
[15] E="Annual malaria deaths that occur in 5-59 months old" | F="#" | G="calc"
    I:M  =I11+($H14*SUM(I9:I10))   <- as written in I15  fmt #,##0
        values: I=13970.94179, J=35491.75693, K=6861.247682, L=84349.68836, M=13865.43486
[16]
    E:M  =Inputs!E48   <- as written in E16
        values: E=Indirect malaria deaths per direct malar…, F=#, G=input, H=0.75, I=-, J=-, K=-, L=-, M=-
[17] E="Implied population of people under age 5" | F="#" | G="calc" | H="-"
    I:M  =I12/I8*100000   <- as written in I17  fmt #,##0
        values: I=4044957.311, J=13629465.15, K=5105036.168, L=33521637.83, M=7089749.816
[18] E="Share of children under 5 years that are 5 months and older" | F="#" | G="calc" | I:M="-"
    H  =(4+H14)/5   <- as written in H18  fmt 0%
        values: H=0.9166666667
[19] E="Estimated population of 5-59-month olds" [note] | F="#" | G="calc" | H="-"
    I:M  =$H18*I17   <- as written in I19  fmt #,##0
        values: I=3707877.535, J=12493676.39, K=4679616.488, L=30728168.01, M=6498937.331
[20] E="Estimated malaria-attributable mortality rate among 5-59-month olds (before SMC adjustments)" | F="#" | G="calc" | H="-"
    I  =I15/I19*(1+$H16)   <- as written in I20  (pattern 1 of 2 in this row)  fmt 0.00%
        values: I=0.006593839173
    J:M  =J15/J19 *(1+$H16)   <- as written in J20  (pattern 2 of 2 in this row)  fmt 0.00%
        values: J=0.004971360927, K=0.002565847752, L=0.004803799386, M=0.003733612091
[21]
    E:F,H:M  =Inputs!E33   <- as written in E21  (pattern 1 of 2 in this row)
        values: E=Proportion of children targeted for vacc…, F=%, H=-, I=0.95, J=0, K=0.2, L=0.6, M=0.05
    G  =Inputs!G45   <- as written in G21  (pattern 2 of 2 in this row)
        values: G=input
[22]
    E:F,H:M  =Inputs!E34   <- as written in E22  (pattern 1 of 2 in this row)
        values: E=Malaria-attributable deaths averted by S…, F=per 1k, H=-, I=2.7, J=1.1, K=1.3, L=1.6, M=1.4
    G  =Inputs!G46   <- as written in G22  (pattern 2 of 2 in this row)
        values: G=input
[23] E="Malaria-attributable mortality reduction among children targeted with vaccination" | F="ppt" | G="calc" | H="-"
    I:M  =I21*I22/1000   <- as written in I23  fmt 0.00%
        values: I=0.002565, J=0, K=0.00026, L=0.00096, M=7e-05
[24] E="Estimated malaria-attributable mortality rate among 5-59-month olds (after SMC adjustments)" | F="#" | G="calc" | H="-"
    I:M  =I20-I23   <- as written in I24  fmt 0.00%
        values: I=0.004028839173, J=0.004971360927, K=0.002305847752, L=0.003843799386, M=0.003663612091
[26] A="Effects on mortality"
[28] C="Indirect effects"
[29] E="Reduction in malaria incidence for treated population in Cisse et al. 2016" | F="%" | G="input" | I:M="-"
    H  =Inputs!H51   <- as written in H29  fmt 0%
        values: H=0.6
[30] E="Reduction in malaria incidence for untreated population in Cisse et al. 2016" | F="%" | G="input" | I:N="-"
    H  =Inputs!H52   <- as written in H30  fmt 0%
        values: H=0.26
[31] E="Unadjusted expected reduction in malaria cases in untreated population as a percentage of the reduction in the treated population" | F="%" | G="calc" | I:M="-"
    H  =H30/H29   <- as written in H31  fmt 0%
        values: H=0.4333333333
[32] E="Ratio of malaria deaths at all ages to malaria deaths in 5- to 59-month olds" | F="%" | G="calc" | H="-"
    I:M  =I13/I15   <- as written in I32  fmt 0%
        values: I=1.882818438, J=1.61051916, K=2.991824457, L=2.265640765, M=1.628985514
[33] E="Malaria-attributable deaths averted in untreated population per death averted in treated population (before adjustments)" | F="#" | G="calc" | H="-"
    I:M  =$H31*(I32-1)   <- as written in I33  fmt #,##0.00
        values: I=0.3825546563, J=0.2645583026, K=0.8631239313, L=0.5484443317, M=0.2725603892
[34]
    E:M  =Inputs!E53   <- as written in E34
        values: E=Adjustment for differences in program co…, F=%, G=input, H=-0.6912579, I=-, J=-, K=-, L=-, M=-
[35] E="Malaria-attributable deaths averted in untreated population per death averted in treated population (after adjustments)" | F="#" | G="calc" | H="-"
    I:M  =I33*(1+$H34)   <- as written in I35  fmt #,##0.00
        values: I=0.1181107279, J=0.08168028592, K=0.2664826951, L=0.1693278547, M=0.08415086695
[37] C="Direct effects"
[38] E="Reduction in malaria mortality for children receiving four doses" | F="%" | G="input" | I:M="-"
    H  =Inputs!H43   <- as written in H38  fmt 0%
        values: H=0.363
[39] E="Reduction in malaria mortality for children receiving three doses" | F="%" | G="input" | I:M="-"
    H  =Inputs!H44   <- as written in H39  fmt 0%
        values: H=0.283
[40]
    E:M  =Inputs!E12   <- as written in E40
        values: E=Percentage of children that receive four…, F=%, G=input, H=0.6, I=-, J=-, K=-, L=-, M=-
[41] E="Effect of vaccination on mortality, before adjustments" [note] | F="%" | G="calc" | I:M="-"
    H  =H40*H38+(1-H40)*H39   <- as written in H41  fmt 0%
        values: H=0.331
[42]
    E:M  =Inputs!E45   <- as written in E42
        values: E=Internal validity adjustment, F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-
[43]
    E:M  =Inputs!E46   <- as written in E43
        values: E=External validity adjustment, F=%, G=input, H=-0.05, I=-, J=-, K=-, L=-, M=-
[44]
    E:M  =Inputs!E47   <- as written in E44
        values: E=Ratio of the reduction in malaria mortal…, F=%, G=input, H=1, I=-, J=-, K=-, L=-, M=-
[45] E="Effect of vaccination on malaria mortality, after adjustments" | F="%" | G="calc" | I:M="-"
    H  =$H41*(1+H42)*(1+H43)*H44   <- as written in H45  fmt 0%
        values: H=0.31445
```
