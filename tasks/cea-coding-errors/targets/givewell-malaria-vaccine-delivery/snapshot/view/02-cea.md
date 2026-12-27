# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] F="unit" | G="type" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | F="xbenchmark" | G="feed"
    I:M  =I39   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="CEA"
[7] C="Grant"
[8] G="supp"
    E:F,H:M  =Inputs!E20   <- as written in E8
        values: E=Grant size, F=$, H=1000000, I=-, J=-, K=-, L=-, M=-
[10] C="Under-five mortality benefits"
[11] E="Cost per child vaccinated" | G="supp" | H="-"
    F  ='Children vaccinated'!F49   <- as written in F11  (pattern 1 of 2 in this row)
        values: F=$
    I:M  ='Children vaccinated'!I44   <- as written in I11  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=14.23848633, J=13.03581251, K=12.57974976, L=13.70617595, M=13.8369735
[12]
    E:M  ='Children vaccinated'!E50   <- as written in E12
        values: E=Total additional children vaccinated if …, F=#, G=calc, H=-, I=70232.18455, J=76711.75075, K=79492.83722, L=72959.8105, M=72270.13915
[13]
    E,I:M  ='Malaria mortality'!E39   <- as written in E13  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=Estimated probability of a child dying f…, I=0.01714380139, J=0.03299417358, K=0.01259806786, L=0.02616704461, M=0.01571653244
    F:H  ='Malaria mortality'!F19   <- as written in F13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=%, G=calc, H=-
[14] E="Average five-year effect of vaccination on mortality, after adjustments" | F="%" | G="supp" | H="-"
    I:M  ='Vaccine efficacy'!I92   <- as written in I14  fmt 0%
        values: I=0.1584301655, J=0.1432497317, K=0.1364290386, L=0.1483119003, M=0.1617086798
[15] E="Malaria deaths averted in people under 5" | F="#" | G="calc" | H="-"
    I:M  =I12*I13*I14   <- as written in I15  fmt #,##0
        values: I=190.7573057, J=362.5709185, K=136.6277008, L=283.1485694, M=183.6745379
[16]
    E:M  =Inputs!E138   <- as written in E16
        values: E=Value assigned to averting a malaria-att…, F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-
[17] E="Units of value generated via deaths averted in the treated population" | F="UoV" | G="calc" | H="-"
    I:M  =$H16*I15   <- as written in I17  fmt #,##0
        values: I=22176.03657, J=42149.81921, K=15883.32818, L=32916.76304, M=21352.64626
[19] C="Initial cost-effectiveness estimate (mortalities averted among people under age 5 only)"
[20] E="Initial cost per life saved" | F="$" | G="calc" | H="-"
    I:M  =$H8/I15   <- as written in I20  fmt "$"#,##0
        values: I=5242.263181, J=2758.081106, K=7319.15998, L=3531.714825, M=5444.412771
[21] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:M  =I17/$H8   <- as written in I21  fmt #,##0.000
        values: I=0.02217603657, J=0.04214981921, K=0.01588332818, L=0.03291676304, M=0.02135264626
[22] E="Value generated per dollar spent, benchmark" | F="UoV" | G="input" | I:M="-"
    H  =Inputs!H145   <- as written in H22  fmt 0.000
        values: H=0.00333
[23] E="Initial cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:M  =I21/$H22   <- as written in I23  fmt #,##0.0
        values: I=6.659470441, J=12.65760337, K=4.769768224, L=9.884913826, M=6.412206084
[25] C="Adjustments for other benefits"
[26] G="supp"
    E:F,H:M  ='Income increases'!E38   <- as written in E26
        values: E=Units of value for long-term income incr…, F=UoV, H=-, I=6830.204901, J=7287.040989, K=6722.770691, L=7279.945818, M=5811.093552
[27] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:M  =I26/I17   <- as written in I27  fmt 0%
        values: I=0.3079993524, J=0.1728842763, K=0.4232595721, L=0.2211622634, M=0.2721486359
[29] C="Percentage of program impact coming from different benefits"
[30] E="Mortality reduction in the vaccinated population" | F="%" | G="calc" | H="-"
    I:M  =1/(1+I27)   <- as written in I30  fmt 0%
        values: I=0.7645263724, J=0.8525990332, K=0.7026125238, L=0.8188919933, M=0.7860716679
[31] E="Long-term income increases in the vaccinated population" | F="%" | G="calc" | H="-"
    I:M  =I27/(1+I27)   <- as written in I31  fmt 0%
        values: I=0.2354736276, J=0.1474009668, K=0.2973874762, L=0.1811080067, M=0.2139283321
[33] C="Supplemental adjustments"
[34] E="Adjustment for additional program benefits and downsides" | F="%" | G="input" | I:M="-"
    H  =Inputs!H172   <- as written in H34  fmt 0%
        values: H=0.4
[35] E="Adjustment for grantee-level factors" | F="%" | G="input" | I:M="-"
    H  =Inputs!H161   <- as written in H35  fmt 0%
        values: H=0
[36] G="supp"
    E:F,H:M  =LeverageFunging!E59   <- as written in E36
        values: E=Adjustment for leverage and funging, F=%, H=-, I=0, J=0, K=0, L=0, M=0
[38] C="Final cost-effectiveness estimate"
[39] E="Final cost-effectiveness in terms of multiples of our benchmark" | F="xbenchmark" | G="calc" | H="-"
    I:M  =I23/I30*(1+$H34)*(1+$H35)*(1+I36)   <- as written in I39  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[40] E="Adjustment for grantee-level factors (only mortality-related factors)" | F="%" | G="input"
    H  =Inputs!H161   <- as written in H40  fmt 0%
        values: H=0
[41] E="Final cost per life-saved equivalent" | F="$" | G="calc" | H="-"
    I:M  =I20/((1+$H$34)*(1+$H$40)*(1+I36))   <- as written in I41  fmt "$"#,##0
        values: I=3744.473701, J=1970.057933, K=5227.971414, L=2522.653446, M=3888.866265
```
