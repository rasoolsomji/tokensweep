# Internal validity adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Internal validity adjustments and plausibility caps"
[3] A="Results"
[4] B="Mortality" | C="ILC Kenya" | D="ILC Uganda" | E="ILC Malawi" | F="DSW Kenya" | G="DSW Uganda" | H="DSW Malawi"
[5] B="Adjustment for bundled interventions in Kremer et al." [note]
    C:H  =$C24   <- as written in C5  fmt #,##0.00
        values: C=0.7509372997, D=0.7509372997, E=0.7509372997, F=0.7509372997, G=0.7509372997, H=0.7509372997
[6] B="Internal validity adjustment for under-5 mortality"
    C:E  =$C5   <- as written in C6  (pattern 1 of 4 in this row)  fmt 0.00
        values: C=0.7509372997, D=0.7509372997, E=0.7509372997
    F  =$F5   <- as written in F6  (pattern 2 of 4 in this row)  fmt 0.00
        values: F=0.7509372997
    G  =$G5   <- as written in G6  (pattern 3 of 4 in this row)  fmt 0.00
        values: G=0.7509372997
    H  =$H5   <- as written in H6  (pattern 4 of 4 in this row)  fmt 0.00
        values: H=0.7509372997
[7] B="Adjustment for smaller Mills-Reincke effect in over-5s" [note]
    F:H  =F35   <- as written in F7  fmt 0.00
        values: F=, G=, H=
[8] B="Internal validity adjustment for over-5 mortality"
    F:H  =F5*F7   <- as written in F8  fmt 0.00
        values: F=0, G=0, H=0
[10] B="Morbidity"
[11] B="Internal validity adjustment for morbidity" [note]
    C  entered values: C=0.9
[13] A="Inputs"
[14] B="Bundled intervention adjustment"
[15] B="Trial" | C="Water treatment" | D="Additional interventions?" [note] | E="Type" | F="Proportion of intervention groups with relevant bundled treatments" [note] | G="Contribution of additional intervention to effect size in groups that include it" [note] | H="Overall contribution of additional mechanism to effect size" | I="Original mortality RR" | J="Adjusted mortality RR" | K="Study weight"
[16] B="Reller 2003" | C="Chlorination" | D="yes" | E="Safe storage vessel" [note]
    F:G  entered values: F=0.5, G=0.2  fmt 0.00
    H  =F16*G16   <- as written in H16  (pattern 1 of 4 in this row)  fmt 0%
        values: H=0.1
    I  ='Mortality effect'!K5   <- as written in I16  (pattern 2 of 4 in this row)  fmt 0.00
        values: I=0.3795669824
    J  =1-((1-I16)*(1-H16))   <- as written in J16  (pattern 3 of 4 in this row)  fmt 0.00
        values: J=0.4416102842
    K  ='Mortality effect'!Q5   <- as written in K16  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.02053813472
[17] B="Boisson 2013" | C="Chlorination" | D="no"
    H  =F17*G17   <- as written in H17  (pattern 1 of 4 in this row)  fmt 0%
        values: H=0
    I  ='Mortality effect'!K6   <- as written in I17  (pattern 2 of 4 in this row)  fmt 0.00
        values: I=1.96947578
    J  =1-((1-I17)*(1-H17))   <- as written in J17  (pattern 3 of 4 in this row)  fmt 0.00
        values: J=1.96947578
    K  ='Mortality effect'!Q6   <- as written in K17  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.0129467747
[18] B="Luby 2018" | C="Chlorination" | D="yes" | E="Safe storage vessel" [note]
    F:G  entered values: F=1, G=0.2  fmt 0.00
    H  =F18*G18   <- as written in H18  (pattern 1 of 4 in this row)  fmt 0%
        values: H=0.2
    I  ='Mortality effect'!K7   <- as written in I18  (pattern 2 of 4 in this row)  fmt 0.00
        values: I=0.8669846577
    J  =1-((1-I18)*(1-H18))   <- as written in J18  (pattern 3 of 4 in this row)  fmt 0.00
        values: J=0.8935877262
    K  ='Mortality effect'!Q7   <- as written in K18  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.2860315298
[19] B="Null 2018" | C="Chlorination" | D="no"
    H  =F19*G19   <- as written in H19  (pattern 1 of 4 in this row)  fmt 0%
        values: H=0
    I  ='Mortality effect'!K8   <- as written in I19  (pattern 2 of 4 in this row)  fmt 0.00
        values: I=0.8769900037
    J  =1-((1-I19)*(1-H19))   <- as written in J19  (pattern 3 of 4 in this row)  fmt 0.00
        values: J=0.8769900037
    K  ='Mortality effect'!Q8   <- as written in K19  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.4275814251
