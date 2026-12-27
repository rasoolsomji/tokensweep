# Children vaccinated

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] I="PATH"
[2] I="Burkina Faso" | J="DRC" | K="Mozambique" | L="Nigeria" | M="Uganda"
[3] A="Supplemental calculations for number of children reached by program" | H="Overall" | O="Source" | P="GW analysis and discussion"
[4] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xcash" | G="main"
    H  =AVERAGE(I4:M4)   <- as written in H4  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: H=10.02216177
    I:M  =CEA!I4   <- as written in I4  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: I=10.0437047, J=9.981619047, K=10.04361381, L=10.02276912, M=10.01910219
[5] A="Additional children vaccinated as a result of coverage increases"
[7] C="Additional children reached in 2024 as a result of speeding up vaccine rollout" [note]
[8] E="Annual births in areas of medium-to-high malaria transmission" | F="#" | G="input" | O="PATH, estimates of target populations, November 10, 2023 (unpublished)"
    H  =sum(I8:M8)   <- as written in H8  fmt #,##0
        values: H=13738271
    I:M  entered values: I=831036, J=3659923, K=586212, L=6917643, M=1743457  fmt #,##0
[10] C="Estimated vaccine coverage rates in the scenario where a grant is made"
[11] E="2024 coverage rate if a grant is made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.48, J=0.0677, K=0.18, L=0.0602, M=0.12  fmt 0%
[12] E="2025 coverage rate if a grant is made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.61, J=0.32, K=0.605, L=0.32, M=0.53  fmt 0%
[13] E="2026 coverage rate if a grant is made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.63, J=0.36, K=0.62, L=0.36, M=0.587  fmt 0%
[14] E="2027 coverage rate if a grant is made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I  entered values: I=0.64  fmt 0%
    J:M  =J22   <- as written in J14  fmt 0%
        values: J=0.39, K=0.63, L=0.39, M=0.61
[15] E="2028 coverage rate if a grant is made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  =I23   <- as written in I15  fmt 0%
        values: I=0.67, J=0.42, K=0.65, L=0.42, M=0.65
[16] E="2029 coverage rate if a grant is made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  =I24   <- as written in I16  fmt 0%
        values: I=0.7, J=0.43, K=0.68, L=0.43, M=0.68
[18] C="Estimated vaccine coverage rates in the counterfactual scenario where no grant is made"
[19] E="2024 coverage rate if a grant is not made" [note] | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.4, J=0.05, K=0.1, L=0.05, M=0.1  fmt 0%
[20] E="2025 coverage rate if a grant is not made" | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.56, J=0.31, K=0.51, L=0.31, M=0.51  fmt 0%
[21] E="2026 coverage rate if a grant is not made" | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.6, J=0.35, K=0.55, L=0.35, M=0.56  fmt 0%
[22] E="2027 coverage rate if a grant is not made" | F="%" | G="input" | H="-" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    I:M  entered values: I=0.64, J=0.39, K=0.63, L=0.39, M=0.61  fmt 0%
[23] E="2028 coverage rate if a grant is not made" [note] | F="%" | G="input" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    H  =H14   <- as written in H23  fmt 0%
        values: H=-
    I:M  entered values: I=0.67, J=0.42, K=0.65, L=0.42, M=0.65  fmt 0%
[24] E="2029 coverage rate if a grant is not made" [note] | F="%" | G="input" | O="GW guesstimate" | P="GW's analysis of coverage rates" [note]
    H  =H16   <- as written in H24  fmt 0%
        values: H=-
    I:M  entered values: I=0.7, J=0.43, K=0.68, L=0.43, M=0.68  fmt 0%
[25] E="Average coverage over 2025-2029" | F="%" | G="calc"
    H  =sumproduct(I25:M25,I$8:M$8)/sum(I$8:M$8)   <- as written in H25  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.4330956251
    I:M  =average(I20:I24)   <- as written in I25  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.634, J=0.38, K=0.604, L=0.38, M=0.602
[27] C="Estimated difference in coverage rates"
[28] E="Year 1 difference between intervention and counterfactual" | F="ppts" | G="input"
    H  =sumproduct(I28:M28,I$8:M$8)/sum(I$8:M$8)   <- as written in H28  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.02064230468
    I:M  =I11-I19   <- as written in I28  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.08, J=0.0177, K=0.08, L=0.0102, M=0.02
[29] E="Year 2 difference between intervention and counterfactual" | F="ppts" | G="input"
    H  =sumproduct(I29:M29,I$8:M$8)/sum(I$8:M$8)   <- as written in H29  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.01731562436
    I:M  =I12-I20   <- as written in I29  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.05, J=0.01, K=0.095, L=0.01, M=0.02
