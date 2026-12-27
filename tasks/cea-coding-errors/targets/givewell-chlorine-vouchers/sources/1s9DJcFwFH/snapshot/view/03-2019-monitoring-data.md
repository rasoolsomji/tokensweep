# 2019 Monitoring Data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] C="2019 Monitoring Data Monitoring data was collected from a random sample of water points and households every two months (for a total of six monitoring periods). We aim to select roughly 1.5% of dispenser targets each monitoring round. We select the sample of dispensers twice a year. First, we conduct sampling using the dispensers in the dipenser database at the start of the year for the first thre…" [note]
[3] D="Kenya" | F="Uganda" | H="Malawi"
[4] B="Variable" | D="N" | E="%" | F="N" | G="%" | H="N" | I="%"
[5] C="Total number of water points/dispensers surveyed in 2019 We aim to select 1.5% of dispensers every two months." [note] | E="n/a" | G="n/a" | I="n/a"
    D,F,H  entered values: D=1640, F=460, H=332  fmt #,##0
[6] C="Total number of households targeted for monitoring in 2019 This number reflects those households who consented to the survey" | E="n/a" | G="n/a" | I="n/a"
    D,F,H  entered values: D=10603, F=3712, H=2480  fmt #,##0
[7] C="Total number of targeted households who did not consent to the survey in 2019 If the household did not provide consent to be surveyed, they were replaced with the next household on the randomized list" | E="n/a" | G="n/a" | I="n/a"
    D,F,H  entered values: D=1, F=0, H=0  fmt #,##0
[9] C="Provided a glass of drinking water Households are asked for a glass of drinking water before they are asked about water treatment methods and test for chlorine. Therefore, this is a qualifying variable for water treatment methods."
[10] C="Yes"
    D,F,H  entered values: D=10256, F=3696, H=2329  fmt #,##0
    E,G  entered values: E=0.968, G=0.9956  fmt 0.00%
    I  =H10/$H$12   <- as written in I10  fmt 0.00%
        values: I=0.9391129032
[11] C="No"
    D,F,H  entered values: D=347, F=16, H=151  fmt #,##0
    E,G  entered values: E=0.032, G=0.0044  fmt 0.00%
    I  =H11/$H$12   <- as written in I11  fmt 0.00%
        values: I=0.06088709677
[12] C="Total"
    D:I  =sum(D10:D11)   <- as written in D12  fmt #,##0
        values: D=10603, E=1, F=3712, G=1, H=2480, I=1
[14] B="c410_watr_~" | C="Self reported water treatment If respondents provided a glass of drinking water, they were asked if the drinking water in the glass was treated with anything."
[15] B="c410_watr_~1" | C="Yes"
    D,F,H  entered values: D=6880, F=2378, H=1717  fmt #,##0
    E,G,I  entered values: E=0.6492, G=0.6398, I=0.6924  fmt 0.00%
[16] B="c410_watr_~0" | C="No"
    D,F,H  entered values: D=2872, F=1219, H=539  fmt #,##0
    E,G,I  entered values: E=0.2736, G=0.3292, I=0.2175  fmt 0.00%
[17] B="c410_wat~999" | C="Don’t know if they treated their water"
    D,F  entered values: D=504, F=99  fmt #,##0
    E,G,I  entered values: E=0.0448, G=0.0266, I=0.0293  fmt 0.00%
    H  entered values: H=73
[18] C="Didn't provide a glass of water"
    D,F  entered values: D=347, F=16  fmt #,##0
    E,G,I  entered values: E=0.0324, G=0.0044, I=0.0608  fmt 0.00%
    H  entered values: H=151
[19] C="Total"
    D:I  =sum(D15:D18)   <- as written in D19  fmt #,##0
        values: D=10603, E=1, F=3712, G=1, H=2480, I=1
[21] B="c411_watr_~" | C="Self reported types of water treatment If respondents self reported treating their water in the previous question (i.e., they state "yes"), then we collected what treatment method was used. Note: Respondents could provide multiple responses if they treated the drinking water in the glass provided with multiple treatment methods. Therefore, the total of responses for the type of water treatment can…"
[22] B="c411_watr_~1" | C="WaterGuard"
    D,F  entered values: D=75, F=32  fmt #,##0
    E,G,I  entered values: E=0.0071, G=0.0085, I=0.0043  fmt 0.00%
    H  entered values: H=11
[23] B="c411_watr_~2" | C="Aquatabs"
    D,F  entered values: D=17, F=3  fmt #,##0
    E,G,I  entered values: E=0.0016, G=0.0008, I=0  fmt 0.00%
    H  entered values: H=0
