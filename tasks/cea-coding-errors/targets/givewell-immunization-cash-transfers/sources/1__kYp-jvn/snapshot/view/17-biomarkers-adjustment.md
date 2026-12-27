# Biomarkers adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Best guess on biomarkers adjustment implied by biomarkers operational pilots"
[3] A="Poor biomarkers results driven by:" [note] | B="Implied Adjustment Factor (Relative to Effect Size in CEA)" | C="Probability"
[4] A="Issues unlikely to lead to vaccine efficacy concerns in New Incentives implementation (i.e., flaws in testing, low vaccine efficacy from issues that are addressed by New Incentives)"
    B  entered values: B=1
    C  entered values: C=0.3  fmt 0.00
[5] A="Issues likely to lead to vaccine efficacy concerns in New Incentives implementation (i.e., low vaccine efficacy in Nigeria due to widespread problems with vaccines or cold chain issues not fully addressed by New Incentives)" [note]
    B  entered values: B=0.3
    C  =1-C4   <- as written in C5  fmt 0.00
        values: C=0.7
[6] A="Weighted average" | B="-"
    C  =sumproduct(B4:B5,C4:C5)   <- as written in C6  fmt 0.00
        values: C=0.51
[8] A="Best guess on biomarkers adjustment when incorporating additional evidence"
[9] A="Source of evidence:" | B="Implied Adjustment Factor (Relative to Effect Size in CEA)" | C="Weight"
[10] A="Meta-analysis we use for main effect of measles vaccine in CEA" [note]
    B:C  entered values: B=1, C=0.1  fmt 0.00
[11] A="Nigerian seroconversion study (Fowotade et al. 2015)" [note]
    B  =0.69/'Vaccine efficacy data'!B20   <- as written in B11  fmt 0.00
        values: B=0.7666666667
    C  entered values: C=0.3  fmt 0.00
[12] A="Meta-analysis with Africa-specific effect (Uzicanin and Zimmerman 2011)" [note]
    B  =0.73/'Vaccine efficacy data'!B20   <- as written in B12  fmt 0.00
        values: B=0.8111111111
    C  entered values: C=0.3  fmt 0.00
[13] A="Biomarkers best guess (taken from table above)"
    B  =C6   <- as written in B13  fmt 0.00
        values: B=0.51
    C  entered values: C=0.3  fmt 0.00
[14] A="Weighted average" | B="-"
    C  =sumproduct(B10:B13,C10:C13)   <- as written in C14  fmt 0.00
        values: C=0.7263333333
[16] A="Best guess on how to apply to other vaccines besides measles"
[17] A="Contribution of measles to CEA"
    B  entered values: B=0.15  fmt 0%
[18] A="Contribution of other vaccines to CEA"
    B  =1-B17   <- as written in B18  fmt 0%
        values: B=0.85
[19] A="Percent of adjustment that applies to non-measles vaccines"
    B  entered values: B=0.75  fmt 0%
[20] A="Measles adjustment"
    B  =C14   <- as written in B20  fmt 0.00
        values: B=0.7263333333
[21] A="Non-measles adjustment"
    B  =1-((1-B20)*B19)   <- as written in B21  fmt 0.00
        values: B=0.79475
[23] A="Biomarkers adjustment factor"
    B  entered values: B=1  fmt 0.00
```
