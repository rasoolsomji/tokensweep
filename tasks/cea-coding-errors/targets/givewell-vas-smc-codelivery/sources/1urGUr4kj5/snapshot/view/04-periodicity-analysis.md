# Periodicity analysis

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Value" | C="Source" | D="Notes" [note]
[2] A="Impact of each round of VAS on mortality"
[3] A="Reduction in mortality for children receiving two doses of VAS" | C="Imdad et. al 2017: https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD008524.pub3/full"
    B  entered values: B=0.24  fmt 0%
[4] A="Reduction in mortality for children receiving one dose only" | C="GiveWell analysis of VAS 1 round effect size in 'Effect of 1 round of VAS' sheet"
    B  ='Effect of 1 round of VAS'!B11   <- as written in B4  fmt 0%
        values: B=0.1366566854
[5] A="Implied dose 2 effect size" | C="Calculation"
    B  =sum(B3-B4)   <- as written in B5  fmt 0%
        values: B=0.1033433146
[6] A="Effectiveness of dose 2 from change to periodicity" | C="Rough guess" [note]
    B  entered values: B=-0.2  fmt 0%
[7] A="Implied effect size for receiving dose 2 with change to periodicity" | C="Calculation"
    B  =sum(B5*(1+B6))   <- as written in B7  fmt 0%
        values: B=0.08267465167
[8] A="Implied effect size for receiving both doses with change to periodicity" | C="Calculation"
    B  =sum(B4+B7)   <- as written in B8  fmt 0%
        values: B=0.2193313371
[9] A="Overall impact on effect size"
[10] A="Proportion of children who receive dose 1 who will also receive dose 2" | C="Rough guess" [note]
    B  entered values: B=0.5  fmt 0%
[11] A="Overall reduction in mortality with regular schedule" | C="Calculation"
    B  =average.weighted(B3, B10, B4, B10)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1883283427
[12] A="Overall reduction in mortality with periodicity change" | C="Calculation"
    B  =average.weighted(B8, B10, B4, B10)   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1779940112
[13] A="Mortality of updated schedule relative to regular schedule" | C="Calculation"
    B  =sum(B12/B11)   <- as written in B13  fmt 0%
        values: B=0.9451259895
[14] A="Implied reduction in effectiveness" | C="Calculation"
    B  =sum(1-B13)   <- as written in B14  fmt 0%
        values: B=0.05487401052
[15] A="Round 1 effect size, accounting for reduced effectiveness because of change to periodicity" | C="Calculation"
    B  =sum(B4-(B11-B12))   <- as written in B15  fmt 0%
        values: B=0.126322354
```
