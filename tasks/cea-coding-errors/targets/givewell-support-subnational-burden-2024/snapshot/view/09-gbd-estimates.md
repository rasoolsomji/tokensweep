# GBD Estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="measure_id" | C="measure_name" | D="location_id" | E="location_name" | F="sex_id" | G="sex_name" | H="age_id" | I="age_name" | J="metric_id" | K="metric_name" | L="year" | M="val" | N="upper" | O="lower"
[3] C="5q0" | E="Chad" | G="Both" | I="<5 years" | K="Probability of death"
    B,D,F,H,J,L:O  entered values: B=53, D=204, F=3, H=1, J=8, L=2021, M=0.1118360588, N=0.1336624862, O=0.0945971681
[4] C="5q0" | E="Democratic Republic of the Congo" | G="Both" | I="<5 years" | K="Probability of death"
    B,D,F,H,J,L:O  entered values: B=53, D=171, F=3, H=1, J=8, L=2021, M=0.05782616204, N=0.07135430924, O=0.04833458874
[5] C="5q0" | E="South Sudan" | G="Both" | I="<5 years" | K="Probability of death"
    B,D,F,H,J,L:O  entered values: B=53, D=435, F=3, H=1, J=8, L=2021, M=0.1285545625, N=0.1592246077, O=0.1034314648
[6] C="5q0" | E="Uganda" | G="Both" | I="<5 years" | K="Probability of death"
    B,D,F,H,J,L:O  entered values: B=53, D=190, F=3, H=1, J=8, L=2021, M=0.06458654946, N=0.08302803498, O=0.05055910153
[7] C="5q0" | E="Zambia" | G="Both" | I="<5 years" | K="Probability of death"
    B,D,F,H,J,L:O  entered values: B=53, D=191, F=3, H=1, J=8, L=2021, M=0.04605220483, N=0.05812350667, O=0.03648159613
[10] B="Uganda 2022 data adjustment"
[11] B="Condition" | C="Sex" | D="Age" | E="Location" | F="Measure" | G="Unit" | H="Forecast Scenario" | I="Year" | J="Value" | K="Lower" | L="Upper" | M="Data Suite"
[12] B="All causes" | C="Both" | D="Under 5" | E="Uganda" | F="Deaths" | G="Rate (per 100,000)" | H="Past estimate" | M="GBD"
    I:L  entered values: I=2021, J=1379.22266, K=1071.14842, L=1787.69469
[13] B="All causes" | C="Both" | D="Under 5" | E="Uganda" | F="Deaths" | G="Rate (per 100,000)" | H="Past estimate" | M="GBD"
    I:L  entered values: I=2022, J=1119.98447, K=894.747724, L=1404.22045
[15] B="Ratio of 2021:2022 all-cause U5 death rate"
[16]
    B  =J13/J12   <- as written in B16
        values: B=0.8120403634
```
