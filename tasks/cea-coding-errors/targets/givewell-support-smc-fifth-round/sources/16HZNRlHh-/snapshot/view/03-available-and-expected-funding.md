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
[6] A="Analysis 'as of' date"
    B  entered values: B=44286  fmt mmmm d, yyyy
[8] A="Current funds held"
[9] A="Total current funds held in the bank"
    B  =-'Source Funds in bank & committe'!B13   <- as written in B9  fmt "$"#,##0
        values: B=99384033.98
[10] A="Committed to future activities"
    B  ='Funding commitments'!B4   <- as written in B10  fmt "$"#,##0
        values: B=55178974.15
[11] A="Uncommitted"
    B  =B9-B10   <- as written in B11  fmt "$"#,##0
        values: B=44205059.83
[13] A="Historical revenue for 2020"
[14] A="Total annual revenue" | B="Not calculated"
[15] A="From GiveWell-influenced donors" | C="Source: Internal donation records. Period used: February 2020 to January 2021 (GiveWell's "metrics year")"
    B  entered values: B=80264675  fmt "$"#,##0
[16] A="From non-GiveWell-influenced donors" | C="See note above about the unit of analysis"
    B  entered values: B=0  fmt "$"#,##0
[18] A="Projected funding for 2022"
[19] A="Funding currently held by GiveWell" | C="Source: Internal donation records"
    B  =1005828.4   <- as written in B19  fmt "$"#,##0
        values: B=1005828.4
[20] A="Projected revenue from donors who give based on GiveWell's top charity list, but do not follow our recommendation for marginal funding" | C="GiveWell maintains both a list of all top charities that meet our criteria and a recommendation for which charity or charities to give to to maximize the impact of additional donations, given cost-effectiveness of remaining funding gaps. Here we aim to estimate the amount donors gave because Malaria Consortium is on our top charity list, but not because it was our marginal recommendation. This is …" [note]
    B  entered values: B=2500000  fmt "$"#,##0
[21] A="Projected revenue from parent organization's unrestricted funding" | C="Our understanding is that Malaria Consortium has not and does not expect to allocate unrestricted funding to this program. In 2019, Malaria Consortium confirmed that it had not allocated unrestricted funding to SMC (or any other direct program work); we assume that this continues to be the case." [note]
    B  entered values: B=0  fmt "$"#,##0
[22] A="Committed funding from Open Philanthropy" | C="Funding committed but not yet paid out by Open Philanthropy to Malaria Consortium."
    B  ='Source OP grants'!D15+'Source OP grants'!D16   <- as written in B22  fmt "$"#,##0
        values: B=24509462.21
[23] A="Q1 2021 funding received by GiveWell for Malaria Consortium" | C="Source: Internal donation records"
    B  entered values: B=539623  fmt "$"#,##0
[24] A="Discretionary funding from GiveWell-influenced donors" | C="Source: Internal donation records"
    B  =245833.12+653202+540000+70903.07   <- as written in B24  fmt "$"#,##0
        values: B=1509938.19
[26] A="Are there any reasons why last year's "Total annual revenue" is not a reasonable projection for next year (ignoring variation in GiveWell-influenced funding)?" | B="No"
[28] A="Bottom line funding and revenue for the next 3 years"
[29] A="Baseline funding for year 1"
    B  =B11+B16+B19+B20+B21+B22+B23+B24   <- as written in B29  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=74269911.63
    C  ="Includes uncommitted funding, plus all sources of revenue apart from revenue from donors who gave as a result of GiveWell specifically recommending donations to "&B5   <- as written in C29  (pattern 2 of 2 in this row)
        values: C=Includes uncommitted funding, plus all s…
[30] A="Revenue projection for year 2" | C="Revenue from non-GiveWell-influenced donors only"
    B  =B16   <- as written in B30  fmt "$"#,##0
        values: B=0
[31] A="Revenue projection for year 3" | C="Revenue from non-GiveWell-influenced donors only"
    B  =B16   <- as written in B31  fmt "$"#,##0
        values: B=0
[32] A="Total"
    B  =SUM(B29:B31)   <- as written in B32  fmt "$"#,##0
        values: B=74269911.63
[34] A="Revenue over three years"
    B  =sum(B29:B31)-B11   <- as written in B34  fmt "$"#,##0
        values: B=30064851.8
```
