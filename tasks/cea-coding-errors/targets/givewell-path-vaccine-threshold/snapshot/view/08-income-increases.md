# Income increases

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for long-term income increases" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xcash" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="Malaria incidence among the vaccine-eligible population"
[7] C="Malaria incidence among people under age 15"
[8] E="Malaria incidence among people age 1 to 4" | F="per 100k" | G="input" | H="-"
    I:M  =Inputs!I37   <- as written in I8  fmt #,##0
        values: I=60060.98378, J=94642.58735, K=83471.63637, L=75399.17222, M=70718.77021
[9] E="Malaria incidence among people age 5 to 14" | F="per 100k" | G="input" | H="-"
    I:M  =Inputs!I38   <- as written in I9  fmt #,##0
        values: I=24693.60871, J=35845.96564, K=32584.04475, L=30218.50354, M=27394.99883
[10] E="Malaria incidence among people age 1 to 4 (percentage)" | F="%" | G="calc" | H="-"
    I:M  =(I8/100000)   <- as written in I10  fmt 0%
        values: I=0.6006098378, J=0.9464258735, K=0.8347163637, L=0.7539917222, M=0.7071877021
[11] E="Malaria incidence among people age 5 to 14 (percentage)" | F="%" | G="calc" | H="-"
    I:M  =I9/100000   <- as written in I11  fmt 0%
        values: I=0.2469360871, J=0.3584596564, K=0.3258404475, L=0.3021850354, M=0.2739499883
[13] A="Long-term income increases"
[15] C="Malaria incidence reduction"
[16] G="supp"
    E:F,H:M  ='Effect on malaria mortality'!E45   <- as written in E16
        values: E=Effect of vaccination on malaria mortali…, F=%, H=0.31445, I=-, J=-, K=-, L=-, M=-
[17] E="Expected reduction in malaria incidence among people age 1 to 4" | F="ppt" | G="calc" | H="-"
    I:M  =I10*$H16   <- as written in I17  fmt 0%
        values: I=0.1888617635, J=0.2976036159, K=0.2624765606, L=0.237092697, M=0.2223751729
[18] G="supp"
    E:F,H:M  ='Effect on malaria mortality'!E31   <- as written in E18
        values: E=Unadjusted expected reduction in malaria…, F=%, H=0.4333333333, I=-, J=-, K=-, L=-, M=-
[19]
    E:M  =Inputs!E53   <- as written in E19
        values: E=Adjustment for differences in program co…, F=%, G=input, H=-0.6912579, I=-, J=-, K=-, L=-, M=-
[20] E="Expected reduction in malaria incidence among people age 5 to 14" | F="ppt" | G="calc" | H="-"
    I:M  =I11*$H16*$H18*(1+$H19)   <- as written in I20  fmt 0.00%
        values: I=0.01038853034, J=0.01508029491, K=0.01370801415, L=0.01271283775, M=0.01152499742
[21] E="National population age 1 to 4" | F="#" | G="input" | H="-"
    I:M  =Inputs!I56   <- as written in I21  fmt #,##0
        values: I=3159819.734, J=10821148.61, K=4037237.425, L=26401071.4, M=5581405.246
[22] E="National population age 5 to 14" | F="#" | G="input" | H="-"
    I:M  =Inputs!I57   <- as written in I22  fmt #,##0
        values: I=6348445.622, J=24065680.16, K=8658112.544, L=60226436.53, M=11987722.12
[23] E="Number of 5-14-year-olds exposed to spillover effects per person targeted to for vaccination" | F="#" | G="calc" | H="-"
    I:M  =I22/I21   <- as written in I23  fmt #,##0.0
        values: I=2.009116392, J=2.223948772, K=2.144563629, L=2.281211835, M=2.147796405
[24] H="-"
    E:G,I:M  ='Children vaccinated'!E46   <- as written in E24
        values: E=Total additional children vaccinated if …, F=#, G=calc, I=132965.76, J=137979.0971, K=143621.94, L=208912.8186, M=116811.619
