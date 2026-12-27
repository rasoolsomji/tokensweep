# Internal validity adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Mortality internal validity adjustment" | B="ILC Kenya" | C="ILC Uganda" | D="ILC Malawi" | E="DSW Kenya" | F="DSW Uganda" | G="DSW Malawi"
[3] A="Adjustment for bundled interventions in Kremer et al." [note]
    B:G  =$B48   <- as written in B3  fmt #,##0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997, E=0.7509372997, F=0.7509372997, G=0.7509372997
[4] A="Adjustment for smaller Mills-Reincke effect in over-5s" [note]
    B:G  =B33   <- as written in B4  fmt 0.00
        values: B=0.7043483151, C=0.5967070947, D=0.6269650495, E=0.7043483151, F=0.5967070947, G=0.6269650495
[5] A="Internal validity adjustment for under-5 mortality"
    B:G  =$B3   <- as written in B5  fmt 0.00
        values: B=0.7509372997, C=0.7509372997, D=0.7509372997, E=0.7509372997, F=0.7509372997, G=0.7509372997
[6] A="Internal validity adjustment for over-5 mortality"
    B:G  =B3*B4   <- as written in B6  fmt 0.00
        values: B=0.5289214218, C=0.4480896144, D=0.4708114412, E=0.5289214218, F=0.4480896144, G=0.4708114412
[9] A="Morbidity internal validity adjustment"
[10] A="Internal validity adjustment for morbidity" [note]
    B  entered values: B=0.9
[13] A="Plausibility limit" [note]
[14] A="Maximum plausible under-5 mortality effect size, vouchers low SDI countries" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","Vouchers low SDI!F15")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1063216718
[15] A="Maximum plausible under-5 mortality effect size, vouchers Kenya" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","Vouchers Kenya!F15")   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1137270745
[16] A="Maximum plausible under-5 mortality effect size, ILC Kenya" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","ILC Kenya!F15")   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1710493711
[17] A="Maximum plausible under-5 mortality effect size, ILC Uganda" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","ILC Uganda!F15")   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1733374154
[18] A="Maximum plausible under-5 mortality effect size, ILC Malawi" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","ILC Malawi!F15")   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1787344087
[19] A="Maximum plausible under-5 mortality effect size, DSW Kenya" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","DSW Kenya!F15")   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  fmt 0.0%
        values: B=0.08241950227
[20] A="Maximum plausible under-5 mortality effect size, DSW Uganda" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","DSW Uganda!F15")   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1392313238
[21] A="Maximum plausible under-5 mortality effect size, DSW Malawi" [note]
    B  =importrange("https://docs.google.com/spreadsheets/d/103Pxagw8lhEMvl_rVLcxCdS3mwJvYxvim_r1gqLqV6Q/edit#gid=1824708218","DSW Malawi!F15")   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1576322905
[24] A="Mills-Reincke adjustment" | B="ILC Kenya" | C="ILC Uganda" | D="ILC Malawi" | E="DSW Kenya" | F="DSW Uganda" | G="DSW Malawi"
[25] A="Percent of all-cause mortality caused by enteric infections in under-5s" [note]
    B:G  entered values: B=0.1735, C=0.0518, D=0.1028, E=0.1735, F=0.0518, G=0.1028  fmt 0.0%
[26] A="Reduction in diarrhea morbidity caused by chlorination"
    B:D  ='ILC_May22 grant'!B34   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.3099323135, C=0.2870359271, D=0.2835479603
    E:G  ='DSW_long term'!B33   <- as written in E26  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1905523371, F=0.2282361135, G=0.247295027
[27] A="Reduction in all-cause mortality implied by enteric infection mortality data"
    B:G  =B25*B26   <- as written in B27  fmt 0.0%
        values: B=0.0537732564, C=0.01486846102, D=0.02914873032, E=0.03306083049, F=0.01182263068, G=0.02542192878
[28] A="Reduction under-5 in all-cause mortality implied by our CEA"
    B:D  ='ILC_May22 grant'!B11   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.1315725465, C=0.07687368272, D=0.1147903712
    E:G  ='DSW_long term'!B10   <- as written in E28  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.08089332782, F=0.06112597386, G=0.1001138852
[29] A="Percent of all-cause mortality reduction not directly attributable to enteric mortality reduction"
    B:G  =1-B27/B28   <- as written in B29  fmt 0%
        values: B=0.5913033697, C=0.8065858107, D=0.7460699011, E=0.5913033697, F=0.8065858107, G=0.7460699011
