# Deaths before vaccine administe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD data, number of deaths by period"
[2] B="Under 5" | C="Early neonatal" | D="Late neonatal" | E="< 1" | G="% neonatal" | H="% < 1 year" | I="Discount" | J="Notes"
    F  entered values: F=43834  fmt m-d
[3] A="All causes" | I="-"
    B:F  entered values: B=420330.34, C=222278.76, D=54881.44, E=352307.75, F=68022.59  fmt #,##0.00
    G  =(C3+D3)/B3   <- as written in G3  (pattern 1 of 2 in this row)  fmt 0%
        values: G=0.6593866148
    H  =E3/B3   <- as written in H3  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.8381687365
[4] A="Lower respiratory infections (S.Pneumoniae)" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=46645.58, C=7851.62, D=7311.18, E=34739.02, F=11906.55  fmt #,##0.00
    G  =(C4+D4)/B4   <- as written in G4  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.3250640254
    H  =E4/B4   <- as written in H4  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7447440894
    I  =G4*1.1   <- as written in I4  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3575704279
[5] A="Lower respiratory infections (HiB)" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=46645.58, C=7851.62, D=7311.18, E=34739.02, F=11906.55  fmt #,##0.00
    G  =(C5+D5)/B5   <- as written in G5  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.3250640254
    H  =E5/B5   <- as written in H5  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7447440894
    I  =I4   <- as written in I5  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.3575704279
[6] A="Pneumococcal meningitis" [note] | J="First dose at 6 weeks, use neonatal share plus 10%"
    B,E:F  entered values: B=934.62, E=579.52, F=355.1  fmt #,##0.00
    C:D  entered values: C=52.15, D=51.06
    G  =(C6+D6)/B6   <- as written in G6  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.1104299073
    H  =E6/B6   <- as written in H6  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.6200594894
    I  =G6*1.1   <- as written in I6  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1214728981
[7] A="Whooping cough" | C:D="Unavailable" | G="Unavailable" | J="First dose at 6 weeks, use 0.15 times % < 1 year"
    B,E:F  entered values: B=5803.57, E=2329.35, F=3474.23  fmt #,##0.00
    H  =E7/B7   <- as written in H7  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.4013650219
    I  =H7*0.15   <- as written in I7  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.06020475328
[8] A="Diphtheria" | C:D="Unavailable" | G="Unavailable" | J="First dose at 6 weeks, use 0.15 times % < 1 year"
    B,F  entered values: B=40.88, F=29.49  fmt #,##0.00
    E  entered values: E=11.39
    H  =E8/B8   <- as written in H8  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.2786203523
    I  =H8*0.15   <- as written in I8  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.04179305284
[9] A="Tetanus" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B,E  entered values: B=2054.73, E=1767.86  fmt #,##0.00
    C:D,F  entered values: C=778.68, D=837.34, F=286.87
    G  =(C9+D9)/B9   <- as written in G9  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.7864877624
    H  =E9/B9   <- as written in H9  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.8603855494
    I  =G9*1.1   <- as written in I9  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.8651365386
[10] A="H influenzae type B meningitis" [note] | J="First dose at 6 weeks, use neonatal share plus 10%"
    B,E:F  entered values: B=5563.76, E=3361.03, F=2202.73  fmt #,##0.00
    C:D  entered values: C=307.75, D=300.82
    G  =(C10+D10)/B10   <- as written in G10  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.109381066
    H  =E10/B10   <- as written in H10  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.6040932751
    I  =G10*1.1   <- as written in I10  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.1203191726
[11] A="Measles" | C:D="Unavailable" | G="Unavailable" | J="Given at 9 months, use 0.75 times % < 1 year"
    B,E:F  entered values: B=2276.93, E=495.27, F=1781.66  fmt #,##0.00
    H  =E11/B11   <- as written in H11  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.2175165684
    I  =H11*0.75   <- as written in I11  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.1631374263
[12] A="Tuberculosis" | B:H="Ignoring" | J="Administered at birth"
    I  entered values: I=0  fmt 0%
[13] A="Diarrhea" | J="First dose at 6 weeks, use neonatal share plus 10%"
    B:F  entered values: B=32378.51, C=866.44, D=1754.28, E=18258.89, F=14119.62  fmt #,##0.00
    G  =(C13+D13)/B13   <- as written in G13  (pattern 1 of 3 in this row)  fmt 0%
        values: G=0.08094010503
    H  =E13/B13   <- as written in H13  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.5639200198
    I  =G13*1.1   <- as written in I13  (pattern 3 of 3 in this row)  fmt 0%
        values: I=0.08903411553
[16] A="Source:" | B="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2019-permalink/966f3e7aca8ff13bfa0cd330046d9ded"
```
