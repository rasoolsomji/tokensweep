# 3 Country Scenario

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Three countries over 4 years"
[2] C="Fiscal year (July 1-June 30)" | G="Grant Period" | H="Estimated New Cases"
[3] A="New children enrolled" | G="FY 24-27 Total" | H="born/year (2027)"
    B:F  entered values: B=2023, C=2024, D=2025, E=2026, F=2027
[4] A="Philippines"
    B:H  entered values: B=800, C=1030, D=1350, E=1770, F=2000, G=6150, H=3190  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[5] A="Chad"
    B:H  entered values: B=75, C=323, D=431, E=592, F=670, G=2016, H=1077  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[6] A="Côte d'Ivoire"
    B:H  entered values: B=0, C=442, D=663, E=810, F=910, G=2825, H=1473  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[7] A="Total"
    B:G  entered values: B=875, C=1795, D=2444, E=3172, F=3580, G=10991  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
[9] A="Breakdown of infants vs. neglected cases"
[10] A="% Infants"
[11] A="Philippines"
    B:F  entered values: B=0.7, C=0.75, D=0.85, E=0.95, F=0.95  fmt 0%
[12] A="Chad"
    B:F  entered values: B=0.6, C=0.65, D=0.75, E=0.9, F=0.97  fmt 0%
[13] A="Côte d'Ivoire" | B="-"
    C:F  entered values: C=0.65, D=0.75, E=0.9, F=0.97  fmt 0%
[14] A="Total"
    B:F  =B23/B7   <- as written in B14  fmt 0%
        values: B=0.6914285714, C=0.7076601671, D=0.8052373159, E=0.9279003783, F=0.9588268156
[16] A="# Infants"
[17] A="Philippines"
    B  entered values: B=560  fmt 0
    C:G  entered values: C=773, D=1147.5, E=1681.5, F=1900, G=5502  fmt #,##0
[18] A="Year-on-year growth, Philippines"
    C:F  =C17/B17   <- as written in C18  fmt 0%
        values: C=1.380357143, D=1.484476067, E=1.465359477, F=1.129943503
[19] A="Chad"
    B:F  entered values: B=45, C=209.95, D=323.25, E=532.8, F=649.9  fmt 0
    G  entered values: G=1715.9  fmt #,##0
[20] A="Year-on-year growth, Chad"
    C:F  =C19/B19   <- as written in C20  fmt 0%
        values: C=4.665555556, D=1.539652298, E=1.648259861, F=1.219782282
[21] A="Côte d'Ivoire" | B="-"
    C:F  entered values: C=287.3, D=497.25, E=729, F=882.7  fmt 0
    G  entered values: G=2396.25  fmt #,##0
[22] A="Year-on-year growth, Cote d'Ivoire"
    D:F  =D21/C21   <- as written in D22  fmt 0%
        values: D=1.730769231, E=1.466063348, F=1.210836763
[23] A="Total"
    B  entered values: B=605  fmt 0
    C:G  entered values: C=1270.25, D=1968, E=2943.3, F=3432.6, G=9614.15  fmt #,##0
[25] A="# Neglected Cases"
[26] A="Philippines"
    B:F  entered values: B=240, C=257, D=202.5, E=88.5, F=100  fmt 0
    G  entered values: G=648  fmt #,##0;(#,##0)
[27] A="Chad"
    B:F  entered values: B=30, C=113.05, D=107.75, E=59.2, F=20.1  fmt 0
    G  entered values: G=300.1  fmt #,##0;(#,##0)
[28] A="Côte d'Ivoire" | B="-"
    C:F  entered values: C=154.7, D=165.75, E=81, F=27.3  fmt 0
    G  entered values: G=428.75  fmt #,##0;(#,##0)
[29] A="Total"
    B:F  entered values: B=270, C=524.75, D=476, E=228.7, F=147.4  fmt 0
    G  entered values: G=1376.85  fmt #,##0;(#,##0)
[31] A="Coverage rate (including infants only)"
[32] A="Philippines"
    B:F  entered values: B=0.1755485893, C=0.2421630094, D=0.3597178683, E=0.5271159875, F=0.5956112853  fmt 0%
[33] A="Chad"
    B:F  entered values: B=0.04178272981, C=0.1949396472, D=0.3001392758, E=0.4947075209, F=0.6034354689  fmt 0%
[34] A="Côte d'Ivoire" | B="-"
    C:F  entered values: C=0.1950441276, D=0.3375763747, E=0.4949083503, F=0.5992532247  fmt 0%
