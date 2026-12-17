# Nutrition and poverty data

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="States currently in GiveWell's model" | K="Potential Expansion States"
[2] D="National" | E="Adamawa" | F="Akwa Ibom" | G="Benue" | H="Ekiti" | I="Nasarawa" | J="Taraba" | K="Anambra" | L="Ebonyi" | M="Imo" | N="Kogi" | O="Ogun" | P="Osun" | Q="Edo" | R="Delta" | S="Rivers"
[3] D="-" | E="North East" | F="South South" | G="North Central" | H="South West" | I="North Central" | J="North East" | K:M="South East" | N="North Central" | O:P="South West" | Q:S="South South"
[4] A="DHS summary data on anthropometrics"
[5] B="DHS timed closest to the most recent VAD survey" [note]
[6] C="Rates of stunting (height for age < 2 SD) in children under 5, 2003" [note] | E:S="-"
    D  entered values: D=0.383  fmt 0%
[7] C="Rates of wasting (weight for height < 2 SD) in children under 5, 2003" [note] | E:S="-"
    D  entered values: D=0.092  fmt 0%
[8] C="Rates of underweight (weight for age < 2 SD) in children under 5, 2003" [note] | E:S="-"
    D  entered values: D=0.287  fmt 0%
[9] B="Most recent DHS (as of 2022)"
[10] C="Rates of stunting (height for age < 2 SD) in children under 5, 2018" [note]
    D:S  entered values: D=0.368, E=0.397, F=0.196, G=0.208, H=0.221, I=0.314, J=0.419, K=0.14, L=0.252, M=0.176, N=0.2, O=0.266, P=0.237, Q=0.16, R=0.237, S=0.168  fmt 0%
[11] C="Rates of wasting (weight for height < 2 SD) in children under 5, 2018" [note]
    D:S  entered values: D=0.068, E=0.042, F=0.042, G=0.08, H=0.033, I=0.056, J=0.053, K=0.023, L=0.045, M=0.069, N=0.039, O=0.057, P=0.045, Q=0.033, R=0.02, S=0.064  fmt 0%
[12] C="Rates of underweight (weight for age < 2 SD) in children under 5, 2018" [note]
    D:S  entered values: D=0.218, E=0.191, F=0.089, G=0.126, H=0.111, I=0.205, J=0.219, K=0.065, L=0.158, M=0.109, N=0.102, O=0.163, P=0.144, Q=0.107, R=0.13, S=0.074  fmt 0%
[13] C="State-level stunting rate relative to national average" | D="-"
    E:S  =E10/$D10   <- as written in E13  fmt 0%
        values: E=1.078804348, F=0.5326086957, G=0.5652173913, H=0.6005434783, I=0.8532608696, J=1.138586957, K=0.3804347826, L=0.6847826087, M=0.4782608696, N=0.5434782609, O=0.722826087, P=0.6440217391, Q=0.4347826087, R=0.6440217391, S=0.4565217391
[14] C="State-level wasting rate relative to national average" | D="-"
    E:S  =E11/$D11   <- as written in E14  fmt 0%
        values: E=0.6176470588, F=0.6176470588, G=1.176470588, H=0.4852941176, I=0.8235294118, J=0.7794117647, K=0.3382352941, L=0.6617647059, M=1.014705882, N=0.5735294118, O=0.8382352941, P=0.6617647059, Q=0.4852941176, R=0.2941176471, S=0.9411764706
[15] B="Comparisons over time"
[16] C="Change in stunting in children under 5, 2003-2018" | E:S="-"
    D  =(D10-D6)/D6   <- as written in D16  fmt 0.0%
        values: D=-0.03916449086
[17] C="Change in wasting in children under 5, 2003-2018" | E:S="-"
    D  =(D11-D7)/D7   <- as written in D17  fmt 0.0%
        values: D=-0.2608695652
[18] A="DHS summary data on dietary intake"
[19] B="Nutrition measures among breastfeeding children"
[20] C="% of children ages 6-23 mos who consumed vitamin-A rich fruits and vegetables in past 24 hours, 2018" [note] | E:S="-"
    D  entered values: D=0.369  fmt 0%
[21] C="Number of children, 2018" [note] | E:S="-"
    D  entered values: D=6550  fmt #,##0
[22] C="% of children ages 6-23 mos who consumed vitamin-A rich fruits and vegetables in past 24 hours, 2008" [note] | E:S="-"
    D  entered values: D=0.416  fmt 0%
[23] C="Number of children, 2008" [note] | E:S="-"
    D  entered values: D=5639  fmt #,##0
