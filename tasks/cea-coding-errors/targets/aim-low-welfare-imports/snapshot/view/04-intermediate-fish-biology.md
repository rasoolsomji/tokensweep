# Intermediate - Fish Biology

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Import (x1000 t)" | C="Aquaculture category" | D="Percentage of farmed species" | E="Age at harvest (years)" | F="Size at harvest (kg)"
[2] B="Source: UK Gov" | C="Source: Fishbase"
[3] A="Cod" | C="Commercial"
    B,E:F  entered values: B=105.465, E=2.5, F=3.5
    D  =B3/sum(B3,B7,B8)   <- as written in D3  fmt 0.00%
        values: D=0.3446895294
[4] A="Haddock" | C="Experimental"
    B  entered values: B=50.856
[5] A="Herring" | C="N/A"
    B  entered values: B=5.43
[6] A="Mackerel" | C="N/A"
    B  entered values: B=20.075
[7] A="Salmon" | C="Commercial"
    B,E:F  entered values: B=90.572, E=2, F=6.024
    D  =B7/sum(B3,B7,B8)   <- as written in D7  fmt 0.00%
        values: D=0.2960149818
[8] A="Tuna" | C="Commercial"
    B,E:F  entered values: B=109.934, E=1.5, F=7.5
    D  =B8/sum(B3,B7,B8)   <- as written in D8  fmt 0.00%
        values: D=0.3592954888
[10] E="Weighted average lifespan (years)" | F="Weighted average size (kg)" | G="Live weight to meat weight percentage"
[11]
    E  =E3*D3+E7*D7+E8*D8   <- as written in E11  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: E=1.99269702
    F  =F3*D3+F7*D7+F8*D8   <- as written in F11  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=5.684323769
    G  entered values: G=0.8  fmt 0%
[13] G="Average meat weight (kg)"
[14]
    G  =F11*G11   <- as written in G14
        values: G=4.547459015
[19] A="Total imports finfish + shellfish"
    B  entered values: B=721
[20] A="Proportion finfish"
    B  entered values: B=0.82
[21] A="Total imports finfish"
    B  =B19*B20   <- as written in B21
        values: B=591.22
[23] A="Percentage accounted for by listed species"
    B  =sum(B3:B8)/B21   <- as written in B23  fmt 0.00%
        values: B=0.6466831298
[24] A="Note: These calculations could still be misleading if the UK Gov source focuses on species that are high-value, and thus high body weight"
[25] A="Even 35% of fish could be a large number of individuals if they are small fish"
[26] A="Although that may be less true for farmed fish"
[28] A="Imports from UK Gov source digitised from figure 4.2 using ImageJ"
```
