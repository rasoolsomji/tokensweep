# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] F="unit" | G="type" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from below for visibility)" | F="xcash" | G="feed"
    I:M  =I43   <- as written in I4  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="CEA"
[7] C="Grant"
[8] I:M="-"
    E:H  =Inputs!E8   <- as written in E8
        values: E=Grant size, F=$, G=input, H=18200000
[10] C="Under-five mortality benefits"
[11] E="Number of years during which the grant would lead to higher coverage than under the counterfactual" | F="#" | G="supp" | H="-"
    I:M  ='Children vaccinated'!I47   <- as written in I11  fmt #,##0
        values: I=3, J=3, K=3, L=3, M=3
[12] E="Average difference in coverage rates between intervention and counterfactual" | F="%" | G="supp" | H="-"
    I:M  ='Children vaccinated'!I35   <- as written in I12  fmt 0.0%
        values: I=0.02666666667, J=0.006283333333, K=0.04083333333, L=0.005033333333, M=0.01116666667
[13] F="#" | G="input" | H="-"
    E,I:M  ='Children vaccinated'!E8   <- as written in E13
        values: E=Annual births in areas of medium-to-high…, I=831036, J=3659923, K=586212, L=6917643, M=1743457
[14]
    E:M  ='Children vaccinated'!E46   <- as written in E14
        values: E=Total additional children vaccinated if …, F=#, G=calc, H=740291.2347, I=132965.76, J=137979.0971, K=143621.94, L=208912.8186, M=116811.619
[15] G="supp"
    E:F,H:M  =Costs!E15   <- as written in E15
        values: E=Costs per child vaccinated, PATH, F=$, H=24.58491894, I=20.53160152, J=32.97600938, K=19.00823788, L=26.13530389, M=23.37096278
[16] G="supp"
    E,I:M  ='Effect on malaria mortality'!E24   <- as written in E16  (pattern 1 of 2 in this row)
        values: E=Estimated malaria-attributable mortality…, I=0.004028839173, J=0.004971360927, K=0.002305847752, L=0.003843799386, M=0.003663612091
    F,H  ='Effect on malaria mortality'!F20   <- as written in F16  (pattern 2 of 2 in this row)
        values: F=#, H=-
[17] G="supp"
    E:F,H:M  ='Effect on malaria mortality'!E45   <- as written in E17
        values: E=Effect of vaccination on malaria mortali…, F=%, H=0.31445, I=-, J=-, K=-, L=-, M=-
[18]
    E:M  =Inputs!E19   <- as written in E18
        values: E=Numbers of years of protection provided …, F=#, G=input, H=4, I=-, J=-, K=-, L=-, M=-
[19] E="Malaria deaths averted in people aged 5-59 months" | F="#" | G="calc"
    H  =sum(I19:M19)   <- as written in H19  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=3501.442642
    I:M  =$H17*I16*I14*$H18   <- as written in I19  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=673.80052, J=862.7802275, K=416.5460379, L=1010.037253, M=538.2786038
[20]
    E:M  =Inputs!E69   <- as written in E20
        values: E=Value assigned to averting a malaria-att…, F=UoV, G=input, H=116.25262, I=-, J=-, K=-, L=-, M=-
[21] E="Units of value generated via deaths averted in the treated population" | F="UoV" | G="calc" | H="-"
    I:M  =$H$20*I19   <- as written in I21  fmt #,##0
        values: I=78331.07581, J=100300.4619, K=48424.56825, L=117419.4769, M=62576.29799
[23] C="Initial cost-effectiveness estimate (mortalities averted among people under age 5 only)"
[24] E="Initial cost per life saved" | F="$" | G="calc"
    H:M  =(H14*H15)/H19   <- as written in H24  fmt "$"#,##0
        values: H=5197.857529, I=4051.644246, J=5273.648903, K=6553.897413, L=5405.741209, M=5071.723045
