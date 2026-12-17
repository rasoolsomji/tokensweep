# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Based on an analysis of VAS coverage compiled by Rethink Priorities as part of a research project commissioned by GiveWell"
[3] D="Overall" | E="Angola" | F="Burkina Faso" | G="Cameroon" | H="Chad" | I="Côte d'Ivoire" | J="DRC" | K="Guinea" | L="Kenya" | M="Madagascar" | N="Mali" | O="Niger" | P="Nigeria" | Q="Togo" | R="Uganda"
[4] B="VAS coverage according to recent surveys"
[5] C="Year of most recent VAS coverage survey" | D="-"
    E:R  entered values: E=2016, F=2021, G=2018, H=2015, I=2021, J=2014, K=2018, L=2022, M=2021, N=2018, O=2012, P=2018, Q=2014, R=2016
[6] C="VAS coverage rate found in survey" | D="-"
    E:R  entered values: E=0.057, F=0.37, G=0.545, H=0.441, I=0.46, J=0.704, K=0.411, L=0.636, M=0.38, N=0.679, O=0.596, P=0.453, Q=0.817, R=0.616  fmt 0.0%
[7] C="Year of analysis" [note] | E:R="-"
    D  entered values: D=2021
[8] C="Years since most recent survey" | D="-"
    E:R  =$D7-E5   <- as written in E8
        values: E=5, F=0, G=3, H=6, I=0, J=7, K=3, L=-1, M=0, N=3, O=9, P=3, Q=7, R=5
[9] C="Maximum years since most recent survey" | E:R="-"
    D  =MAX(E8:R8)   <- as written in D9
        values: D=9
[10] C="Relative weight placed on each survey in overall average" | D="-"
    E:R  =(($D9+1)-E8)/($D9+1)   <- as written in E10  fmt #,##0.00
        values: E=0.5, F=1, G=0.7, H=0.4, I=1, J=0.3, K=0.7, L=1.1, M=1, N=0.7, O=0.1, P=0.7, Q=0.3, R=0.5
[11] C="Weighted average VAS coverage across countries" | E:R="-"
    D  =SUMPRODUCT(E6:R6,E10:R10)/SUM(E10:R10)   <- as written in D11  fmt 0%
        values: D=0.4888888889
[12] B="Regression toward the overall mean"
[13] C="Minimum mean regression" | E:R="-"
    D  entered values: D=0.05  fmt 0%
[14] C="Maximum mean regression" | E:R="-"
    D  entered values: D=0.9  fmt 0%
[15] C="Regression toward the mean based on survey recency" | D="-"
    E:R  =$D13+((E8/$D9)*($D14-$D13))   <- as written in E15  fmt 0%
        values: E=0.5222222222, F=0.05, G=0.3333333333, H=0.6166666667, I=0.05, J=0.7111111111, K=0.3333333333, L=-0.04444444444, M=0.05, N=0.3333333333, O=0.9, P=0.3333333333, Q=0.7111111111, R=0.5222222222
[16] C="Best guess baseline VAS coverage rate corresponding to GBD 2021 mortality estimates" | D="-"
    E:R  =E6+(($D11-E6)*E15)   <- as written in E16  fmt 0%
        values: E=0.2825419753, F=0.3759444444, G=0.5262962963, H=0.4705314815, I=0.4614444444, J=0.5510320988, K=0.436962963, L=0.6425382716, M=0.3854444444, N=0.6156296296, O=0.4996, P=0.464962963, Q=0.5836765432, R=0.5496197531
```
