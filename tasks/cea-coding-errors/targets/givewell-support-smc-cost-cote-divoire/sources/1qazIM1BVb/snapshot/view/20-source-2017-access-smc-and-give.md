# Source 2017 ACCESS-SMC and Give

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="UNITAID - ACCESS-SMC" | E="GiveWell / Good Ventures" | H="Source:" | I="https://givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_GiveWell_SMC_cost_per_treatment_estimate_(2017).xlsx"
[2] A="Item" | B="Total expenditures" | E="Item" | F="Total expenditures"
[3] A="Burkina" | E="Burkina"
    B,F  entered values: B=4931409, F=909954.7  fmt #,##0
[4] A="Chad" | E="Chad"
    B,F  entered values: B=2630611, F=122277.03  fmt #,##0
[5] A="Nigeria" | E="Nigeria"
    B,F  entered values: B=4102772, F=665272.55  fmt #,##0
[6] A="Above-country" | E="Guinea Bissau"
    B,F  entered values: B=965412, F=339077  fmt #,##0
[7] A="MC Total" | E="Above-country"
    B  =SUM(B3:B6)   <- as written in B7  fmt #,##0
        values: B=12630204
    F  entered values: F=667007.89  fmt #,##0
[8] A="MC OH" | E="MC Total"
    B  entered values: B=1009803  fmt #,##0
    F  =SUM(F3:F7)   <- as written in F8  fmt #,##0
        values: F=2703589.17
[9] A="MC Grand Total" | E="MC OH"
    B  =B7+B8   <- as written in B9  fmt #,##0
        values: B=13640007
    F  entered values: F=270358.917  fmt #,##0
[10] A="Research / Evaluation" | E="MC Grand Total"
    B  entered values: B=2748814  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    F  =F8+F9   <- as written in F10  fmt #,##0
        values: F=2973948.087
[11] A="OH on Research" | E="Research / Evaluation"
    B,F  entered values: B=219910, F=628358.76  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[12] A="Research Total" | E="OH on Research"
    B  =SUM(B10:B11)   <- as written in B12  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=2968724
    F  entered values: F=62835.876  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[13] A="2017 Total" | E="Research Total"
    B  =B12+B9   <- as written in B13  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=16608731
    F  =SUM(F11:F12)   <- as written in F13  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=691194.636
[14] E="2017 Total"
    F  =F13+F10   <- as written in F14  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=3665142.723
[16] A="(w/o OH)" | E="(w/o OH)"
    B  =B13-B11-B8   <- as written in B16  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=15379018
    F  =F14-F12-F9   <- as written in F16  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=3331947.93
[17] A="(total OH)" | E="(total OH)"
    B  =B11+B8   <- as written in B17  (pattern 1 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: B=1229713
    F  =F12+F9   <- as written in F17  (pattern 2 of 2 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: F=333194.793
[20] A="Other costs (added by GiveWell)"
[21] C="Source"
[22] A="Additional overhead (as a rough percentage of other overhead costs)" | C="Arbitrary assumption; Malaria Consortium told us that not all core staff time that supported ACCESS-SMC was included in the above ACCESS-SMC cost estimates. Conversation with Malaria Consortium, November 7, 2016."
    B  =(B17+F17)*0.25   <- as written in B22  fmt "$"#,##0
        values: B=390726.9483
[23] A="Estimate of government contributions (as a percentage of total recurrent costs)" | C="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or of "start-up costs" vs. "recurrent costs" for 2017 as our understanding is that this data was not collected again in 2017. Our…"
    B  =('Source 2015 ACCESS-SMC costs'!I40+'Source 2016 ACCESS-SMC costs'!I42)/('Source 2015 ACCESS-SMC costs'!I38+'Source 2016 ACCESS-SMC costs'!I39)   <- as written in B23  fmt 0.0%
        values: B=0.1179251792
[24] A="Estimate of government contributions" | C="Calculation"
    B  =(B7+F8)/(1-B23)-(B7+F8)   <- as written in B24  fmt "$"#,##0
        values: B=2049985.177
[26] A="Total cost, including additional overhead and government contributions"
    B  =B13+F14+B22+B24   <- as written in B26  fmt "$"#,##0
        values: B=22714585.85
[28] A="Combination of costs reported by Malaria Consortium and other costs (added by GiveWell)"
[30] B="Burkina Faso" | C="Chad" | D="Nigeria" | E="Guinea-Bissau"
[31] A="In-country costs covered by Malaria Consortium"
    B  =(B3+F3)   <- as written in B31  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=5841363.7
    C  =B4+F4   <- as written in C31  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=2752888.03
    D  =B5+F5   <- as written in D31  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=4768044.55
    E  =F6   <- as written in E31  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=339077
[32] A="Above-country costs allocation (weighted by in-country costs)"
    B:E  =($B$6+$F$7)*(B31/sum($B$31:$E$31))   <- as written in B32  fmt "$"#,##0
        values: B=695956.3902, C=327986.7706, D=568078.1481, E=40398.58106
[33] A="Research costs allocation, including research overheads (weighted by in-country costs)"
    B:E  =($B$12+$F$13)*(B31/sum($B$31:$E$31))   <- as written in B33  fmt "$"#,##0
        values: B=1560348.399, C=735353.0188, D=1273642.776, E=90574.44141
[34] A="Overhead costs allocation for ACCESS-SMC and for GiveWell supported projects and additional overhead costs added by GiveWell (weighted by in-country costs)"
    B:E  =($B$8+$F$9+$B$22)*(B31/sum($B$31:$E$31))   <- as written in B34  fmt "$"#,##0
        values: B=712357.0291, C=335715.9799, D=581465.2579, E=41350.59838
[35] A="Total costs attributed to Malaria Consortium"
    B:E  =sum(B31:B34)   <- as written in B35  fmt "$"#,##0
        values: B=8810025.519, C=4151943.799, D=7191230.732, E=511400.6208
[36] A="Total government contributions (weighted by in-country costs)"
    B:E  =$B$24*(B31/sum($B$31:$E$31))   <- as written in B36  fmt "$"#,##0
        values: B=873978.7431, C=411884.2352, D=713389.8516, E=50732.34702
[37] A="Total costs"
    B:E  =sum(B35:B36)   <- as written in B37  fmt "$"#,##0
        values: B=9684004.262, C=4563828.035, D=7904620.584, E=562132.9679
```
