# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda" | O="Notes"
[3] A="Supplemental calculations for cost per child-year of the program" | H="Overall"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xcash" | G="main"
    I:M  =CEA!I4   <- as written in I4  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="Costs per actor"
[7] C="Additional children vaccinated"
[8] H="-"
    E:G,I:M  ='Children vaccinated'!E46   <- as written in E8
        values: E=Total additional children vaccinated if …, F=#, G=calc, I=132965.76, J=137979.0971, K=143621.94, L=208912.8186, M=116811.619
[9]
    E:M  =Inputs!E12   <- as written in E9
        values: E=Percentage of children that receive four…, F=%, G=input, H=0.6, I=-, J=-, K=-, L=-, M=-
[10] E="Average number of doses received by each child who receives at least 3 doses" | F="#" | G="calc" | I:M="-"
    H  =3+H9   <- as written in H10  fmt #,##0.0
        values: H=3.6
[12] C="Costs to grantee"
[13]
    E:M  =Inputs!E8   <- as written in E13
        values: E=Grant size, F=$, G=input, H=18200000, I=-, J=-, K=-, L=-, M=-
[14] F="%" | G="calc" | H="-"
    E,I:M  =Inputs!E9   <- as written in E14
        values: E=Rough share of total grant allocated to …, I=0.15, J=0.25, K=0.15, L=0.3, M=0.15
[15] E="Costs per child vaccinated, PATH" | F="$" | G="calc"
    H  =sumproduct(I15:M15,I8:M8)/sum(I8:M8)   <- as written in H15  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: H=24.58491894
    I:M  =I14/I8*$H$13   <- as written in I15  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=20.53160152, J=32.97600938, K=19.00823788, L=26.13530389, M=23.37096278
[17] C="Vaccine costs"
[18]
    E:M  =Inputs!E16   <- as written in E18
        values: E=Cost per dose of vaccine, F=$, G=input, H=-, I=9.81, J=3.9, K=3.9, L=3.9, M=3.9
[20] C="Costs to other actors"
[21]
    E:M  =Inputs!E13   <- as written in E21
        values: E=Cost per child vaccinated, domestic gove…, F=$, G=input, H=8.25, I=-, J=-, K=-, L=-, M=-
[22]
    E:M  =Inputs!E14   <- as written in E22
        values: E=Cost per dose paid by countries with Gav…, F=%, G=input, H=-, I=0, J=0, K=0, L=0.35, M=0
[23]
    E:M  =Inputs!E15   <- as written in E23
        values: E=Cost per dose paid by countries with Gav…, F=$, G=input, H=-, I=0.2, J=0.2, K=0.2, L=0, M=0.2
[24] E="Vaccine costs per child vaccinated borne by domestic governments" | F="$" | G="calc" | H="-"
    I:M  =(I23*$H$10)+(I22*I18*$H10)   <- as written in I24  fmt "$"#,##0.00
        values: I=0.72, J=0.72, K=0.72, L=4.914, M=0.72
[25] E="Costs per child vaccinated, domestic governments (including co-financing vaccines)" | F="$" | G="calc" | H="-"
    I:M  =$H21+I24   <- as written in I25  fmt "$"#,##0.00
        values: I=8.97, J=8.97, K=8.97, L=13.164, M=8.97
[26] E="Total vaccine costs per child vaccinated" | F="$" | G="calc" | H="-"
    I:M  =$H10*I18   <- as written in I26  fmt "$"#,##0.00
        values: I=35.316, J=14.04, K=14.04, L=14.04, M=14.04
[27] E="Cost per child vaccinated , Gavi" | F="$" | G="calc" | H="-"
    I:M  =I26-I24   <- as written in I27  fmt "$"#,##0.00
        values: I=34.596, J=13.32, K=13.32, L=9.126, M=13.32
[29] C="Summary of costs"
[30] E="Total annual costs per child, all actors" | F="$" | G="calc" | H="-"
    I:M  =I27+I25+I15   <- as written in I30  fmt "$"#,##0.00
        values: I=64.09760152, J=55.26600938, K=41.29823788, L=48.42530389, M=45.66096278
[31] E="Percentage of total costs borne by grantee" | F="%" | G="calc" | H="-"
    I:M  =I15/I30   <- as written in I31  fmt 0.0%
        values: I=0.3203177815, J=0.5966779536, K=0.4602675285, L=0.5397034564, M=0.5118368374
[32] E="Percentage of total costs borne by domestic governments" | F="%" | G="calc" | H="-"
    I:M  =I25/I30   <- as written in I32  fmt 0.0%
        values: I=0.1399428339, J=0.162305911, K=0.2172005505, L=0.2718413504, M=0.1964478945
[33] E="Percentage of total costs borne by Gavi" | F="%" | G="calc" | H="-"
    I:M  =I27/I30   <- as written in I33  fmt 0.0%
        values: I=0.5397393846, J=0.2410161354, K=0.3225319211, L=0.1884551932, M=0.2917152681
[34] E="CHECKSUM" | F="%" | G="calc" | H="-"
    I:M  =sum(I31:I33)   <- as written in I34  fmt 0.00%
        values: I=1, J=1, K=1, L=1, M=1
```
