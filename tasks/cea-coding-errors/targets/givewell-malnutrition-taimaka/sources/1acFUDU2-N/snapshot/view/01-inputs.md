# Inputs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Inputs"
[2] A="SAM Target"
    B  entered values: B=14120
[3] A="% under 6 months"
    B  entered values: B=0.05  fmt 0.00%
[4] A="% admitted to ITP"
    B  entered values: B=0.45  fmt 0.00%
[5] A="% of ITP admissions requiring referral to tertiary care"
    B  entered values: B=0.1  fmt 0.00%
[7] A="Number of OTPs"
    B  entered values: B=6
[8] A="Number of ITPs"
    B  entered values: B=3
[9] A="Total ITP bedspace (excluding tertiary)"
    B  entered values: B=90
[10] A="Number of LGAs"
    B  entered values: B=2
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
[19] A="Projected exchange rate" | C="Dollar to naira"
    B  entered values: B=1650
[20] A="Duration" | C="months"
    B  entered values: B=12
[21] A="% of budget added as contingency funding"
    B  entered values: B=0  fmt 0.00%
[22] A="Expected rate of inflation"
    B  entered values: B=0.2  fmt 0%
[24] A="Intermediate Values"
[25] A="# of U6 SAM"
    B  =ceiling(B2*B3,1)   <- as written in B25
        values: B=706
[26] A="# of ITP admissions"
    B  =ceiling(B2*B4,1)   <- as written in B26
        values: B=6354
[27] A="# of tertiary care referrals"
    B  =ceiling(B5*B26,1)   <- as written in B27
        values: B=636
```
