# Detailed Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="2026 Budget Summary"
[2] A="Activity Code" | B="Category" | C="Sub-Category" | D="NGN" | E="USD"
[3] B="OTP" | C="Therapeutic food and Commodities"
    A  entered values: A=1
    D  ='AC 1 - OTP'!H19   <- as written in D3  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=892406592
    E  =D3/Inputs!$B$19   <- as written in E3  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=540852.48
[4] B="OTP" | C="Drugs"
    D  ='AC 1 - OTP'!H41   <- as written in D4  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=84641328
    E  =D4/Inputs!$B$19   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=51297.77455
[5] B="OTP" | C="Equipment and Supplies"
    D  ='AC 1 - OTP'!H66   <- as written in D5  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=8228880
    E  =D5/Inputs!$B$19   <- as written in E5  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=4987.2
[6] B="OTP" | C="Counseling Supplies and Incentives"
    D  ='AC 1 - OTP'!H73   <- as written in D6  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=4325587.2
    E  =D6/Inputs!$B$19   <- as written in E6  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2621.568
[7] B="OTP" | C="Community Mobilization"
    D  ='AC 1 - OTP'!H95   <- as written in D7  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=4241520
    E  =D7/Inputs!$B$19   <- as written in E7  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2570.618182
[8] B="OTP" | C="ITP Referral Transport"
    D  ='AC 1 - OTP'!H103   <- as written in D8  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2668680
    E  =D8/Inputs!$B$19   <- as written in E8  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1617.381818
[9] B="OTP" | C="Staffing"
    D  ='AC 1 - OTP'!H128   <- as written in D9  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=84828960
    E  =D9/Inputs!$B$19   <- as written in E9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=51411.49091
[10] B="OTP" | C="Transport Cost for Supervision"
    D  ='AC 1 - OTP'!H136   <- as written in D10  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=588960
    E  =D10/Inputs!$B$19   <- as written in E10  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=356.9454545
[11] B="OTP" | C="Training"
    D  ='AC 1 - OTP'!H146   <- as written in D11  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=4050000
    E  =D11/Inputs!$B$19   <- as written in E11  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2454.545455
[12] B="ITP" | C="Caregiver Meals"
    A  entered values: A=2
    D  ='AC 2 - ITP'!H18   <- as written in D12  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=106747200
    E  =D12/Inputs!$B$19   <- as written in E12  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=64695.27273
[13] B="ITP" | C="Therapeutic Formula"
    D  ='AC 2 - ITP'!H25   <- as written in D13  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=73045584
    E  =D13/Inputs!$B$19   <- as written in E13  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=44270.05091
[14] B="ITP" | C="Drugs"
    D  ='AC 2 - ITP'!H77   <- as written in D14  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=102541032.7
    E  =D14/Inputs!$B$19   <- as written in E14  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=62146.08045
[15] B="ITP" | C="Laboratory Investigations"
    D  ='AC 2 - ITP'!H94   <- as written in D15  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=36370296
    E  =D15/Inputs!$B$19   <- as written in E15  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=22042.60364
[16] B="ITP" | C="Non-Drug Consumables and Equipment"
    D  ='AC 2 - ITP'!H143   <- as written in D16  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=18566820
    E  =D16/Inputs!$B$19   <- as written in E16  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=11252.61818
[17] B="ITP" | C="Referral Care"
    D  ='AC 2 - ITP'!H157   <- as written in D17  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=91771020
    E  =D17/Inputs!$B$19   <- as written in E17  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=55618.8
[18] B="ITP" | C="Training"
    D  ='AC 2 - ITP'!H177   <- as written in D18  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=3180000
    E  =D18/Inputs!$B$19   <- as written in E18  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1927.272727
[19] B="ITP" | C="Staffing"
    D  ='AC 2 - ITP'!H193   <- as written in D19  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=73844640
    E  =D19/Inputs!$B$19   <- as written in E19  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=44754.32727
[20] B="ITP" | C="Transport Cost for Supervision"
    D  ='AC 2 - ITP'!H199   <- as written in D20  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=912000
    E  =D20/Inputs!$B$19   <- as written in E20  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=552.7272727
[21] B="Logistics" | C="ITP Expansion"
    A  entered values: A=3
    D  ='AC 3 - Logistics'!H13   <- as written in D21  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=36000000
    E  =D21/Inputs!$B$19   <- as written in E21  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=21818.18182
[22] C="Transportation of Commodites to Facilities"
    D  ='AC 3 - Logistics'!H18   <- as written in D22  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=4320000
    E  =D22/Inputs!$B$19   <- as written in E22  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2618.181818
