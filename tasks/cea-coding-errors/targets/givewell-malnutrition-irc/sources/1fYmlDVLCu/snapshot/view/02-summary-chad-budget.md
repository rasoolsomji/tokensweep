# SUMMARY CHAD BUDGET

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[3] A="SUMMARY CHAD BUDGET"
[5] A="N°" | B="RUBRIQUES" | C="3 MONTHS" | D="Y4" | E="Y5" | F="TOTAL"
[6] B="TOTAL PERSONNEL"
    A  entered values: A=1
    C:E  entered values: C=43813, D=180385, E=187599  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C6:E6)   <- as written in F6  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=411797
[7] B="TOTAL BENEFITS"
    A  entered values: A=2
    C:E  entered values: C=31447, D=104370, E=105313  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C7:E7)   <- as written in F7  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=241130
[8] B="TOTAL TRAVEL & CONFERENCES"
    A  entered values: A=3
    C:E  entered values: C=1507, D=6633, E=7165  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C8:E8)   <- as written in F8  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=15305
[9] B="TOTAL FACILITIES"
    A  entered values: A=4
    C:E  entered values: C=35557, D=126556, E=132881  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C9:E9)   <- as written in F9  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=294994
[10] B="TOTAL PROFESSIONAL"
    A  entered values: A=5
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C10:E10)   <- as written in F10  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[11] B="TOTAL OFFICE SUPPLIES & EQUIPMENT"
    A  entered values: A=6
    C:E  entered values: C=11458, D=115256, E=65342  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C11:E11)   <- as written in F11  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=192056
[12] B="TOTAL PROGRAM SUPPLIES & DIRECT ASSITANCE"
    A  entered values: A=7
    C:E  entered values: C=73751, D=433118, E=361291  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C12:E12)   <- as written in F12  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=868160
[13] B="TOTAL CONTRACTUAL"
    A  entered values: A=8
    C:E  entered values: C=8153, D=32789, E=34429  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C13:E13)   <- as written in F13  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=75371
[14] B="TOTAL Miscellaneous"
    A  entered values: A=9
    C:E  entered values: C=83, D=347, E=364  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C14:E14)   <- as written in F14  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=794
[15] B="TOTAL CONTRIBUTIONS IN-KIND"
    A  entered values: A=10
    C:E  entered values: C=0, D=0, E=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    F  =SUM(C15:E15)   <- as written in F15  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[16] B="Total Direct Cost"
    C:E  =SUM(C6:C15)   <- as written in C16  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=205769, D=999454, E=894384
    F  =SUM(C16:E16)   <- as written in F16  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=2099607
[17] B="ICR(11.11%)"
    C:F  entered values: C=18757.013, D=106935.4165, E=98968.4355, F=228764.7879  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[18] B="Total Granted Amount"
    C:F  =C16+C17   <- as written in C18  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=224526.013, D=1106389.417, E=993352.4355, F=2328371.788
[19]
    F  entered values: F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[27] A="N°" | B="RUBRIQUES" | C="3 MONTHS" | D="Y4" | E="Y5" | F="TOTAL" | G="total benefits Program staff" | H="Budget Maxim" | I="Total coût support"
[28] B="TOTAL PERSONNEL"
    A  entered values: A=1
    C:F,H  entered values: C=41105.26316, D=172642.1053, E=152261.0526, F=366008.4211, H=2300000  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    G  =F28*45%   <- as written in G28  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=164703.7895
    I  =H28*20%   <- as written in I28  (pattern 2 of 2 in this row)
        values: I=460000
[29] B="TOTAL BENEFITS"
    A  entered values: A=2
    C:F  entered values: C=0, D=0, E=0, F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
    H  =H28/1.1111   <- as written in H29  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: H=2070020.7
    G  EMPTY (no value, no formula)
[30] B="TOTAL TRAVEL & CONFERENCES"
    A  entered values: A=3
    C:F  entered values: C=1894.736842, D=7578.947368, E=7578.947368, F=17052.63158  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[31] B="TOTAL FACILITIES"
    A  entered values: A=4
    C:F  entered values: C=0, D=0, E=0, F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[32] B="TOTAL PROFESSIONAL"
    A  entered values: A=5
    C:F  entered values: C=0, D=0, E=0, F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[33] B="TOTAL OFFICE SUPPLIES & EQUIPMENT"
    A  entered values: A=6
    C:F  entered values: C=0, D=36938.59649, E=3578.947368, F=40517.54386  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[34] B="TOTAL PROGRAM SUPPLIES & DIRECT ASSITANCE"
    A  entered values: A=7
    C:F  entered values: C=73751.98523, D=433114.8661, E=361292.0591, F=868158.9104  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[35] B="TOTAL CONTRACTUAL"
    A  entered values: A=8
    C:F  entered values: C=0, D=0, E=0, F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[36] B="TOTAL Miscellaneous"
    A  entered values: A=9
    C:F  entered values: C=9526.315789, D=40000, E=40000, F=89526.31579  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[37] B="TOTAL CONTRIBUTIONS IN-KIND"
    A  entered values: A=10
    C:F  entered values: C=0, D=0, E=0, F=0  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[38] B="Total Direct Cost"
    C:E  =SUM(C28:C37)   <- as written in C38  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=126278.301, D=690274.5152, E=564711.0065
    F  =SUM(C38:E38)   <- as written in F38  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=1381263.823
[39] B="ICR(11.11%)"
    C:E  entered values: C=0, D=0, E=0
    F  =SUM(C39:E39)   <- as written in F39  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=0
[40] B="Total Granted Amount"
    C:F  =C38+C39   <- as written in C40  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: C=126278.301, D=690274.5152, E=564711.0065, F=1381263.823
[41]
    F  entered values: F=1381263.823  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[42] C="Autres couts programmes" | G="Benefits staffs programmes et autres couts programmes"
    F  =G28   <- as written in F42  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=164703.7895
[43] C="Total Cout support à ne pas depasser" | G="Tous les Coûts supports(21%)"
    F  =I28   <- as written in F43  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=460000
[44] C="Total Before ICR" | G="Total Before ICR"
    F  =F38+F42+F43   <- as written in F44  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=2005967.612
[45] C="ICR (11,11%)" | G="IRC(11,11%)"
    F  =(F44-F33)*11.11%   <- as written in F45  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=218361.5026
[46] C="TOTAL BUDGET ROUND 2"
    F  entered values: F=2300000  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
[47]
    F  =F46/25/1.1111   <- as written in F47  (pattern 1 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=82800.82801
    G  =F18-F46   <- as written in G47  (pattern 2 of 2 in this row)  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: G=28371.7879
[48]
    F  entered values: F=0.1111  fmt _(* #,##0.00_);_(* \(#,##0.00\);_(* "-"??_);_(@_)
[49]
    F  =2300000-F18   <- as written in F49  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=-28371.7879
[50]
    F  =F49/1.1111   <- as written in F50  fmt _("$"* #,##0.00_);_("$"* \(#,##0.00\);_("$"* "-"??_);_(@_)
        values: F=-25534.86446
```
