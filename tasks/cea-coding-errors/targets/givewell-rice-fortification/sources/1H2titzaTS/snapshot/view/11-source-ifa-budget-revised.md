# Source IFA budget revised

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Source: IFA, GiveWell Summary Budget"
[3] B="Summary Table" | C="Aug - Dec 2022" | G="Jan - Jul 2026" | H="TOTAL"
    D:F  entered values: D=2023, E=2024, F=2025
[4] B="Grant Budget"
    C,G  entered values: C=1313326, G=1452468  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    D  =2212722+380014   <- as written in D4  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=2592736
    E  =2649323+122692   <- as written in E4  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=2772015
    F  =2446858+209268   <- as written in F4  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=2656126
    H  =SUM(C4:G4)   <- as written in H4  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=10786671
[5] B="Available Evidence Action Funding"
    D:G  entered values: D=0, E=0, F=0, G=1601176  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(C5:G5)   <- as written in H5  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=1601176
[6] B="Grant Budget"
    C:H  =C5-C4   <- as written in C6  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=-1313326, D=-2592736, E=-2772015, F=-2656126, G=148708, H=-9185495
[10] A="Current Budget" | C="Aug - Dec 2022" | G="Jan - Jul 2026*" | H="Total"
    D:F  entered values: D=2023, E=2024, F=2025
[11] B="Expense Types" | C:H="USD"
[12] B="Global Personnel"
    C:G  entered values: C=176297, D=324306, E=340521, F=357547, G=218997  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(C12:G12)   <- as written in H12  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=1417668
[13] B="Global Team Activities"
    C:G  entered values: C=54118, D=74993, E=78742, F=82678, G=50641  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(C13:G13)   <- as written in H13  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=341172
[14] B="GLOBAL SUBTOTAL"
    C:H  =C12+C13   <- as written in C14  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=230415, D=399299, E=419263, F=440225, G=269638, H=1758840
[15] B="India Personnel"
    C:G  entered values: C=351730, D=767524, E=788955, F=828403.2, G=507397  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(C15:G15)   <- as written in H15  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=3244009.2
[16] B="India Program Activities"
    C:G  entered values: C=138889.6, D=355667, E=384882, F=416130.4, G=254880  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =SUM(C16:G16)   <- as written in H16  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=1550449
[17] B="India Monitoring & Evaluation (including coverage validation surveys and private school pilots)"
    C,G  entered values: C=230472, G=1087.2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    D  =1610.4+317416   <- as written in D17  (pattern 1 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=319026.4
    E  =257832.8+103976   <- as written in E17  (pattern 2 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=361808.8
    F  =1775.2+173664   <- as written in F17  (pattern 3 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=175439.2
    H  =SUM(C17:G17)   <- as written in H17  (pattern 4 of 4 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=1087833.6
[18] B="Shared Direct Costs and Goods & Services Tax and Fee"
    C,E,G  entered values: C=161481.6, E=394256.8, G=197903.2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    D  =351087.2+4630   <- as written in D18  (pattern 1 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: D=355717.2
    F  =387074.4+3682   <- as written in F18  (pattern 2 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=390756.4
    H  =SUM(C18:G18)   <- as written in H18  (pattern 3 of 3 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=1500115.2
[19] B="INDIA SUBTOTAL"
    C:H  =SUM(C15,C16,C17,C18)   <- as written in C19  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=882573.2, D=1797934.6, E=1929902.6, F=1810729.2, G=961267.4, H=7382407
[20] B="Global Indirect Expenses"
    C:H  =SUM(C14,C19)*0.18   <- as written in C20  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=200337.876, D=395502.048, E=422849.808, F=405171.756, G=221562.972, H=1645424.46
[21] B="TOTAL"
    C:H  =sum(C14,C19,C20)   <- as written in C21  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=1313326.076, D=2592735.648, E=2772015.408, F=2656125.956, G=1452468.372, H=10786671.46
[22] B="*Exchange rate: 1 USD to 73 INR"
```
