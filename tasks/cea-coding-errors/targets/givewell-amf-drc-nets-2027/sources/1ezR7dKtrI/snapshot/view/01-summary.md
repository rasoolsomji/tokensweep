# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main evidence: PBO effects on prevalence in randomized trials (Protopopoff et al 2018, Protopopoff et al 2023 ; Staedke et al 2020, Maiteki-Sebuguzi et al 2023; Mosha et al 2022, Mosha et al 2024)"
[3] A="Summary Results"
[4] A="Reduction in average PBO relative risk reduction in year two relative to year one, ITT"
    B  ='RCT evidence on net effectivene'!C30-1   <- as written in B4  fmt 0%
        values: B=-0.3168750949
[5] A="Reduction in average PBO relative risk reduction in year three relative to year one, ITT"
    B  ='RCT evidence on net effectivene'!C31-1   <- as written in B5  fmt 0%
        values: B=-0.5110761172
[6] A="Reduction in average PBO relative risk reduction in year two relative to year one, TOT" [note]
    B  ='RCT evidence on net effectivene'!C36-1   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0%
        values: B=-0.1397596223
    C:E  ='RCT evidence on net effectivene'!D32   <- as written in C6  (pattern 2 of 2 in this row)
        values: C=, D=, E=
[7] A="Reduction in average PBO relative risk reduction in year three relative to year one, TOT"
    B  ='RCT evidence on net effectivene'!C37-1   <- as written in B7  fmt 0%
        values: B=-0.09429231862
[8] A="Average of ITT and TOT estimates, year two versus year one comparison"
    B  =average(B4,B6)   <- as written in B8  fmt 0%
        values: B=-0.2283173586
[9] A="Average of ITT and TOT estimates, year three versus year one comparison"
    B  =average(B5,B7)   <- as written in B9  fmt 0%
        values: B=-0.3026842179
[11] A="Supporting evidence 1: Cochrane review evidence on washed vs. unwashed PBO nets"
[12] B="High resistance" | C="Medium Resistance"
[13] A="Relative risk of mosquito mortality, PBO vs. standard, unwashed"
    B:C  entered values: B=1.84, C=1.68
[14] A="Relative risk of mosquito mortality, PBO vs. standard, washed"
    B:C  entered values: B=1.2, C=1.07
[15] A="Reduction in RR after washing"
    B:C  =-((B13-1)-(B14-1))/(B13-1)   <- as written in B15  fmt 0%
        values: B=-0.7619047619, C=-0.8970588235
[16] A="Subjective weighting in terms of relevance to typical CEA countries and informativeness of RR reduction" [note]
    B:C  entered values: B=0.5, C=0.5  fmt 0%
[17] A="Weighted average reduction in relative risk of mosquito mortality, PBO vs. standard, after washing"
    B  =AVERAGE.WEIGHTED(B15:C15,B16:C16)   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  fmt 0%
        values: B=-0.8294817927
[19] A="Relative risk of blood feeding, PBO vs. standard, unwashed"
    B:C  entered values: B=0.6, C=0.9
[20] A="Relative risk of blood feeding, PBO vs. standard, washed"
    B:C  entered values: B=0.81, C=0.91
[21] A="Reduction in RR after washing"
    B:C  =-((1-B19)-(1-B20))/(1-B19)   <- as written in B21  fmt 0%
        values: B=-0.525, C=-0.1
[22] A="Subjective weighting in terms of relevance to typical CEA countries and informativeness of RR reduction" [note]
    B:C  entered values: B=1, C=0  fmt 0%
[23] A="Weighted average reduction in relative risk of blood feeding, PBO vs. standard, after washing"
    B  =AVERAGE.WEIGHTED(B21:C21,B22:C22)   <- Google-only formula recovered from the export wrapper, as in B23; the stored result is all the export keeps  fmt 0%
        values: B=-0.525
[25] A="Supporting evidence 2: Chemical content over time (Lukole et al, 2022, Mechan et al 2022, Mosha et al 2024)"
[27] A="Summary results" | B="Year 1" | C="Year 2" | D="Year 3"
[28] A="PBO content of PBO net, % target/initial concentration, end of year" [note]
    B:D  ='Evidence on chemical content'!C21   <- as written in B28  fmt 0%
        values: B=0.447662905, C=0.2869445456, D=0.05645833333
[29] A="linear interpolation of PBO content at midpoint of year"
    B  =(1+B28)/2   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7238314525
    C:D  =(B28+C28)/2   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3673037253, D=0.1717014394
[30] A="constant within-year rate of decay interpolation of PBO content at midpoint of year"
    B  =B28^0.5   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6690761578
    C:D  =B28*(C28/B28)^0.5   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3584053973, D=0.1272808344
[32] A="Final adjustment"
[33] A="Decline in relative efficacy during year one"
    B  =min('RCT evidence on net effectivene'!D29-1,0)   <- as written in B33  fmt 0%
        values: B=0
[34] A="Approximate average decline in years two and three"
    B  =round(average(B8,B9),1)   <- as written in B34  fmt 0%
        values: B=-0.3
[35] A="Adjustment for assumed higher efficacy in year two and lower in year three"
    B  entered values: B=0.1  fmt 0%
[36] A="Decline in relative efficacy during year two"
    B  =B34+B35   <- as written in B36  fmt 0%
        values: B=-0.2
[37] A="Decline in relative efficacy during year three"
    B  =B34-B35   <- as written in B37  fmt 0%
        values: B=-0.4
```
