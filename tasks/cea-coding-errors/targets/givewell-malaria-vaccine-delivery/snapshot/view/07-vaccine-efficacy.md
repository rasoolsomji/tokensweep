# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for the effect size of vaccination campaigns" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
    N  =average(I4:M4)   <- as written in N4  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: N=14.1605711
[5] A="Expected number of doses received"
[7] C="Malaria vaccine dropout rates, adjusted for dropout rates over time"
[8] E="Among children vaccinated, percentage who would receive one dose" [note] | F="%" | G="supp"
    H  =Inputs!H24   <- as written in H8  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=-
    I:M  ='Children vaccinated'!I22   <- as written in I8  (pattern 2 of 2 in this row)  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1
[9] E="Among children vaccinated, percentage who would receive two doses (relative to those who receive one)" | F="%" | G="supp"
    H  =Inputs!H25   <- as written in H9  (pattern 1 of 2 in this row)
        values: H=-
    I:M  ='Children vaccinated'!I23   <- as written in I9  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7877790834, J=0.7240223464, K=0.7100977199, L=0.7578947368, M=0.7755813953
[10] E="Among children vaccinated, percentage who would receive three doses (relative to those who receive two)" | F="%" | G="supp"
    H  =Inputs!H26   <- as written in H10  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=-
    I:M  ='Children vaccinated'!I24   <- as written in I10  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7770883055, J=0.7111111111, K=0.6664220183, L=0.752, M=0.7436281859
[11] E="Among children vaccinated, percentage who would receive four doses (relative to those who receive three)" | F="%" | G="supp" | H="-"
    I:M  ='Children vaccinated'!I25   <- as written in I11  fmt 0%
        values: I=0.4662529833, J=0.4266666667, K=0.399853211, L=0.4512, M=0.4461769115
[13] C="Share of children who receive 1 to 4 doses"
[14] E="Share of vaccinated children who will receive all 4 doses of the vaccine" | F="%" | G="calc" | H="-"
    I:M  =I8*I9*I10*I11   <- as written in I14  fmt 0%
        values: I=0.2854279133, J=0.219673743, K=0.1892204381, L=0.2571555032, M=0.2573299397
[15] E="Share of vaccinated children who will receive only 3 doses of the vaccine" | F="%" | G="calc" | H="-"
    I:M  =I8*I9*I10-I14   <- as written in I15  fmt 0%
        values: I=0.3267459998, J=0.2951865922, K=0.2840043176, L=0.3127813389, M=0.3194142464
[16] E="Share of vaccinated children who will receive only 2 doses of the vaccine" | F="%" | G="calc" | H="-"
    I:M  =I8*I9-(I15+I14)   <- as written in I16  fmt 0%
        values: I=0.1756051704, J=0.2091620112, K=0.2368729642, L=0.1879578947, M=0.1988372093
[17] E="Share of vaccinated children who will receive only 1 dose of the vaccine" | F="%" | G="calc" | H="-"
    I:M  =I8-SUM(I14:I16)   <- as written in I17  fmt 0%
        values: I=0.2122209166, J=0.2759776536, K=0.2899022801, L=0.2421052632, M=0.2244186047
[19] A="Malaria vaccine efficacy"
[21] C="Vaccine used"
[22] E="Vaccine used" | F="%" | G="input"
    H:M  =Inputs!H23   <- as written in H22  fmt 0%
        values: H=, I=R21, J=R21, K=R21, L=R21, M=R21
[24] C="Data from clinical trials"
[25] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E91   <- as written in E25
        values: E=Efficacy of RTS,S vaccine against multip…, H=0.551
[26]
    E:H  =Inputs!E92   <- as written in E26
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.676
[27]
    E:H  =Inputs!E93   <- as written in E27
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.62
[28]
    E:H  =Inputs!E94   <- as written in E28
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.746
[29]
    E:H  =Inputs!E95   <- as written in E29
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.279
[30]
    E:H  =Inputs!E96   <- as written in E30
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.446
[31]
    E:H  =Inputs!E97   <- as written in E31
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.05
[32]
    E:H  =Inputs!E98   <- as written in E32
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.248
[33]
    E:M  =Inputs!E105   <- as written in E33
        values: E=Efficacy of R21 vaccine against multiple…, F=%, G=input, H=0.79, I=-, J=-, K=-, L=-, M=-
