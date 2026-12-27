# Deaths before vaccine administe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD data, number of deaths by period"
[2] B="Under 5" | C="Early neonatal" | D="Late neonatal" | E="< 1" | G="% neonatal" | H="% < 1 year" | I="Discount" | J="Notes"
    F  entered values: F=43834  fmt m-d
[3] A="All causes" | I="-"
    B:F  entered values: B=789036.63, C=212639.58, D=56104.32, E=483194.63, F=305842  fmt #,##0.00
    G  =(C3+D3)/B3   <- as written in G3  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.3405974955
    H  =E3/B3   <- as written in H3  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6123855492
[4] A="Lower respiratory infections (S.Pneumoniae)" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=153068.76, C=30610.42, D=16826.7, E=100405.74, F=52663.03  fmt #,##0.00
    G  =(C4+D4)/B4   <- as written in G4  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.30990726
    H  =E4/B4   <- as written in H4  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.6559518742
    I  =G4*1.1   <- as written in I4  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.340897986
[5] A="Lower respiratory infections (HiB)" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=153068.76, C=30610.42, D=16826.7, E=100405.74, F=52663.03  fmt #,##0.00
    G  =(C5+D5)/B5   <- as written in G5  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.30990726
    H  =E5/B5   <- as written in H5  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.6559518742
    I  =I4   <- as written in I5  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.340897986
[6] A="Pneumococcal meningitis" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B,E:F  entered values: B=7345.82, E=3738.83, F=3607  fmt #,##0.00
    C:D  entered values: C=432.89, D=472.72
    G  =(C6+D6)/B6   <- as written in G6  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.1232823565
    H  =E6/B6   <- as written in H6  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.508973811
    I  =G6*1.1   <- as written in I6  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1356105921
[7] A="Whooping cough" | C:D="Unavailable" | G="Unavailable" | J="First dose at 6 weeks, use 0.15 times % < 1 year"
    B,E:F  entered values: B=10640.75, E=5043.34, F=5597.42  fmt #,##0.00
    H  =E7/B7   <- as written in H7  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.4739647111
    I  =H7*0.15   <- as written in I7  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.07109470667
[8] A="Diphtheria" | C:D="Unavailable" | G="Unavailable" | J="First dose at 6 weeks, use 0.15 times % < 1 year"
    B,F  entered values: B=1627.75, F=1372.66  fmt #,##0.00
    E  entered values: E=255.09
    H  =E8/B8   <- as written in H8  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.1567132545
    I  =H8*0.15   <- as written in I8  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.02350698817
[9] A="Tetanus" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B,E  entered values: B=2256.16, E=1981.04  fmt #,##0.00
    C:D,F  entered values: C=846.59, D=894.36, F=275.11
    G  =(C9+D9)/B9   <- as written in G9  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.7716429686
    H  =E9/B9   <- as written in H9  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.8780582937
    I  =G9*1.1   <- as written in I9  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.8488072654
[10] A="H influenzae type B meningitis" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B,E:F  entered values: B=6426.13, E=2865.06, F=3561.07  fmt #,##0.00
    C:D  entered values: C=321.59, D=353.87
    G  =(C10+D10)/B10   <- as written in G10  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.1051114746
    H  =E10/B10   <- as written in H10  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.4458453221
    I  =G10*1.1   <- as written in I10  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.115622622
[11] A="Measles" | C:D="Unavailable" | G="Unavailable" | J="Given at 9 months, use 0.75 times % < 1 year"
    B,E:F  entered values: B=20323.63, E=5625.33, F=14698.3  fmt #,##0.00
    H  =E11/B11   <- as written in H11  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.2767876605
    I  =H11*0.75   <- as written in I11  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2075907454
[12] A="Tuberculosis" | B:H="Ignoring" | J="Administered at birth"
    I  entered values: I=0  fmt 0%
[13] A="Diarrhea" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=104266.88, C=1934.3, D=3654.73, E=56015.14, F=48251.75  fmt #,##0
    G  =(C13+D13)/B13   <- as written in G13  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.05360311923
    H  =E13/B13   <- as written in H13  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.5372285044
    I  =G13*1.1   <- as written in I13  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.05896343115
[16] A="Source:" | B="https://gbd2017.healthdata.org/gbd-search?params=gbd-api-2017-permalink/ebeed8841b25fb5caed4a8df73702b18"
[18] A="Have not updated this with Pakistan-specific estimates."
```
