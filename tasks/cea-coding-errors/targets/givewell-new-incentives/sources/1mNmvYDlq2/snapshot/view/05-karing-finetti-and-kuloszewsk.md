# Karing, Finetti, and Kuloszewsk

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: https://files.givewell.org/files/DWDA%202009/Interventions/Immunization/Karing_Finetti_and_Kuloszewski_2024_Incentives.pdf"
[2] B="Karing, Finetti, and Kuloszewski 2024"
[3] B="Study Results" | C="Timely completion of vaccinations" | R="Timeliness"
[4] C="Visit" | D="Control" | E="Signaling Reward" | F="% decrease" | G="Double Reward" | H="% decrease" | I="Intiation Reward" | J="% decrease"
[5] B="BCG" | C="Visit 1"
    D  entered values: D=0.98  fmt 0.0
    E,G,I  entered values: E=-0.011, G=-0.026, I=-0.038  fmt 0.00
    F,H,J  =E5/$D5   <- as written in F5  fmt 0%
        values: F=-0.0112244898, H=-0.02653061224, J=-0.0387755102
[6] B="Penta1" | C="Visit 2"
    D  entered values: D=0.938  fmt 0.0
    E,G,I  entered values: E=-0.047, G=-0.072, I=-0.049  fmt 0.00
    F,H,J  =E6/$D6   <- as written in F6  fmt 0%
        values: F=-0.05010660981, H=-0.07675906183, J=-0.05223880597
[7] B="Penta2" | C="Visit 3"
    D  entered values: D=0.837  fmt 0.0
    E,G,I  entered values: E=-0.022, G=-0.094, I=-0.049  fmt 0.00
    F,H,J  =E7/$D7   <- as written in F7  fmt 0%
        values: F=-0.02628434886, H=-0.1123058542, J=-0.05854241338
[8] B="Penta3" | C="Visit 4"
    D  entered values: D=0.714  fmt 0.0
    E,G,I  entered values: E=-0.04, G=-0.121, I=-0.039  fmt 0.00
    F,H,J  =E8/$D8   <- as written in F8  fmt 0%
        values: F=-0.05602240896, H=-0.1694677871, J=-0.05462184874
[9] B="Measles1" | C="Visit 5"
    D  entered values: D=0.662  fmt 0.0
    E,G,I  entered values: E=-0.021, G=-0.192, I=-0.057  fmt 0.00
    F,H,J  =E9/$D9   <- as written in F9  fmt 0%
        values: F=-0.03172205438, H=-0.2900302115, J=-0.08610271903
[10] C="Weighted average:"
    D  =AVERAGE.WEIGHTED(D5:D9,$D$23:$D$27)   <- Google-only formula recovered from the export wrapper, as in D10; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=0.8787183216
    E:J  =AVERAGE.WEIGHTED(E5:E9,$D23:$D27)   <- Google-only formula recovered from the export wrapper, as in E10; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=-0.03059463833, F=-0.03490471549, G=-0.08252195832, H=-0.09922329075, I=-0.04714544634, J=-0.05445819997
[12] B="Study Results" | C="Overall completion of vaccinations"
[13] C="Visit" | D="Control" | E="Signaling Reward" | F="% change" | G="Double Reward" | H="% change" | I="Intiation Reward" | J="% change"
[14] B="BCG" | C="Visit 1"
    D:E,G,I  entered values: D=0.998, E=0.001, G=-0.001, I=-0.007  fmt 0.00
    F,H,J  =E14/$D14   <- as written in F14  fmt 0%
        values: F=0.001002004008, H=-0.001002004008, J=-0.007014028056
[15] B="Penta1" | C="Visit 2"
    D:E,G,I  entered values: D=0.98, E=0.013, G=-0.002, I=-0.007  fmt 0.00
    F,H,J  =E15/$D15   <- as written in F15  fmt 0%
        values: F=0.01326530612, H=-0.002040816327, J=-0.007142857143