[24] B="c411_watr_~3" | C="PUR"
    D,F  entered values: D=5, F=0  fmt #,##0
    E,G,I  entered values: E=0.0005, G=0, I=0  fmt 0.00%
    H  entered values: H=0
[25] B="c411_watr_~4" | C="Filtered"
    D,F  entered values: D=247, F=3  fmt #,##0
    E,G,I  entered values: E=0.0216, G=0.0008, I=0.0004  fmt 0.00%
    H  entered values: H=1
[26] B="c411_watr_~5" | C="Boiled"
    D,F  entered values: D=162, F=103  fmt #,##0
    E,G,I  entered values: E=0.0149, G=0.0268, I=0.0019  fmt 0.00%
    H  entered values: H=5
[27] B="c411_watr~_6" | C="Solar Disinfection"
    D,F  entered values: D=19, F=2  fmt #,##0
    E,G,I  entered values: E=0.0018, G=0.0005, I=0.0018  fmt 0.00%
    H  entered values: H=4
[28] B="c411_watr_~7" | C="Chlorine Dispenser" [note]
    D,F  entered values: D=6429, F=2278  fmt #,##0
    E,G,I  entered values: E=0.6086, G=0.6137, I=0.6853  fmt 0.00%
    H  entered values: H=1699
[30] C="No treatment"
    D,F  entered values: D=2872, F=1219  fmt #,##0
    E,G,I  entered values: E=0.2736, G=0.3292, I=0.2175  fmt 0.00%
    H  entered values: H=539
[31] C="Don’t know if they treated their water"
    D,F  entered values: D=504, F=99  fmt #,##0
    E,G,I  entered values: E=0.0448, G=0.0266, I=0.0293  fmt 0.00%
    H  entered values: H=73
[32] C="Didn't provide a glass of water"
    D,F  entered values: D=347, F=16  fmt #,##0
    E,G,I  entered values: E=0.0324, G=0.0044, I=0.0608  fmt 0.00%
    H  entered values: H=151
[34] C="% of households who report using non-chlorine treatment methods If respondents self reported treating their water (see above), we collect what treatment method was used. If they treated their water but don't report using waterguard or the chlorine dispenser (see options above) for treatment at all, then we describe these methods as "non-chlorine treatment methods" below. If they treated their wate…"
[35] B="non_chlorine" | C="Non-chlorine treatment methods only (i.e., no WaterGuard /chlorine dispenser at all)"
    D,F,H  entered values: D=378, F=85, H=8  fmt #,##0
    E,G,I  entered values: E=0.0337, G=0.0221, I=0.00315  fmt 0.00%
[36] C="Non-chlorine treatment AND chlorine treatment methods"
    D,F,H  entered values: D=71, F=26, H=2  fmt #,##0
    E,G,I  entered values: E=0.0065, G=0.0067, I=0.00104  fmt 0.00%
[37] C="Chlorine treatment methods only"
    D,F,H  entered values: D=6431, F=2267, H=1707  fmt #,##0
    E,G,I  entered values: E=0.609, G=0.611, I=0.68817  fmt 0.00%
[38] C="No treatment"
    D,F,H  entered values: D=2872, F=1219, H=539  fmt #,##0
    E,G,I  entered values: E=0.2736, G=0.3292, I=0.21746  fmt 0.00%
[39] C="Don’t know if they treated their water"
    D,F,H  entered values: D=504, F=99, H=73  fmt #,##0
    E,G,I  entered values: E=0.0448, G=0.0266, I=0.02935  fmt 0.00%
[40] C="Didn't provide a glass of water"
    D,F,H  entered values: D=347, F=16, H=151  fmt #,##0
    E,G,I  entered values: E=0.0324, G=0.0044, I=0.06083  fmt 0.00%
[41] C="Total"
    D:I  =sum(D35:D40)   <- as written in D41  fmt #,##0
        values: D=10603, E=1, F=3712, G=1, H=2480, I=1
[43] C="% of households who treat their water with chlorine We only conducted TCR and FCR tests if the respondent provides a glass of drinking water, and we report the rates separately as they are two separate measures."
[44] C="Using all households surveyed for the denominator"
[45] B="TCR adoption" | C="TCR confirmed chlorine adoption"
    D,F,H  entered values: D=5141, F=2206, H=1600  fmt #,##0
    E,G,I  entered values: E=0.49, G=0.5951, I=0.6457  fmt 0%
[46] B="FCR adoption" | C="FCR confirmed chlorine adoption"
    D,F,H  entered values: D=4663, F=2088, H=1493  fmt #,##0
    E,G,I  entered values: E=0.45, G=0.5629, I=0.6032  fmt 0%
```
