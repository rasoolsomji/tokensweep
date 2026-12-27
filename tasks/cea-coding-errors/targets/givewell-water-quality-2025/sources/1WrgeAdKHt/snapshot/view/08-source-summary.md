# Source Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Evidence Action revised budget proposal to GiveWell for Dispensers for Safe Water (DSW) funding submitted Nov. 15, 2021"
[3] B="4 year + exit scenario 12,000 new dispensers per country (24,000 total)"
[4] B="Malawi" | C="Uganda" | D="Kenya"
[5] A="Total Expansion for 4 years"
    B:C  entered values: B=23795928, C=22825358.72  fmt "$"#,##0
[6] A="Start-up costs (15 months)"
    B:C  entered values: B=5366821.8, C=5516885.22  fmt "$"#,##0
[7] A="Maintenance costs (4 years)"
    B:C  entered values: B=13249095.2, C=12446076.5  fmt "$"#,##0
[8] A="Exit Grant Expansion (18 months)"
    B:C  entered values: B=5180011, C=4862397  fmt "$"#,##0
[10] A="Current footprint maintenance in Kenya, Uganda, Malawi"
    B:D  entered values: B=6242251, C=7600052.76, D=13833446  fmt "$"#,##0
[11] A="Exit Grant current footprint (18 months)"
    B:D  entered values: B=2684592.596, C=3173339.521, D=5949322.926  fmt "$"#,##0
[12] A="New geography scoping grant"
    B  entered values: B=976941.6588  fmt "$"#,##0
[13] A="Total"
    B  =B5+C5+B10+C10+D10+B11+C11+D11+B12   <- as written in B13  fmt "$"#,##0
        values: B=87081233.18
```
