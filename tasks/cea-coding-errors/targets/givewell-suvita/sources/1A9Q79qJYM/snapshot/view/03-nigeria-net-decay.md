# Nigeria net decay

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | B="Projected equivalent coverage years, Nigeria"
[2]
    A  entered values: A=1
    B  ='Net coverage years summary'!B6   <- as written in B2  fmt 0.000
        values: B=0.9146532771
[3]
    A  entered values: A=2
    B  ='Net coverage years summary'!C6   <- as written in B3  fmt 0.000
        values: B=0.7151602172
[4]
    A  entered values: A=3
    B  ='Net coverage years summary'!D6   <- as written in B4  fmt 0.000
        values: B=0.4806857537
[5]
    A  entered values: A=4
    B  ='Net coverage years summary'!E6   <- as written in B5  fmt 0.000
        values: B=0.2031450085
[6]
    A  entered values: A=5
    B  ='Net coverage years summary'!F6   <- as written in B6  fmt 0.000
        values: B=0.06128736181
[7]
    A  entered values: A=6
    B  ='Net coverage years summary'!G6   <- as written in B7  fmt 0.000
        values: B=0.01021456029
[9] A="Months after distribution" | B="Effective nets in place, Nigeria"
[10]
    A  entered values: A=0
    B  entered values: B=1  fmt 0.000
[11] D="< yr 1 average"
    A  =A10+3   <- as written in A11  (pattern 1 of 3 in this row)
        values: A=3
    B  =average(B10,B12)   <- as written in B11  (pattern 2 of 3 in this row)  fmt 0.000
        values: B=0.9573266386
    C  =average(B10:B14)   <- as written in C11  (pattern 3 of 3 in this row)  fmt 0.000
        values: C=0.910333335
[12]
    A  =A11+3   <- as written in A12  (pattern 1 of 2 in this row)
        values: A=6
    B  =B2   <- as written in B12  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.9146532771
[13]
    A  =A12+3   <- as written in A13  (pattern 1 of 2 in this row)
        values: A=9
    B  =average(B12,B14)   <- as written in B13  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.8647800121
[14]
    A  =A13+3   <- as written in A14  (pattern 1 of 2 in this row)
        values: A=12
    B  =average(B12,B16)   <- as written in B14  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.8149067471
[15] D="< yr 2 average"
    A  =A14+3   <- as written in A15  (pattern 1 of 3 in this row)
        values: A=15
    B  =average(B14,B16)   <- as written in B15  (pattern 2 of 3 in this row)  fmt 0.000
        values: B=0.7650334821
    C  =average(B14:B18)   <- as written in C15  (pattern 3 of 3 in this row)  fmt 0.000
        values: C=0.7099130066
[16]
    A  =A15+3   <- as written in A16  (pattern 1 of 2 in this row)
        values: A=18
    B  =B3   <- as written in B16  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.7151602172
[17]
    A  =A16+3   <- as written in A17  (pattern 1 of 2 in this row)
        values: A=21
    B  =average(B16,B18)   <- as written in B17  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.6565416013
[18]
    A  =A17+3   <- as written in A18  (pattern 1 of 2 in this row)
        values: A=24
    B  =average(B16,B20)   <- as written in B18  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.5979229854
[19] D="< yr 3 average"
    A  =A18+3   <- as written in A19  (pattern 1 of 3 in this row)
        values: A=27
    B  =average(B18,B20)   <- as written in B19  (pattern 2 of 3 in this row)  fmt 0.000
        values: B=0.5393043695
    C  =average(B18:B22)   <- as written in C19  (pattern 3 of 3 in this row)  fmt 0.000
        values: C=0.4742258114
[20]
    A  =A19+3   <- as written in A20  (pattern 1 of 2 in this row)
        values: A=30
    B  =B4   <- as written in B20  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.4806857537
[21]
    A  =A20+3   <- as written in A21  (pattern 1 of 2 in this row)
        values: A=33
    B  =average(B20,B22)   <- as written in B21  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.4113005674
[22] C="< average interval with AMF support" [note]
    A  =A21+3   <- as written in A22  (pattern 1 of 2 in this row)
        values: A=36
    B  =average(B20,B24)   <- as written in B22  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.3419153811
[23]
    A  =A22+3   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=39
    B  =average(B22,B24)   <- as written in B23  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.2725301948
[24]
    A  =A23+3   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=42
    B  =B5   <- as written in B24  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.2031450085
[25] C="< average interval without AMF support" [note]
    A  =A24+3   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=45
    B  =average(B24,B26)   <- as written in B25  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.1676805968
[26]
    A  =A25+3   <- as written in A26  (pattern 1 of 2 in this row)
        values: A=48
    B  =average(B24,B28)   <- as written in B26  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.1322161851
[27]
    A  =A26+3   <- as written in A27  (pattern 1 of 2 in this row)
        values: A=51
    B  =average(B26,B28)   <- as written in B27  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.09675177348
[28]
    A  =A27+3   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=54
    B  =B6   <- as written in B28  (pattern 2 of 2 in this row)  fmt 0.000
        values: B=0.06128736181
[30] A="For more information about how we model LLIN decay rates, see this page."
```