[24] C="% of children under 3 who consumed vitamin-A rich fruits and vegetables in past 7 days, 2003" [note] | E:S="-"
    D  entered values: D=0.3  fmt 0%
[25] C="Number of children" [note] | E:S="-"
    D  entered values: D=1980  fmt #,##0
[26] B="Nutrition measures among non-breastfeeding children"
[27] C="% of children ages 6-23 mos who consumed vitamin-A rich fruits and vegetables in past 24 hours, 2018" [note] | E:S="-"
    D  entered values: D=0.57  fmt 0%
[28] C="Number of children, 2018" [note] | E:S="-"
    D  entered values: D=2417  fmt #,##0
[29] C="% of children ages 6-23 mos who consumed vitamin-A rich fruits and vegetables in past 24 hours, 2008" [note] | E:S="-"
    D  entered values: D=0.905  fmt 0%
[30] C="Number of children, 2008" [note] | E:S="-"
    D  entered values: D=1799  fmt #,##0
[31] C="% of children under 3 who consumed vitamin-A rich fruits and vegetables in past 7 days, 2003" [note] | E:S="-"
    D  entered values: D=0.703  fmt 0%
[32] C="Number of children" [note] | E:S="-"
    D  entered values: D=980
[33] B="Nutrition estimates for children overall"
[34] C="% of children ages 6-23 mos who consumed vitamin-A rich fruits and vegetables in past 24 hours, 2018" | E:S="-"
    D  =average.weighted({D20,D27},{D21,D28})   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  fmt 0%
        values: D=0.4231783205
[35] C="% of children ages 6-23 mos who consumed vitamin-A rich fruits and vegetables in past 24 hours, 2008" | E:S="-"
    D  =average.weighted({D22,D29},{D23,D30})   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  fmt 0%
        values: D=0.5342725195
[36] C="% of children under 3 who consumed vitamin-A rich fruits and vegetables in past 7 days, 2003" | E:S="-"
    D  =average.weighted({D24,D31},{D25,D32})   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  fmt 0%
        values: D=0.4334256757
[37] A="DHS summary data on anemia"
[38] C="Percentage of children aged 6-59 mos with any anemia, 2018" [note]
    D:S  entered values: D=0.679, E=0.56, F=0.747, G=0.62, H=0.719, I=0.679, J=0.709, K=0.752, L=0.793, M=0.592, N=0.636, O=0.595, P=0.576, Q=0.659, R=0.698, S=0.789  fmt 0%
[39] C="State-level anemia rate relative to national average" | D="-"
    E:S  =E38/$D38   <- as written in E39  fmt 0%
        values: E=0.824742268, F=1.100147275, G=0.913107511, H=1.058910162, I=1, J=1.044182622, K=1.107511046, L=1.167893962, M=0.8718703976, N=0.9366715758, O=0.8762886598, P=0.8483063328, Q=0.970544919, R=1.027982327, S=1.162002946
[40] A="Poverty headcount data"
[41] B="World Bank poverty headcount data"
[42] C="% of Nigerian population below international poverty line ($1.90/day), 2003" [note] | E:S="-"
    D  entered values: D=0.559  fmt 0%
[43] C="% of Nigerian population below international poverty line ($1.90/day), 2018" [note] | E:S="-"
    D  entered values: D=0.391  fmt 0%
[44] C="Percent decline in poverty rate since the most recent VAD survey" | E:S="-"
    D  =(D42-D43)/D42   <- as written in D44  fmt 0%
        values: D=0.3005366726
[45] C="Estimated change in VAD rate over time, wealth proxy" [note] | E:S="-"
    D  =-1*D44   <- as written in D45  fmt 0%
        values: D=-0.3005366726
[46] B="Poverty headcount data from national survey"
[47] C="% of population in poverty" [note]
    D:S  entered values: D=0.4009, E=0.7541, F=0.2682, G=0.329, H=0.2804, I=0.573, J=0.8772, K=0.1478, L=0.7976, M=0.2886, N=0.2851, O=0.0932, P=0.0852, Q=0.1199, R=0.0602, S=0.2391  fmt 0%
[48] C="State-level poverty relative to national average" | D="-"
    E:S  =E47/$D47   <- as written in E48  fmt 0%
        values: E=1.88101771, F=0.6689947618, G=0.8206535296, H=0.6994262908, I=1.429284111, J=2.188076827, K=0.3686704914, L=1.989523572, M=0.7198802694, N=0.7111499127, O=0.2324769269, P=0.2125218259, Q=0.2990770766, R=0.1501621352, S=0.5964080818
```
