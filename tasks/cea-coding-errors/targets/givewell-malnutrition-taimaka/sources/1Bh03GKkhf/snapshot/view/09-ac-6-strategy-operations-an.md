# AC 6 - Strategy, Operations, an

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 6 - Strategy, Operations, and Fundraising (US)" | B="Outputs" | C="USD"
[2] B="All sub-AC costs"
    C  =(B8+B13+B22+B28+B34+B40+B44)*(1+Inputs!B23)   <- as written in C2  fmt "$"#,##0.00
        values: C=208418.3267
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt "$"#,##0.00
        values: C=0
[4] B="Total Cost - AC 6"
    C  =C2+C3   <- as written in C4  fmt "$"#,##0.00
        values: C=208418.3267
[7] A="Item/Category" | B="Annual Total" | C="Notes"
[8] A="Personnel"
    B  =SUM(B9:B11)   <- as written in B8  fmt "$"#,##0.00
        values: B=167220
[9] A="Salaries"
    B  entered values: B=157200  fmt "$"#,##0.00
[10] A="Employer Taxes"
    B  entered values: B=9180  fmt "$"#,##0.00
[11] A="Workers Comp Insurance"
    B  =840   <- as written in B11  fmt "$"#,##0.00
        values: B=840
    C  entered values: C=9180  fmt "$"#,##0.00
[13] A="Accounting/Finance"
    B  =sum(B14:B20)   <- as written in B13  fmt "$"#,##0.00
        values: B=20896.65
[14] A="US Tax Filing Preparation"
    B  entered values: B=2900  fmt "$"#,##0.00
[15] A="Bookkeeping Software"
[16] A="US"
    B  entered values: B=360  fmt "$"#,##0.00
[17] A="Nigeria"
    B  entered values: B=232.2  fmt "$"#,##0.00
[18] A="Audited Financial Statements"
    B  entered values: B=15000  fmt "$"#,##0.00
[19] A="Bank Fees"
    B  entered values: B=1432.45  fmt "$"#,##0.00
[20] A="Payroll Provider"
    B  entered values: B=972  fmt "$"#,##0.00
[22] A="Technical Infrastructure"
    B  =sum(B23:B26)   <- as written in B22  fmt "$"#,##0.00
        values: B=851.08
[23] A="Internal Server" | C="Internal server, forms backend for our data collection, M+E"
[24] A="Digital Ocean Hosting"
    B  entered values: B=539.16  fmt "$"#,##0.00
[25] A="Domain Name"
    B  entered values: B=15.16  fmt "$"#,##0.00
[26] A="Starlink" | C="Internet for Nigerian office"
    B  entered values: B=296.76  fmt "$"#,##0.00
[28] A="Fundraising"
    B  =sum(B29:B32)   <- as written in B28  fmt "$"#,##0.00
        values: B=1720.16
[29] A="Website"
[30] A="Squarespace Hosting"
    B  entered values: B=276  fmt "$"#,##0.00
[31] A="Domain Name"
    B  entered values: B=15.16  fmt "$"#,##0.00
[32] A="Connective Impact Membership" | C="Donor intelligence/fundraising resource provider for assistance with identifying grant opportunities + connecting with new foundations"
    B  entered values: B=1429  fmt "$"#,##0.00
[34] A="Travel"
    B  =sum(B35:B38)   <- as written in B34  fmt "$"#,##0.00
        values: B=8700
[35] A="US - Nigeria (for E.D.)" | C="Roundtrip flights (domestic + international) for E.D. to work in Nigeria"
    B  entered values: B=3200  fmt "$"#,##0.00
[36] A="Skoll World Forum" | C="For fundraising - flights from US to UK, accomodation - for E.D. + partnerships director"
    B,D  entered values: B=2500, D=1624.05  fmt "$"#,##0.00
[37] A="EA Global London" | C="For fundraising - flights from US to UK - for E.D."
    B  entered values: B=1000  fmt "$"#,##0.00
[38] A="Nutrition conference" | C="Would likely visit at least 1 sector conference in a year to build links with other implementers, important regulatory bodies like the WHO. Flights from Nigeria to elsewhere in Africa, plus accomodation. Using SUN in Kigali as a template."
    B  entered values: B=2000  fmt "$"#,##0.00
[40] A="Legal"
    B  =sum(B41:B42)   <- as written in B40  fmt "$"#,##0.00
        values: B=2600
[41] A="Contract legal support" | C="Based on need, estimated at 3 hours of legal support per quarter"
    B  entered values: B=2400  fmt "$"#,##0.00
[42] A="Government filing fees" | C="Unevenly distributed over the course of the year, depending on needs (e.g., registering as a foreign corporation in a new US state). Averaged over 12 months for simplicity."
    B  entered values: B=200  fmt "$"#,##0.00
[44] A="Misc."
    B  =sum(B45:B46)   <- as written in B44  fmt "$"#,##0
        values: B=360
[45] A="Misc. office costs" | C="e.g., stationary, mail, printer ink, etc."
    B  entered values: B=360  fmt "$"#,##0
```
