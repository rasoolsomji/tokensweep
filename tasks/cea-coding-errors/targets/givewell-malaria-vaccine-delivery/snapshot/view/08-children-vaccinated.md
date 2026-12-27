# Children vaccinated

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for number of children reached by program" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=12.19481623, J=20.78426555, K=9.504065593, L=16.89951724, M=11.42019091
[5] A="Doses per child"
[7] C="Vaccination coverage"
[8]
    E:M  =Inputs!E8   <- as written in E8
        values: E=Coverage of the 1st dose of the pentaval…, F=%, G=input, H=-, I=0.851, J=0.179, K=0.614, L=0.475, M=0.688
[9]
    E:G,I:M  =Inputs!E9   <- as written in E9  (pattern 1 of 2 in this row)
        values: E=Coverage of the 2nd dose of the pentaval…, F=%, G=input, I=0.838, J=0.162, K=0.545, L=0.45, M=0.667
    H  =Inputs!H10   <- as written in H9  (pattern 2 of 2 in this row)
        values: H=-
[10] H="-"
    E:G,I:M  =Inputs!E10   <- as written in E10
        values: E=Coverage of the 3rd dose of the pentaval…, F=%, G=input, I=0.814, J=0.144, K=0.454, L=0.423, M=0.62
[12] C="Dropout rates, based on most recent coverage estimates"
[13] E="Dropout rate from the 1st dose to the 2nd dose of the pentavalent vaccine" | F="%" | G="calc" | H="-"
    I:M  =1-I9/I8   <- as written in I13  fmt 0%
        values: I=0.01527614571, J=0.09497206704, K=0.1123778502, L=0.05263157895, M=0.03052325581
[14] E="Dropout rate from the 2nd dose to the 3rd dose of the pentavalent vaccine" | F="%" | G="calc" | H="-"
    I:M  =1-I10/I9   <- as written in I14  fmt 0%
        values: I=0.02863961814, J=0.1111111111, K=0.1669724771, L=0.06, M=0.07046476762
[16] C="Adjustments to dropout rates for malaria vaccines"
[17] E="Adjustment for dropout between the 1st and 2nd dose" | F="%" | G="input"
    H:M  =Inputs!H13   <- as written in H17
        values: H=-, I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2
[18] E="Adjustment for dropout between the 2nd and 3rd dose" | F="%" | G="input"
    H:M  =Inputs!H14   <- as written in H18
        values: H=-, I=-0.2, J=-0.2, K=-0.2, L=-0.2, M=-0.2
[19] E="Dropout between malaria vaccine doses 3 and 4, relative to dropout between doses 2 and 3" | F="%" | G="input"
    H:M  =Inputs!H15   <- as written in H19
        values: H=-, I=-0.4, J=-0.4, K=-0.4, L=-0.4, M=-0.4
[21] C="Estimated malaria vaccine doses received per child"
[22] E="Among children vaccinated, percentage who would receive one dose" [note] | F="%" | G="input"
    H  ='Vaccine efficacy'!H8   <- as written in H22  fmt "$"#,##0.00
        values: H=-
    I:M  entered values: I=1, J=1, K=1, L=1, M=1  fmt 0%
[23] E="Among children vaccinated, % of children who complete the 1st dose who go on to complete the 2nd" | F="%" | G="calc"
    H  ='Vaccine efficacy'!H9   <- as written in H23  (pattern 1 of 2 in this row)
        values: H=-
    I:M  =(1-I13)*(1+I17)   <- as written in I23  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7877790834, J=0.7240223464, K=0.7100977199, L=0.7578947368, M=0.7755813953
[24] E="Among children vaccinated, % of children who complete the 2nd dose who go on to complete the 3rd" | F="%" | G="calc"
    H  ='Vaccine efficacy'!H10   <- as written in H24  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=-
    I:M  =(1-I14)*(1+I18)   <- as written in I24  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.7770883055, J=0.7111111111, K=0.6664220183, L=0.752, M=0.7436281859
[25] E="Among children vaccinated, % of children who complete the 3rd dose who go on to complete the 4th" | F="%" | G="calc"
    H  ='Vaccine efficacy'!H11   <- as written in H25  (pattern 1 of 2 in this row)
        values: H=-
    I:M  =I24*(1+I19)   <- as written in I25  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.4662529833, J=0.4266666667, K=0.399853211, L=0.4512, M=0.4461769115