[20] B="Humphrey 2019" | C="Chlorination" | D="yes" | E="Handwashing, infant play space and education to prevent geophagia, education on hygienic prep of complementary food, education on safe disposal of feces" [note]
    F:G  entered values: F=1, G=0.67  fmt 0.00
    H  =F20*G20   <- as written in H20  (pattern 1 of 4 in this row)  fmt 0%
        values: H=0.67
    I  ='Mortality effect'!K9   <- as written in I20  (pattern 2 of 4 in this row)  fmt 0.00
        values: I=0.9445427136
    J  =1-((1-I20)*(1-H20))   <- as written in J20  (pattern 3 of 4 in this row)  fmt 0.00
        values: J=0.9816990955
    K  ='Mortality effect'!Q9   <- as written in K20  (pattern 4 of 4 in this row)  fmt 0%
        values: K=0.2529021356
[22] B="Pooled effect size estimate, adjusted for bundled treatments"
    C  =AVERAGE.WEIGHTED(J16:J20,K16:K20)   <- Google-only formula recovered from the export wrapper, as in C22; the stored result is all the export keeps  fmt 0.00
        values: C=0.9134209085
[23] B="Pooled effect size, original"
    C  ='Mortality effect'!B12   <- as written in C23  fmt 0.00
        values: C=0.8847052989
[24] B="Adjustment for bundled treatments"
    C  =(1-C22)/(1-C23)   <- as written in C24  fmt 0.00
        values: C=0.7509372997
[26] B="Mills-Reincke adjustment" | C="Uduma Mali" | D="Uduma Burkina Faso" | E="Uduma Cote d'Ivoire"
[27] B="Percent of all-cause mortality caused by enteric infections in under-5s" [note]
    C:E  ='Over-5 mortality scaling'!B16   <- as written in C27  fmt 0.0%
        values: C=0.06671600944, D=0.1167914347, E=0.07429388203
[28] B="Reduction in diarrhea morbidity caused by chlorination"
    C:E  ='Uduma CEA'!G36   <- as written in C28  fmt 0.0%
        values: C=0.247891299, D=0.2845558218, E=0.2674791947
[29] B="Reduction in all-cause mortality implied by enteric infection mortality data"
    C:E  =C27*C28   <- as written in C29  fmt 0.0%
        values: C=0.01653831825, D=0.03323368268, E=0.01987206774
[30] B="Reduction under-5 in all-cause mortality implied by our CEA"
    C:E  ='Uduma CEA'!G12   <- as written in C30  fmt 0.0%
        values: C=0.08932578218, D=0.1149811267, E=0.08658006047
[31] B="Percent of all-cause mortality reduction not directly attributable to enteric mortality reduction"
    C:E  =1-C29/C30   <- as written in C31  fmt 0%
        values: C=0.8148539219, D=0.7109640197, E=0.7704775484
[32] B="All-cause mortality reduction is X fold greater than expected"
    C:E  =C30/C29   <- as written in C32  fmt #,##0.0
        values: C=5.401140603, D=3.459776873, E=4.356872249
[33] B="Estimated non-enteric deaths averted per enteric death averted, for illustration only"
    C:E  =C32-1   <- as written in C33  fmt #,##0.0
        values: C=4.401140603, D=2.459776873, E=3.356872249
[34] B="Impact of Mills-Reincke effect in over-5s relative to under-5s" [note]
    C:E  entered values: C=0.5, D=0.5, E=0.5
[35] B="Adjustment for smaller Mills-Reincke effect in over-5s"
    C:E  =1-C31*C34   <- as written in C35  fmt 0.00
        values: C=0.5925730391, D=0.6445179901, E=0.6147612258
[37] A="Plausibility limit"
[38] B="Under-five mortality"
[39] B="Maximum plausible under-5 mortality effect size, ILC Kenya" [note]
    C  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","ILC Kenya!F15")   <- Google-only formula recovered from the export wrapper, as in C39; the stored result is all the export keeps  fmt 0.0%
        values: C=#REF!
[40] B="Maximum plausible under-5 mortality effect size, ILC Uganda" [note]
    C  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","ILC Uganda!F15")   <- Google-only formula recovered from the export wrapper, as in C40; the stored result is all the export keeps  fmt 0.0%
        values: C=#REF!
[41] B="Maximum plausible under-5 mortality effect size, ILC Malawi" [note]
    C  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","ILC Malawi!F15")   <- Google-only formula recovered from the export wrapper, as in C41; the stored result is all the export keeps  fmt 0.0%
        values: C=#REF!
[42] B="Maximum plausible under-5 mortality effect size, DSW Kenya" [note]
    C  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","DSW Kenya!F15")   <- Google-only formula recovered from the export wrapper, as in C42; the stored result is all the export keeps  fmt 0.0%
        values: C=#REF!
[43] B="Maximum plausible under-5 mortality effect size, DSW Uganda" [note]
    C  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","DSW Uganda!F15")   <- Google-only formula recovered from the export wrapper, as in C43; the stored result is all the export keeps  fmt 0.0%
        values: C=#REF!
[44] B="Maximum plausible under-5 mortality effect size, DSW Malawi" [note]
    C  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","DSW Malawi!F15")   <- Google-only formula recovered from the export wrapper, as in C44; the stored result is all the export keeps  fmt 0.0%
        values: C=#REF!
```