[25] E="Units of value generated per dollar (before final adjustments)" | F="UoV" | G="calc" | H="-"
    I:M  =I21/(I14*I15)   <- as written in I25  fmt #,##0.000
        values: I=0.02869270176, J=0.02204405757, K=0.01773793709, L=0.02150539871, M=0.02292172087
[26] E="Initial cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc"
    I:M  =I25/Inputs!$H76   <- as written in I26  fmt #,##0.0
        values: I=8.55349583, J=6.571488319, K=5.287803574, L=6.410910332, M=6.833125913
[28] C="Adjustments for other benefits"
[29] E="Adjustment to account for mortalities averted among people age 5 and older" [note] | F="%" | G="calc" | H="-"
    I:M  =I19*'Effect on malaria mortality'!I35*Inputs!$H70/I21   <- as written in I29  fmt 0%
        values: I=0.07436124479, J=0.05142503007, K=0.1677746405, L=0.1066069973, M=0.05298048133
[30] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="calc" | H="-"
    I:M  ='Income increases'!I44/I21   <- as written in I30  fmt 0%
        values: I=0.3396572719, J=0.4346014719, K=0.8258823089, L=0.4516752848, M=0.4401152001
[32] C="Percentage of program impact coming from different benefits"
[33] E="Mortality reduction in the vaccinated population" | F="%" | G="calc"
    H  =sumproduct(I33:M33,I$14:M$14)/sum(I$14:M$14)   <- as written in H33  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.6365400896
    I:M  =1/(1+SUM(I29:I30))   <- as written in I33  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7072043175, J=0.6729355087, K=0.5015908079, L=0.6417322532, M=0.6697494423
[34] E="Mortality reduction in the untreated population" | F="%" | G="calc"
    H  =sumproduct(I34:M34,I$14:M$14)/sum(I$14:M$14)   <- as written in H34  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.05712755404
    I:M  =I29/(1+SUM(I$29:I$30))   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.05258859337, J=0.03460572877, K=0.08415421749, L=0.06841314857, M=0.03548364782
[35] E="Long-term income increases in the general population" | F="%" | G="calc"
    H  =sumproduct(I35:M35,I$14:M$14)/sum(I$14:M$14)   <- as written in H35  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.3063323564
    I:M  =I30/(1+SUM(I$29:I$30))   <- as written in I35  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2402070892, J=0.2924587625, K=0.4142549746, L=0.2898545983, M=0.2947669098
[37] C="Supplemental adjustments"
[38] E="Adjustment for additional program benefits and downsides" | F="%" | G="calc" | I:M="-"
    H  =sum(Inputs!H94:H101)   <- as written in H38  fmt 0%
        values: H=0.416
[39] E="Adjustment for charity-level factors" | F="%" | G="calc" | I:M="-"
    H  =sum(Inputs!H81:H91)   <- as written in H39  fmt 0%
        values: H=-0.09
[40] G="supp"
    E:F,I:M  =LeverageFunging!E42   <- as written in E40  (pattern 1 of 2 in this row)
        values: E=Adjustment for leverage and funging, F=%, I=-0.3555480454, J=-0.206757362, K=-0.2606337635, L=-0.2213948975, M=-0.2378909868
    H  =sumproduct(I40:M40,I$14:M$14)/sum(I$14:M$14)   <- as written in H40  (pattern 2 of 2 in this row)  fmt 0%
        values: H=-0.2529778708
[42] C="Final cost-effectiveness estimate"
[43] E="Final cost-effectiveness in terms of multiples of GiveDirectly's unconditional cash transfer program" | F="xcash" | G="calc" | H="-"
    I:M  =I26/I33*(1+$H38)*(1+$H39)*(1+I40)   <- as written in I43  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[44] E="Final cost per life saved" | F="$" | G="calc" | H="-"
    I:M  =I24*(I19/(sum(I19,I19*'Effect on malaria mortality'!I35)))/(1+sum(Inputs!H98:H101))   <- as written in I44  fmt "$"#,##0
        values: I=3675.103512, J=4875.422961, K=5174.88114, L=4622.947437, M=4678.060222
```