[16] B="Penta2" | C="Visit 3"
    D:E,G,I  entered values: D=0.95, E=-0.003, G=-0.022, I=-0.009  fmt 0.00
    F,H,J  =E16/$D16   <- as written in F16  fmt 0%
        values: F=-0.003157894737, H=-0.02315789474, J=-0.009473684211
[17] B="Penta3" | C="Visit 4"
    D:E,G,I  entered values: D=0.905, E=0.02, G=-0.009, I=-0.027  fmt 0.00
    F,H,J  =E17/$D17   <- as written in F17  fmt 0%
        values: F=0.02209944751, H=-0.009944751381, J=-0.02983425414
[18] B="Measles1" | C="Visit 5"
    D:E,G,I  entered values: D=0.771, E=0.022, G=-0.086, I=-0.025  fmt 0.00
    F,H,J  =E18/$D18   <- as written in F18  fmt 0%
        values: F=0.02853437095, H=-0.1115434501, J=-0.03242542153
[19] C="Weighted average:"
    D,F,H,J  =AVERAGE.WEIGHTED(D14:D18,$D$23:$D$27)   <- Google-only formula recovered from the export wrapper, as in D19; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=0.9560773593, F=0.006715654997, H=-0.01586859738, J=-0.01071308371
    E,G,I  =AVERAGE.WEIGHTED(E14:E18,$D32:$D36)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.01629210136, G=-0.03763010781, I=-0.01924595362
[21] B="GiveWell Estimates" | C="Proportion of under-5 vaccine-preventable mortalities that oculd be prevented by:"
[22] C="Visit" | D="Nigeria Average"
[23] C="Visit 1"
    D  =SUM(D31)   <- as written in D23  fmt 0%
        values: D=0.1498531341
[24] C="Visit 2"
    D  =SUM(D32,D35,D38)   <- as written in D24  fmt 0%
        values: D=0.3669630444
[25] C="Visit 3"
    D  =SUM(D33,D36,D39)   <- as written in D25  fmt 0%
        values: D=0.3688269119
[26] C="Visit 4"
    D  =SUM(D34,D37)   <- as written in D26  fmt 0%
        values: D=0.06227913699
[27] C="Visit 5"
    D  =D40   <- as written in D27  fmt 0%
        values: D=0.05207777261
[29] B="GiveWell Estimates" | C="Proportion of vaccine-preventable mortalities among people under age 5 that could be prevented by:"
[30] C="Vaccine Dose" | D="Nigeria Average" [note]
[31] C="The BCG vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I20:AT20)   <- as written in D31  fmt 0%
        values: D=0.1498531341
[32] C="1st dose of the Penta vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I21:AT21)   <- as written in D32  fmt 0%
        values: D=0.07148884224
[33] C="2nd dose of the Penta vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I22:AT22)   <- as written in D33  fmt 0%
        values: D=0.1123396092
[34] C="3rd dose of the Penta vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I23:AT23)   <- as written in D34  fmt 0%
        values: D=0.0204253835
[35] C="1st dose of the PCV vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I24:AT24)   <- as written in D35  fmt 0%
        values: D=0.1464881372
[36] C="2nd dose of the PCV vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I25:AT25)   <- as written in D36  fmt 0%
        values: D=0.2301956442
[37] C="3rd dose of the PCV vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I26:AT26)   <- as written in D37  fmt 0%
        values: D=0.04185375349
[38] C="1st dose of the rotavirus vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I27:AT27)   <- as written in D38  fmt 0%
        values: D=0.1489860649
[39] C="2nd dose of the rotavirus vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I28:AT28)   <- as written in D39  fmt 0%
        values: D=0.02629165851
[40] C="1st dose of the measles vaccine"
    D  =AVERAGE('Aggregation across vaccines'!I29:AT29)   <- as written in D40  fmt 0%
        values: D=0.05207777261
```
