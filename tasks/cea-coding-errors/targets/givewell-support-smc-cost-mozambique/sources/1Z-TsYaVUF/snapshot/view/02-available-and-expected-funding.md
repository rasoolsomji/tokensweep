# Available and expected funding

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Key for information source:" | E="Green = from the charity"
    A  ="Available and expected funding: "&B5   <- as written in A1
        values: A=Available and expected funding: Malaria …
[2] E="Yellow = GiveWell's donation records"
[3] E="Blue = calculation"
[4] A="Scope of analysis"
[5] A="Unit of analysis" | B="Malaria Consortium's SMC program" | C="This analysis is focused on the part of Malaria Consortium's SMC work that is funded entirely or in part by philanthropic funding, including GiveWell-directed funding. It excludes Malaria Consortium's SMC work that is exclusively funded by institutional funding."
[6] A="Analysis 'as of' date" | C="This is the date as of which Malaria Consortium provided us with financial data."
    B  entered values: B=45046  fmt mmmm d, yyyy
[8] A="Current funds held"
[9] A="Total current funds held in the bank" | C="Funds in the bank as of April 30, 2023. See sheet "Source: Funds in bank (2023)""
    B  =abs('Source Funds in bank (2023)'!B14)   <- as written in B9  fmt "$"#,##0
        values: B=183913124.9
[10] A="Committed to future activities" | C="See sheet "Funding commitments""
    B  ='Funding commitments'!B4   <- as written in B10  fmt "$"#,##0
        values: B=64895381.19
[11] A="Uncommitted"
    B  =B9-B10   <- as written in B11  fmt "$"#,##0
        values: B=119017743.7
[13] A="Historical revenue for 2022"
[14] A="Total annual revenue" | B="Not calculated"
[15] A="From GiveWell-influenced donors" | C="Source: Internal donation records. Period used: February 2022 to January 2023 (GiveWell's "metrics year")"
    B  entered values: B=128434199  fmt "$"#,##0
[16] A="From non-GiveWell-influenced donors" | C="See note above about the unit of analysis"
    B  entered values: B=0  fmt "$"#,##0
[18] A="Projected funding for 2024"
[19] A="Funding currently held by GiveWell" | C="Source: Internal donation records"
    B  entered values: B=1342178.1  fmt "$"#,##0
[20] A="Projected revenue from donors who give based on GiveWell's top charity list, but do not follow our recommendation for marginal funding" | C="GiveWell maintains a list of all charities that meet our criteria, along with a recommendation to donate to our Top Charities Fund. Some donors give based on our top charity list but do not follow our donation recommendation. In 2022, donors gave $5.7 million to GiveWell earmarked for Malaria Consortium or directly to Malaria Consortium (source: internal donation records)."
    B  entered values: B=5747124  fmt "$"#,##0
[21] A="Projected revenue from parent organization's unrestricted funding" | C="Our understanding is that Malaria Consortium has not and does not expect to allocate unrestricted funding to this program. In 2019, Malaria Consortium confirmed that it had not allocated unrestricted funding to SMC (or any other direct program work); we assume that this continues to be the case." [note]
    B  entered values: B=0  fmt "$"#,##0
[22] A="Discretionary grants from other Effective Altruism orgs" | C="Source: Internal donation records. This figure includes grants from Effective Altruism New Zealand, Effective Altruism Australia, and Doneer Effectief that GiveWell recommended."
    B  =37000+310000+106000   <- as written in B22  fmt "$"#,##0
        values: B=453000
[23] A="Q3 2023 TCF grant" | C="$6,392,822 for Nigeria 2026. Source: Internal donation records"
    B  entered values: B=6392822.27  fmt "$"#,##0
[25] A="Bottom line funding and revenue for the next 3 years"
[26] A="Baseline funding for year 1"
    B  =B11+SUM(B19:B22)+B23   <- as written in B26  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=132952868.1
    C  ="Includes uncommitted funding, plus all sources of projected revenue, apart from additional grants that GiveWell may make or recommend to "&B5   <- as written in C26  (pattern 2 of 2 in this row)
        values: C=Includes uncommitted funding, plus all s…
[27] A="Revenue projection for year 2" | C="We do not include any projected revenue from GiveWell-directed sources in year 2." [note]
    B  =0   <- as written in B27  fmt "$"#,##0
        values: B=0
[28] A="Revenue projection for year 3" | C="We do not include any projected revenue from GiveWell-directed sources in year 3." [note]
    B  =0   <- as written in B28  fmt "$"#,##0
        values: B=0
[29] A="Total"
    B  =SUM(B26:B28)   <- as written in B29  fmt "$"#,##0
        values: B=132952868.1
[30] A="Total, less Q3 2023 TCF grant"
    B  =B29-B23   <- as written in B30  fmt "$"#,##0
        values: B=126560045.8
```
