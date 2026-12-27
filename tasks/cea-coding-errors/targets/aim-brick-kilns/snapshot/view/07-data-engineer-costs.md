# Data Engineer costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Cost Adjustments" | H="Portion of per kiln cost that's engineers"
    I  ='CEA-Health'!B20   <- as written in I2  fmt 0%
        values: I=0.3
[3] A="country" | C="Median engineer salary (monthly)" | D="Multiplication factor" | E="Cost estimate (naive)" | F="cost estimate - adjust only engineer portion" | G="Adjust only engineer, adjust for AIM discount"
[4] A="Bangladesh" | B="South Asia" | I="https://www.payscale.com/research/BD/Job=Mechanical_Engineer/Salary"
    C  entered values: C=183
    D  =C4/C4   <- as written in D4  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: D=1
    E  entered values: E=486  fmt [$$]#,##0.00
    F  =(486*$I$2)*D4+486*(1-$I$2)   <- as written in F4  (pattern 2 of 3 in this row)  fmt [$$]#,##0.00
        values: F=486
    G  =F4*(1-'CEA-Health'!$B$27)   <- as written in G4  (pattern 3 of 3 in this row)  fmt [$$]#,##0.00
        values: G=388.8
[5] A="India" | B="South Asia" | I="https://www.payscale.com/research/IN/Job=Mechanical_Engineer/Salary"
    C  entered values: C=468
    D  =C5/$C$4   <- as written in D5  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =$E$4*D5   <- as written in E5  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D5+486*(1-$I$2)   <- as written in F5  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F5*(1-'CEA-Health'!$B$27)   <- as written in G5  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[6] A="Nepal" | B="South Asia" | I="https://www.payscale.com/research/NP/Job=Mechanical_Engineer/Salary"
    C  entered values: C=291.95  fmt 0
    D  =C6/$C$4   <- as written in D6  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=1.595355191
    E  =$E$4*D6   <- as written in E6  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=775.342623
    F  =(486*$I$2)*D6+486*(1-$I$2)   <- as written in F6  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=572.8027869
    G  =F6*(1-'CEA-Health'!$B$27)   <- as written in G6  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=458.2422295
[7] A="Pakistan" | B="South Asia" | I="https://www.payscale.com/research/PK/Job=Mechanical_Engineer/Salary"
    C  entered values: C=150
    D  =C7/$C$4   <- as written in D7  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =$E$4*D7   <- as written in E7  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D7+486*(1-$I$2)   <- as written in F7  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F7*(1-'CEA-Health'!$B$27)   <- as written in G7  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[8] A="IND-Uttar Pradesh" | B="South Asia"
    D  =D5   <- as written in D8  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D8   <- as written in E8  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D8+486*(1-$I$2)   <- as written in F8  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F8*(1-'CEA-Health'!$B$27)   <- as written in G8  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[9] A="IND-Bihar" | B="South Asia"
    D  =D5   <- as written in D9  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D9   <- as written in E9  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D9+486*(1-$I$2)   <- as written in F9  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F9*(1-'CEA-Health'!$B$27)   <- as written in G9  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[10] A="IND-Haryana" | B="South Asia" | J="Note: I’m not entirely sure about these figures. I went to AIM's costing spreadsheet, which pulls in ILO figures, and got the stats for professionals. India: 422, Pakistan 274, Bangladesh 200, Nepal 246. Those data also indicate that India is quite a bit more expensive than the other countries, but differs on Pakistan vs Bangladesh. There is also the question whether I should try to get state/prov…"
    D  =D5   <- as written in D10  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D10   <- as written in E10  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D10+486*(1-$I$2)   <- as written in F10  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F10*(1-'CEA-Health'!$B$27)   <- as written in G10  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[11] A="IND-Punjab" | B="South Asia"
    D  =D5   <- as written in D11  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D11   <- as written in E11  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D11+486*(1-$I$2)   <- as written in F11  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F11*(1-'CEA-Health'!$B$27)   <- as written in G11  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[12] A="IND-West Bengal" | B="South Asia"
    D  =D5   <- as written in D12  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D12   <- as written in E12  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D12+486*(1-$I$2)   <- as written in F12  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F12*(1-'CEA-Health'!$B$27)   <- as written in G12  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[13] A="IND-Jharkhand" | B="South Asia"
    D  =D5   <- as written in D13  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D13   <- as written in E13  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D13+486*(1-$I$2)   <- as written in F13  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F13*(1-'CEA-Health'!$B$27)   <- as written in G13  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[14] A="IND-Uttarakhand" | B="South Asia"
    D  =D5   <- as written in D14  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D14   <- as written in E14  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D14+486*(1-$I$2)   <- as written in F14  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F14*(1-'CEA-Health'!$B$27)   <- as written in G14  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[15] A="IND-Madhya Pradesh" | B="South Asia"
    D  =D5   <- as written in D15  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D15   <- as written in E15  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D15+486*(1-$I$2)   <- as written in F15  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F15*(1-'CEA-Health'!$B$27)   <- as written in G15  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[16] A="IND-Himachal Pradesh" | B="South Asia"
    D  =D5   <- as written in D16  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=2.557377049
    E  =486*D16   <- as written in E16  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=1242.885246
    F  =(486*$I$2)*D16+486*(1-$I$2)   <- as written in F16  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=713.0655738
    G  =F16*(1-'CEA-Health'!$B$27)   <- as written in G16  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=570.452459
