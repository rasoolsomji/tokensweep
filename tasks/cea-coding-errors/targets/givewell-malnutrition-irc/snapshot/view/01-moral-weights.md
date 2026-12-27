# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Moral weights"
[2] A="Value of doubling consumption for one person for one year" [note]
    B  entered values: B=1  fmt 0
[3] A="Value of averting one year of life lived with disease/disability (YLD)" [note]
    B  entered values: B=2.3
[5] A="Moral weight of deaths averted: IRC" [note]
[7] C="Stillbirth (1 month before birth)" | D="Early Neonatal" | E="Late Neonatal" | F="Post Neonatal" | G="1 to 4" | H="5 to 9" | I="10 to 14" | J="15 to 19" | K="20 to 24" | L="25 to 29" | M="30 to 34" | N="35 to 39" | O="40 to 44" | P="45 to 49" | Q="50 to 54" | R="55 to 59" | S="60 to 64" | T="65 to 69" | U="70 to 74" | V="75 to 79" | W="80 to 84" | X="80 plus"
[8] A="Age-specific moral weights"
    C:X  entered values: C=33.4, D=83.6, E=84.5, F=100.7, G=127.3, H=134.3, I=133.1, J=126.3, K=118, L=112.7, M=106.3, N=99.7, O=86.4, P=75.7, Q=65.2, R=54.8, S=39.6, T=31.4, U=21.2, V=16.5, W=12.4, X=12.4  fmt 0
[9] A="% of children admitted for malnutrition treatment in each age bracket" [note]
    F  =AVERAGE('IRC Untreated mortality'!B23:F23)   <- as written in F9  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.3123831474
    G  =1-F9   <- as written in G9  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.6876168526
[11] A="Value of preventing one death via malnutrition treatment"
    B  =SUMPRODUCT(C8:X8,C9:X9)   <- as written in B11  fmt #,##0
        values: B=118.9906083
[14] A="Development benefits of seasonal malaria chemoprevention from our CEA" [note]
[16] B="Burkina Faso" | C="Nigeria" | D="Togo" | E="Chad" | F="FCT, Nigeria" | G="Oyo, Nigeria" | H="Mozambique"
[17] A="Units of value per treatment-year (before internal and external validity adjustments)"
    B:H  entered values: B=0.13, C=0.1, D=0.12, E=0.04, F=0.03, G=0.11, H=0.06  fmt 0.00
[18] A="Internal validity adjustment — SMC"
    B:H  entered values: B=0.95, C=0.95, D=0.95, E=0.95, F=0.95, G=0.95, H=0.95  fmt 0%
[19] A="External validity adjustment — SMC"
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
[20] A="Units of value per treatment-year from development benefits, adjusted for internal and external validity (before accounting for leverage and funging)"
    B:H  =B17*B18*B19   <- as written in B20  fmt 0.00
        values: B=0.1235, C=0.095, D=0.114, E=0.038, F=0.0285, G=0.1045, H=0.057
[22] A="Average of all countries"
    B  =(B20+D20+E20+H20+(C20+F20+G20)/3)/5   <- as written in B22  fmt #,##0.00
        values: B=0.0817
```
