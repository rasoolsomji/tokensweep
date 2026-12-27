# Internal validity adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Mortality internal validity adjustment" | D="Morbidity internal validity adjustment"
[3] A="Adjustment for bundled interventions" [note] | D="Internal validity adjustment for morbidity" [note]
    B  =B41   <- as written in B3  fmt #,##0.00
        values: B=0.7957578162
    E  entered values: E=0.9
[4] A="Adjustment for smaller Mills-Reincke effect in over-5s" [note]
    B  =B26   <- as written in B4  fmt 0.00
        values: B=0.6335468189
[6] A="Internal validity adjustment for under-5 mortality"
    B  =B3   <- as written in B6  fmt 0.00
        values: B=0.7957578162
[7] A="Internal validity adjustment for over-5 mortality"
    B  =B3*B4   <- as written in B7  fmt 0.00
        values: B=0.504149833
[10] A="Plausibility limit" [note]
[11] A="Maximum plausible under-5 mortality effect size, ILC Kenya"
    B  entered values: B=0.109  fmt 0.0%
[12] A="Maximum plausible under-5 mortality effect size, DSW Kenya"
    B  entered values: B=0.056  fmt 0.0%
[13] A="Maximum plausible under-5 mortality effect size, DSW Uganda"
    B  entered values: B=0.084  fmt 0.0%
[14] A="Maximum plausible under-5 mortality effect size, DSW Malawi"
    B  entered values: B=0.109  fmt 0.0%
[17] A="Mills-Reincke adjustment"
[18] A="Percent of all-cause mortality caused by enteric infections, Kenya 2019"
    B  entered values: B=0.1735  fmt 0.00%
[19] A="Reduction in diarrhea morbidity caused by in-line chlorination in Kenya"
    B  ='ILC Kenya'!B33   <- as written in B19  fmt 0.0%
        values: B=0.1677994612
[20] A="Reduction in all-cause mortality implied by enteric infection mortality data, ILC Kenya"
    B  =B18*B19   <- as written in B20  fmt 0.0%
        values: B=0.02911320651
[21] A="Reduction in all-cause mortality implied by our CEA, ILC Kenya"
    B  ='ILC Kenya'!B10   <- as written in B21  fmt 0.0%
        values: B=0.109
[22] A="Percent of all-cause mortality reduction not directly attributable to enteric mortality reduction"
    B  =1-B20/B21   <- as written in B22  fmt 0%
        values: B=0.7329063623
[23] A="All-cause mortality reduction is X fold greater than expected"
    B  =B21/B20   <- as written in B23  fmt #,##0.00
        values: B=3.744005318
[24] A="Estimated non-enteric deaths averted per enteric death averted, for illustration only"
    B  =B23-1   <- as written in B24  fmt #,##0.00
        values: B=2.744005318
[25] A="Impact of Mills-Reincke effect in over-5s relative to under-5s" [note]
    B  entered values: B=0.5
[26] A="Adjustment for smaller Mills-Reincke effect in over-5s"
    B  =1-B22*B25   <- as written in B26  fmt 0.00
        values: B=0.6335468189
[30] A="Bundled intervention adjustment"
[32] A="Trial" | B="Water treatment" | C="Additional interventions?" [note] | D="Type" | E="Proportion of intervention groups with relevant bundled treatments" [note] | F="Contribution of additional intervention to effect size in groups that include it" [note] | G="Overall contribution of additional mechanism to effect size" | H="Original mortality RR" | I="Adjusted mortality RR" [note] | J="Study weight"
[33] A="Reller 2003" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F  entered values: E=0.5, F=0.2  fmt 0.00
    G  =E33*F33   <- as written in G33  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.1
    H  ='Mortality effect size'!K4   <- as written in H33  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.3795669824
    I  =1-((1-H33)*(1-G33))   <- as written in I33  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.4416102842
    J  ='Mortality effect size'!Q4   <- as written in J33  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.01955927109
[34] A="Boisson 2013" | B="Chlorination" | C="no"
    G  =E34*F34   <- as written in G34  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0
    H  ='Mortality effect size'!K5   <- as written in H34  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=1.96947578
    I  =1-((1-H34)*(1-G34))   <- as written in I34  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=1.96947578
    J  ='Mortality effect size'!Q5   <- as written in J34  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.01232972125
[35] A="Luby 2018" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F  entered values: E=1, F=0.2  fmt 0.00
    G  =E35*F35   <- as written in G35  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.2
    H  ='Mortality effect size'!K6   <- as written in H35  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.8669846577
    I  =1-((1-H35)*(1-G35))   <- as written in I35  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.8935877262
    J  ='Mortality effect size'!Q6   <- as written in J35  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.2723990425
[36] A="Null 2018" | B="Chlorination" | C="no"
    G  =E36*F36   <- as written in G36  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0
    H  ='Mortality effect size'!K7   <- as written in H36  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.8330369844
    I  =1-((1-H36)*(1-G36))   <- as written in I36  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.8330369844
    J  ='Mortality effect size'!Q7   <- as written in J36  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.4548633439
[37] A="Humphrey 2019" | B="Chlorination" | C="yes" | D="Handwashing, infant play space and education to prevent geophagia, education on hygienic prep of complementary food, education on safe disposal of feces" [note]
    E:F  entered values: E=1, F=0.67  fmt 0.00
    G  =E37*F37   <- as written in G37  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.67
    H  ='Mortality effect size'!K8   <- as written in H37  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.9445427136
    I  =1-((1-H37)*(1-G37))   <- as written in I37  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.9816990955
    J  ='Mortality effect size'!Q8   <- as written in J37  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.2408486213
[39] A="Pooled effect size estimate, adjusted for bundled treatments"
    B  =AVERAGE.WEIGHTED(I33:I37,J33:J37)   <- Google-only formula recovered from the export wrapper, as in B39; the stored result is all the export keeps  fmt 0.00
        values: B=0.8916919656
[40] A="Pooled effect size, original"
    B  ='Mortality effect size'!B11   <- as written in B40  fmt 0.00
        values: B=0.8638932195
[41] A="Adjustment for bundled treatments"
    B  =(1-B39)/(1-B40)   <- as written in B41  fmt 0.00
        values: B=0.7957578162
```
