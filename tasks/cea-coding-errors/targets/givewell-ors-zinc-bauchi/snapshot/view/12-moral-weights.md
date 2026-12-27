# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Early Neonatal" | C="Late Neonatal" | D="Post Neonatal" | E="1 to 4" | G="Data source"
[2] A="Moral weights" | G="measure" | H="location" | I="sex" | J="age" | K="cause" | L="metric" | M="year" | N="val" | O="upper" | P="lower"
    B:E  entered values: B=83.6, C=84.5, D=100.7, E=127.3
[3] B="0-6 days" | C="7-27 days" | D="28-364 days" | E="1-4 years" | G="Deaths" | H="Nigeria" | I="Both" | J="0-6 days" | K="Diarrheal diseases" | L="Number"
    M:P  entered values: M=2019, N=1991.044, O=2762.666, P=1440.158
[4] A="Nigeria" | G="Deaths" | H="Nigeria" | I="Both" | J="7-27 days" | K="Diarrheal diseases" | L="Number"
    M:P  entered values: M=2019, N=4695.038, O=6295.126, P=3505.688
[5] A="Number of deaths from diarrhea (2019, IHME, Nigeria)" | G="Deaths" | H="Nigeria" | I="Both" | J="28-364 days" | K="Diarrheal diseases" | L="Number"
    B:E  =INDEX($N:$N, MATCH($A4&B$3,$H:$H&$J:$J,0))   <- as written in B5
        values: B=1991.044, C=4695.038, D=62131.26, E=63737.6
    M:P  entered values: M=2019, N=62131.26, O=82314.04, P=46298.11
    F  EMPTY (no value, no formula)
[6] A="% of deaths in each age bracket (under 5)" | G="Deaths" | H="Nigeria" | I="Both" | J="1-4 years" | K="Diarrheal diseases" | L="Number"
    B:E  =B5/sum($B5:$E5)   <- as written in B6  fmt 0%
        values: B=0.01502051881, C=0.0354195621, D=0.4687208116, E=0.4808391075
    M:P  entered values: M=2019, N=63737.6, O=89270.81, P=43361.41
    F  EMPTY (no value, no formula)
[7] A="Value of preventing an under 5 death from diarrhea (Nigeria)"
    B  =SUMPRODUCT(B6:E6,$B$2:$E$2)   <- as written in B7  fmt 0
        values: B=112.6596725
```