[34]
    E,H  =Inputs!E106   <- as written in E34  (pattern 1 of 2 in this row)
        values: E=Efficacy of R21 vaccine against multiple…, H=0.68
    F:G,I:M  =Inputs!F107   <- as written in F34  (pattern 2 of 2 in this row)
        values: F=%, G=input, I=-, J=-, K=-, L=-, M=-
[35] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E100   <- as written in E35
        values: E=Efficacy of RTS,S malaria vaccine, 19-30…, H=0.161
[36] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E101   <- as written in E36
        values: E=Efficacy of RTS,S malaria vaccine, 31-46…, H=0.029
[37] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E102   <- as written in E37
        values: E=Efficacy of RTS,S malaria vaccine, 19-30…, H=0.374
[38] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E103   <- as written in E38
        values: E=Efficacy of RTS,S malaria vaccine, 31-46…, H=0.123
[39] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E108   <- as written in E39
        values: E=Partial efficacy from receiving 2 doses …, H=0.4
[40] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E109   <- as written in E40
        values: E=Weight on the 6–18 month window for mont…, H=0.8
[41] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E110   <- as written in E41
        values: E=Weight on the 18+ month window for month…, H=0.5
[42] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E111   <- as written in E42
        values: E=Weight on the 18+ month window for month…, H=1
[43] F="%" | G="input" | I:M="-"
    E,H  =Inputs!E112   <- as written in E43
        values: E=Share of the year-2 dose-4 increment lef…, H=0.5
[45] C="Malaria transmission intensity"
[46] E="Malaria transmission intensity" | F="char" | G="input" | H="-"
    I:M  =Inputs!I86   <- as written in I46  fmt 0%
        values: I=Medium, J=Medium, K=Medium, L=Medium, M=Medium
[48] C="Malaria vaccine efficacy (4 doses)"
[49] E="Estimated vaccine efficacy, months 0-6 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I57   <- as written in I49  fmt 0%
        values: I=0.709, J=0.709, K=0.709, L=0.709, M=0.709
[50] E="Estimated vaccine efficacy, months 7-12 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I58   <- as written in I50  fmt 0%
        values: I=0.4389717426, J=0.4389717426, K=0.4389717426, L=0.4389717426, M=0.4389717426
[51] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I  =1-(1-I59)*((1-$H$37)/(1-$H$35))   <- as written in I51  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.4433999041
    J:M  =1-(1-J59)*(1-$H$37)/(1-$H$35)   <- as written in J51  (pattern 2 of 2 in this row)  fmt 0%
        values: J=0.4433999041, K=0.4433999041, L=0.4433999041, M=0.4433999041
[52] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  =1-(1-I60)*(1-$H$38)/(1-$H$36)   <- as written in I52  fmt 0%
        values: I=0.2201496891, J=0.2201496891, K=0.2201496891, L=0.2201496891, M=0.2201496891
[53] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  =1-(1-I61)*(1-$H$43*(1-(1-$H$38)/(1-$H$36)))   <- as written in I53  fmt 0%
        values: I=0.1182685897, J=0.1182685897, K=0.1182685897, L=0.1182685897, M=0.1182685897
[54] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[56] C="Malaria vaccine efficacy (3 doses)"
[57] E="Estimated vaccine efficacy, months 0-6 after primary series" | F="%" | G="calc" | H="-"
    I:M  =AVERAGE(AVERAGE($H27,$H28), AVERAGE($H33,$H34))   <- as written in I57  fmt 0%
        values: I=0.709, J=0.709, K=0.709, L=0.709, M=0.709
[58] E="Estimated vaccine efficacy, months 7-12 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I57*((1-$H40)+$H40*IFS(I$46="High",$H$29/$H$27,I$46="Medium",AVERAGE($H$29/$H$27,$H$30/$H$28),I$46="Low",$H$30/$H$28))   <- as written in I58  fmt 0%
        values: I=0.4389717426, J=0.4389717426, K=0.4389717426, L=0.4389717426, M=0.4389717426
