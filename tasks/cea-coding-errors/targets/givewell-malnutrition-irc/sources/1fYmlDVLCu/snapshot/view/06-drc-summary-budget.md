# DRC Summary budget

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="International Rescue Committee"
[2] A="PROJECT NAME: Nutrition Programming (TFM22)"
[3] A="FROM / TO PROJECT DATES: 1 June 2023 - 31 May 2025 (15 months)"
[4] A="Donor Name:GIVEWELL/TANGANYIKA"
[7] A="By Categories"
[8] A="Budget Categories" | B="Total USD 3 MONTHS" | C="Total USD Y4" | D="Total USD All Year" | E="% / Categories"
[9] A="A. PERSONNEL"
    B:C  entered values: B=103945.1349, C=308841.5433  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B9:C9)   <- as written in D9  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=412786.6782
    E  =D9/$D$18   <- as written in E9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.2751923804
[10] A="B. BENEFITS"
    B:C  entered values: B=64488.54616, C=195739.9127  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B10:C10)   <- as written in D10  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=260228.4589
    E  =D10/$D$18   <- as written in E10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.1734864346
[11] A="C. TRAVEL"
    B:C  entered values: B=4219, C=8988.6224  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B11:C11)   <- as written in D11  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=13207.6224
    E  =D11/$D$18   <- as written in E11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.008805121965
[12] A="D. EQUIPMENT"
    B:C  entered values: B=0, C=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B12:C12)   <- as written in D12  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=0
    E  =D12/$D$18   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0
[13] A="E. SUPPLIES"
    B:C  entered values: B=38952.95, C=501136.74  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B13:C13)   <- as written in D13  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=540089.69
    E  =D13/$D$18   <- as written in E13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.3600614439
[14] A="F. CONTRACTED SERVICES"
    B:C  entered values: B=706.95, C=1800  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B14:C14)   <- as written in D14  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=2506.95
    E  =D14/$D$18   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.001671307662
[15] A="G. OTHER DIRECT COSTS"
    B:C  entered values: B=36445.07128, C=84742.84056  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    D  =SUM(B15:C15)   <- as written in D15  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=121187.9118
    E  =D15/$D$18   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.0807923116
[16] A="Subtotals Direct Costs"
    B:D  =SUM(B9:B15)   <- as written in B16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: B=248757.6523, C=1101249.659, D=1350007.311
    E  =D16/$D$18   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.9000090001
[17] A="Indirect Cost Recovery"
    B:D  entered values: B=27636.97517, C=122348.8371, D=411080.5091  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    E  =D17/$D$18   <- as written in E17  fmt 0.00%
        values: E=0.274054929
[18] A="TOTAL PROJECT COSTS"
    B:C  =B17+B16   <- as written in B18  (pattern 1 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: B=276394.6275, C=1223598.496
    D  =SUM(B18:C18)   <- as written in D18  (pattern 2 of 3 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=1499993.124
    E  =D18/$D$18   <- as written in E18  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=1
[21] A="% By Sectors"
[22] A="Sectors" | B="Total USD 3 MONTH" | C="Total USD Y4" | D="Total USD All Year" | E="% / Categories"
[23] A="OADM"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B23,C23)   <- as written in D23  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D23/$D$30   <- as written in E23  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[24] A="OADF"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B24,C24)   <- as written in D24  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D24/$D$30   <- as written in E24  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[25] A="HEHS"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B25,C25)   <- as written in D25  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D25/$D$30   <- as written in E25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[26] A="MEAL"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B26,C26)   <- as written in D26  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D26/$D$30   <- as written in E26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[27] A="HENU"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B27,C27)   <- as written in D27  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D27/$D$30   <- as written in E27  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[28] A="OPSC"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B28,C28)   <- as written in D28  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D28/$D$30   <- as written in E28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[29] A="ICR"
    B:C  entered values: B=#VALUE!, C=#VALUE!  fmt #,##0;[Red](#,##0)
    D  =SUM(B29,C29)   <- as written in D29  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: D=#VALUE!
    E  =D29/$D$30   <- as written in E29  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=#VALUE!
[30] A="TOTAL PROJECT COSTS"
    B:E  =SUM(B23:B29)   <- as written in B30  fmt fmt#40
        values: B=#VALUE!, C=#VALUE!, D=#VALUE!, E=#VALUE!
[33] A="TU Calculation / # of Days"
    D  entered values: D=0.02  fmt 0.00%
[34] A="Sectors" | B="Project Total USD" | E="# of Days"
[35] A="Year 1 : 3 Months"
    B  =B30   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: B=#VALUE!
    E  =B35*$D$33   <- as written in E35  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: E=#VALUE!
[36] A="Year 2 : 12 Months"
    B  =C30   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: B=#VALUE!
    E  =B36*$D$33   <- as written in E36  (pattern 2 of 2 in this row)  fmt #,##0;[Red](#,##0)
        values: E=#VALUE!
[37]
    E  =1.2675/450   <- as written in E37  fmt #,##0;[Red](#,##0)
        values: E=0.002816666667
[38] A="TOTAL PROJECT COSTS"
    B,E  =SUM(B35:B37)   <- as written in B38  fmt #,##0;[Red](#,##0)
        values: B=#VALUE!, E=#VALUE!
[41] C="Cible/Admnissions"
    D  entered values: D=9488
[42] C="Coût Actuel Par Enfant"
    D  =D30/D41   <- as written in D42  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=#VALUE!
[43] C="Coût Par Enfant de Reference"
    D  entered values: D=152  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[44] C="GAP"
    D  =D43-D42   <- as written in D44  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: D=#VALUE!
```
