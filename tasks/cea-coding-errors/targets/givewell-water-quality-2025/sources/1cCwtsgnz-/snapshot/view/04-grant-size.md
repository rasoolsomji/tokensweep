# Grant size

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Grant size - 2021"
[2] A="Grant size"
[3] A="DSW expected budget"
[4] C="Malawi" | D="Uganda" | E="Kenya" | F="Other" | G="Total" | H="% of total" | I="Source/notes"
[5] A="Scale up" | I="Calc"
    C  ='Source Summary'!$B$6   <- as written in C5  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: C=5366821.8
    D  ='Source Summary'!$C$6   <- as written in D5  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: D=5516885.22
    G  =sum(C5:F5)   <- as written in G5  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: G=10883707.02
    H  =G5/$G$13   <- as written in H5  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.1405864257
    E:F  EMPTY (no value, no formula)
[6] A="Maintenance" | I="Calc"
    C:E  =sum(C7:C8)   <- as written in C6  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=19491346.2, D=20046129.26, E=10118021.5
    G  =sum(C6:F6)   <- as written in G6  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=49655496.96
    H  =G6/$G$13   <- as written in H6  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6414072723
    F  EMPTY (no value, no formula)
[7] B="Current footprint" | I="Calc"
    C  ='Source Summary'!$B$10   <- as written in C7  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: C=6242251
    D  ='Source Summary'!$C$10   <- as written in D7  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: D=7600052.76
    E  =sum('Source Current footprint detail'!$B$18:$D$18)   <- as written in E7  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: E=10118021.5
    G  =sum(C7:F7)   <- as written in G7  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: G=23960325.26
    F  EMPTY (no value, no formula)
[8] B="Expansion" | I="Calc"
    C  ='Source Summary'!$B$7   <- as written in C8  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=13249095.2
    D  ='Source Summary'!$C$7   <- as written in D8  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=12446076.5
    G  =sum(C8:F8)   <- as written in G8  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=25695171.7
    E:F  EMPTY (no value, no formula)
[9] A="Exit" | I="Calc"
    C:D  =sum(C10:C11)   <- as written in C9  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=7864603.596, D=8035736.521
    G  =sum(C9:F9)   <- as written in G9  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=15900340.12
    H  =G9/$G$13   <- as written in H9  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2053870046
    E:F  EMPTY (no value, no formula)
[10] B="Current footprint" | I="Calc"
    C  ='Source Summary'!$B$11   <- as written in C10  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=2684592.596
    D  ='Source Summary'!$C$11   <- as written in D10  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=3173339.521
    G  =sum(C10:F10)   <- as written in G10  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=5857932.117
    E:F  EMPTY (no value, no formula)
[11] B="Expansion" | I="Calc"
    C  ='Source Summary'!$B$8   <- as written in C11  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=5180011
    D  ='Source Summary'!$C$8   <- as written in D11  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: D=4862397
    G  =sum(C11:F11)   <- as written in G11  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: G=10042408
    E:F  EMPTY (no value, no formula)
[12] A="Scoping" | I="Calc"
    F  ='Source Summary'!$B$12   <- as written in F12  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: F=976941.6588
    G  =sum(C12:F12)   <- as written in G12  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=976941.6588
    H  =G12/$G$13   <- as written in H12  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.01261929742
[13] A="Total" | I="Calc"
    G  =sum(G5:G6,G9,G12)   <- as written in G13  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=77416485.76
    H  =G13/$G$13   <- as written in H13  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[15] A="DSW expected revenue"
[16] B="Funds received by DSW from non-GW donors, 4 years" | I="'Source: DSW fundraising [redacted]' tab"
    C  =sum('Source DSW fundraising redacted'!B10:E10)   <- as written in C16  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=10573106
[17] B="Rollover funds" | I="'Source: DSW fundraising [redacted]' tab"
    C  ='Source DSW fundraising redacted'!A35   <- as written in C17  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=2120000
[18] A="Total"
    C  =sum(C16:C17)   <- as written in C18  (pattern 1 of 2 in this row)  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: C=12693106
    G  =SUM(C18:E18)   <- as written in G18  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=12693106
[20] A="Grant size" | I="Calc"
    C  =G13-G18   <- as written in C20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=64723379.76
    G  =SUM(C20:E20)   <- as written in G20  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=64723379.76
[21] B="Exit grant" | I="Calc. We do not subtract DSW expected revenue from the exit grant, since it is in the spirit of the grant that we absorb the cost of exit."
    C  =G9   <- as written in C21  fmt "$"#,##0
        values: C=15900340.12
[22] B="Grant for maintenance, scale up and scoping" | I="Calc"
    C  =C20-C21   <- as written in C22  fmt "$"#,##0
        values: C=48823039.64
[24] A="DSW grant - fine grained. N.b. we subtract DSW revenue from the budget to estimate grant size"
[25] C="Malawi" | D="Uganda" | E="Kenya" | F="Other" | G="Total (by project phase)" | H="% of total (by project phase)"
[26] A="Scale up" | I="Calc"
    C:D  =C5-(C5/($G$13-$C$21))*$C$18   <- as written in C26  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=4259443.61, D=4378543.275
    G  =sum(C26:F26)   <- as written in G26  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=8637986.885
    H  =G26/$G$34   <- as written in H26  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.1334600714
    E:F  EMPTY (no value, no formula)
