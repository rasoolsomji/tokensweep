# Vaccination

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Baseline vaccination rates" [note]
[3] B="Niger" | C="Nigeria"
[4] A="Percentage of live births who received BCG vaccine, 2020" [note]
    B:C  entered values: B=0.94, C=0.75  fmt 0%
[5] A="Percentage of surviving infants who received the first dose of DTP-containing vaccine, 2020" [note]
    B:C  entered values: B=0.93, C=0.7  fmt 0%
[6] A="Percentage of surviving infants who received the third dose of DTP-containing vaccine, 2020" [note]
    B:C  entered values: B=0.81, C=0.56  fmt 0%
[7] A="Percentage of surviving infants who received the third dose of Hib-containing vaccine, 2020" [note]
    B:C  entered values: B=0.81, C=0.56  fmt 0%
[8] A="Percentage of surviving infants who received the first dose of measles-containing vaccine, 2020" [note]
    B:C  entered values: B=0.79, C=0.59  fmt 0%
[9] A="Percentage of children who received the 2nd dose of measles-containing vaccine, 2020" [note]
    B:C  entered values: B=0.6, C=0.36  fmt 0%
[10] A="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV), 2020" [note]
    B:C  entered values: B=0.81, C=0.52  fmt 0%
[11] A="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose), 2020" [note] | C="ND"
    B  entered values: B=0.83  fmt 0%
[12] A="Average of vaccination rates"
    B:C  =AVERAGE(B4:B11)   <- as written in B12  fmt 0%
        values: B=0.815, C=0.5771428571
[15] A="Benefits of moving vaccination earlier" [note]
[16] B="Niger" | C="Nigeria"
[17] A="Number of deaths of children <1 year from diarrheal diseases"
    B  =H44   <- as written in B17  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=9470.283088
    C  =H52   <- as written in C17  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=68817.34731
[18] A="Number of deaths of children <1 year from lower respiratory diseases"
    B  =H48   <- as written in B18  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=9460.140508
    C  =H56   <- as written in C18  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=89016.82477
[19] A="Number of deaths of individuals >1 year from diarrheal diseases"
    B  =sum(H45:H47)   <- as written in B19  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=19223.7896
    C  =sum(H53:H55)   <- as written in C19  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=112320.9673
[20] A="Number of deaths of individuals >1 year from lower resipratory diseases"
    B  =sum(H49:H51)   <- as written in B20  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=14181.50912
    C  =sum(H57:H59)   <- as written in C20  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=83961.56875
[21] A="Proportion of lifetime deaths from diarrhea and lower respiratory infections that occur at <1 year, as a proxy for the fraction of vaccine-preventable diseases that occur in children <1 year"
    B:C  =(B17+B18)/sum(B17:B20)   <- as written in B21  fmt 0%
        values: B=0.3617113276, C=0.4457122989
[22] A="Number of months vaccination is moved earlier on average" [note]
    B:C  entered values: B=4, C=4  fmt 0
[23] A="Fraction of total vaccine benefits that are attributed to these extra months"
    B:C  =B21/(12/B22)   <- as written in B23  fmt 0%
        values: B=0.1205704425, C=0.1485707663
[26] A="Double-counting adjustments"
[28] A="Double-counting adjustment for vaccination benefits" | B="Niger, Dakoro and Mirriah" | D="Nigeria, Kaita"
[29] A="Percentage of total deaths in children under 5 that causally require malnutrition" [note]
    B,D  entered values: B=0.309, D=0.309  fmt 0%
[30] A="% of deaths prevented by vaccination that would also be prevented by malnutrition treatment (starting assumption)" [note]
    B,D  =B29   <- as written in B30  fmt 0%
        values: B=0.309, D=0.309
[31] A="Adjustment for vaccine-preventable and malnutrition treatment-preventable deaths overlapping more commonly than by chance" [note]
    B,D  entered values: B=1.5, D=1.5  fmt 0%
[32] A="Adjustment for some vaccine-preventable deaths occurring prior to malnutrition treatment" [note]
    B,D  entered values: B=0.5, D=0.5  fmt 0%
[33] A="% of vaccine-preventable deaths that would also be prevented by malnutrition treatment, adjusted"
    B,D  =B30*B31*B32   <- as written in B33  fmt 0%
        values: B=0.23175, D=0.23175
[34] A="Double-counting adjustment for vaccination benefits in children who receive malnutrition treatment"
    B,D  =1-B33   <- as written in B34  fmt 0%
        values: B=0.76825, D=0.76825
[35] A="Total number of children 6-59 months in ALIMA health districts, 2023"
    B  =139068+126137   <- as written in B35  fmt #,##0
        values: B=265205
    D  entered values: D=57748  fmt #,##0
[36] A="Annual number of children who go from no treatment to receiving malnutrition treatment due to ALIMA's program"
    B  ='Main CEA'!B24+'Main CEA'!B25   <- as written in B36  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=23664.34367
    D  ='Main CEA'!C24+'Main CEA'!C25   <- as written in D36  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=39764.88732
[37] A="Fraction of total children in ALIMA health districts 6-59 months who go from no treatment to receiving malnutrition treatment due to ALIMA's program"
    B,D  =B36/B35   <- as written in B37  fmt 0%
        values: B=0.08923038281, D=0.6885933247
[38] A="Double-counting adjustment for vaccination benefits, all vaccinated children"
    B,D  =1-((1-B34)*B37)   <- as written in B38  fmt 0%
        values: B=0.9793208588, D=0.840418497
