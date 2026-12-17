# Deaths before vaccine administe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD data, number of deaths by period"
[2] B="Under 5" | C="Early neonatal" | D="Late neonatal" | E="< 1" | G="% neonatal" | H="% < 1 year" | I="Discount" | J="Notes"
    F  entered values: F=43834  fmt m-d
[3] A="All causes" | I="-"
    B:F  entered values: B=773095.33, C=222358.23, D=54828.78, E=484831.66, F=288263.68  fmt #,##0
    G  =(C3+D3)/B3   <- as written in G3  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.3585418243
    H  =E3/B3   <- as written in H3  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6271304989
[4] A="Lower respiratory infections (S.Pneumoniae)" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=129443.96, C=22958.6, D=12742.74, E=89016.82, F=40427.14  fmt #,##0
    G  =(C4+D4)/B4   <- as written in G4  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.2758053755
    H  =E4/B4   <- as written in H4  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.6876861616
    I  =G4*1.1   <- as written in I4  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3033859131
[5] A="Lower respiratory infections (HiB)" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=129443.96, C=22958.6, D=12742.74, E=89016.82, F=40427.14  fmt #,##0
    G  =(C5+D5)/B5   <- as written in G5  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.2758053755
    H  =E5/B5   <- as written in H5  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.6876861616
    I  =I4   <- as written in I5  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3033859131
[6] A="Pneumococcal meningitis" [note] | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=7345.82, C=432.89, D=472.72, E=3738.83, F=3607  fmt #,##0
    G  =(C6+D6)/B6   <- as written in G6  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.1232823565
    H  =E6/B6   <- as written in H6  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.508973811
    I  =G6*1.1   <- as written in I6  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1356105921
[7] A="Whooping cough" | C:D="Unavailable" | G="Unavailable" | J="First dose at 6 weeks, use 0.15 times % < 1 year"
    B,E  entered values: B=17904.91, E=6179.11  fmt #,##0
    F  entered values: F=11725.8  fmt #,##0.00
    H  =E7/B7   <- as written in H7  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.3451070125
    I  =H7*0.15   <- as written in I7  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.05176605188
[8] A="Diphtheria" | C:D="Unavailable" | G="Unavailable" | J="First dose at 6 weeks, use 0.15 times % < 1 year"
    B  entered values: B=2788.68  fmt #,##0
    E  entered values: E=469.31
    F  entered values: F=2319.37  fmt #,##0.00
    H  =E8/B8   <- as written in H8  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.1682910911
    I  =H8*0.15   <- as written in I8  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.02524366367
[9] A="Tetanus" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=2851.39, C=985.77, D=1198.45, E=2438.72, F=412.67  fmt #,##0
    G  =(C9+D9)/B9   <- as written in G9  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.76601938
    H  =E9/B9   <- as written in H9  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.8552740944
    I  =G9*1.1   <- as written in I9  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.842621318
[10] A="H influenzae type B meningitis" [note] | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=6426.13, C=321.59, D=353.87, E=2865.06, F=3561.07  fmt #,##0
    G  =(C10+D10)/B10   <- as written in G10  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.1051114746
    H  =E10/B10   <- as written in H10  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.4458453221
    I  =G10*1.1   <- as written in I10  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.115622622
[11] A="Measles" | C:D="Unavailable" | G="Unavailable" | J="Given at 9 months, use 0.75 times % < 1 year"
    B  entered values: B=6076.42  fmt #,##0.00
    E:F  entered values: E=1095.17, F=4981.24  fmt #,##0
    H  =E11/B11   <- as written in H11  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.1802327686
    I  =H11*0.75   <- as written in I11  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1351745765
[12] A="Tuberculosis" | B:H="Ignoring" | J="Administered at birth"
    I  entered values: I=0  fmt 0%
[13] A="Diarrhea" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=132554.95, C=1991.04, D=4695.04, E=68817.35, F=63737.6  fmt #,##0
    G  =(C13+D13)/B13   <- as written in G13  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.05044006278
    H  =E13/B13   <- as written in H13  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.5191609216
    I  =G13*1.1   <- as written in I13  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.05548406906
[16] A="Source:" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/2f7c4794ecd8a1d9aabd3fc8eb136c14"
```
