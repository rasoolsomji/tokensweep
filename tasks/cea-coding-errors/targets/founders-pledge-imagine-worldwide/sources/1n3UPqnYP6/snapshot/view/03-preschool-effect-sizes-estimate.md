# Preschool Effect Sizes Estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Perry preschool" | B="table 3 from Heckman" | D="male" | F="female"
[3] A="Age ≤ 27"
    D:G  entered values: D=186923, E=185239, F=189633, G=165059  fmt #,##0
[4] A="Ages 28–40"
    D:G  entered values: D=370772, E=287920, F=356159, G=290948  fmt #,##0
[5] A="Ages 41–65"
    D:G  entered values: D=563995, E=503699, F=524181, G=402315  fmt #,##0
[6] D="male" | F="femaile" | H="all"
[7] C="up to 40"
    D,F  =(sum(D$3:D4)-sum(E$3:E4))/sum(E$3:E4)   <- as written in D7  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.1786629864, F=0.1968939073
    H  =average(D7:F7)   <- as written in H7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.1877784469
    E,G  EMPTY (no value, no formula)
[8] C="all"
    D,F  =(sum(D$3:D5)-sum(E$3:E5))/sum(E$3:E5)   <- as written in D8  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.1482631048, F=0.2465869452
    H  =average(D8:F8)   <- as written in H8  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.197425025
    E,G  EMPTY (no value, no formula)
[10]
    D  =average(D7:F8)   <- as written in D10  fmt 0.00%
        values: D=0.1926017359
[12] A="original paper says 19-36%" | C="https://www.jstor.org/stable/40057261?read-now=1&seq=8#page_scan_tab_contents"
[15] A="cpcc" | B="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3989926/"
[17]
    B  entered values: B=11582  fmt #,##0
[18]
    B  entered values: B=10796  fmt "$"#,##0
[19]
    B  =(B17-B18)/B18   <- as written in B19  fmt 0.00%
        values: B=0.0728047425
```
