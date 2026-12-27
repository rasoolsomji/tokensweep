# Another approach 2.0

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="MALI"
[2] A="TOTAL NEED" | B="Estimate" | C="CI: High Value" | D="CI: Low Value" | F="Data Source" | H="White cells are calculated based on assumptions"
[3] A="Total number of children under 5" | H="Green cells should be entered by user"
    B  entered values: B=1000000  fmt #,##0
[4] A="Estimated incidence of GAM" | H="Yellow cells are estimated data, not based on an external source"
    B  entered values: B=0.1  fmt 0%
[5] A="Estimated incidence of SAM" | H="*All numbers on an annual basis"
    B  entered values: B=0.03  fmt 0%
[6] A="Estimated incidence of MAM" | F="What we care about is:"
    B  entered values: B=0.07  fmt 0%
[7] A="Total number of children with GAM" | F="In the states/provinces/districts that qualify as "humanitarian situation"/"
    B  =B3*B4   <- as written in B7  fmt #,##0
        values: B=100000
[8] F="The DIFFERENCE between the total amount of need, and the amount of need that can be met by IRC + other implementers with usual funding."
[9] A="Total number of SAM children" | F="1. They don't want to just diplace existing IRC funding (unrestricted or grant-funded)"
    B  =B3*B5   <- as written in B9  fmt #,##0
        values: B=30000
[10] A="Treated % (i.e. estimated coverage)" | F="2. They don't want to fund IRC displacing other existing services (i.e. swap IRC for ACF)"
    B  entered values: B=0.35  fmt 0%
[11] A="Untreated %"
    B  =1-B10   <- as written in B11  fmt 0%
        values: B=0.65
[12] A="Treated #"
    B  =B10*$B$9   <- as written in B12  fmt #,##0
        values: B=10500
[13] A="Untreated #"
    B  =B11*$B$9   <- as written in B13  fmt #,##0
        values: B=19500
[15] A="Total number of MAM children"
    B  entered values: B=70000  fmt #,##0
[16] A="Treated % (i.e. estimated coverage)"
    B  entered values: B=0.15  fmt 0%
[17] A="Untreated %"
    B  =1-B16   <- as written in B17  fmt 0%
        values: B=0.85
[18] A="Treated #"
    B  =B16*$B$15   <- as written in B18  fmt #,##0
        values: B=10500
[19] A="Untreated #"
    B  =B17*$B$15   <- as written in B19  fmt #,##0
        values: B=59500
[21] A="Total Treated" | F="Note that we want to probably show estimates of #s treated over last few years, so it reflects "steady state" of funding."
    B  =B12+B18   <- as written in B21  fmt #,##0
        values: B=21000
[22] A="Total Treated BY IRC DIRECTLY" | F="We could pull this from IRC annual stats."
    B  entered values: B=15000
[23] A="Total Untreated" | F="THIS is what GiveWell cares about."
    B  =B13+B19   <- as written in B23  fmt #,##0
        values: B=79000
[25] A="UNTREATED (DELIVERY GAP)" | B="Estimate" | C="CI: High Value" | D="CI: Low Value" | F="Data Source"
[26] A="Current total delivery gap across Mali"
    B:D,F  =B23   <- as written in B26  fmt #,##0
        values: B=79000, C=, D=, F=THIS is what GiveWell cares about.
    E  EMPTY (no value, no formula)
[27] A="SAM delivery gap"
    B:D,F  =B13   <- as written in B27  fmt #,##0
        values: B=19500, C=, D=, F=
    E  EMPTY (no value, no formula)
[28] A="MAM delivery gap"
    B:D,F  =B19   <- as written in B28  fmt #,##0
        values: B=59500, C=, D=, F=
    E  EMPTY (no value, no formula)
[30] A="IRC-ADDRESSIBLE DELIVERY GAP" | B="Estimate" | C="CI: High Value" | D="CI: Low Value" | F="Data Source" | H="(Need to mull this section over a bit more)"
[31] A="Simplified Protocol"
[32] A="% of total gap reached with new SP programming"
    B  entered values: B=0.25  fmt 0%
[33] A="Total # reached with new SP"
    B  =B32*B26   <- as written in B33  fmt #,##0
        values: B=19750
[34] A="SAM (33%)"
    B  =0.33*B33   <- as written in B34  fmt #,##0
        values: B=6517.5
[35] A="MAM (67%)"
    B  =0.67*B33   <- as written in B35  fmt #,##0
        values: B=13232.5
[37] A="Standard CMAM Programming"
[38] A="% of total gap reached with new CMAM prog"
    B  entered values: B=0.3  fmt 0%
[39] A="Total # reached with new SP"
    B  =B38*B26   <- as written in B39  fmt #,##0
        values: B=23700
[40] A="SAM (100%)"
    B  =1*B39   <- as written in B40  fmt #,##0
        values: B=23700
[41] A="MAM (0%)"
[43] A="Total SP + CMAM treatment"
    B  =B33+B39   <- as written in B43  fmt #,##0
        values: B=43450
[44] A="% of Delivery Gap addressed through IRC"
    B  =B43/B26   <- as written in B44  fmt 0%
        values: B=0.55
```