[30] E="Year 3 difference between intervention and counterfactual" | F="ppts" | G="input"
    H  =sumproduct(I30:M30,I$8:M$8)/sum(I$8:M$8)   <- as written in H30  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.01592739865
    I:M  =I13-I21   <- as written in I30  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.03, J=0.01, K=0.07, L=0.01, M=0.027
[31] E="Year 4 difference between intervention and counterfactual" | F="ppts" | G="input"
    H  =sumproduct(I31:M31,I$8:M$8)/sum(I$8:M$8)   <- as written in H31  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0
    I:M  =I14-I22   <- as written in I31  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0, J=0, K=0, L=0, M=0
[32] E="Year 5 difference between intervention and counterfactual" | F="ppts" | G="input"
    H  =sumproduct(I32:M32,I$8:M$8)/sum(I$8:M$8)   <- as written in H32  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0
    I:M  =I15-I23   <- as written in I32  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0, J=0, K=0, L=0, M=0
[33] E="Year 6 difference between intervention and counterfactual" | F="ppts" | G="input"
    H  =sumproduct(I33:M33,I$8:M$8)/sum(I$8:M$8)   <- as written in H33  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0
    I:M  =I16-I24   <- as written in I33  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0, J=0, K=0, L=0, M=0
[34] E="Average difference over 3 years of grant period" [note] | F="ppts" | G="calc"
    H  =sumproduct(I34:M34,I$8:M$8)/sum(I$8:M$8)   <- as written in H34  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.0179617759
    I:M  =AVERAGE(I28:I30)   <- as written in I34  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.05333333333, J=0.01256666667, K=0.08166666667, L=0.01006666667, M=0.02233333333
[35] E="Average difference over 6 years" | F="ppts" | G="calc"
    H  =sumproduct(I35:M35,I$8:M$8)/sum(I$8:M$8)   <- as written in H35  (pattern 1 of 2 in this row)  fmt 0.0%
        values: H=0.008980887948
    I:M  =AVERAGE(I28:I33)   <- as written in I35  (pattern 2 of 2 in this row)  fmt 0.0%
        values: I=0.02666666667, J=0.006283333333, K=0.04083333333, L=0.005033333333, M=0.01116666667
[37] A="Total additional children vaccinated as a result of the grant"
[39] E="Additional children vaccinated in year 1 if a grant is made" | F="#" | G="calc" | H="-"
    I:M  =I28*I$8   <- as written in I39  fmt #,##0
        values: I=66482.88, J=64780.6371, K=46896.96, L=70559.9586, M=34869.14
[40] E="Additional children vaccinated in year 2 if a grant is made" | F="#" | G="calc" | H="-"
    I:M  =I29*I$8   <- as written in I40  fmt #,##0
        values: I=41551.8, J=36599.23, K=55690.14, L=69176.43, M=34869.14
[41] E="Additional children vaccinated in year 3 if a grant is made" | F="#" | G="calc" | H="-"
    I:M  =I30*I$8   <- as written in I41  fmt #,##0
        values: I=24931.08, J=36599.23, K=41034.84, L=69176.43, M=47073.339
[42] E="Additional children vaccinated in year 4 if a grant is made" | F="#" | G="calc" | H="-"
    I:M  =I31*I$8   <- as written in I42  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0
[43] E="Additional children vaccinated in year 5 if a grant is made" | F="#" | G="calc" | H="-"
    I:M  =I32*I$8   <- as written in I43  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0
[44] E="Additional children vaccinated in year 6 if a grant is made" | F="#" | G="calc" | H="-"
    I:M  =I33*I$8   <- as written in I44  fmt #,##0
        values: I=0, J=0, K=0, L=0, M=0
[45] E="Sparkline graph showing additional children vaccinated over time" | F="chart" | G="calc"
[46] E="Total additional children vaccinated if we make the grant" | F="#" | G="calc"
    H  =sum(I46:M46)   <- as written in H46  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=740291.2347
    I:M  =SUM(I39:I44)   <- as written in I46  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=132965.76, J=137979.0971, K=143621.94, L=208912.8186, M=116811.619
[47] E="Number of years during which the grant would lead to higher coverage than under the counterfactual" | F="#" | G="calc" | H="-"
    I:M  =countif(I28:I33, ">0")   <- as written in I47  fmt #,##0
        values: I=3, J=3, K=3, L=3, M=3
```
