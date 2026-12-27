# Under 5

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="-1 month" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="80 plus"
[2] A="Moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4
[4] A="% in each age bracket"
    D:E  entered values: D=0, E=0.05311117868  fmt 0.0%
    F:G  entered values: F=0.3298581114, G=0.6170307099  fmt 0%
[6] A="Value of preventing death"
    B  =SUMPRODUCT(C2:X2,C4:X4)   <- as written in B6  fmt #,##0
        values: B=116.2526158
[9] A="Doubling consumption for one person for one year"
    B  entered values: B=1
[10] A="One year lived with disability (YLD)"
    B  entered values: B=2.3
```