[36] A="Country Budget"
[37] A="Philippines"
    B:G  entered values: B=206700, C=245000, D=305000, E=382230, F=408000, G=1340230  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[38] A="Chad"
    B:G  entered values: B=26250, C=112830.4, D=145000, E=197830.4, F=212830.4, G=668491.2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[39] A="Côte d'Ivoire"
    B:G  entered values: B=0, C=140000, D=202000, E=245000, F=266000, G=853000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[40] A="Total"
    B:G  entered values: B=232950, C=497830.4, D=652000, E=825060.4, F=886830.4, G=2861721.2  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[42] A="Program Management Budget" | H="As % of Country Budget"
[43] A="Philippines"
    B:F  entered values: B=45913, C=48233, D=47152, E=48311, F=50694  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  entered values: G=194390  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H  entered values: H=0.1450422689  fmt 0%
[44] A="Chad"
    B:F  entered values: B=48205, C=50977, D=42309, E=42012, F=42819  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  entered values: G=178117  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H  entered values: H=0.2664462898  fmt 0%
[45] A="Côte d'Ivoire"
    B:F  entered values: B=0, C=41078, D=38304, E=39309, F=41242  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    G  entered values: G=159933  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H  entered values: H=0.1874947245  fmt 0%
[46] A="Total"
    B:G  entered values: B=94118, C=140288, D=127765, E=129632, F=134755, G=532440  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    H  entered values: H=0.1860558604  fmt 0%
[48] A="Incremental study costs"
    B:G  entered values: B=100000, C=25000, D=25000, E=25000, F=125000, G=300000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[49] A="Allocation for MF overhead (18%)"
    B:G  entered values: B=76872.24, C=119361.312, D=144857.7, E=176344.632, F=206385.372, G=646949.016  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[50] A="Grant Total"
    B:G  entered values: B=503940.24, C=782479.712, D=949622.7, E=1156037.032, F=1352970.772, G=4341110.216  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    H  =sum(G40,G46,G48:G49)   <- as written in H50  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: H=4341110.216
[51] A="Grant total without enhanced M&E"
    B:G  =B50-B48   <- as written in B51  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=403940.24, C=757479.712, D=924622.7, E=1131037.032, F=1227970.772, G=4041110.216
[53] A="COST PER CHILD ANALYSIS"
[54] G="Average over 4 years"
[55] A="Philippines"
[56] A="CPC - only in country costs"
    B:G  entered values: B=258.375, C=237.8640777, D=225.9259259, E=215.9491525, F=204, G=217.9235772  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[57] A="CPC - in country + PM/M&E"
    B:G  entered values: B=315.76625, C=284.692233, D=260.8533333, E=243.2435028, F=229.347, G=249.5317073  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[59] A="Chad"
[60] A="CPC - only in country costs"
    B:G  entered values: B=350, C=349.3201238, D=336.4269142, E=334.172973, F=312.9858824, G=329.9561698  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[61] A="CPC - in country + PM/M&E"
    B:G  entered values: B=992.7333333, C=507.1436533, D=434.5916473, E=405.1391892, F=375.955, G=417.871767  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[63] A="Côte d'Ivoire"
[64] A="CPC - only in country costs"
    B:G  entered values: B=0, C=316.7420814, D=304.6757164, E=302.4691358, F=292.3076923, G=301.9469027  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[65] A="CPC - in country + PM/M&E"
    B:G  entered values: B=0, C=409.678733, D=362.4494721, E=350.9987654, F=337.6285714, G=358.560354  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[67] A="Overall (3 countries)"
[68] A="CPC - only in country costs"
    B:G  entered values: B=266.2285714, C=277.3428412, D=266.7757774, E=260.107314, F=247.7179888, G=260.3695023  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[69] A="CPC - in country + PM/M&E"
    B:G  entered values: B=373.792, C=355.4977159, D=319.0527823, E=300.9749054, F=285.3590503, G=308.8127741  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[70] A="CPC fully loaded (grant only)"
    B:G  entered values: B=575.9317029, C=435.9218451, D=388.5526596, E=364.4505145, F=377.9247966, G=394.9695402  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[71] A="Cost per infant fully loaded"
    B:G  =B50/B23   <- as written in B71  fmt 0
        values: B=832.9590744, C=616.0044968, D=482.5318598, E=392.7690117, F=394.153345, G=451.5334394
```
