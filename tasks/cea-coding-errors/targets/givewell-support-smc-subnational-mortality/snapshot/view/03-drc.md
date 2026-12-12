# DRC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="DRC" | C="Haut-Katanga" | D="Haut-Lomami" | E="Lualaba" | F="Tanganyika"
[2] A="Malaria deaths per year, all-ages" [note]
    B:F  entered values: B=62358.61, C=3606.861328, D=3139.898451, E=2286.275665, F=3272.299487  fmt #,##0
[3] A="Malaria deaths per year, early neonatal" [note]
    B  entered values: B=0  fmt #,##0
    C:F  =$B3/$B$2*C$2   <- as written in C3  fmt #,##0
        values: C=0, D=0, E=0, F=0
[4] A="Malaria deaths per year, late neonatal" [note]
    B  entered values: B=2849.06  fmt #,##0
    C:F  =$B4/$B$2*C$2   <- as written in C4  fmt #,##0
        values: C=164.7914271, D=143.4566787, E=104.4560895, F=149.5058594
[5] A="Malaria deaths per year, post neonatal" [note]
    B  =22403.94-sum(B3:B4)   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19554.88
    C:F  =$B5/$B$2*C$2   <- as written in C5  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1131.066591, D=984.6328746, E=716.9474476, F=1026.152183
[6] A="Malaria deaths per year, 1 to 4 years of age" [note]
    B  =47816.38-22403.94   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=25412.44
    C:F  =$B6/$B$2*C$2   <- as written in C6  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1469.871556, D=1279.5744, E=931.7052314, F=1333.530596
[8] A="Malaria deaths per year, under 5 years of age"
    B:F  =sum(B3:B6)   <- as written in B8  fmt #,##0
        values: B=47816.38, C=2765.729574, D=2407.663954, E=1753.108768, F=2509.188639
[9] A="Malaria deaths per year, 5 years of age and older"
    B  =B2-sum(B3:B6)   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=14542.23
    C:F  =$B9/$B$2*C$2   <- as written in C9  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=841.1317541, D=732.2344974, E=533.1668965, F=763.1108482
[11] A="Malaria mortality rate per 100,000 people per year" [note]
    B:F  entered values: B=67.23537314, C=42.5279, D=49.9526, E=62.6749, F=74.678  fmt #,##0
[12] A="Estimated under-5 malaria mortality rate per 100,000 people per year" [note]
    B  entered values: B=352.61  fmt 0
    C:F  =$B12*(C11/$B$11)   <- as written in C12  fmt #,##0
        values: C=223.0338305, D=261.9720166, E=328.6929998, F=391.6422019
[14] A="Malaria incidence rate, all ages, per 100,000 people per year" [note]
    B  =301.8985108*100   <- as written in B14  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=30189.85108
    C  =271.3929675*100   <- as written in C14  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=27139.29675
    D  =325.076757*100   <- as written in D14  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=32507.6757
    E  =343.2735528*100   <- as written in E14  (pattern 4 of 5 in this row)  fmt #,##0
        values: E=34327.35528
    F  =333.5951768*100   <- as written in F14  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=33359.51768
[15] A="Malaria incidence rate, under 5, per 100,000 people per year" [note]
    B  entered values: B=83305.68  fmt #,##0
    C:F  =($B15/$B14)*C14   <- as written in C15  fmt #,##0
        values: C=74888.00009, D=89701.47028, E=94722.68236, F=92052.03754
[16] A="Malaria incidence rate, 5-14, per 100,000 people per year" [note]
    B  entered values: B=34167.69  fmt #,##0
    C:F  =($B16/$B14)*C14   <- as written in C16  fmt #,##0
        values: C=30715.19219, D=36790.91305, E=38850.35506, F=37754.99441
```
