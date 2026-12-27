# DRC adjustment calculation (39 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="DRC: Adjustment for program impact being to move distributions closer together"
[3] A="Assumptions"
[5] A="Cost per net in a counterfactual distribution" | C="< arbitrary base value; this doesn't matter for the model"
    B  entered values: B=5  fmt "$"#,##0.00
[6] A="Optional (if different): Cost per net for an AMF distribution"
    B  entered values: B=5  fmt "$"#,##0.00
[8] A="Scenario 1: Counterfactual interval between distributions without GiveWell funding" | B="39 mos" [note]
[9] A="Scenario 2: Interval between distributions with GiveWell funding" | B="30 mos" [note]
[10] A="Scenario 3: interval between distributions modeled in GiveWell's standard CEA model" | B="36 mos"
[12] A="Simplifying model assumptions:"
[13] A="Everyone immediately uses any new distributed nets"
[14] A="When a net wears out, it isn't replaced until a new net distribution happens"
[15] A="Any remaining nets when a new distribution happens are thrown away (we don't think this is realistic, but account for it separately with the pre-existing net adjustment)"
[16] A="Both spacing scenarios share the same initial population coverage rate and net decay function"
[17] A="Linear net decay within each year post-distribution (see net decay sheets)"
[19] A="Question: How much less cost-effective is it to do the thing AMF is doing in DRC (moving up distributions by 9 months to 30-month intervals) than it is to do the thing modeled in our CEA?"
[22] A="Scenario 1: New nets are delivered every 3.25 years (39 months)"
[23] A="Distribution spacing (years)"
    B  entered values: B=3.25
[24] A="Average coverage years per year"
    B  =average('DRC net decay'!B10:B23)   <- as written in B24  fmt #,##0.00
        values: B=0.5524847526
[25] A="Net cost per year"
    B  =B5/B23   <- as written in B25  fmt "$"#,##0.00
        values: B=1.538461538
[26] A="Cost per net coverage year"
    B  =B25/B24   <- as written in B26  fmt "$"#,##0.00
        values: B=2.784622619
[28] A="Scenario 2: New nets are delivered every 2.5 years (30 months)"
[29] A="Distribution spacing (years)"
    B  entered values: B=2.5
[30] A="Average coverage years per year"
    B  =average('DRC net decay'!B10:B20)   <- as written in B30  fmt #,##0.00
        values: B=0.6486171602
[31] A="Net cost per year"
    B  =B6/B29   <- as written in B31  fmt "$"#,##0.00
        values: B=2
[32] A="Cost per net coverage year"
    B  =B31/B30   <- as written in B32  fmt "$"#,##0.00
        values: B=3.08348302
[34] A="Incrememental cost-effectiveness (i.e. what is cost-effectiveness relative to distributions every 39 months?)"
[35] A="Average incremental coverage years per year during the distribution"
    B  =B30-B24   <- as written in B35  fmt #,##0.00
        values: B=0.09613240767
[36] A="Incremental net cost per year"
    B  =B31-B25   <- as written in B36  fmt "$"#,##0.00
        values: B=0.4615384615
[37] A="Cost per incremental net coverage year"
    B  =B36/B35   <- as written in B37  fmt "$"#,##0.00
        values: B=4.801070448
[39] A="Scenario 3: New nets are delivered every 3 years (36 months)—this is what is modeled in our CEA"
[40] A="Distribution spacing (years)"
    B  entered values: B=3
[41] A="Average coverage years per year"
    B  =average('DRC net decay'!B10:B22)   <- as written in B41  fmt #,##0.00
        values: B=0.5844785235
[42] A="Cost per year"
    B  =B6/B40   <- as written in B42  fmt "$"#,##0.00
        values: B=1.666666667
[43] A="Cost per net coverage year"
    B  =B42/B41   <- as written in B43  fmt "$"#,##0.00
        values: B=2.851544753
[45] A="How much less cost-effective is moving from every 3.25 years to every 2.5 years, versus moving from no intervention to every 3 years?"
    B  =B43/B37-1   <- as written in B45  fmt 0.0%
        values: B=-0.4060606309
```
