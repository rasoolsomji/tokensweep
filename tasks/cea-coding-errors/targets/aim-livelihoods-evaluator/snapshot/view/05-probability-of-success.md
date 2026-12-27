# Probability of Success

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Establishing a livelihoods non-profit evaluator"
[2] A="Rough estimation of probability of success"
[3] A="Results"
[4] A="Method 1"
    B  =B21   <- as written in B4  fmt 0.00%
        values: B=0.6346153846
[5] A="Method 2"
    B  =B30   <- as written in B5  fmt 0.00%
        values: B=0.5
[6] A="Method 3"
    B  =B39   <- as written in B6  fmt 0.00%
        values: B=0.5375
[7] A="Average of methods"
    B  =AVERAGE(B4:B6)   <- as written in B7  fmt 0.00%
        values: B=0.5573717949
[9] A="Method 1"
[10] A="We list several evaluators in the field and provide them with a subjective scores based on the following Success - report author viewed an organization as being successful (100%), progressing, but not yet strongest in field (25%), and shut down (0%). Comparability - This was assumed to be either 100% or 50%, and these figures were then used to give weights. Maximum Impact was a national charity ev…"
[11] A="Evaluator" | B="Success" | C="Comparability" | D="Weight"
[12] A="Happier Lives Institute"
    B:C  entered values: B=0.25, C=1  fmt 0.0%
    D  =C12/SUM($C$12:$C$19)   <- as written in D12  fmt 0%
        values: D=0.1538461538
[13] A="Giving Green"
    B:C  entered values: B=1, C=1  fmt 0.0%
    D  =C13/SUM($C$12:$C$19)   <- as written in D13  fmt 0%
        values: D=0.1538461538
[14] A="GiveWell"
    B:C  entered values: B=1, C=1  fmt 0.0%
    D  =C14/SUM($C$12:$C$19)   <- as written in D14  fmt 0%
        values: D=0.1538461538
[15] A="Animal Charity Evaluators"
    B:C  entered values: B=1, C=1  fmt 0.0%
    D  =C15/SUM($C$12:$C$19)   <- as written in D15  fmt 0%
        values: D=0.1538461538
[16] A="Founders Pledge"
    B:C  entered values: B=1, C=0.5  fmt 0.0%
    D  =C16/SUM($C$12:$C$19)   <- as written in D16  fmt 0%
        values: D=0.07692307692
[17] A="SoGive"
    B:C  entered values: B=0.25, C=1  fmt 0.0%
    D  =C17/SUM($C$12:$C$19)   <- as written in D17  fmt 0%
        values: D=0.1538461538
[18] A="Maximum Impact"
    B:C  entered values: B=0, C=0.5  fmt 0.0%
    D  =C18/SUM($C$12:$C$19)   <- as written in D18  fmt 0%
        values: D=0.07692307692
[19] A="CEARCH"
    B:C  entered values: B=0.25, C=0.5  fmt 0.0%
    D  =C19/SUM($C$12:$C$19)   <- as written in D19  fmt 0%
        values: D=0.07692307692
[21] A="Result Method 1"
    B  =AVERAGE.WEIGHTED(B12:B19,D12:D19)   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  fmt 0.00%
        values: B=0.6346153846
[23] A="Method 2"
[24] A="Based on public statements from AIM on success of endeavors - Source (also here)"
[25] A="Description" | B="Success" | C="Chance"
[26] A="About ⅖ of the charities each year exceed the cost-effectiveness of the strongest charities in their fields and have been supported by multiple independent funding bodies (Open Philanthropy, GiveWell, EA funds, etc.)."
    B:C  entered values: B=1, C=0.4  fmt 0.0%
[27] A="About ⅖ make progress, but remain small-scale or have an unclear cost-effectiveness."
    B:C  entered values: B=0.25, C=0.4  fmt 0.0%
[28] A="About ⅕ shut down in their first 24 months without having a significant impact."
    B:C  entered values: B=0, C=0.2  fmt 0.0%
[30] A="Result method 2"
    B  =AVERAGE.WEIGHTED(B26:B28,C26:C28)   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  fmt 0.00%
        values: B=0.5
[32] A="Method 3"
[33] A="Based on public statements from AIM on chance for Effective Giving Organizations vs. our non-profits - https://forum.effectivealtruism.org/posts/MayBxEme6mWn9fswG/a-short-comparison-of-starting-an-effective-giving"
[34] A="Description" | B="Success"
[35] A="AIM charities"
    B  =B30   <- as written in B35  fmt 0.00%
        values: B=0.5
[36] A="Increase (ppt) 'In general, founding an Effective Giving Initiative I would expect to have higher odds of success'." [note]
    B  entered values: B=0.075  fmt 0.00%
[37] A="Discount because EGIs are not evaluators" [note]
    B  entered values: B=0.5  fmt 0%
[39] A="Result method 3"
    B  =B35+(B36*B37)   <- as written in B39  fmt 0.00%
        values: B=0.5375
```
