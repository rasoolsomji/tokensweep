# WHO estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="WHO Case notifications" [note]
[2] A="country" | B="iso2" | C="iso3" | D="iso_numeric" | E="g_whoregion" | F="year" | G="newrel_sexunk04" [note] | H="newrel_m04" [note] | I="newrel_f04" [note] | J="TOTAL 0-4 notifications" | K="0-4 incidence" [note] | L="% case detection ratio"
[3] A="India" | B="IN" | C="IND" | E="SEA"
    D,F,H:I  entered values: D=356, F=2022, H=20145, I=12219
    J  =sum(G3:I3)   <- as written in J3  (pattern 1 of 3 in this row)
        values: J=32364
    K  =K8+K9   <- as written in K3  (pattern 2 of 3 in this row)
        values: K=140000
    L  =J3/K3   <- as written in L3  (pattern 3 of 3 in this row)  fmt 0%
        values: L=0.2311714286
    G  EMPTY (no value, no formula)
[6] A="Source:" | B="WHO TB incidence estimates disaggregated by age group, sex and risk factor" [note]
[7] A="country" | B="iso2" | C="iso3" | D="iso_numeric" | E="year" | F="measure" | G="unit" | H="age_group" | I="sex" | J="risk_factor" | K="best" | L="lo" | M="hi"
[8] A="India" | B="IN" | C="IND" | F="inc" | G="num" | H="0-4" | I="f" | J="all"
    D:E,K:M  entered values: D=356, E=2022, K=64000, L=28000, M=100000
[9] A="India" | B="IN" | C="IND" | F="inc" | G="num" | H="0-4" | I="m" | J="all"
    D:E,K:M  entered values: D=356, E=2022, K=76000, L=33000, M=119000
```