[27] A="Maintenance" | I="Calc"
    C:E  =sum(C28:C29)   <- as written in C27  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=15469544.76, D=15909855.1, E=8030291.233
    G  =sum(C27:F27)   <- as written in G27  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=39409691.09
    H  =G27/$G$34   <- as written in H27  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.6088942085
    F  EMPTY (no value, no formula)
[28] B="Current footprint" | I="Calc"
    C:E  =C7-(C7/($G$13-$C$21))*$C$18   <- as written in C28  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=4954238.677, D=6031874.613, E=8030291.233
    G  =sum(C28:F28)   <- as written in G28  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=19016404.52
    F  EMPTY (no value, no formula)
[29] B="Expansion" | I="Calc"
    C:D  =C8-(C8/($G$13-$C$21))*$C$18   <- as written in C29  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=10515306.08, D=9877980.488
    G  =sum(C29:F29)   <- as written in G29  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=20393286.57
    E:F  EMPTY (no value, no formula)
[30] A="Exit" | I="Calc"
    C:D  =sum(C31:C32)   <- as written in C30  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: C=7864603.596, D=8035736.521
    G  =sum(C30:F30)   <- as written in G30  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=15900340.12
    H  =G30/$G$34   <- as written in H30  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.2456660974
    E:F  EMPTY (no value, no formula)
[31] B="Current footprint" | I="Calc"
    C:D  =C10   <- as written in C31  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=2684592.596, D=3173339.521
    G  =sum(C31:F31)   <- as written in G31  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=5857932.117
    E:F  EMPTY (no value, no formula)
[32] B="Expansion" | I="Calc"
    C:D  =C11   <- as written in C32  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=5180011, D=4862397
    G  =sum(C32:F32)   <- as written in G32  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=10042408
    E:F  EMPTY (no value, no formula)
[33] A="Scoping" | I="Calc"
    F  =F12-(F12/($G$13-$C$21))*$C$18   <- as written in F33  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: F=775361.6687
    G  =sum(C33:F33)   <- as written in G33  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: G=775361.6687
    H  =G33/$G$34   <- as written in H33  (pattern 3 of 3 in this row)  fmt 0%
        values: H=0.01197962269
[34] A="Total" | I="Calc"
    G  =sum(G26:G27,G30,G33)   <- as written in G34  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: G=64723379.76
    H  =sum(H26:H33)   <- as written in H34  (pattern 2 of 2 in this row)  fmt 0%
        values: H=1
[36] A="Total (by country)" | I="Calc"
    C:F  =sum(C26,C27,C30,C33)   <- as written in C36  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=27593591.96, D=28324134.9, E=8030291.233, F=775361.6687
    G  =sum(C36:F36)   <- as written in G36  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=64723379.76
[37] A="% of total (by country)" | I="Calc"
    C:F  =C36/sum($C$36:$F$36)   <- as written in C37  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.4263311351, D=0.4376182919, E=0.1240709503, F=0.01197962269
    G  =sum(C37:F37)   <- as written in G37  (pattern 2 of 2 in this row)  fmt 0%
        values: G=1
[39] A="Extension of DSW's current footprint in Kenya, Malawi, and Uganda" | I="Calc"
    C  =sum(G28,G31)   <- as written in C39  fmt "$"#,##0
        values: C=24874336.64
[40] A="Expansion of DSW's footprint in Malawi and Uganda" | I="Calc"
    C  =sum(G26,G29,G32)   <- as written in C40  fmt "$"#,##0
        values: C=39073681.45
[42] A="DSW budget - fine grained [redacted]"
[43] A="[redacted]"
[44] B:C="[redacted]"
[45] B:C="[redacted]"
[46] B:C="[redacted]"
[47] B:C="[redacted]"
[48] B:C="[redacted]"
[49] A="[redacted]"
[50] B:C="[redacted]"
[51] B:C="[redacted]"
[52] B:C="[redacted]"
[53] B:C="[redacted]"
[54] B:C="[redacted]"
[55] B:C="[redacted]"
[56] A="[redacted]"
[57] B:C="[redacted]"
[58] B:C="[redacted]"
[59] B:C="[redacted]"
[60] B:C="[redacted]"
[61] B:C="[redacted]"
[62] A="[redacted]"
[63] B:C="[redacted]"
[64] B:C="[redacted]"
[65] B:C="[redacted]"
[66] B:C="[redacted]"
[67] B:C="[redacted]"
[68] B:C="[redacted]"
[70] A="Disbursement schedule [redacted]"
[71] A="[redacted]"
[73] A="[redacted]"
[74] B:C="[redacted]"
[75] B:C="[redacted]"
[76] B:C="[redacted]"
[77] B:C="[redacted]"
[78] B:C="[redacted]"
[79] B:C="[redacted]"
[80] A="[redacted]"
[81] A="[redacted]"
[82] A="[redacted]"
```
