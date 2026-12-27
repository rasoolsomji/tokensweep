# Spillover

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? This tab tries to reconstruct the Egger et al. multiplier from the bottom-up, given population census estimates and treatment effects estimated on recipients and non-recipients (Table 1)"
[2] A="Transfer amount" | B="BOTEC" | D="Notes" | E="Source"
[3] A="Recipient households" | E=""We provided one-time cash transfers of about USD 1000 to over 10,500 poor households across 653 randomized villages in rural Kenya", Egger et al. (2022)"
    B  entered values: B=10500  fmt #,##0
[4] A="Size of transfer (PPP)" | E=""These households received a series of three transfers totaling KES 87,000, or USD 1871 PPP (USD 1000 nominal)""
    B  entered values: B=1871  fmt "$"#,##0
[5] A="Total amount transferred" | D="Denominator of the multiplier"
    B  =B3*B4   <- as written in B5  fmt "$"#,##0
        values: B=19645500
[6] A="Consumption multiplier"
[7] A="Recipients"
[8] A="Average effect on annual consumption, recipients (PPP)" | E="Table 1, column 2"
    B  entered values: B=338  fmt "$"#,##0
[9] A="Median timing of follow-up (months)" | E=""The 5th/95th percentiles of timing ranged from 12 to 27 months, and the median survey was conducted 19 months after the experimental start month""
    B  entered values: B=19
[10] A="Timing of follow-up (years, rounded)"
    B  entered values: B=2
[11] A="Average increase in consumption, recipient households" | E=""The increase in GDP is fairly stable over time; in fact, we cannot reject that the expenditure response is constant across all quarters (p-value of 0.53)", Egger et al. (2022), page 29"
    B  =B10*B8   <- as written in B11  fmt "$"#,##0
        values: B=676
[12] A="Total increase in consumption, recipients" | D="Note: doesn't include asset expenditure"
    B  =B11*B3   <- as written in B12  fmt "$"#,##0
        values: B=7098000
[13] A="Non-recipients"
[14] A="Number of households in sampling frame" | E=""Our household and enterprise censuses of the study area count 65,383 households and 12,095 non-farm enterprises""
    B  entered values: B=65000  fmt #,##0
[15] A="% of households defined as nearby non-recipients" | E=""We find that nonrecipient households account for 82% of the household contribution to the expenditure multiplier and 85% of the contribution to the income multiplier, both of which are somewhat higher than their share in the local population of 67%""
    B  entered values: B=0.67  fmt 0%
[16] A="Implied number of non-recipient households that were nearby recipient households"
    B  =B14*B15   <- as written in B16  fmt #,##0
        values: B=43550
[17] A="Implied number of households that i) didn't receive transfers; ii) weren't nearby those that did (i.e. 'pure' controls)"
    B  =B14-B3-B16   <- as written in B17  fmt #,##0
        values: B=10950
[18] A="Average effect on annual consumption, non-recipients (PPP)" | E="Table 1, column 3"
    B  entered values: B=334  fmt "$"#,##0
[19] A="Average increase in consumption, non-recipient households" | D="Assume same 2 year follow-up"
    B  =B18*B10   <- as written in B19  fmt "$"#,##0
        values: B=668
[20] A="Total increase in consumption, non-recipients"
    B  =B19*B16   <- as written in B20  fmt "$"#,##0
        values: B=29091400
[22] A="Total increase in consumption among recipients + nearby non-recipients"
    B  =B20+B12   <- as written in B22  fmt "$"#,##0
        values: B=36189400
[23] A="Implied consumption multiplier" | D="Consumption multiplier in Egger et al. = 2.0. Roughly checks out"
    B  =B22/B5   <- as written in B23  fmt 0.00
        values: B=1.842121605
[25] A="Transfer amount that still needs to be 'explained'" | D="Remainder of the cash transfer that isn't yet accounted for"
    B  =B5-B12   <- as written in B25  fmt "$"#,##0
        values: B=12547500
[26] A="Total increase in economic activity if we include this as investment expenditure (metal roofs, farming equipment, radios etc.)" | D="Assume all the transfer which isn't consumed goes towards investment"
    B  =B25+B22   <- as written in B26  fmt "$"#,##0
        values: B=48736900
[27] A="Implied total economic multiplier" | D="Checks out"
    B  =B26/B5   <- as written in B27  fmt 0.0
        values: B=2.48081749
[29] A="Sense checks"
[31] B="Bottom-up model" | C="Egger et al."
[32] A="Consumption gains to recipients" | E=""We find that nonrecipient households account for 82% of the household contribution to the expenditure multiplier and 85% of the contribution to the income multiplier, both of which are somewhat higher than their share in the local population of 67%" See Table 5 - consumption contributes ~2.0 of the 2.5 multiplier, implying a ~80% contribution"
    B  =B12/$B$26   <- as written in B32  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1456391358
    C  =0.8*0.18   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.144
[33] A="Asset/investment gains to recipients"
    B  =B25/$B$26   <- as written in B33  fmt 0%
        values: B=0.2574537978
    C  entered values: C=0.2  fmt 0%
[34] A="Consumption gains to non-recipients" | E=""We find that nonrecipient households account for 82% of the household contribution to the expenditure multiplier and 85% of the contribution to the income multiplier, both of which are somewhat higher than their share in the local population of 67%" See Table 5 - consumption contributes ~2.0 of the 2.5 multiplier, implying a ~80% contribution"
    B  =B20/$B$26   <- as written in B34  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.5969070663
    C  =0.8*0.82   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.656
```
