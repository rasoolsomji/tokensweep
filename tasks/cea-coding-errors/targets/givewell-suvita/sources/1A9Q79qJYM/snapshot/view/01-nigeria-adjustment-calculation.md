# Nigeria adjustment calculation 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Nigeria: Adjustment for program impact being to move distributions closer together"
[3] A="Assumptions"
[5] A="Cost per net in a counterfactual distribution" | C="< arbitrary base value; this doesn't matter for the model"
    B  entered values: B=5  fmt "$"#,##0.00
[6] A="Optional (if different): Cost per net for an AMF distribution"
    B  entered values: B=5  fmt "$"#,##0.00
[8] A="Scenario 1: Counterfactual interval between distributions without GiveWell funding" | B="45 mos" [note]
[9] A="Scenario 2: Interval between distributions with GiveWell funding" | B="36 mos" [note]
[11] A="Simplifying model assumptions:"
[12] A="Everyone immediately uses any new distributed nets"
[13] A="When a net wears out, it isn't replaced until a new net distribution happens"
[14] A="Any remaining nets when a new distribution happens are thrown away (we don't think this is realistic, but account for it separately with the pre-existing net adjustment)."
[15] A="Both spacing scenarios share the same initial population coverage rate and net decay function"
[16] A="Linear net decay within each year post-distribution (see net decay sheets)"
[18] A="Question: How much less cost-effective is it to do the thing AMF is doing in Nigeria (moving up distributions by 9 months to 36-month intervals) than it is to do the thing modeled in our CEA?"
[21] A="Scenario 1: New nets are delivered every 3.75 years (45 months)"
[22] A="Distribution spacing (years)"
    B  entered values: B=3.75
[23] A="Average coverage years per year"
    B  =average('Nigeria net decay'!B10:B25)   <- as written in B23  fmt #,##0.00
        values: B=0.606430427
[24] A="Net cost per year"
    B  =B5/B22   <- as written in B24  fmt "$"#,##0.00
        values: B=1.333333333
[25] A="Cost per net coverage year"
    B  =B24/B23   <- as written in B25  fmt "$"#,##0.00
        values: B=2.198658369
[27] A="Scenario 2: New nets are delivered every 3 years (36 months)—this is what is modeled in our CEA"
[28] A="Distribution spacing (years)"
    B  entered values: B=3
[29] A="Average coverage years per year"
    B  =average('Nigeria net decay'!B10:B22)   <- as written in B29  fmt #,##0.00
        values: B=0.6968870025
[30] A="Net cost per year"
    B  =B5/B28   <- as written in B30  fmt "$"#,##0.00
        values: B=1.666666667
[31] A="Cost per net coverage year"
    B  =B30/B29   <- as written in B31  fmt "$"#,##0.00
        values: B=2.391588106
[33] A="Incrememental cost-effectiveness (i.e. what is cost-effectiveness relative to distributions every 45 months?)"
[34] A="Average incremental coverage years per year"
    B  =B29-B23   <- as written in B34  fmt #,##0.00
        values: B=0.09045657547
[35] A="Incremental net cost per year"
    B  =B30-B24   <- as written in B35  fmt "$"#,##0.00
        values: B=0.3333333333
[36] A="Cost per incremental net coverage year"
    B  =B35/B34   <- as written in B36  fmt "$"#,##0.00
        values: B=3.685009427
[38] A="How much less cost-effective is moving from every 3.75 years to every 3 years, versus moving from no intervention to every 3 years?"
    B  =B31/B36-1   <- as written in B38  fmt 0%
        values: B=-0.3509953899
```
