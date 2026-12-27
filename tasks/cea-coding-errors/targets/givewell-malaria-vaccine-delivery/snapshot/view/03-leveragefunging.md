# LeverageFunging

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for the leverage/funging adjustment" | F="unit" | G="type" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="Costs"
[7] C="GiveWell costs"
[8] E="Grant size"
    F:M  =Inputs!F20   <- as written in F8
        values: F=$, G=input, H=1000000, I=-, J=-, K=-, L=-, M=-
[10] C="Total costs"
[11] E="Total additional children vaccinated if we make the grant" | F="#" | G="feed" | H="-"
    I:M  ='Children vaccinated'!I50   <- as written in I11  fmt #,##0
        values: I=70232.18455, J=76711.75075, K=79492.83722, L=72959.8105, M=72270.13915
[12] E="Total costs of vaccination per child vaccinated, covered by grant" | F="$" | G="feed" | H="-"
    I:M  ='Children vaccinated'!I44   <- as written in I12  fmt "$"#,##0.00
        values: I=14.23848633, J=13.03581251, K=12.57974976, L=13.70617595, M=13.8369735
[13] E="Total costs of vaccination per child vaccinated, domestic government, not covered by grant" | F="$" | G="feed" | H="-"
[14] E="Total costs of vaccination per child vaccinated, Gavi, not covered by grant" | F="$" | G="feed" | H="-"
[15] E="Total costs of vaccination per child vaccinated, other actors, not covered by grant" | F="$" | G="feed" | H="-"
[17] C="Cost breakdown"
[18] E="Percentage of total costs covered by grant" | G="supp"
    F,H  ='Costs to all actors'!F51   <- as written in F18  (pattern 1 of 2 in this row)
        values: F=$, H=-
    I:M  =I12/SUM(I$12:I$15)   <- as written in I18  (pattern 2 of 2 in this row)  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1
[19] G="supp"
    E:F,H  ='Costs to all actors'!E52   <- as written in E19  (pattern 1 of 2 in this row)
        values: E=Percentage of total costs borne by domes…, F=%, H=-
    I:M  =I13/SUM(I$12:I$15)   <- as written in I19  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0
[20] G="supp"
    E:F,H  ='Costs to all actors'!E53   <- as written in E20  (pattern 1 of 2 in this row)
        values: E=Percentage of total costs borne by Gavi, F=%, H=-
    I:M  =I14/SUM(I$12:I$15)   <- as written in I20  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0
[22] C="Total costs"
[23] E="Total spending by all contributors" | F="$" | G="calc" | H="-"
    I:M  =SUM(I12:I15)*I11   <- as written in I23  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000
[25] C="Total spending attributable to different actors"
[26] E="Total spending by grant" | F="$" | G="calc" | H="-"
    I:M  =I12*I11   <- as written in I26  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000
[27] E="Total spending by domestic governments" | F="$" | G="calc" | H="-"
    I:M  =I19*I23   <- as written in I27  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0
[28] E="Total spending by Gavi" | F="$" | G="calc" | H="-"
    I:M  =I23*I20   <- as written in I28  fmt "$"#,##0
        values: I=0, J=0, K=0, L=0, M=0
[30] A="Counterfactual funding scenarios"
[32] C="Probability of scenarios in the absence of philanthropic funding"
[33]
    E:H  =Inputs!E177   <- as written in E33
        values: E=Scenario 1: Domestic governments would r…, F=%, G=input, H=0
[34]
    E:M  =Inputs!E178   <- as written in E34
        values: E=Scenario 2: Other actor(s) would replace…, F=%, G=input, H=0, I=-, J=-, K=-, L=-, M=-
[35]
    E:H  =Inputs!E179   <- as written in E35
        values: E=Scenario 3: Other actors' upstream costs…, F=%, G=input, H=0
[36] E="Scenario 4: Distributions would go unfunded" | F="%" | G="calc" | I:M="-"
    H  =1-SUM(H33:H35)   <- as written in H36  fmt 0%
        values: H=1
[38] A="Value of spending"
[40] C="Cost-effectiveness of the program (before leverage and funging)"
[41] G="main"
    E:F,H:M  =CEA!E21   <- as written in E41
        values: E=Units of value generated per dollar (bef…, F=UoV, H=-, I=0.02217603657, J=0.04214981921, K=0.01588332818, L=0.03291676304, M=0.02135264626
[42] E="Adjustment to account for developmental benefits (long-term income increases)" | F="%" | G="main" | H="-"
    I:M  =CEA!I27   <- as written in I42  fmt 0%
        values: I=0.3079993524, J=0.1728842763, K=0.4232595721, L=0.2211622634, M=0.2721486359
[43] E="Total additional benefits adjustment" | F="%" | G="calc" | H="-"
    I:M  =I42   <- as written in I43  fmt 0%
        values: I=0.3079993524, J=0.1728842763, K=0.4232595721, L=0.2211622634, M=0.2721486359
[44] E="Total supplemental charity-level adjustment" | F="%" | G="input" | I:M="-"
    H  =Inputs!H161   <- as written in H44  fmt 0%
        values: H=0
[45] E="Total supplemental intervention-level adjustment" | F="%" | G="input" | I:M="-"
    H  =Inputs!H172   <- as written in H45  fmt 0%
        values: H=0.4
[46] E="Units of value generated per dollar donated to grantee (after supplemental adjustments)" | F="UoV" | G="calc" | H="-"
    I:M  =I41*(1+I43)*(1+$H44)*(1+$H45)   <- as written in I46  fmt #,##0.000
        values: I=0.04060873806, J=0.06921160428, K=0.03164853843, L=0.0562753924, M=0.03802923574
[48] C="Counterfactual value of spending from non-philanthropic actors"
[49] E="Counterfactual value per dollar spent by domestic governments" | F="UoV" | G="input"
    H:M  =Inputs!H182   <- as written in H49  fmt 0.000
        values: H=0.0051, I=-, J=-, K=-, L=-, M=-
[50] E="Counterfactual value per dollar spent by Gavi" | F="UoV" | G="input" | I:M="-"
    H  =Inputs!H184   <- as written in H50  fmt 0.000
        values: H=0.01665
[51] E="Counterfactual value per dollar spent by the Global Fund or PMI" | F="UoV" | G="input" | I:M="-"
    H  =Inputs!H183   <- as written in H51  fmt 0.000
        values: H=0.01665
[53] A="Value generated across different counterfactual scenarios" [note]
[55] D="Change in value under different scenarios"
[56] E="The Global Fund and/or PMI would fund the program (funging)" | F="UoV" | G="calc" | H="-"
    I:M  =-I26*(I46-$H51)*$H34   <- as written in I56  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0
[57] E="Nobody would fund the program (leverage)" | F="UoV" | G="calc" | H="-"
    I:M  =-$H36*(I27*$H49+I28*$H50)   <- as written in I57  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0
[58] E="Total change in value" | F="UoV" | G="calc" | H="-"
    I:M  =SUM(I56:I57)   <- as written in I58  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0
[59] E="Adjustment for leverage and funging" | F="%" | G="calc" | H="-"
    I:M  =I58/(I26*I46)   <- as written in I59  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0
```
