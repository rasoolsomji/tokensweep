# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights"
[2] A="Value of doubling consumption for one person for one year" [note]
    B  entered values: B=1  fmt 0
[3] A="Value of averting one year of life lived with disease/disability (YLD)" [note]
    B  entered values: B=2.3
[5] A="Moral weight of deaths averted" [note] | C="Stillbirth (1 month before birth)" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="80 plus"
[6] A="Age-specific moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4  fmt 0
[7] A="% of children admitted for malnutrition treatment in each age bracket" [note]
    F  ='Untreated mortality'!B24   <- as written in F7  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.3649
    G  =1-F7   <- as written in G7  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.6351
[9] A="Value of preventing one death via malnutrition treatment"
    B  =SUMPRODUCT(C6:X6,C7:X7)   <- as written in B9  fmt #,##0
        values: B=117.59366
```