[26] E="Total number of doses a vaccinated child will receive, on average" | F="#" | G="calc" | H="-"
    I:M  =I22+I22*I23+I22*I23*I24+I22*I23*I24*I25   <- as written in I26  fmt #,##0.0
        values: I=2.68538091, J=2.458556425, K=2.372542914, L=2.584987082, M=2.609655521
[28] A="Costs of vaccination"
[30] C="Vaccine costs"
[31]
    E:M  =Inputs!E24   <- as written in E31
        values: E=Costs per dose of vaccine, F=$, G=input, H=-, I=2.99, J=2.99, K=2.99, L=2.99, M=2.99
[32]
    E:M  =Inputs!E27   <- as written in E32
        values: E=Vaccine wastage, F=%, G=input, H=0.1, I=, J=, K=, L=, M=
[33] E="Costs per dose of vaccine, adjusted for wastage" | G="calc"
    F,H  =Inputs!F26   <- as written in F33  (pattern 1 of 2 in this row)
        values: F=$, H=-
    I:M  =I31/(1-$H32)   <- as written in I33  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=3.322222222, J=3.322222222, K=3.322222222, L=3.322222222, M=3.322222222
[35] C="Non-vaccine costs"
[36]
    E:M  =Inputs!E28   <- as written in E36
        values: E=Injection supplies costs, F=$, G=input, H=-, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04
[37]
    E:M  =Inputs!E29   <- as written in E37
        values: E=Recurring direct delivery costs per dose…, F=$, G=input, H=0.5, I=-, J=-, K=-, L=-, M=-
[38]
    E:M  =Inputs!E30   <- as written in E38
        values: E=Other costs of introduction, per dose, F=$, G=input, H=1.38, I=-, J=-, K=-, L=-, M=-
[40] C="Total costs of vaccination covered by grant"
[41] E="Total vaccine costs, adjusted for wastage" | G="calc" | H="-"
    F  =Inputs!F29   <- as written in F41  (pattern 1 of 2 in this row)
        values: F=$
    I:M  =I33*I26   <- as written in I41  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=8.921432133, J=8.167870788, K=7.882114791, L=8.587901528, M=8.669855564
[42] E="Total delivery costs, adjusted for wastage" | F="$" | G="calc" | H="-"
    I:M  =(I36+$H$37)/(1-$H$32)*I26   <- as written in I42  fmt "$"#,##0.00
        values: I=1.611228546, J=1.475133855, K=1.423525748, L=1.550992249, M=1.565793313
[43] E="Total other costs of administration" | F="$" | G="calc" | H="-"
    I:M  =$H$38*I26   <- as written in I43  fmt "$"#,##0.00
        values: I=3.705825655, J=3.392807866, K=3.274109221, L=3.567282173, M=3.601324619
[44] E="Total costs of vaccination per child" [note] | F="$" | G="calc" | H="-"
    I:M  =SUM(I41:I43)   <- as written in I44  fmt "$"#,##0.00
        values: I=14.23848633, J=13.03581251, K=12.57974976, L=13.70617595, M=13.8369735
[46] A="Additional children vaccinated as a result of the grant"
[48] C="GiveWell costs"
[49] E="Grant size" | F="$" | G="input" | I:M="-"
    H  =Inputs!H20   <- as written in H49  fmt "$"#,##0
        values: H=1000000
[50] E="Total additional children vaccinated if we make the grant" | F="#" | G="calc" | H="-"
    I:M  =$H49/I44   <- as written in I50  fmt #,##0
        values: I=70232.18455, J=76711.75075, K=79492.83722, L=72959.8105, M=72270.13915
[52] A="Additional doses administered as a result of the grant (illustrative)"
[54] C="Malaria vaccine retention rates"
[55] E="Among children vaccinated, percentage who would receive one dose" | F="%" | G="feed" | H="-"
    I:M  =I22   <- as written in I55  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1
