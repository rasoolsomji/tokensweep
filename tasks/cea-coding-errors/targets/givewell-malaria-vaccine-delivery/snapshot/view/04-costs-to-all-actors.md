# Costs to all actors

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for cost per child-year of the program" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="Costs of vaccination"
[7] C="Doses per child"
[8] E="Among children vaccinated, percentage who would receive one dose" [note] | F="%" | G="supp"
    H  ='Vaccine efficacy'!H8   <- as written in H8  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=-
    I:M  ='Children vaccinated'!I22   <- as written in I8  (pattern 2 of 2 in this row)  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1
[9] E="Among children vaccinated, percentage who would receive two doses (relative to those who receive one)" | F="%" | G="supp"
    H  ='Vaccine efficacy'!H9   <- as written in H9  (pattern 1 of 2 in this row)
        values: H=-
    I:M  ='Children vaccinated'!I23   <- as written in I9  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7877790834, J=0.7240223464, K=0.7100977199, L=0.7578947368, M=0.7755813953
[10] E="Among children vaccinated, percentage who would receive three doses (relative to those who receive two)" | F="%" | G="supp"
    H  ='Vaccine efficacy'!H10   <- as written in H10  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=-
    I:M  ='Children vaccinated'!I24   <- as written in I10  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7770883055, J=0.7111111111, K=0.6664220183, L=0.752, M=0.7436281859
[11] E="Among children vaccinated, percentage who would receive four doses (relative to those who receive three)" | F="%" | G="supp"
    H  ='Vaccine efficacy'!H11   <- as written in H11  (pattern 1 of 2 in this row)
        values: H=-
    I:M  ='Children vaccinated'!I25   <- as written in I11  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.4662529833, J=0.4266666667, K=0.399853211, L=0.4512, M=0.4461769115
[12] E="Total number of doses a vaccinated child will receive, on average" | F="#" | G="calc" | H="-"
    I:M  =I8+I8*I9+I8*I9*I10+I8*I9*I10*I11   <- as written in I12  fmt #,##0.0
        values: I=2.68538091, J=2.458556425, K=2.372542914, L=2.584987082, M=2.609655521
[14] C="Vaccine costs"
[15]
    E:M  =Inputs!E24   <- as written in E15
        values: E=Costs per dose of vaccine, F=$, G=input, H=-, I=2.99, J=2.99, K=2.99, L=2.99, M=2.99
[16]
    E:M  =Inputs!E27   <- as written in E16
        values: E=Vaccine wastage, F=%, G=input, H=0.1, I=, J=, K=, L=, M=
[17] E="Total vaccine cost per dose, adjusted for wastage" | F="$" | G="calc" | H="-"
    I:M  =I15/(1-$H$16)   <- as written in I17  fmt "$"#,##0.00
        values: I=3.322222222, J=3.322222222, K=3.322222222, L=3.322222222, M=3.322222222
[18] E="Total vaccine costs per child" | H="-"
    F:G  =Inputs!F29   <- as written in F18  (pattern 1 of 2 in this row)
        values: F=$, G=input
    I:M  =I17*I12   <- as written in I18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=8.921432133, J=8.167870788, K=7.882114791, L=8.587901528, M=8.669855564
[20] C="Non-vaccine costs"
[21]
    E:M  =Inputs!E28   <- as written in E21
        values: E=Injection supplies costs, F=$, G=input, H=-, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04
[22]
    E:M  =Inputs!E29   <- as written in E22
        values: E=Recurring direct delivery costs per dose…, F=$, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-
[23]
    E:M  =Inputs!E30   <- as written in E23
        values: E=Other costs of introduction, per dose, F=$, G=input, H=1.38, I=-, J=-, K=-, L=-, M=-
[24] E="Total non-vaccine costs" | H="-"
    F:G  =Inputs!F41   <- as written in F24  (pattern 1 of 2 in this row)
        values: F=per 100k, G=input
    I:M  =(I21+$H$22+$H$23)*I$12   <- as written in I24  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=5.155931347, J=4.720428335, K=4.555282394, L=4.963175198, M=5.0105386
[26] C="Total costs of vaccination, per child"
[27] E="Total costs of vaccination" | F="$" | G="calc" | H="-"
    I:M  =I18+I24   <- as written in I27  fmt "$"#,##0.00
        values: I=14.07736348, J=12.88829912, K=12.43739719, L=13.55107673, M=13.68039416
