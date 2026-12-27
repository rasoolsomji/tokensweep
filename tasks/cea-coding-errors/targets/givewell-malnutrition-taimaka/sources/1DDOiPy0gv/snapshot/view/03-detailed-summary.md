# Detailed Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2027 Budget Summary"
[2] A="Activity Code" | B="Category" | C="Sub-Category" | D="NGN" | E="USD"
[3] B="OTP" | C="Therapeutic food and Commodities"
    A  entered values: A=1
    D  ='AC 1 - OTP'!H19   <- as written in D3  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1834767729
    E  =D3/Inputs!$B$19   <- as written in E3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=918992.1005
[4] B="OTP" | C="Drugs"
    D  ='AC 1 - OTP'!H41   <- as written in D4  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=174015993.6
    E  =D4/Inputs!$B$19   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=87160.52772
[5] B="OTP" | C="Equipment and Supplies"
    D  ='AC 1 - OTP'!H66   <- as written in D5  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=15799449.6
    E  =D5/Inputs!$B$19   <- as written in E5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=7913.573554
[6] B="OTP" | C="Counseling Supplies and Incentives"
    D  ='AC 1 - OTP'!H73   <- as written in D6  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=8855322.624
    E  =D6/Inputs!$B$19   <- as written in E6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=4435.423303
[7] B="OTP" | C="Community Mobilization"
    D  ='AC 1 - OTP'!H89   <- as written in D7  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=8627558.4
    E  =D7/Inputs!$B$19   <- as written in E7  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=4321.341548
[8] B="OTP" | C="ITP Referral Transport"
    D  ='AC 1 - OTP'!H93   <- as written in D8  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=8230118.4
    E  =D8/Inputs!$B$19   <- as written in E8  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=4122.273178
[9] B="OTP" | C="Staffing"
    D  ='AC 1 - OTP'!H119   <- as written in D9  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=153883929.6
    E  =D9/Inputs!$B$19   <- as written in E9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=77076.84929
[10] B="OTP" | C="Transport Cost for Supervision"
    D  ='AC 1 - OTP'!H127   <- as written in D10  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=848102.4
    E  =D10/Inputs!$B$19   <- as written in E10  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=424.7945905
[11] B="OTP" | C="Training"
    D  ='AC 1 - OTP'!H137   <- as written in D11  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=7490880
    E  =D11/Inputs!$B$19   <- as written in E11  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=3752.006011
[12] B="ITP" | C="Caregiver Meals"
    A  entered values: A=2
    D  ='AC 2 - ITP'!H18   <- as written in D12  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=219469824
    E  =D12/Inputs!$B$19   <- as written in E12  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=109927.2847
[13] B="ITP" | C="Therapeutic Formula"
    D  ='AC 2 - ITP'!H25   <- as written in D13  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=150180065.3
    E  =D13/Inputs!$B$19   <- as written in E13  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=75221.67056
[14] B="ITP" | C="Drugs"
    D  ='AC 2 - ITP'!H77   <- as written in D14  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=210821060.4
    E  =D14/Inputs!$B$19   <- as written in E14  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=105595.322
[15] B="ITP" | C="Laboratory Investigations"
    D  ='AC 2 - ITP'!H94   <- as written in D15  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=74776504.32
    E  =D15/Inputs!$B$19   <- as written in E15  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=37453.7963
[16] B="ITP" | C="Non-Drug Consumables and Equipment"
    D  ='AC 2 - ITP'!H143   <- as written in D16  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=37163059.2
    E  =D16/Inputs!$B$19   <- as written in E16  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=18614.10428
[17] B="ITP" | C="Referral Care"
    D  ='AC 2 - ITP'!H153   <- as written in D17  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=188667878.4
    E  =D17/Inputs!$B$19   <- as written in E17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=94499.313
[18] B="ITP" | C="Training"
    D  ='AC 2 - ITP'!H173   <- as written in D18  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=5477760
    E  =D18/Inputs!$B$19   <- as written in E18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2743.681443
[19] B="ITP" | C="Staffing"
    D  ='AC 2 - ITP'!H189   <- as written in D19  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=133759641.6
    E  =D19/Inputs!$B$19   <- as written in E19  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=66997.06566
[20] B="ITP" | C="Transport Cost for Supervision"
    D  ='AC 2 - ITP'!H195   <- as written in D20  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1313280
    E  =D20/Inputs!$B$19   <- as written in E20  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=657.7911345
[21] B="Logistics" | C="ITP Expansion"
    A  entered values: A=3
    D  ='AC 3 - Logistics'!H13   <- as written in D21  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=
    E  =D21/Inputs!$B$19   <- as written in E21  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=0