[25] E="Total 5-14-year-olds exposed to spillover effects from vaccinations" | F="#" | G="calc" | H="-"
    I:M  =I23*I24   <- as written in I25  fmt #,##0
        values: I=267143.6879, J=306858.4435, K=308006.3889, L=476574.3942, M=250887.5753
[26]
    E:M  =Inputs!E19   <- as written in E26
        values: E=Numbers of years of protection provided …, F=#, G=input, H=4, I=-, J=-, K=-, L=-, M=-
[27] E="Malaria cases averted among people under age 5" | F="#" | G="calc" | H="-"
    I:M  =I17*I24*$H26   <- as written in I27  fmt #,##0
        values: I=100448.5917, J=164252.3129, K=150789.5713, L=198126.8144, M=103904.0159
[28] E="Malaria cases averted among people age 5 to 14" | F="#" | G="calc" | H="-"
    I:M  =I25*I20*$H26   <- as written in I28  fmt #,##0
        values: I=11100.92123, J=18510.06329, K=16888.62375, L=24234.45179, M=11565.91463
[30] C="Long-term income increases for people under age 15"
[31] E="Increase in annual income per malaria case averted among people under age 15" | F="%" | G="input" | I:M="-"
    H  =Inputs!H60   <- as written in H31  fmt 0.0%
        values: H=0.00645
[32] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =(ln(1+H31)-ln(1))   <- as written in H32  fmt 0.000
        values: H=0.006429287765
[33] E="Average number of years between getting vaccinated and the beginning of long-term benefits" | F="#" | G="input" | I:M="-"
    H  =Inputs!H61   <- as written in H33  fmt 0.0
        values: H=12
[34] E="Discount rate for future benefits" | F="%" | G="input" | I:M="-"
    H  =Inputs!H62   <- as written in H34  fmt 0.0%
        values: H=0.04
[35] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =H32/(1+H34)^H33   <- as written in H35  fmt 0.000
        values: H=0.004015714169
[36] E="Expected number of years long-term benefits of vaccination will last" | F="#" | G="input" | I:M="-"
    H  =Inputs!H63   <- as written in H36  fmt 0
        values: H=40
[37] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =pv(H34,H36,-H35,,1)   <- as written in H37  fmt #,##0.00
        values: H=0.08266140743
[38] E="Multiplier for resource sharing within households" | F="#" | G="input" | I:M="-"
    H  =Inputs!H64   <- as written in H38  fmt 0
        values: H=2
[39] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =H37*H38   <- as written in H39  fmt 0.00
        values: H=0.1653228149
[40] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:M  =$H$39*I27   <- as written in I40  fmt #,##0
        values: I=16606.44392, J=27154.65471, K=24928.95638, L=32754.88266, M=17177.70438
[41] E="Present value of increase in units of annual ln(income) among people age 5 to 14" | F="ln($)" | G="calc" | H="-"
    I:M  =$H$39*I28   <- as written in I41  fmt #,##0
        values: I=1835.235545, J=3060.135767, K=2792.074817, L=4006.507787, M=1912.109563
[42] E="Total present value of increase in units of annual ln(income) among people under age 15" | F="ln($)" | G="calc" | H="-"
    I:M  =sum(I40:I41)   <- as written in I42  fmt #,##0
        values: I=18441.67947, J=30214.79048, K=27721.0312, L=36761.39045, M=19089.81395
[43]
    E:M  =Inputs!E71   <- as written in E43
        values: E=Value assigned to increasing ln(consumpt…, F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-
[44] E="Units of value for long-term income increases" | F="UoV" | G="calc" | H="-"
    I:M  =I42*Inputs!$H71   <- as written in I44  fmt #,##0
        values: I=26605.71952, J=43590.72838, K=39992.99424, L=53035.47569, M=27540.77991
```
