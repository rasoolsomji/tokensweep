# Effect of 1 round of VAS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Parameter" | B="Value" | C="Notes"
[2] A="Sources of evidence"
[3] A="Impact of 2 annual rounds of VAS on mortality, from Imdad et. al. 2017" | C="See cell note" [note]
    B  entered values: B=0.24  fmt 0%
[4] A="Prior estimate of the impact of relative impact of 1 round of VAS on mortality relative to 2 rounds" | C="Reasoning in cell note" [note]
    B  entered values: B=0.55  fmt 0%
[5] A="Implied estimate of the impact of 1 round of VAS on mortality" | C="Calculation"
    B  =sum(B3*B4)   <- as written in B5  fmt 0%
        values: B=0.132
[6] A="Impact of 1 round of VAS on mortality in trials with 12 month follow-ups in Imdad et. al. 2017" | C="We have identified 2 trials in Imdad et. al. 2017 which measured the impact of 1 round of VAS on mortality, and had 12 month follow ups (Fisker et. al. 2014, Venkataro et al. 1996). We interpret these as the most direct evidence on this question."
    B  =sum(1-('Trial effects'!D36))   <- as written in B6  fmt 0%
        values: B=0.1785668541
[7] A="Weight assigned to each source"
[8] A="Weight assigned to prior" | C="Assigned most of the weight because we only have data from 2 relevant trials, comprising <10% of the total random-effects meta-analysis weight. We would expect these estimates to be very noisy. In Fisker et. al., some children (in both treatment and control groups) also received more than 1 round of VAS over the course of the year, which causes us to downweight this trial (details in cell note)." [note]
    B  entered values: B=0.9  fmt 0%
[9] A="Weight assigned to VAS trials" | C="Assigned a small amount of weight because these trials directly investigate the impact of 1 round of VAS on mortality over a year (and are therefore comparable to Malaria Consortium's program)"
    B  entered values: B=0.1  fmt 0%
[10] A="Output"
[11] A="Final estimate of the impact of 1 round of VAS on mortality" | C="Calculation"
    B  =AVERAGE.WEIGHTED(B5, B8, B6, B9)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0%
        values: B=0.1366566854
[12] A="Final estimate of the impact of 1 round of VAS on mortality, relative to 2 rounds" | C="Calculation"
    B  =sum(B11/B3)   <- as written in B12  fmt 0%
        values: B=0.5694028559
[13] A="Adjustment for periodicity"
[14] A="Final estimate of the impact of 1 round of VAS on mortality, accounting for periodicity change" | C="This adjustment accounts for possible reduced effectiveness from Malaria Consortium's program changing the dosing schedule for VAS in locations where it operates. See the 'Periodicty analysis' sheet for more details."
    B  ='Periodicity analysis'!B15   <- as written in B14  fmt 0%
        values: B=0.126322354
[15] A="Final estimate of the impact of 1 round of VAS on mortality, relative to 2 rounds, accounting for periodicity change" | C="Calculation"
    B  =sum(B14/B3)   <- as written in B15  fmt 0%
        values: B=0.5263431415
```
