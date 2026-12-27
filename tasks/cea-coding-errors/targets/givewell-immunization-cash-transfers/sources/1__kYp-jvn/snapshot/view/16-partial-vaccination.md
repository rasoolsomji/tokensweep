# Partial vaccination

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] B="%" | C="Partial vaccine adjustment" [note]
[4] A="PCV vaccine (3 doses)"
    B  ='Vaccine efficacy data'!G17   <- as written in B4  fmt 0%
        values: B=0.2748542005
    C  entered values: C=1.1714  fmt 0.00
[5] A="DPT vaccine (3 doses)"
    B  ='Vaccine efficacy data'!G18   <- as written in B5  fmt 0%
        values: B=0.158602092
    C  entered values: C=1.1714  fmt 0.00
[6] A="HiB vaccine (3 doses)"
    B  ='Vaccine efficacy data'!G19   <- as written in B6  fmt 0%
        values: B=0.04336175154
    C  entered values: C=1.1714  fmt 0.00
[7] A="Measles vaccine"
    B  ='Vaccine efficacy data'!G20   <- as written in B7  fmt 0%
        values: B=0.3206690477
    C  entered values: C=1  fmt 0.00
[8] A="BCG vaccine"
    B  ='Vaccine efficacy data'!G21   <- as written in B8  fmt 0%
        values: B=0.07447999556
    C  entered values: C=1  fmt 0.00
[9] A="Rotavirus vaccine (2 doses)"
    B  ='Vaccine efficacy data'!G22   <- as written in B9  fmt 0%
        values: B=0.1280329126
    C  entered values: C=1.0929  fmt 0.00
[11] A="Partial vaccine adjustment overall"
    B  entered values: B=1  fmt 0.00
```
