# Funding commitments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Funding commitments: "&'Available and expected funding'!B5   <- as written in A1
        values: A=Funding commitments: Malaria Consortium'…
[2]
    A  ="As of: "&text('Available and expected funding'!B6,"MMMM D, YYYY")   <- as written in A2
        values: A=As of: April 30, 2023
[3] A="Total funding commitments"
[4] A="Total funding commitments"
    B  =SUM(B8:B12)   <- as written in B4  fmt "$"#,##0
        values: B=64895381.19
[6] A="Itemized funding commitments"
[7] A="Description" | B="Amount"
[8]
    A:B  ='Source Funds in bank (2023)'!A18   <- as written in A8
        values: A=SPAQ for South Sudan 2023, B=99960
[9]
    A:B  ='Source Funds in bank (2023)'!A19   <- as written in A9
        values: A=Artemeter-lumefantrine for South Sudan 2…, B=11657.5
[10]
    A:B  ='Source Funds in bank (2023)'!A20   <- as written in A10
        values: A=SPAQ for Mozambique 2023/24, B=1479399.3
[11]
    A:B  ='Source Funds in bank (2023)'!A21   <- as written in A11
        values: A=Management fee (12%), B=190922.016
[12] A="Forecast spending for 2023 May-Dec and remainder of 2023-2024 Mozambique cycle" [note]
    B  ='Source 2023-26 projections (202'!D19+('Source Mozambique (2023)'!J10*1.12)   <- as written in B12  fmt "$"#,##0
        values: B=63113442.38
```