[29] A="Costs per actor"
[31] C="GiveWell costs"
[32] E="Grant size" | F="$" | G="input" | I:M="-"
    H  entered values: H=1000000  fmt "$"#,##0
[34] C="Additional children vaccinated"
[35] G="supp"
    E:F,H  ='Children vaccinated'!E50   <- as written in E35  (pattern 1 of 2 in this row)
        values: E=Total additional children vaccinated if …, F=#, H=-
    I:M  =$H32/I27   <- as written in I35  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=71036.02897, J=77589.75722, K=80402.6747, L=73794.87403, M=73097.30904
[36] E="Average number of doses received by each child who receives at least 1 dose" | F="#" | G="feed"
    H:M  =H12   <- as written in H36  fmt #,##0.0
        values: H=-, I=2.68538091, J=2.458556425, K=2.372542914, L=2.584987082, M=2.609655521
[38] C="Vaccine costs"
[39]
    E:M  =Inputs!E24   <- as written in E39
        values: E=Costs per dose of vaccine, F=$, G=input, H=-, I=2.99, J=2.99, K=2.99, L=2.99, M=2.99
[41] C="Costs to other actors"
[42]
    E:M  =Inputs!E29   <- as written in E42
        values: E=Recurring direct delivery costs per dose…, F=$, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-
[43]
    E:M  =Inputs!E25   <- as written in E43
        values: E=Cost per dose paid by countries with Gav…, F=%, G=input, H=-, I=0, J=0, K=0, L=0.35, M=0
[44]
    E:M  =Inputs!E26   <- as written in E44
        values: E=Cost per dose paid by countries with Gav…, F=$, G=input, H=-, I=0.2, J=0.2, K=0.2, L=0, M=0.2
[45] E="Vaccine costs per child vaccinated borne by domestic governments" | F="$" | G="calc" | H="-"
    I:K,M  =((I44*I$36)+(I43*I39*I$36))/(1-$H16)   <- as written in I45  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: I=0.5967513133, J=0.5463458721, K=0.5272317586, M=0.5799234491
    L  =((L44*L$36)+(L43*L39*L$36))/( 1-$H16)   <- as written in L45  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: L=3.005765535
[46] E="Costs per child vaccinated, domestic governments (including co-financing vaccines)" | F="$" | G="calc" | H="-"
    I:M  =$H42*I$36+I21*I$36+I45   <- as written in I46  fmt "$"#,##0.00
        values: I=2.046857005, J=1.873966341, K=1.808404932, L=4.401658559, M=1.989137431
[47] E="Total vaccine costs per child vaccinated" | F="$" | G="calc" | H="-"
    I:M  =I36*I39/(1-$H16)   <- as written in I47  fmt "$"#,##0.00
        values: I=8.921432133, J=8.167870788, K=7.882114791, L=8.587901528, M=8.669855564
[48] E="Cost per child vaccinated, Gavi" | F="$" | G="calc" | H="-"
    I:M  =I47-I45   <- as written in I48  fmt "$"#,##0.00
        values: I=8.32468082, J=7.621524916, K=7.354883032, L=5.582135993, M=8.089932115
[50] C="Summary of costs"
[51] E="Total costs per child, all actors" | F="$" | G="calc" | H="-"
    I:M  =I48+I46   <- as written in I51  fmt "$"#,##0.00
        values: I=10.37153782, J=9.495491258, K=9.163287964, L=9.983794553, M=10.07906955
[52] E="Percentage of total costs borne by domestic governments" | F="%" | G="calc" | H="-"
    I:M  =I46/I51   <- as written in I52  fmt 0%
        values: I=0.1973532796, J=0.1973532796, K=0.1973532796, L=0.4408803222, M=0.1973532796
[53] E="Percentage of total costs borne by Gavi" | F="%" | G="calc" | H="-"
    I:M  =I48/I51   <- as written in I53  fmt 0%
        values: I=0.8026467204, J=0.8026467204, K=0.8026467204, L=0.5591196778, M=0.8026467204
[54] E="Percentage of total costs borne by other actors" | F="%" | G="calc" | H="-"
    I:M  =I49/I52   <- as written in I54  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0
[55] E="CHECKSUM" | F="%" | G="calc" | H="-"
    I:M  =sum(I52:I54)   <- as written in I55  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1
```