[17] A="PAK-Azad Kashmir" | B="South Asia"
    D  =D7   <- as written in D17  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D17   <- as written in E17  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D17+486*(1-$I$2)   <- as written in F17  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F17*(1-'CEA-Health'!$B$27)   <- as written in G17  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[18] A="PAK-Islamabad" | B="South Asia"
    D  =D7   <- as written in D18  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D18   <- as written in E18  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D18+486*(1-$I$2)   <- as written in F18  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F18*(1-'CEA-Health'!$B$27)   <- as written in G18  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[19] A="PAK-Balochistan" | B="South Asia"
    D  =D7   <- as written in D19  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D19   <- as written in E19  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D19+486*(1-$I$2)   <- as written in F19  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F19*(1-'CEA-Health'!$B$27)   <- as written in G19  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[20] A="PAK-Khyber-Pakhtunkhwa" | B="South Asia"
    D  =D7   <- as written in D20  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D20   <- as written in E20  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D20+486*(1-$I$2)   <- as written in F20  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F20*(1-'CEA-Health'!$B$27)   <- as written in G20  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[21] A="PAK-Islamabad" | B="South Asia"
    D  =D7   <- as written in D21  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D21   <- as written in E21  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D21+486*(1-$I$2)   <- as written in F21  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F21*(1-'CEA-Health'!$B$27)   <- as written in G21  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[22] A="PAK-Punjab" | B="South Asia"
    D  =D7   <- as written in D22  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D22   <- as written in E22  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D22+486*(1-$I$2)   <- as written in F22  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F22*(1-'CEA-Health'!$B$27)   <- as written in G22  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
[23] A="PAK-Sindh" | B="South Asia"
    D  =D7   <- as written in D23  (pattern 1 of 4 in this row)  fmt #,##0.00
        values: D=0.8196721311
    E  =486*D23   <- as written in E23  (pattern 2 of 4 in this row)  fmt [$$]#,##0.00
        values: E=398.3606557
    F  =(486*$I$2)*D23+486*(1-$I$2)   <- as written in F23  (pattern 3 of 4 in this row)  fmt [$$]#,##0.00
        values: F=459.7081967
    G  =F23*(1-'CEA-Health'!$B$27)   <- as written in G23  (pattern 4 of 4 in this row)  fmt [$$]#,##0.00
        values: G=367.7665574
```
