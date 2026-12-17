# Estimated adjustment and VAD ra

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="States currently in GiveWell's model" | K="Potential Expansion States"
[2] D="National" | E="Adamawa" | F="Akwa Ibom" | G="Benue" | H="Ekiti" | I="Nasarawa" | J="Taraba" | K="Anambra" | L="Ebonyi" | M="Imo" | N="Kogi" | O="Ogun" | P="Osun" | Q="Edo" | R="Delta" | S="Rivers"
[3] D="-" | E="North East" | F="South South" | G="North Central" | H="South West" | I="North Central" | J="North East" | K:M="South East" | N="North Central" | O:P="South West" | Q:S="South South"
[4] A="Most Recent National Survey of Vitamin A Deficiency"
[5] C="Maziya-Dixon et al. 2006 - national prevalence of VAD in children under 5 (serum retinol <0.7 μmol/L), 2001 survey" [note] | E:S="-"
    D  entered values: D=0.295  fmt 0.0%
[6] C="Maziya-Dixon et al. 2006 - national prevalence of severe VAD in children under 5 (serum retinol <0.35 μmol/L), 2001 survey" [note] | E:S="-"
    D  entered values: D=0.047  fmt 0.0%
[7] A="Improving Circumstances Adjustment"
[8] B="Implied adjustments for each proxy"
[9] C="Changes in low height-for-age (stunting)" | E:S="-"
    D  ='Nutrition and poverty data'!D16   <- as written in D9  fmt 0%
        values: D=-0.03916449086
[10] C="Changes in low weight-for-height (wasting/acute malnutrition)" | E:S="-"
    D  ='Nutrition and poverty data'!D17   <- as written in D10  fmt 0%
        values: D=-0.2608695652
[11] C="Changes in poverty rates/wealth" | E:S="-"
    D  ='Nutrition and poverty data'!D45   <- as written in D11  fmt 0%
        values: D=-0.3005366726
[12] B="Weight placed on each method"
[13] C="Changes in low height-for-age (stunting)" | E:S="-"
    D  =1/3   <- as written in D13  fmt 0%
        values: D=0.3333333333
[14] C="Changes in low weight-for-height (wasting/acute malnutrition)" | E:S="-"
    D  =1/3   <- as written in D14  fmt 0%
        values: D=0.3333333333
[15] C="Changes in poverty rates/wealth" | E:S="-"
    D  =1/3   <- as written in D15  fmt 0%
        values: D=0.3333333333
[16] B="Overall adjustment"
[17] C="Weighted average improving circumstances adjustment" | E:S="-"
    D  =sumproduct(D9:D11,D13:D15)   <- as written in D17  fmt 0.0%
        values: D=-0.2001902429
[18] A="Additional Time Trend Adjustments"
[19] B="Improving circumstances over time"
[20] C="Approximate number of years between proxy comparison estimates" [note] | E:S="-"
    D  entered values: D=15
[21] C="Years since national VAD survey as of 2022" [note] | E:S="-"
    D  entered values: D=21
[22] C="Additional years not accounted for in proxy comparison" | E:S="-"
    D  =D21-D20   <- as written in D22  fmt #,##0.0
        values: D=6
[23] C="Average annualized rate of improving circumstances" | E:S="-"
    D  =D17/D20   <- as written in D23  fmt 0.00%
        values: D=-0.01334601619
[24] C="Estimated additional time trend adjustment (percentage points)" | E:S="-"
    D  =D23*D22   <- as written in D24  fmt 0.00%
        values: D=-0.08007609716
[25] C="Final improving circumstances adjustment" | E:S="-"
    D  =D17+D24   <- as written in D25  fmt 0.0%
        values: D=-0.2802663401
[26] A="Estimate of Current National VAD rate"
[27] B="Estimated national vitamin A deficiency rate"
[28] C="Estimated national VAD rate for Nigeria, 2022" | E:S="-"
    D  =D5*(1+D25)   <- as written in D28  fmt 0.0%
        values: D=0.2123214297
[29] B="Sanity check"
[30] C="Is the GiveWell VAD estimate within the bounds of the proportion of children likely not to be consuming many vitamin-A rich foods?" | E:S="-"
    D  =ifs(D28>=(1-'Nutrition and poverty data'!D34),"No",D28<(1-'Nutrition and poverty data'!D34),"Yes")   <- as written in D30
        values: D=Yes
