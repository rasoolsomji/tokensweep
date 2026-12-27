# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Best guess" | C="25th percentile" [note] | D="75th percentile" [note] | E="25th percentile cost- effectiveness" [note] | F="75th percentile cost- effectiveness" [note]
[2] A="Grant size"
    B  =round('Cost-effectiveness analysis (CE'!E3,-5)   <- as written in B2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=5200000
[3] A="Disability benefits"
[4] A="Number of infants with clubfoot treated by MiracleFeet"
    B  =round('Cost-effectiveness analysis (CE'!E6,-2)   <- as written in B4  fmt #,##0
        values: B=9800
    C:D  entered values: C=8000, D=11000  fmt #,##0
    E:F  entered values: E=7, F=10
[5] A="Percentage of those infants who would have been treated without MiracleFeet"
    B  ='Cost-effectiveness analysis (CE'!E17   <- as written in B5  fmt 0%
        values: B=0.08510165367
    C:D  entered values: C=0.16, D=0.02  fmt 0%
    E:F  entered values: E=8, F=9
[6] A="Probability of condition"
    B  entered values: B=1  fmt 0%
[7] A="Long-term effectiveness of Ponseti treatment"
    B:D  entered values: B=0.5, C=0.25, D=0.75  fmt 0%
    E:F  entered values: E=4, F=12
[8] A="Cost per case of clubfoot averted"
    B  =round(B2/(B4*(1-B5)*B6*B7),-2)   <- as written in B8  fmt "$"#,##0
        values: B=1200
[9] A="Expected years of clubfoot disability averted per successful treatment"
    B  ='Cost-effectiveness analysis (CE'!E27   <- as written in B9
        values: B=62
[10] A="Moral weight for each year of clubfoot averted"
    B  ='Cost-effectiveness analysis (CE'!E48*average('Cost-effectiveness analysis (CE'!E22,'Cost-effectiveness analysis (CE'!E24)   <- as written in B10  fmt #,##0.0
        values: B=0.4769625
[11] A="Moral weight for each lifetime of clubfoot averted"
    B:D  entered values: B=30, C=15, D=40  fmt #,##0
    E:F  entered values: E=4, F=11
[12] A="Cost-effectiveness from disability benefits only"
    B  =B11/B8/0.00335   <- as written in B12  fmt #,##0
        values: B=7.462686567
[13] A="Primary benefit streams (as % of total)"
[14] A="Disability benefits"
    B  ='Cost-effectiveness analysis (CE'!E49/'Cost-effectiveness analysis (CE'!E71   <- as written in B14  fmt 0%
        values: B=0.8026995047
[15] A="Increased income in adulthood"
    B  =1-B14   <- as written in B15  fmt 0%
        values: B=0.1973004953
[16] A="Additional upside and downside adjustments"
    B  =product(B17:B20)   <- as written in B16  fmt #,##0.00
        values: B=0.9037387358
[17] A="Supplemental charity-level adjustments"
    B  ='Cost-effectiveness analysis (CE'!E93   <- as written in B17  fmt 0%
        values: B=0.94
[18] A="Supplemental intervention-level adjustments"
    B  ='Cost-effectiveness analysis (CE'!E109   <- as written in B18  fmt 0%
        values: B=1.063463889
[19] A="Downstream costs to government inccurred as a result of funding to NGO (leveraging)"
    B  ='No leveraging_Cost-effectivenes'!E198   <- as written in B19  fmt 0%
        values: B=0.9586489193
[20] A="Chance that other funders fund similar programs without us (funging)"
    B  ='No funging_Cost-effectiveness a'!E198   <- as written in B20  fmt 0%
        values: B=0.9430456344
[21] A="Additional benefits and downside adjustments"
    B  =1/B14*B16   <- as written in B21  fmt #,##0.0
        values: B=1.125874291
    C:D  entered values: C=0.9, D=1.3  fmt #,##0.0
    E:F  entered values: E=7, F=10
[22] A="Final cost-effectiveness (after all adjustments)"
    B  =B12*B21   <- as written in B22  fmt #,##0
        values: B=8.402046949
[23] A="Cost per infant treated"
    B  =round(B2/B4,-1)   <- as written in B23  fmt "$"#,##0
        values: B=530
```
