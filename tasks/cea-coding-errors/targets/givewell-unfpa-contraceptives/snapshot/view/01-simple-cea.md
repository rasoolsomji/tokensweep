# Simple CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Simple CEA"
[2] B="Best guess" | C="Confidence intervals (25th - 75th percentile)" | D="Implied cost-effectiveness" [note]
[3] A="Grant size"
    B  =CEA!B3   <- as written in B3  fmt "$"#,##0
        values: B=10000000
[4] A="Grant amount going to family planning commodities"
    B  =CEA!$B$6   <- as written in B4  fmt "$"#,##0
        values: B=6009478.284
[5] A="Amount going to family planning commodities, including funding matched by governments"
    B  =CEA!B9+B4   <- as written in B5  fmt "$"#,##0
        values: B=7643373.174
[6] A="Population reached"
[7] A="Cost / couple-year of protection (CYP)" | C="$2.30 / $2.80" | D="17-21x"
    B  =CEA!B12   <- as written in B7  fmt "$"#,##0.00
        values: B=2.49
[8] A="Couple-years of protection covered by grant and matched funding"
    B  =B5/B7   <- as written in B8  fmt #,##0
        values: B=3069627.781
[9] A="Adjustments"
[10] A="Adjustment for supply chain leakage" | C="-15% / -35%" | D="17-22x"
    B  =CEA!B17   <- as written in B10  fmt 0%
        values: B=-0.25
[11] A="Adjustment for expiry" | C="-5% / -15%" | D="18-21x"
    B  =CEA!B18   <- as written in B11  fmt 0%
        values: B=-0.1
[12] A="Adjustment for people switching from private to public sector" | C="-10% / -40%" | D="15-24x"
    B  =CEA!B19   <- as written in B12  fmt 0%
        values: B=-0.25
[13] A="Adjustment for uncertainty around CYP estimates" | C="-5% / -15%" | D="18-21x"
    B  =CEA!B20   <- as written in B13  fmt 0%
        values: B=-0.1
[14] A="Results"
[15] A="Couple-years of protection covered by grant, after adjustments"
    B  =B8*(1+B10)*(1+B11)*(1+B12)*(1+B13)   <- as written in B15  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1398599.158
    C  =B15/B8   <- as written in C15  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.455625
[16] A="Units of value per couple-year of protection"
    B  =CEA!$B$25   <- as written in B16  fmt #,##0.0
        values: B=0.7
[17] A="Initial cost-effectiveness estimate" [note]
    B  =(B16*B15)/B3/0.00333   <- as written in B17  fmt #,##0
        values: B=29.39998229
[18] A="Adjustment for leverage and funging"
    B  =CEA!B32   <- as written in B18  fmt 0.0%
        values: B=-0.3404055655
[19] A="Final cost-effectiveness (after all adjustments)"
    B  =B17*(1+B18)   <- as written in B19  fmt 0
        values: B=19.39206469
```
