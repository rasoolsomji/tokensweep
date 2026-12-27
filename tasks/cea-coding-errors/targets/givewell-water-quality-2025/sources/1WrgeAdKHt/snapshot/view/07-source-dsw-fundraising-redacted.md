# Source DSW fundraising redacted

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: DSW, Email to GiveWell, October 15, 2021 (unpublished) unless otherwise specified"
[3] A="DSW Future Fundraising Potential"
[4] A="Funding Type"
    B:E  entered values: B=2022, C=2023, D=2024, E=2025
[5] A:E="[redacted]"
[6] A:E="[redacted]"
[7] A:E="[redacted]"
[8] A:E="[redacted]"
[9] A:E="[redacted]"
[10] A="Total Revenue"
    B:E  entered values: B=3868175, C=2234977, D=2234977, E=2234977  fmt "$"#,##0
[12] A="Source: DSW, Funding Pipeline_GW submission, 9.30.2021 (unpublished)"
[13] B="DSW"
[14] E="YTD 2021" | F="2018 to 2021 total for GW"
    B:D  entered values: B=2018, C=2019, D=2020
[15] A="Non GiveWell sources"
[16] A:F="[redacted]"
[17] A:F="[redacted]"
[18] A:F="[redacted]"
[19] A:F="[redacted]"
[20] A:F="[redacted]"
[21] A:F="[redacted]"
[22] A:F="[redacted]"
[23] A="TOTAL"
    B:F  entered values: B=2981510.8, C=8684227.07, D=3996093.08, E=1263192.46, F=16925023.41  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[26] A="GiveWell"
[27] A="Other individuals (aggregator)"
    B:F  entered values: B=32101.67, C=65078.08, D=39256.37, E=45515.31, F=181951.43  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[28] A="Foundation Grants (stand out charity)"
    B:F  entered values: B=100000, C=100000, D=50000, E=0, F=250000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[29] A="TOTAL GIVEWELL"
    B:F  =SUM(B27:B28)   <- as written in B29  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=132101.67, C=165078.08, D=89256.37, E=45515.31, F=431951.43
[32] A="TOTAL REVENUE"
    B:F  =B23+B29   <- as written in B32  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=3113612.47, C=8849305.15, D=4085349.45, E=1308707.77, F=17356974.84
[34] A="Rollover funds" | B="Source: DSW, Email to GiveWell, November 1, 2021 (unpublished)"
[35]
    A  entered values: A=2120000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
```
