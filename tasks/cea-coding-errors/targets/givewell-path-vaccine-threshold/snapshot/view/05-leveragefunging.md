# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xcash" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:M  =Inputs!F8   <- as written in F8
        values: F=$, G=input, H=18200000, I=-, J=-, K=-, L=-, M=-
[10] C="Cost breakdown"
[11] G="supp"
    E:F,H:M  =Costs!E14   <- as written in E11
        values: E=Rough share of total grant allocated to …, F=%, H=-, I=0.15, J=0.25, K=0.15, L=0.3, M=0.15
[12] G="supp"
    E:F,H:M  =Costs!E31   <- as written in E12
        values: E=Percentage of total costs borne by grant…, F=%, H=-, I=0.3203177815, J=0.5966779536, K=0.4602675285, L=0.5397034564, M=0.5118368374
[13] G="supp"
    E:F,H:M  =Costs!E32   <- as written in E13
        values: E=Percentage of total costs borne by domes…, F=%, H=-, I=0.1399428339, J=0.162305911, K=0.2172005505, L=0.2718413504, M=0.1964478945
[14] G="supp"
    E:F,H:M  =Costs!E33   <- as written in E14
        values: E=Percentage of total costs borne by Gavi, F=%, H=-, I=0.5397393846, J=0.2410161354, K=0.3225319211, L=0.1884551932, M=0.2917152681
[16] A="Counterfactual funding scenarios"
[18] C="Probability of scenarios in the absence of philanthropic funding"
[19] E="Scenario 2: Other actor(s) would replace the grantee's costs"
    F:G,I:M  =Inputs!F107   <- as written in F19
        values: F=%, G=input, I=-, J=-, K=-, L=-, M=-
    H  entered values: H=0.2  fmt 0%
[20] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | I:M="-"
    H  =1-SUM(H19)   <- as written in H20  fmt 0%
        values: H=0.8
[22] A="Value of spending"
[24] C="Cost-effectiveness of the program (before leverage and funging)"
[25] G="main"
    E:F,H:M  =CEA!E25   <- as written in E25
        values: E=Units of value generated per dollar (bef…, F=UoV, H=-, I=0.02869270176, J=0.02204405757, K=0.01773793709, L=0.02150539871, M=0.02292172087
[26] E="Total additional benefits adjustment" | F="%" | G="main" | H="-"
    I:M  =SUM(CEA!I29:I30)   <- as written in I26  fmt 0%
        values: I=0.4140185167, J=0.4860265019, K=0.9936569495, L=0.5582822821, M=0.4930956814
[27] E="Total supplemental charity-level adjustment" | F="%" | G="main" | I:M="-"
    H  =CEA!H39   <- as written in H27  fmt 0%
        values: H=-0.09
[28] E="Total supplemental intervention-level adjustment" | F="%" | G="main" | I:M="-"
    H  =CEA!H38   <- as written in H28  fmt 0%
        values: H=0.416
[29] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:M  =I25*(1+I26)*(1+$H27)*(1+$H28)   <- as written in I29  fmt #,##0.000
        values: I=0.05227947125, J=0.04221071775, K=0.04556781316, L=0.04318155496, M=0.04410009293
[31] C="Counterfactual value of spending from non-philanthropic actors"
[32] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input"
    H:M  =Inputs!H111   <- as written in H32  fmt 0.000
        values: H=0.0051, I=-, J=-, K=-, L=-, M=-
[33] E="Counterfactual value per dollar spent by Gavi" | F="UoV" | G="input" | I:M="-"
    H  =Inputs!H113   <- as written in H33  fmt 0.000
        values: H=0.007
[34] E="Counterfactual value per dollar spent by the Global Fund or PMI" [note] | F="UoV" | G="input" | I:M="-"
    H  =Inputs!H112   <- as written in H34  fmt 0.000
        values: H=0.015433
[36] A="Value generated across different counterfactual scenarios" [note]
[38] D="Change in value under different scenarios"
[39] E="The Global Fund and/or PMI would fund the program (funging)" | F="UoV" | G="calc" | H="-"
    I:M  =-($H8*I11)*(I29-$H34)*$H19   <- as written in I39  fmt #,##0
        values: I=-20118.1733, J=-24367.72315, K=-16453.60798, L=-30301.42201, M=-15652.23274
[40] E="Nobody would fund the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:M  =-$H20*I11*$H$8/I12*(I13*$H32+I14*$H33)   <- as written in I40  fmt #,##0
        values: I=-30626.69492, J=-15341.84061, K=-15969.26606, L=-21897.13859, M=-12988.23719
[41] E="Total change in value" | F="UoV" | G="calc" | H="-"
    I:M  =SUM(I39:I40)   <- as written in I41  fmt #,##0
        values: I=-50744.86822, J=-39709.56376, K=-32422.87404, L=-52198.5606, M=-28640.46993
[42] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:M  =I41/($H8*I11*I29)   <- as written in I42  fmt 0%
        values: I=-0.3555480454, J=-0.206757362, K=-0.2606337635, L=-0.2213948975, M=-0.2378909868
```
