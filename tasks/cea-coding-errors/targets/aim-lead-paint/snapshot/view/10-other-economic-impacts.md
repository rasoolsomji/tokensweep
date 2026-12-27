# Other economic impacts

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Estimates of economic impacts from Gould (2009) - https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2717145/" [note]
[3] B="Lower" | C="Upper" | D="Mid" | E="Percent"
[4] A="Health care"
    B:C  entered values: B=11, C=53
    D  =(C4+B4)/2   <- as written in D4  (pattern 1 of 2 in this row)
        values: D=32
    E  =D4/$D$10   <- as written in E4  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1216475642
[5] A="Lifetime earnings"
    B:C  entered values: B=165, C=233
    D  =(C5+B5)/2   <- as written in D5  (pattern 1 of 2 in this row)
        values: D=199
    E  =D5/$D$10   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.7564957899
[6] A="Tax revenue"
    B:C  entered values: B=25, C=35
    D  =(C6+B6)/2   <- as written in D6  (pattern 1 of 2 in this row)
        values: D=30
    E  =D6/$D$10   <- as written in E6  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1140445914
[7] A="Special education"
    B:C  entered values: B=0.03, C=0.146
    D  =(C7+B7)/2   <- as written in D7  (pattern 1 of 2 in this row)
        values: D=0.088
    E  =D7/$D$10   <- as written in E7  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.0003345308015
[8] A="ADHD"
    B:C  entered values: B=0.267, C=0.267
    D  =(C8+B8)/2   <- as written in D8  (pattern 1 of 2 in this row)
        values: D=0.267
    E  =D8/$D$10   <- as written in E8  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.001014996864
[9] A="Direct costs of crime"
    B:C  entered values: B=1.7, C=1.7
    D  =(C9+B9)/2   <- as written in D9  (pattern 1 of 2 in this row)
        values: D=1.7
    E  =D9/$D$10   <- as written in E9  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.006462526848
[10]
    B:D  =sum(B4:B9)   <- as written in B10  (pattern 1 of 2 in this row)
        values: B=202.997, C=323.113, D=263.055
    E  =D10/$D$10   <- as written in E10  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=1
[12] A="Proportion of lifetime earnings"
    B  =(E4+E7+E8+E9)/E5   <- as written in B12  fmt 0%
        values: B=0.1711306533
```
