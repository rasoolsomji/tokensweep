# Pure Earth BOTEC (Simple)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D="Funded" | I="Unfunded"
[2] D="Overall" | E="Bihar" | F="Jharkhand, Uttar Pradesh, West Bengal, or Tamil Nadu, India" | G="Philippines" | I="Michoacán, Mexico" | J="Peru"
[4] B="Accounting cost ($ millions)"
    D  =sum(E4:G4)   <- as written in D4  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: D=3.625074
    E:J  ='Pure earth BOTEC (more detailed'!G6   <- as written in E4  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: E=1.299573, F=1.329073, G=0.996428, H=, I=0.836243, J=0.957206
[5] B="True estimated cost ($ millions)"
    D  =sum(E5:G5)   <- as written in D5  (pattern 1 of 2 in this row)  fmt "$"#,##0.0
        values: D=9.0141494
    E:J  ='Pure earth BOTEC (more detailed'!G24   <- as written in E5  (pattern 2 of 2 in this row)  fmt "$"#,##0.0
        values: E=3.231532702, F=3.304887731, G=2.477728967, H=, I=2.079411161, J=2.380199105
[7] B="Expected reduction in country average BLL (ug/dl)"
    E:G,I:J  ='Pure earth BOTEC (more detailed'!G42   <- as written in E7  fmt 0.0
        values: E=0.385, F=0.244, G=0.244, I=0.291375, J=0.226875
    H  EMPTY (no value, no formula)
[9] B="Child births per year"
    D  =sum(E9:G9)   <- as written in D9  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=7089964.123
    E:G,I:J  ='Pure earth BOTEC (more detailed'!G47   <- as written in E9  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=2727405.642, F=1742591.481, G=2619967, I=80217.50663, J=771959.4
    H  EMPTY (no value, no formula)
[10] B="Number of years benefits are counterfactually sustained for (assuming additional funding)"
    E:G,I:J  ='Pure earth BOTEC (more detailed'!G48   <- as written in E10  fmt #,##0
        values: E=7, F=7, G=7, I=7, J=7
    H  EMPTY (no value, no formula)
[11] B="Children in country cohorts"
    D  =sum(E11:G11)   <- as written in D11  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=49629748.86
    E:G,I:J  ='Pure earth BOTEC (more detailed'!G49   <- as written in E11  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=19091839.5, F=12198140.37, G=18339769, I=561522.5464, J=5403715.8
    H  EMPTY (no value, no formula)
[13] B="Value of reducing BLLs by 1 ug/dl for one person throughout childhood (in $ spent on GiveDirectly's cash transfer program)"
    E:G,I:J  ='Pure earth BOTEC (more detailed'!G72/('Pure earth BOTEC (more detailed'!G77/1000)   <- as written in E13  fmt "$"#,##0.0
        values: E=9.697699091, F=9.697699091, G=9.697699091, I=9.697699091, J=9.697699091
    H  EMPTY (no value, no formula)
[15] B="Expected value (in $ millions spent on cash transfers)"
    D  =sum(E15:H15)   <- as written in D15  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=143.5415413
    E:G,I:J  =E13*E7*E11/1000000   <- as written in E15  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=71.2815621, F=28.86371031, G=43.39626892, I=1.58667577, J=11.88906897
    H  EMPTY (no value, no formula)
[16] B="Cost-effectiveness (in multiples of cash transfers)"
    D:G,I:J  =D15/D5   <- as written in D16  fmt 0
        values: D=15.9240251, E=22.05812804, F=8.733643218, G=17.51453428, I=0.7630409029, J=4.994989263
    H  EMPTY (no value, no formula)
[17] B="Speculative adjustments"
    D:G  ='Pure earth BOTEC (more detailed'!$F$90   <- as written in D17  fmt 0%
        values: D=1.134, E=1.134, F=1.134, G=1.134
[18] B="Adjusted cost-effectiveness (multiples of cash)"
    D:G  =D16*D17   <- as written in D18  fmt 0
        values: D=18.05784447, E=25.01391719, F=9.903951409, G=19.86148187
```
