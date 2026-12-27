# Annual cost per person

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="3-year grant (2022-2025)"
[2] B="Year 1 (2022-2023)" | C="Year 2 (2023-2024)" | D="Year 3 (2024-2025)"
[3] A="Number of beneficiaries, accounting for wastage"
    B:D  entered values: B=1367745.6, C=2734076.8, D=4532548.8
[4] A="Total budget (USD millions)"
    B:D  entered values: B=1.35, C=1.97, D=2.59
[5] A="Cost per person"
    B:D  =B4*1000000/B3   <- as written in B5  fmt "$"#,##0.00
        values: B=0.9870256574, C=0.7205357216, D=0.5714224191
[6] A="3-year average"
    B  =sum(B4:D4)*1000000/sum(B3:D3)   <- as written in B6  fmt "$"#,##0.00
        values: B=0.6844736997
[8] A="Source:"
[9] A="https://docs.google.com/spreadsheets/d/1W6wnDseysPHAwvwk1oEAxgZqnj2bGf1LW__7pogPemU/edit#gid=1474235672"
[10] A=""Option 1: Menu of Scale up Options" tab"
[12] A="Steady state"
[13] B="Year 1 (2022-2023)" | C="Year 2 (2023-2024)" | D="Year 3 (2024-2025)" | E="Year 4 (2025-2026)" | F="Year 5 (2026-2027)"
[14] A="Number of beneficiaries, accounting for wastage"
    B:F  entered values: B=1367745.6, C=2734076.8, D=4920897.15, E=7250366.5, F=10558288.65
[15] A="Total budget (USD millions)"
    B:F  entered values: B=1.36, C=1.99, D=2.84, E=3.74, F=4.5
[16] A="Cost per person"
    B:F  =B15*1000000/B14   <- as written in B16  fmt "$"#,##0.00
        values: B=0.9943369586, C=0.7278508051, D=0.577130534, E=0.5158359926, F=0.4262054343
[17] A="Steady-state (Year 5)"
    B  =F16   <- as written in B17  fmt "$"#,##0.00
        values: B=0.4262054343
[19] A="Source:"
[20] A="https://docs.google.com/spreadsheets/d/1Ev71TDoSOtqTyTvUavdq2DZdzwOWU9YRvYq_dRiG1wE/edit#gid=1474235672&range=A1"
[21] A=""Option 5: Menu of Scale up Options" tab"
[23] A="These cost estimates come from Fortify Health, which has matched the assumptions in our previous CEA of Fortify Health."
[24] A="They have also incorporated "scaling factors," which make discounts to account for time to ramp up production of atta at partner mills."
[25] A="This leads to costs that are roughly 50% higher. I use these costs that incorporate scaling factors above."
```