[22] C="Transportation of Commodites to Facilities"
    D  ='AC 3 - Logistics'!H18   <- as written in D22  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=6220800
    E  =D22/Inputs!$B$19   <- as written in E22  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=3115.852742
[23] C="Staffing"
    D  ='AC 3 - Logistics'!H24   <- as written in D23  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=5876582.4
    E  =D23/Inputs!$B$19   <- as written in E23  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2943.442224
[24] C="Transport Cost for Supervision"
    D  ='AC 3 - Logistics'!H30   <- as written in D24  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=242611.2
    E  =D24/Inputs!$B$19   <- as written in E24  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=121.5182569
[25] C="Vehicle Expenses"
    D  ='AC 3 - Logistics'!H39   <- as written in D25  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=24377483.52
    E  =D25/Inputs!$B$19   <- as written in E25  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=12210.10945
[26] B="M + E" | C="Staffing"
    A  entered values: A=4
    D  ='AC 4 - M+E'!H19   <- as written in D26  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=30481920
    E  =D26/Inputs!$B$19   <- as written in E26  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=15267.67844
[27] C="Triannual MUAC Screening"
    D  ='AC 4 - M+E'!H32   <- as written in D27  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=9930729.6
    E  =D27/Inputs!$B$19   <- as written in E27  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=4974.069421
[28] C="M + E Equipment"
    D  ='AC 4 - M+E'!H38   <- as written in D28  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1935360
    E  =D28/Inputs!$B$19   <- as written in E28  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=969.3764087
[29] C="Patient Cards"
    D  ='AC 4 - M+E'!H43   <- as written in D29  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1129075.2
    E  =D29/Inputs!$B$19   <- as written in E29  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=565.5272727
[30] B="Project and Office Support" | C="Staffing"
    A  entered values: A=5
    D  ='AC 5 - Project and Office Suppo'!H17   <- as written in D30  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=3164313.6
    E  =D30/Inputs!$B$19   <- as written in E30  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1584.930428
[31] C="Office Maintenance and Running Costs"
    D  ='AC 5 - Project and Office Suppo'!H38   <- as written in D31  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=18276019.2
    E  =D31/Inputs!$B$19   <- as written in E31  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=9154.029151
[32] C="Staff Cohesion"
    D  ='AC 5 - Project and Office Suppo'!H44   <- as written in D32  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1728000
    E  =D32/Inputs!$B$19   <- as written in E32  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=865.5146506
[33] C="Government Coordination"
    D  ='AC 5 - Project and Office Suppo'!H57   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1676160
    E  =D33/Inputs!$B$19   <- as written in E33  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=839.5492111
[34] C="Performance Awards"
    D  ='AC 5 - Project and Office Suppo'!H63   <- as written in D34  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=725760
    E  =D34/Inputs!$B$19   <- as written in E34  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=363.5161533
[35] C="Bookkeeping/Accounting"
    D  ='AC 5 - Project and Office Suppo'!H68   <- as written in D35  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=5419008
    E  =D35/Inputs!$B$19   <- as written in E35  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2714.253944
[36] C="Office Equipment"
    D  ='AC 5 - Project and Office Suppo'!H73   <- as written in D36  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=383616
    E  =D36/Inputs!$B$19   <- as written in E36  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=192.1442524
[37] B="Strategy, Operations, and Fundraising" | C="Personnel"
    A  entered values: A=6
    E  ='AC 6 - Strategy, Operations, an'!B8*(1+Inputs!B23)   <- as written in E37  fmt "$"#,##0.00
        values: E=177403.698
[38] C="Accounting/Finance"
    E  ='AC 6 - Strategy, Operations, an'!B13*(1+Inputs!B23)   <- as written in E38  fmt "$"#,##0.00
        values: E=22169.25599
[39] C="Technical Infrastructure"
    E  ='AC 6 - Strategy, Operations, an'!B22*(1+Inputs!B23)   <- as written in E39  fmt "$"#,##0.00
        values: E=902.910772
[40] C="Fundraising"
    E  ='AC 6 - Strategy, Operations, an'!B28*(1+Inputs!B23)   <- as written in E40  fmt "$"#,##0.00
        values: E=1824.917744
[41] C="Travel"
    E  ='AC 6 - Strategy, Operations, an'!B34*(1+Inputs!B23)   <- as written in E41  fmt "$"#,##0.00
        values: E=9229.83
[42] C="Legal"
    E  ='AC 6 - Strategy, Operations, an'!B40*(1+Inputs!B23)   <- as written in E42  fmt "$"#,##0.00
        values: E=2758.34
[43] C="Misc."
    E  ='AC 6 - Strategy, Operations, an'!B44*(1+Inputs!B23)   <- as written in E43  fmt "$"#,##0.00
        values: E=381.924
```