[41] A="IHME data" [note]
[43] A="measure" | B="location" | C="sex" | D="age" | E="cause" | F="metric" | G="year" | H="val" | I="upper" | J="lower"
[44] A="Deaths" | B="Niger" | C="Both" | D="<1 year" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=9470.283088, I=15489.63825, J=4782.090351
[45] A="Deaths" | B="Niger" | C="Both" | D="1-4 years" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=13505.04174, I=24272.47714, J=5812.136853
[46] A="Deaths" | B="Niger" | C="Both" | D="5-19 years" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=930.5580295, I=1796.19186, J=470.3876796
[47] A="Deaths" | B="Niger" | C="Both" | D="20+ years" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=4788.189828, I=8195.128634, J=2679.608615
[48] A="Deaths" | B="Niger" | C="Both" | D="<1 year" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=9460.140508, I=12928.68677, J=6706.236467
[49] A="Deaths" | B="Niger" | C="Both" | D="1-4 years" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=7929.418687, I=12501.48962, J=4654.33286
[50] A="Deaths" | B="Niger" | C="Both" | D="5-19 years" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=712.6254652, I=1101.278669, J=424.5741394
[51] A="Deaths" | B="Niger" | C="Both" | D="20+ years" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=5539.464963, I=7041.947953, J=4338.539662
[52] A="Deaths" | B="Nigeria" | C="Both" | D="<1 year" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=68817.34731, I=91661.43568, J=51653.79342
[53] A="Deaths" | B="Nigeria" | C="Both" | D="1-4 years" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=63737.59854, I=89270.80987, J=43361.41082
[54] A="Deaths" | B="Nigeria" | C="Both" | D="5-19 years" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=7884.249776, I=14313.66675, J=4118.404781
[55] A="Deaths" | B="Nigeria" | C="Both" | D="20+ years" | E="Diarrheal diseases" | F="Number"
    G:J  entered values: G=2019, H=40699.11903, I=74192.5828, J=21802.78772
[56] A="Deaths" | B="Nigeria" | C="Both" | D="<1 year" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=89016.82477, I=116220.8389, J=69182.3875
[57] A="Deaths" | B="Nigeria" | C="Both" | D="1-4 years" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=40427.13616, I=54091.82135, J=28458.14248
[58] A="Deaths" | B="Nigeria" | C="Both" | D="5-19 years" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=3119.469026, I=4482.939659, J=2300.390838
[59] A="Deaths" | B="Nigeria" | C="Both" | D="20+ years" | E="Lower respiratory infections" | F="Number"
    G:J  entered values: G=2019, H=40414.96356, I=50625.31336, J=32164.3993
[62] A="Survey data on the impact of the ALIMA program on card-confirmed vaccination rates in children 12-24 months Niger" [note]
[63] B="ALIMA-supported zone" [note] | C="Control zone" [note] | D="Difference"
[64] A="BCG"
    B:C  entered values: B=0.543, C=0.503  fmt 0.0%
    D  =B64-C64   <- as written in D64  fmt 0.0%
        values: D=0.04
[65] A="Polio 0"
    B:C  entered values: B=0.311, C=0.154  fmt 0.0%
    D  =B65-C65   <- as written in D65  fmt 0.0%
        values: D=0.157
[66] A="Polio 1"
    B:C  entered values: B=0.552, C=0.523  fmt 0.0%
    D  =B66-C66   <- as written in D66  fmt 0.0%
        values: D=0.029
[67] A="Polio 2"
    B:C  entered values: B=0.548, C=0.495  fmt 0.0%
    D  =B67-C67   <- as written in D67  fmt 0.0%
        values: D=0.053
[68] A="Polio 3"
    B:C  entered values: B=0.532, C=0.464  fmt 0.0%
    D  =B68-C68   <- as written in D68  fmt 0.0%
        values: D=0.068
[69] A="Rotavirus 1"
    B:C  entered values: B=0.492, C=0.491  fmt 0.0%
    D  =B69-C69   <- as written in D69  fmt 0.0%
        values: D=0.001
[70] A="Rotavirus 2"
    B:C  entered values: B=0.489, C=0.458  fmt 0.0%
    D  =B70-C70   <- as written in D70  fmt 0.0%
        values: D=0.031
[71] A="PCV 1"
    B:C  entered values: B=0.501, C=0.504  fmt 0.0%
    D  =B71-C71   <- as written in D71  fmt 0.0%
        values: D=-0.003
[72] A="PCV 2"
    B:C  entered values: B=0.489, C=0.465  fmt 0.0%
    D  =B72-C72   <- as written in D72  fmt 0.0%
        values: D=0.024
[73] A="PCV 3"
    B:C  entered values: B=0.476, C=0.431  fmt 0.0%
    D  =B73-C73   <- as written in D73  fmt 0.0%
        values: D=0.045
[74] A="PENTA 1"
    B:C  entered values: B=0.551, C=0.526  fmt 0.0%
    D  =B74-C74   <- as written in D74  fmt 0.0%
        values: D=0.025
[75] A="PENTA 2"
    B:C  entered values: B=0.541, C=0.504  fmt 0.0%
    D  =B75-C75   <- as written in D75  fmt 0.0%
        values: D=0.037
[76] A="PENTA 3"
    B:C  entered values: B=0.53, C=0.462  fmt 0.0%
    D  =B76-C76   <- as written in D76  fmt 0.0%
        values: D=0.068
[77] A="Measles"
    B:C  entered values: B=0.501, C=0.419  fmt 0.0%
    D  =B77-C77   <- as written in D77  fmt 0.0%
        values: D=0.082
[78] A="Yellow fever"
    B:C  entered values: B=0.494, C=0.415  fmt 0.0%
    D  =B78-C78   <- as written in D78  fmt 0.0%
        values: D=0.079
[79] A="Mean difference"
    D  =AVERAGE(D64:D78)   <- as written in D79  fmt 0.0%
        values: D=0.04906666667
```