[31] A="Sub-national Variation: State-specific Adjustments"
[32] B="Implied adjustments for each proxy relative to national average"
[33] C="Variation in low height-for-age (stunting)" | D="-"
    E:S  =index('Nutrition and poverty data'!$E13:$S13,match(E$2,'Nutrition and poverty data'!$E$2:$S$2,false))   <- as written in E33  fmt 0%
        values: E=1.078804348, F=0.5326086957, G=0.5652173913, H=0.6005434783, I=0.8532608696, J=1.138586957, K=0.3804347826, L=0.6847826087, M=0.4782608696, N=0.5434782609, O=0.722826087, P=0.6440217391, Q=0.4347826087, R=0.6440217391, S=0.4565217391
[34] C="Variation in low weight-for-height (wasting/acute malnutrition)" | D="-"
    E:S  =index('Nutrition and poverty data'!$E14:$S14,match(E$2,'Nutrition and poverty data'!$E$2:$S$2,false))   <- as written in E34  fmt 0%
        values: E=0.6176470588, F=0.6176470588, G=1.176470588, H=0.4852941176, I=0.8235294118, J=0.7794117647, K=0.3382352941, L=0.6617647059, M=1.014705882, N=0.5735294118, O=0.8382352941, P=0.6617647059, Q=0.4852941176, R=0.2941176471, S=0.9411764706
[35] C="Variation in anemia rates" | D="-"
    E:S  =index('Nutrition and poverty data'!$E39:$S39,match(E$2,'Nutrition and poverty data'!$E$2:$S$2,false))   <- as written in E35  fmt 0%
        values: E=0.824742268, F=1.100147275, G=0.913107511, H=1.058910162, I=1, J=1.044182622, K=1.107511046, L=1.167893962, M=0.8718703976, N=0.9366715758, O=0.8762886598, P=0.8483063328, Q=0.970544919, R=1.027982327, S=1.162002946
[36] C="Variation in poverty rates/wealth" | D="-"
    E:S  =index('Nutrition and poverty data'!$E48:$S48,match(E$2,'Nutrition and poverty data'!$E$2:$S$2,false))   <- as written in E36  fmt 0%
        values: E=1.88101771, F=0.6689947618, G=0.8206535296, H=0.6994262908, I=1.429284111, J=2.188076827, K=0.3686704914, L=1.989523572, M=0.7198802694, N=0.7111499127, O=0.2324769269, P=0.2125218259, Q=0.2990770766, R=0.1501621352, S=0.5964080818
[37] B="Weight placed on each method"
[38] C="Variation in low height-for-age (stunting)" | E:S="-"
    D  entered values: D=0.25  fmt 0%
[39] C="Variation in low weight-for-height (wasting/acute malnutrition)" | E:S="-"
    D  entered values: D=0.25  fmt 0%
[40] C="Variation in anemia rates" | E:S="-"
    D  entered values: D=0.25  fmt 0%
[41] C="Variation in poverty rates/wealth" | E:S="-"
    D  entered values: D=0.25  fmt 0%
[42] B="Estimated state-level vitamin A deficiency rates"
[43] C="Weighted average state-specific adjustment for sub-national variation"
    E:S  =sumproduct($D$38:$D$41,E33:E36)   <- as written in E43  fmt 0%
        values: E=1.100552846, F=0.7298494479, G=0.868862255, H=0.7110435122, I=1.026518598, J=1.287564542, K=0.5487129034, L=1.125991212, M=0.7711793547, N=0.6912072903, O=0.6674567419, P=0.5916536509, Q=0.5474246805, R=0.5290709621, S=0.7890273093
[44] C="Final estimated state-level vitamin A deficiency rates"
    E:S  =$D$28*E43   <- as written in E44  fmt 0%
        values: E=0.2336709537, F=0.1549626782, G=0.1844780762, H=0.1509697751, I=0.2179518963, J=0.2733775445, K=0.1165035081, L=0.239072064, M=0.1637379031, N=0.1467581201, O=0.1417153697, P=0.125620749, Q=0.1162299908, R=0.1123331031, S=0.1675274064
```
