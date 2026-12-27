# Internal validity adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Mortality internal validity adjustment" | D="Morbidity internal validity adjustment"
[3] A="Adjustment for bundled interventions in Kremer et al." [note] | D="Internal validity adjustment for morbidity" [note]
    B  =B42   <- as written in B3  fmt #,##0.00
        values: B=0.7509372997
    E  entered values: E=0.9
[4] A="Adjustment for smaller Mills-Reincke effect in over-5s" [note]
    B  =B27   <- as written in B4  fmt 0.00
        values: B=0.7037310606
[6] A="Internal validity adjustment for under-5 mortality"
    B  =B3   <- as written in B6  fmt 0.00
        values: B=0.7509372997
[7] A="Internal validity adjustment for over-5 mortality"
    B  =B3*B4   <- as written in B7  fmt 0.00
        values: B=0.5284579023
[10] A="Plausibility limit" [note]
[11] A="Maximum plausible under-5 mortality effect size, vouchers"
    B  =importrange("https://docs.google.com/spreadsheets/d/16BHcu3CdiPj_FhC4fsyfcLU7MCmIN7PEZocCXc4Ih0Y/edit#gid=1824708218","Vouchers low SDI!F15")   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.0%
        values: B=0.084019675
[18] A="Mills-Reincke adjustment"
[19] A="Percent of all-cause mortality caused by enteric infections, Kenya 2019"
    B  entered values: B=0.1735  fmt 0.00%
[20] A="Reduction in diarrhea morbidity caused by in-line chlorination in Kenya"
    B  entered values: B=0.31  fmt 0.00%
[21] A="Reduction in all-cause mortality implied by enteric infection mortality data, ILC Kenya"
    B  =B19*B20   <- as written in B21  fmt 0.0%
        values: B=0.053785
[22] A="Reduction in all-cause mortality implied by our CEA, ILC Kenya"
    B  entered values: B=0.132  fmt 0.00%
[23] A="Percent of all-cause mortality reduction not directly attributable to enteric mortality reduction"
    B  =1-B21/B22   <- as written in B23  fmt 0%
        values: B=0.5925378788
[24] A="All-cause mortality reduction is X fold greater than expected"
    B  =B22/B21   <- as written in B24  fmt #,##0.00
        values: B=2.454215859
[25] A="Estimated non-enteric deaths averted per enteric death averted, for illustration only"
    B  =B24-1   <- as written in B25  fmt #,##0.00
        values: B=1.454215859
[26] A="Impact of Mills-Reincke effect in over-5s relative to under-5s" [note]
    B  entered values: B=0.5
[27] A="Adjustment for smaller Mills-Reincke effect in over-5s"
    B  =1-B23*B26   <- as written in B27  fmt 0.00
        values: B=0.7037310606
[31] A="Bundled intervention adjustment"
[33] A="Trial" | B="Water treatment" | C="Additional interventions?" [note] | D="Type" | E="Proportion of intervention groups with relevant bundled treatments" [note] | F="Contribution of additional intervention to effect size in groups that include it" [note] | G="Overall contribution of additional mechanism to effect size" | H="Original mortality RR" | I="Adjusted mortality RR" [note] | J="Study weight"
[34] A="Reller 2003" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F  entered values: E=0.5, F=0.2  fmt 0.00
    G  =E34*F34   <- as written in G34  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.1
    H  ='Mortality effect size'!K5   <- as written in H34  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.3795669824
    I  =1-((1-H34)*(1-G34))   <- as written in I34  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.4416102842
    J  ='Mortality effect size'!Q5   <- as written in J34  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.02053813472
[35] A="Boisson 2013" | B="Chlorination" | C="no"
    G  =E35*F35   <- as written in G35  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0
    H  ='Mortality effect size'!K6   <- as written in H35  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=1.96947578
    I  =1-((1-H35)*(1-G35))   <- as written in I35  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=1.96947578
    J  ='Mortality effect size'!Q6   <- as written in J35  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.0129467747
[36] A="Luby 2018" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F  entered values: E=1, F=0.2  fmt 0.00
    G  =E36*F36   <- as written in G36  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.2
    H  ='Mortality effect size'!K7   <- as written in H36  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.8669846577
    I  =1-((1-H36)*(1-G36))   <- as written in I36  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.8935877262
    J  ='Mortality effect size'!Q7   <- as written in J36  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.2860315298
[37] A="Null 2018" | B="Chlorination" | C="no"
    G  =E37*F37   <- as written in G37  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0
    H  ='Mortality effect size'!K8   <- as written in H37  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.8769900037
    I  =1-((1-H37)*(1-G37))   <- as written in I37  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.8769900037
    J  ='Mortality effect size'!Q8   <- as written in J37  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.4275814251
[38] A="Humphrey 2019" | B="Chlorination" | C="yes" | D="Handwashing, infant play space and education to prevent geophagia, education on hygienic prep of complementary food, education on safe disposal of feces" [note]
    E:F  entered values: E=1, F=0.67  fmt 0.00
    G  =E38*F38   <- as written in G38  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.67
    H  ='Mortality effect size'!K9   <- as written in H38  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.9445427136
    I  =1-((1-H38)*(1-G38))   <- as written in I38  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.9816990955
    J  ='Mortality effect size'!Q9   <- as written in J38  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.2529021356
[40] A="Pooled effect size estimate, adjusted for bundled treatments"
    B  =AVERAGE.WEIGHTED(I34:I38,J34:J38)   <- Google-only formula recovered from the export wrapper, as in B40; the stored result is all the export keeps  fmt 0.00
        values: B=0.9134209085
[41] A="Pooled effect size, original"
    B  ='Mortality effect size'!B12   <- as written in B41  fmt 0.00
        values: B=0.8847052989
[42] A="Adjustment for bundled treatments"
    B  =(1-B40)/(1-B41)   <- as written in B42  fmt 0.00
        values: B=0.7509372997
```