[56] E="Among children vaccinated, % of children who complete the 1st dose who go on to complete the 2nd" | F="%" | G="feed" | H="-"
    I:M  =I23   <- as written in I56  fmt 0%
        values: I=0.7877790834, J=0.7240223464, K=0.7100977199, L=0.7578947368, M=0.7755813953
[57] E="Among children vaccinated, % of children who complete the 2nd dose who go on to complete the 3rd" | F="%" | G="feed" | H="-"
    I:M  =I24   <- as written in I57  fmt 0%
        values: I=0.7770883055, J=0.7111111111, K=0.6664220183, L=0.752, M=0.7436281859
[58] E="Among children vaccinated, % of children who complete the 3rd dose who go on to complete the 4th" | F="%" | G="feed" | H="-"
    I:M  =I25   <- as written in I58  fmt 0%
        values: I=0.4662529833, J=0.4266666667, K=0.399853211, L=0.4512, M=0.4461769115
[60] C="Number of doses administered"
[61] E="% of vaccinated children who receive at least 1 dose" | H="-"
    I:M  =I55   <- as written in I61  fmt 0%
        values: I=1, J=1, K=1, L=1, M=1
[62] E="% of vaccinated children who receive at least 2 doses" | H="-"
    I:M  =I55*I56   <- as written in I62  fmt 0%
        values: I=0.7877790834, J=0.7240223464, K=0.7100977199, L=0.7578947368, M=0.7755813953
[63] E="% of vaccinated children who receive at least 3 doses" | H="-"
    I:M  =I55*I56*I57   <- as written in I63  fmt 0%
        values: I=0.612173913, J=0.5148603352, K=0.4732247557, L=0.5699368421, M=0.576744186
[64] E="% of vaccinated children who receive at least 4 doses" | H="-"
    I:M  =I55*I56*I57*I58   <- as written in I64  fmt 0%
        values: I=0.2854279133, J=0.219673743, K=0.1892204381, L=0.2571555032, M=0.2573299397
[65] E="1st doses administered" | H="-"
    I:M  =I61*I$50   <- as written in I65  fmt #,##0
        values: I=70232.18455, J=76711.75075, K=79492.83722, L=72959.8105, M=72270.13915
[66] E="2nd doses administered" | H="-"
    I:M  =I62*I$50   <- as written in I66  fmt #,##0
        values: I=55327.44597, J=55541.02177, K=56447.68246, L=55295.85638, M=56051.37536
[67] E="3rd doses administered" | H="-"
    I:M  =I63*I$50   <- as written in I67  fmt #,##0
        values: I=42994.31124, J=39495.8377, K=37617.97848, L=41582.48399, M=41681.38258
[68] E="4th doses administered" | H="-"
    I:M  =I64*I$50   <- as written in I68  fmt #,##0
        values: I=20046.22588, J=16851.55742, K=15041.66949, L=18762.01678, M=18597.27055
[69] E="Total doses administered" | H="-"
    I:M  =SUM(I65:I68)   <- as written in I69  fmt #,##0
        values: I=188600.1676, J=188600.1676, K=188600.1676, L=188600.1676, M=188600.1676
[70] E="Total costs of doses covered by grant (check)"
    I:M  =I69*((I31+I36+$H37)/(1-$H32)+$H38)   <- as written in I70  fmt "$"#,##0
        values: I=1000000, J=1000000, K=1000000, L=1000000, M=1000000
[72] C="Share of doses administered as a result of the grant that are..."
[73] E="1st doses administered"
    I:M  =I65/I$69   <- as written in I73  fmt 0%
        values: I=0.3723866496, J=0.4067427495, K=0.421488688, L=0.3868491285, M=0.3831923378
[74] E="2nd doses administered"
    I:M  =I66/I$69   <- as written in I74  fmt 0%
        values: I=0.2933584135, J=0.2944908399, K=0.2992981563, L=0.2931909185, M=0.297196848
[75] E="3rd doses administered"
    I:M  =I67/I$69   <- as written in I75  fmt 0%
        values: I=0.2279653925, J=0.2094157084, K=0.1994588814, L=0.2204795707, M=0.221003953
[76] E="4th doses administered"
    I:M  =I68/I$69   <- as written in I76  fmt 0%
        values: I=0.1062895443, J=0.08935070223, K=0.0797542742, L=0.0994803823, M=0.09860686117
```