[59] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  =I57*IFS(I$46="High",$H$29/$H$27,I$46="Medium",AVERAGE($H$29/$H$27,$H$30/$H$28),I$46="Low",$H$30/$H$28)*((1-$H$41)+$H$41*IFS(I$46="High",$H$31/$H$29,I$46="Medium",AVERAGE($H$31/$H$29,$H$32/$H$30),I$46="Low",$H$32/$H$30))   <- as written in I59  fmt 0%
        values: I=0.2540136094, J=0.2540136094, K=0.2540136094, L=0.2540136094, M=0.2540136094
[60] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  =I57*IFS(I$46="High",$H$29/$H$27,I$46="Medium",AVERAGE($H$29/$H$27,$H$30/$H$28),I$46="Low",$H$30/$H$28)*((1-$H$42)+$H$42*IFS(I$46="High",$H$31/$H$29,I$46="Medium",AVERAGE($H$31/$H$29,$H$32/$H$30),I$46="Low",$H$32/$H$30))   <- as written in I60  fmt 0%
        values: I=0.1365625406, J=0.1365625406, K=0.1365625406, L=0.1365625406, M=0.1365625406
[61] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  =I60 * I$60/I$59   <- as written in I61  fmt 0%
        values: I=0.07341861536, J=0.07341861536, K=0.07341861536, L=0.07341861536, M=0.07341861536
[62] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[64] C="Malaria vaccine efficacy (2 doses)"
[65] E="Estimated vaccine efficacy, months 0-6 after primary series" | F="%" | G="calc" | H="-"
    I:M  =$H39*I57   <- as written in I65  fmt 0%
        values: I=0.2836, J=0.2836, K=0.2836, L=0.2836, M=0.2836
[66] E="Estimated vaccine efficacy, months 7-12 after primary series" | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[67] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[68] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[69] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[70] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[72] C="Share of malaria deaths by age group"
[73] E="Share of u5 malaria mortality for children under 6 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I80   <- as written in I73  fmt 0%
        values: I=0.1490098853, J=0.1446475118, K=0.1599414966, L=0.1100261499, M=0.1522242168
[74] E="Share of u5 malaria mortality for children aged 6-11 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I81   <- as written in I74  fmt 0%
        values: I=0.1696886102, J=0.2069442111, K=0.2194757857, L=0.1662296025, M=0.2062797336
[75] E="Share of u5 malaria mortality for children aged 12-18 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I82   <- as written in I75  fmt 0%
        values: I=0.1335353884, J=0.1201006303, K=0.1223596111, L=0.1275374395, M=0.1336535406
[76] E="Share of u5 malaria mortality for children aged 19-30 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I83   <- as written in I76  fmt 0%
        values: I=0.2133655097, J=0.1989267997, K=0.1957951937, L=0.2164406676, M=0.2068100353
[77] E="Share of u5 malaria mortality for children aged 31-42 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I84   <- as written in I77  fmt 0%
        values: I=0.1529102426, J=0.1509023388, K=0.1401211652, L=0.1710564562, M=0.1395629895
[78] E="Share of u5 malaria mortality for children aged 43-54 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I85   <- as written in I78  fmt 0%
        values: I=0.1257102426, J=0.1237023388, K=0.1129211652, L=0.1438564562, M=0.1123629895
[79] E="Share of u5 malaria mortality for children aged 55-59 months" | F="#" | G="supp" | H="-"
    I:M  ='Malaria mortality'!I86   <- as written in I79  fmt 0%
        values: I=0.0557801213, J=0.05477616942, K=0.0493855826, L=0.0648532281, M=0.04910649473
[81] C="Reduction in malaria mortality"
[82] E="Reduction in malaria mortality in treated population over first five years of life, children who receive 4 doses" [note] | F="%" | G="calc" | H="-"
    I:M  =SUMPRODUCT(I74:I79,I49:I54)   <- as written in I82  fmt 0%
        values: I=0.3220644487, J=0.3354995567, K=0.3403389717, L=0.3244836173, M=0.3406357696
[83] E="Reduction in malaria mortality in treated population over first five years of life, children who receive 3 doses" [note] | F="%" | G="calc" | H="-"
    I  =SUMPRODUCT(I$74:I$79,I57:I62)   <- as written in I83  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.2632365131
    J:M  =SUMPRODUCT(J74:J79,J57:J62)   <- as written in J83  (pattern 2 of 2 in this row)  fmt 0%
        values: J=0.2796640043, K=0.2864812055, L=0.2627426415, M=0.2847636338