[23] C="Staffing"
    D  ='AC 3 - Logistics'!H24   <- as written in D23  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=4080960
    E  =D23/Inputs!$B$19   <- as written in E23  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2473.309091
[24] C="Transport Cost for Supervision"
    D  ='AC 3 - Logistics'!H30   <- as written in D24  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=168480
    E  =D24/Inputs!$B$19   <- as written in E24  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=102.1090909
[25] C="Vehicle Expenses"
    D  ='AC 3 - Logistics'!H39   <- as written in D25  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=11863204.8
    E  =D25/Inputs!$B$19   <- as written in E25  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=7189.821091
[26] B="M + E" | C="Staffing"
    A  entered values: A=4
    D  ='AC 4 - M+E'!H18   <- as written in D26  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=7588800
    E  =D26/Inputs!$B$19   <- as written in E26  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=4599.272727
[27] C="Triannual MUAC Screening"
    D  ='AC 4 - M+E'!H31   <- as written in D27  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=4597560
    E  =D27/Inputs!$B$19   <- as written in E27  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2786.4
[28] C="M + E Equipment"
    D  ='AC 4 - M+E'!H37   <- as written in D28  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1008000
    E  =D28/Inputs!$B$19   <- as written in E28  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=610.9090909
[29] C="Patient Cards"
    D  ='AC 4 - M+E'!H42   <- as written in D29  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=550800
    E  =D29/Inputs!$B$19   <- as written in E29  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=333.8181818
[30] B="Project and Office Support" | C="Staffing"
    A  entered values: A=5
    D  ='AC 5 - Project and Office Suppo'!H17   <- as written in D30  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=2197440
    E  =D30/Inputs!$B$19   <- as written in E30  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=1331.781818
[31] C="Office Maintenance and Running Costs"
    D  ='AC 5 - Project and Office Suppo'!H38   <- as written in D31  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=12691680
    E  =D31/Inputs!$B$19   <- as written in E31  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=7691.927273
[32] C="Staff Cohesion"
    D  ='AC 5 - Project and Office Suppo'!H44   <- as written in D32  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1200000
    E  =D32/Inputs!$B$19   <- as written in E32  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=727.2727273
[33] C="Government Coordination"
    D  ='AC 5 - Project and Office Suppo'!H57   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1164000
    E  =D33/Inputs!$B$19   <- as written in E33  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=705.4545455
[34] C="Performance Awards"
    D  ='AC 5 - Project and Office Suppo'!H63   <- as written in D34  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=504000
    E  =D34/Inputs!$B$19   <- as written in E34  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=305.4545455
[35] C="Bookkeeping/Accounting"
    D  ='AC 5 - Project and Office Suppo'!H68   <- as written in D35  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=3763200
    E  =D35/Inputs!$B$19   <- as written in E35  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=2280.727273
[36] C="Office Equipment"
    D  ='AC 5 - Project and Office Suppo'!H73   <- as written in D36  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=266400
    E  =D36/Inputs!$B$19   <- as written in E36  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: E=161.4545455
[37] B="Strategy, Operations, and Fundraising" | C="Personnel"
    A  entered values: A=6
    E  ='AC 6 - Strategy, Operations, an'!B8*(1+Inputs!B23)   <- as written in E37  fmt "$"#,##0.00
        values: E=167200
[38] C="Accounting/Finance"
    E  ='AC 6 - Strategy, Operations, an'!B13*(1+Inputs!B23)   <- as written in E38  fmt "$"#,##0.00
        values: E=20896.65
[39] C="Technical Infrastructure"
    E  ='AC 6 - Strategy, Operations, an'!B22*(1+Inputs!B23)   <- as written in E39  fmt "$"#,##0.00
        values: E=851.08
[40] C="Fundraising"
    E  ='AC 6 - Strategy, Operations, an'!B28*(1+Inputs!B23)   <- as written in E40  fmt "$"#,##0.00
        values: E=1720.16
[41] C="Travel"
    E  ='AC 6 - Strategy, Operations, an'!B34*(1+Inputs!B23)   <- as written in E41  fmt "$"#,##0.00
        values: E=8700
[42] C="Legal"
    E  ='AC 6 - Strategy, Operations, an'!B40*(1+Inputs!B23)   <- as written in E42  fmt "$"#,##0.00
        values: E=2600
[43] C="Misc."
    E  ='AC 6 - Strategy, Operations, an'!B44*(1+Inputs!B23)   <- as written in E43  fmt "$"#,##0.00
        values: E=360
```