[30] A="All-cause mortality reduction is X fold greater than expected"
    B:G  =B28/B27   <- as written in B30  fmt #,##0.0
        values: B=2.446802655, C=5.170251487, D=3.938091641, E=2.446802655, F=5.170251487, G=3.938091641
[31] A="Estimated non-enteric deaths averted per enteric death averted, for illustration only"
    B:G  =B30-1   <- as written in B31  fmt #,##0.0
        values: B=1.446802655, C=4.170251487, D=2.938091641, E=1.446802655, F=4.170251487, G=2.938091641
[32] A="Impact of Mills-Reincke effect in over-5s relative to under-5s" [note]
    B:G  entered values: B=0.5, C=0.5, D=0.5, E=0.5, F=0.5, G=0.5
[33] A="Adjustment for smaller Mills-Reincke effect in over-5s"
    B:G  =1-B29*B32   <- as written in B33  fmt 0.00
        values: B=0.7043483151, C=0.5967070947, D=0.6269650495, E=0.7043483151, F=0.5967070947, G=0.6269650495
[37] A="Bundled intervention adjustment"
[39] A="Trial" | B="Water treatment" | C="Additional interventions?" [note] | D="Type" | E="Proportion of intervention groups with relevant bundled treatments" [note] | F="Contribution of additional intervention to effect size in groups that include it" [note] | G="Overall contribution of additional mechanism to effect size" | H="Original mortality RR" | I="Adjusted mortality RR" [note] | J="Study weight"
[40] A="Reller 2003" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F  entered values: E=0.5, F=0.2  fmt 0.00
    G  =E40*F40   <- as written in G40  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.1
    H  ='Mortality effect size'!K4   <- as written in H40  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.3795669824
    I  =1-((1-H40)*(1-G40))   <- as written in I40  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.4416102842
    J  ='Mortality effect size'!Q4   <- as written in J40  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.02053813472
[41] A="Boisson 2013" | B="Chlorination" | C="no"
    G  =E41*F41   <- as written in G41  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0
    H  ='Mortality effect size'!K5   <- as written in H41  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=1.96947578
    I  =1-((1-H41)*(1-G41))   <- as written in I41  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=1.96947578
    J  ='Mortality effect size'!Q5   <- as written in J41  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.0129467747
[42] A="Luby 2018" | B="Chlorination" | C="yes" | D="Safe storage vessel" [note]
    E:F  entered values: E=1, F=0.2  fmt 0.00
    G  =E42*F42   <- as written in G42  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.2
    H  ='Mortality effect size'!K6   <- as written in H42  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.8669846577
    I  =1-((1-H42)*(1-G42))   <- as written in I42  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.8935877262
    J  ='Mortality effect size'!Q6   <- as written in J42  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.2860315298
[43] A="Null 2018" | B="Chlorination" | C="no"
    G  =E43*F43   <- as written in G43  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0
    H  ='Mortality effect size'!K7   <- as written in H43  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.8769900037
    I  =1-((1-H43)*(1-G43))   <- as written in I43  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.8769900037
    J  ='Mortality effect size'!Q7   <- as written in J43  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.4275814251
[44] A="Humphrey 2019" | B="Chlorination" | C="yes" | D="Handwashing, infant play space and education to prevent geophagia, education on hygienic prep of complementary food, education on safe disposal of feces" [note]
    E:F  entered values: E=1, F=0.67  fmt 0.00
    G  =E44*F44   <- as written in G44  (pattern 1 of 4 in this row)  fmt 0%
        values: G=0.67
    H  ='Mortality effect size'!K8   <- as written in H44  (pattern 2 of 4 in this row)  fmt 0.00
        values: H=0.9445427136
    I  =1-((1-H44)*(1-G44))   <- as written in I44  (pattern 3 of 4 in this row)  fmt 0.00
        values: I=0.9816990955
    J  ='Mortality effect size'!Q8   <- as written in J44  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0.2529021356
[46] A="Pooled effect size estimate, adjusted for bundled treatments"
    B  =AVERAGE.WEIGHTED(I40:I44,J40:J44)   <- Google-only formula recovered from the export wrapper, as in B46; the stored result is all the export keeps  fmt 0.00
        values: B=0.9134209085
[47] A="Pooled effect size, original"
    B  ='Mortality effect size'!B11   <- as written in B47  fmt 0.00
        values: B=0.8847052989
[48] A="Adjustment for bundled treatments"
    B  =(1-B46)/(1-B47)   <- as written in B48  fmt 0.00
        values: B=0.7509372997
```
