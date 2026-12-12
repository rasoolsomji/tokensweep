# Scratch

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="...by April 2022" | C="...by April 2023" | D="Difference"
[2] A="How much philanthropic income had MC raised..."
    B  =-'Source Funds in bank (2022)'!B5   <- as written in B2  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=319594089.6
    C  =-'Source Funds in bank (2023)'!B6   <- as written in C2  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=401876636
    D  =abs(B2-C2)   <- as written in D2  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=82282546.39
[3] A="How much had MC spent..."
    B  ='Source Funds in bank (2022)'!B11   <- as written in B3  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=144748358.7
    C  ='Source Funds in bank (2023)'!B12   <- as written in C3  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=217963511.1
    D  =abs(B3-C3)   <- as written in D3  (pattern 3 of 3 in this row)  fmt [$$]#,##0
        values: D=73215152.38
[5] B="Date" | C="Type" | D="Amount"
[6] A="How much we expected MC to raise" | C="https://www.givewell.org/research/grants/malaria-consortium-SMC-july-and-august-2022"
    B  entered values: B=44743  fmt yyyy-mm-dd
    D  entered values: D=13500000  fmt "$"#,##0
[7] C="https://www.givewell.org/research/grants/Malaria-Consortium-SMC-renewal-Nigeria-Burkina-Chad-Togo-January-2023"
    B  entered values: B=44927  fmt yyyy-mm-dd
    D  entered values: D=87490260  fmt "$"#,##0
[8] B="May 2022-April 2023" | C="Projected revenue from donors who give based on GiveWell's top charity list"
    D  entered values: D=13458441  fmt "$"#,##0
[9] C="Total"
    D  =SUM(D6:D8)   <- as written in D9  fmt "$"#,##0
        values: D=114448701
[11] B="...between May-Dec 2022" | C="...between Jan-April 2023" | D="Total"
[12] A="How much we expected MC to spend..."
    B  ='Source 2022-25 projections (202'!D16   <- as written in B12  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=55828341.58
    C  ='Source 2022-25 projections (202'!B16/'Source 2022-25 projections (202'!E16*'Source 2023 spending'!I11   <- as written in C12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=22808201.43
    D  =B12+C12   <- as written in D12  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=78636543.01
[14] B="As of May 2022" | C="As of now" | D="Difference"
[15] A="MC's projected Sahel spending, May 2023 - Dec 2026"
    B  =((('Source 2022-25 projections (202'!C16+'Source 2022-25 projections (202'!D16)/'Source 2022-25 projections (202'!E16)*'Source 2022-25 projections (202'!G17)+'Source 2022-25 projections (202'!I17+'Source 2022-25 projections (202'!K17+'Source 2022-25 projections (202'!M17   <- as written in B15  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=222783266.6
    C  ='Source 2023-26 projections (202'!E20+'Source 2023-26 projections (202'!G20+'Source 2023-26 projections (202'!I20+'Source 2023-26 projections (202'!K20   <- as written in C15  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=195394828.8
    D  =abs(B15-C15)   <- as written in D15  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=27388437.8
[16] A="MC's projected Nigeria spending, May 2023 - Dec 2026"
    B  =((('Source 2022-25 projections (202'!C16+'Source 2022-25 projections (202'!D16)/'Source 2022-25 projections (202'!E16)*'Source 2022-25 projections (202'!G6)+'Source 2022-25 projections (202'!I6+'Source 2022-25 projections (202'!K6+'Source 2022-25 projections (202'!M6   <- as written in B16  (pattern 1 of 3 in this row)  fmt [$$]#,##0
        values: B=179653977.4
    C  ='Source 2023-26 projections (202'!E7+'Source 2023-26 projections (202'!G7+'Source 2023-26 projections (202'!I7+'Source 2023-26 projections (202'!K7   <- as written in C16  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=152058155.5
    D  =abs(B16-C16)   <- as written in D16  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=27595821.84
[19] B="Projected" | C="Actual / new projected" | D="Difference"
[20] A="Sahel RFMF"
    B  entered values: B=63945065  fmt [$$]#,##0
    C  ='Spending opportunities'!R51   <- as written in C20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=73451962.58
    D  =abs(B20-C20)   <- as written in D20  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=9506897.584
[21] A="May 2022-April 2023 income"
    B  =D9   <- as written in B21  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=114448701
    C  =D2   <- as written in C21  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=82282546.39
    D  =abs(B21-C21)   <- as written in D21  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=32166154.61
[22] A="May 2022-April 2023 expenditure"
    B  =D12   <- as written in B22  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=78636543.01
    C  =D3   <- as written in C22  (pattern 2 of 3 in this row)  fmt [$$]#,##0
        values: C=73215152.38
    D  =abs(B22-C22)   <- as written in D22  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5421390.63
[23] A="May 2023 - Dec 2026 expenditure"
    B:D  =B15   <- as written in B23  fmt [$$]#,##0
        values: B=222783266.6, C=195394828.8, D=27388437.8
[24]
    D  =D21+D22+D23   <- as written in D24  fmt "$"#,##0
        values: D=64975983.03
```
