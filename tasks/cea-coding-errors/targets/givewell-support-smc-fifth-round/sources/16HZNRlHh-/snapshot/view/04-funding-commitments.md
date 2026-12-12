# Funding commitments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="Funding commitments: "&'Available and expected funding'!B5   <- as written in A1
        values: A=Funding commitments: Malaria Consortium'…
[2]
    A  ="As of: "&text('Available and expected funding'!B6,"MMMM D, YYYY")   <- as written in A2
        values: A=As of: March 31, 2021
[3] A="Total funding commitments"
[4] A="Total funding commitments"
    B  =SUM(B8:B11)   <- as written in B4  fmt "$"#,##0
        values: B=55178974.15
[6] A="Itemized funding commitments"
[7] A="Description" | B="Amount"
[8] A="SPAQ 2021 (excluding Borno)"
    B  ='Source Funds in bank & committe'!B17   <- as written in B8  fmt [$$]#,##0
        values: B=10536180
[9] A="Freight 2021 (excluding Borno)"
    B  ='Source Funds in bank & committe'!B18   <- as written in B9  fmt [$$]#,##0
        values: B=899547.8
[10] A="Management fee (12%)"
    B  ='Source Funds in bank & committe'!B19   <- as written in B10  fmt [$$]#,##0
        values: B=1372287.336
[11] A="Forecast costs for 2021 (including all Borno costs)"
    B  ='Source Room for funding'!B2   <- as written in B11  fmt "$"#,##0
        values: B=42370959.02
```