[84] E="Reduction in malaria mortality in treated population over first five years of life, 2 doses" | F="%" | G="calc" | H="-"
    I:M  =SUMPRODUCT(I$74:I$79,I65:I70)   <- as written in I84  fmt 0%
        values: I=0.04812368984, J=0.05868937828, K=0.06224333282, L=0.04714271526, M=0.05850093245
[85] E="Reduction in malaria mortality in treated population over first five years of life, 1-dose" | F="%" | G="input" | H="-"
    I:M  entered values: I=0, J=0, K=0, L=0, M=0  fmt 0%
[86] E="Reduction in malaria mortality in treated population over first five years of life, aggregated across the expected number of doses received" | F="%" | G="calc" | H="-"
    I:M  =SUMPRODUCT(I82:I85,I14:I17)   <- as written in I86  fmt 0%
        values: I=0.1863884299, J=0.1685290962, K=0.1605047514, L=0.1744845886, M=0.1902455057
[88] C="Adjustments"
[89] E="Internal validity adjustment" | F="%" | G="input" | I:M="-"
    H  =Inputs!H113   <- as written in H89  fmt 0%
        values: H=0
[90] E="External validity adjustment" | F="%" | G="input" | I:M="-"
    H  =Inputs!H114   <- as written in H90  fmt 0%
        values: H=-0.15
[91] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | F="%" | G="input" | I:M="-"
    H  =Inputs!H115   <- as written in H91  fmt 0%
        values: H=1
[92] E="Reduction in malaria mortality in treated population over first five years of life, aggregated across the expected number of doses received, IV/EV adjusted" | F="%" | G="calc" | H="-"
    I:M  =I86*(1+$H89)*(1+$H90)*$H91   <- as written in I92  fmt 0%
        values: I=0.1584301655, J=0.1432497317, K=0.1364290386, L=0.1483119003, M=0.1617086798
[93] E="Reduction in malaria incidence during first five years of life, aggregated across the expected number of doses received, IV/EV adjusted" | F="%" | G="calc" | H="-"
    I:M  =(SUMPRODUCT(I49:I54,{6;6;12;12;12;12})*I14 + SUMPRODUCT(I57:I62,{6;6;12;12;12;12})*I15 + SUMPRODUCT(I65:I70,{6;6;12;12;12;12})*I16)/60*(1+$H89)*(1+$H90)   <- as written in I93  fmt 0%
        values: I=0.1276769965, J=0.1077615875, K=0.09943731899, L=0.118994199, M=0.1204670821
[95] C="Malaria vaccine efficacy (illustrative)"
[96] E="Estimated vaccine efficacy, months 0-5 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I49*I$14+I57*I$15+I65*I$16   <- as written in I96  fmt 0%
        values: I=0.4838329307, J=0.424354324, K=0.4026935244, L=0.45739008, M=0.4653018605
[97] E="Estimated vaccine efficacy, months 6-12 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I50*I$14+I58*I$15+I66*I$16   <- as written in I97  fmt 0%
        values: I=0.2687270494, J=0.2260091386, K=0.2077322957, L=0.2501861688, M=0.2531744004
[98] E="Estimated vaccine efficacy, months 13-24 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I51*I$14+I59*I$15+I67*I$16   <- as written in I98  fmt 0%
        values: I=0.2095566401, J=0.1723847283, K=0.1560412859, L=0.1934734423, M=0.1952356362
[99] E="Estimated vaccine efficacy, months 25-36 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I52*I$14+I60*I$15+I68*I$16   <- as written in I99  fmt 0%
        values: I=0.1074581302, J=0.08867253719, K=0.08044117175, L=0.09932691835, M=0.1002711272
[100] E="Estimated vaccine efficacy, months 37-48 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I53*I$14+I61*I$15+I69*I$16   <- as written in I100  fmt 0%
        values: I=0.05774639564, J=0.04765269465, K=0.04323003811, L=0.0533773915, M=0.05388500074
[101] E="Estimated vaccine efficacy, months 49-60 after primary series" | F="%" | G="calc" | H="-"
    I:M  =I54*I$14+I62*I$15+I70*I$16   <- as written in I101  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0
```
