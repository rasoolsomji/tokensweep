# Moral weight estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="85 plus"
[2] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[4] A="% of deaths in each age bracket"
    F  ='Additional calculations'!$B$6   <- as written in F4  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.3220830997
    G  =1-F4   <- as written in G4  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.6779169003
[5] A="% of deaths in each age bracket (under 5)"
    F  ='Additional calculations'!$B$6   <- as written in F5  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.3220830997
    G  =1-F5   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.6779169003
[7] A="Value of preventing a death through VAS"
    D  =SUMPRODUCT(F5:G5,F2:G2)   <- as written in D7  fmt 0
        values: D=118.7325895
[9] A="Doubling consumption for one person for one year"
    B  entered values: B=1
[10] A="One year lived with disability (YLD)"
    B  entered values: B=2.3
```
