# IRC Downside adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Risk of wastage"
[3] A="Double treatment" [note]
    B  entered values: B=0.05  fmt 0%
[4] A="Ineffective goods" [note]
    B  entered values: B=0  fmt 0%
[5] A="Goods purchased and left in storage until they expire / Cash doesn't reach recipients or is taken back from them inappropriately" [note]
    B  entered values: B=0  fmt 0%
[6] A="Total adjustment for risk of wastage"
    B  =sum(B3:B5)   <- as written in B6  fmt 0%
        values: B=0.05
[8] A="Quality of monitoring and evaluation"
[9] A="Misappropriation without monitoring results" [note]
    B  entered values: B=0.025  fmt 0%
[10] A="False monitoring results" [note]
    B  entered values: B=0.025  fmt 0%
[11] A="Total adjustment for quality of monitoring and evaluation"
    B  =sum(B9:B10)   <- as written in B11  fmt 0%
        values: B=0.05
[13] A="Confidence in funds being used for intended purpose"
[14] A="Change of priorities" [note]
    B  entered values: B=0  fmt 0%
[15] A="Non-funding bottlenecks" [note]
    B  entered values: B=0.05  fmt 0%
[16] A="Within-org fungibility" [note]
    B  entered values: B=0.05  fmt 0%
[17] A="Total adjustment for confidence in funds being used for intended purpose"
    B  =sum(B14:B16)   <- as written in B17  fmt 0%
        values: B=0.1
[19] A="Total downside adjustment factor"
    B  =1-sum(B6,B11,B17)   <- as written in B19  fmt 0%
        values: B=0.8
```
