# Income increases

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for long-term income increases" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="Malaria incidence among the vaccine-eligible population"
[7] C="Malaria incidence among people under age 15"
[8]
    E:M  =Inputs!E82   <- as written in E8
        values: E=Malaria incidence among people under 5 y…, F=per 100k, G=input, H=-, I=71846.825, J=83147.275, K=80222.017, L=79093.6, M=62958.34
[9] H="-"
    E:G,I:M  =Inputs!E83   <- as written in E9
        values: E=Malaria incidence among people age 5 to …, F=per 100k, G=input, I=31151.56, J=34122.312, K=33848.31, L=33024.86, M=26301.768
[10] E="Malaria incidence among people under 5 (percentage)" | F="%" | G="calc" | H="-"
    I:M  =(I8/100000)   <- as written in I10  fmt 0%
        values: I=0.71846825, J=0.83147275, K=0.80222017, L=0.790936, M=0.6295834
[11] E="Malaria incidence among people age 5 to 14 (percentage)" | F="%" | G="calc" | H="-"
    I:M  =I9/100000   <- as written in I11  fmt 0%
        values: I=0.3115156, J=0.34122312, K=0.3384831, L=0.3302486, M=0.26301768
[13] A="Long-term income increases"
[15] C="Malaria incidence reduction"
[16] E="Average five-year effect of vaccination on malaria incidence" [note] | G="supp"
    F,H  ='Vaccine efficacy'!F86   <- as written in F16  (pattern 1 of 2 in this row)
        values: F=%, H=-
    I:M  ='Vaccine efficacy'!I93   <- as written in I16  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1276769965, J=0.1077615875, K=0.09943731899, L=0.118994199, M=0.1204670821
[17] E="Expected reduction in malaria incidence among people under 5" | F="ppt" | G="calc" | H="-"
    I:M  =I10*I16   <- as written in I17  fmt 0%
        values: I=0.09173186825, J=0.08960082354, K=0.07977062294, L=0.09411679579, M=0.07584407512
[18]
    E:M  =Inputs!E122   <- as written in E18
        values: E=Adjustment for differences in program co…, F=%, G=input, H=-0.69, I=-, J=-, K=-, L=-, M=-
[19] E="National population under age 5" | F="#" | G="input" | H="-"
    I:M  =Inputs!I125   <- as written in I19  fmt #,##0
        values: I=4044957.311, J=13629465.15, K=5105036.17, L=33521637.83, M=7089749.816
[20] E="National population age 5 to 14" | F="#" | G="input" | H="-"
    I:M  =Inputs!I126   <- as written in I20  fmt #,##0
        values: I=6348445.622, J=24065680.16, K=8658112.544, L=60226436.53, M=11987722.12
[21] E="Number of 5-14-year-olds exposed to spillover effects per person targeted to for vaccination" | F="#" | G="calc" | H="-"
    I:M  =I20/I19   <- as written in I21  fmt #,##0.0
        values: I=1.5694716, J=1.765709798, K=1.695994358, L=1.796643614, M=1.69085263
[22] G="supp" | H="-"
    E:F,I:M  ='Children vaccinated'!E50   <- as written in E22
        values: E=Total additional children vaccinated if …, F=#, I=70232.18455, J=76711.75075, K=79492.83722, L=72959.8105, M=72270.13915
[23] E="Total 5-14-year-olds exposed to spillover effects from vaccinations" | F="#" | G="calc" | H="-"
    I:M  =I21*I22   <- as written in I23  fmt #,##0
        values: I=110227.419, J=135450.6899, K=134819.4035, L=131082.7776, M=122198.1548
[24] E="Malaria cases averted among people under age 5, in the five year period following vaccination" [note] | F="#" | G="calc" | H="-"
    I:M  =I22*I10*I16*5   <- as written in I24  fmt #,##0
        values: I=32212.6475, J=34367.18021, K=31705.96572, L=34333.71793, M=27406.30931
[26] C="Long-term income increases for people under age 15"
[27] E="Increase in annual income per malaria case averted among people under age 15" | F="%" | G="input" | I:M="-"
    H  =Inputs!H129   <- as written in H27  fmt 0.0%
        values: H=0.00645
[28] E="Adjusted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =(ln(1+H27)-ln(1))   <- as written in H28  fmt 0.000
        values: H=0.006429287765
[29] E="Average number of years between getting vaccinated and the beginning of long-term benefits" | F="#" | G="input" | I:M="-"
    H  =Inputs!H130   <- as written in H29  fmt 0.0
        values: H=15
[30] E="Discount rate for future benefits" | F="%" | G="input" | I:M="-"
    H  =Inputs!H131   <- as written in H30  fmt 0.0%
        values: H=0.04
[31] E="Discounted increase in ln(income) per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =H28/(1+H30)^H29   <- as written in H31  fmt 0.000
        values: H=0.003569955274
[32] E="Expected number of years long-term benefits of vaccination will last" | F="#" | G="input" | I:M="-"
    H  =Inputs!H132   <- as written in H32  fmt 0
        values: H=40
[33] E="Present value of individual lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =pv(H30,H32,-H31,0,1)   <- as written in H33  fmt #,##0.00
        values: H=0.0734856902
[34] E="Multiplier for resource sharing within households" | F="#" | G="input" | I:M="-"
    H  =Inputs!H133   <- as written in H34  fmt 0
        values: H=2
[35] E="Present value of total lifetime benefits per malaria case averted among people under age 15" | F="ln($)" | G="calc" | I:M="-"
    H  =H33*H34   <- as written in H35  fmt 0.00
        values: H=0.1469713804
[36] E="Present value of increase in units of annual ln(income) among people under age 5" | F="ln($)" | G="calc" | H="-"
    I:M  =$H$35*I24   <- as written in I36  fmt #,##0
        values: I=4734.33727, J=5050.991916, K=4659.86955, L=5046.073918, M=4027.943112
[37]
    E:M  =Inputs!E140   <- as written in E37
        values: E=Value assigned to increasing ln(consumpt…, F=UoV, G=input, H=1.442695041, I=-, J=-, K=-, L=-, M=-
[38] E="Units of value for long-term income increases" | F="UoV" | G="calc" | H="-"
    I:M  =I36*$H37   <- as written in I38  fmt #,##0
        values: I=6830.204901, J=7287.040989, K=6722.770691, L=7279.945818, M=5811.093552
```
