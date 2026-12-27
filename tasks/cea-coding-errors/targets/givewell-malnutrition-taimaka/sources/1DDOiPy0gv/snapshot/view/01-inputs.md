# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs"
[2] A="SAM Target"
    B  entered values: B=20160
[3] A="% under 6 months"
    B  entered values: B=0.05  fmt 0.00%
[4] A="% admitted to ITP"
    B  entered values: B=0.45  fmt 0.00%
[5] A="% of ITP admissions requiring referral to tertiary care"
    B  entered values: B=0.1  fmt 0.00%
[7] A="Number of OTPs"
    B  entered values: B=8
[8] A="Number of ITPs"
    B  entered values: B=4
[9] A="Total ITP bedspace (excluding tertiary)"
    B  entered values: B=120
[10] A="Number of LGAs"
    B  entered values: B=3
[12] A="Average LOS - OTP (SAM)" | C="weeks"
    B  entered values: B=7
[13] A="Average ITP LOS Breakdown"
[14] A="Stabilization phase" | C="days"
    B  entered values: B=3
[15] A="Transition phase" | C="days"
    B  entered values: B=4
[16] A="Total" | C="days"
    B  entered values: B=7
[17] A="Average LOS - tertiary care (ITP)" | C="days"
    B  entered values: B=10
[19] A="Projected exchange rate" | C="Dollar to naira. Modeled at a 10% increase over expected rate in 2026. Rate is volatile, this is likely an underestimate of the increase, but could be an overestimate."
    B  =1.1*1.1*1650   <- as written in B19
        values: B=1996.5
[20] A="Duration" | C="months"
    B  entered values: B=12
[21] A="% of budget added as contingency funding"
    B  entered values: B=0  fmt 0.00%
[22] A="Expected rate of inflation (Nigeria)" | C="From 2024"
    B  entered values: B=0.728  fmt 0.0%
[23] A="Expected rate of inflation (US)"
    B  entered values: B=0.0609  fmt 0.00%
[25] A="Intermediate Values"
[26] A="# of U6 SAM"
    B  =ceiling(B2*B3,1)   <- as written in B26
        values: B=1008
[27] A="# of ITP admissions"
    B  =ceiling(B2*B4,1)   <- as written in B27
        values: B=9072
[28] A="# of tertiary care referrals"
    B  =ceiling(B5*B27,1)   <- as written in B28
        values: B=908
```
