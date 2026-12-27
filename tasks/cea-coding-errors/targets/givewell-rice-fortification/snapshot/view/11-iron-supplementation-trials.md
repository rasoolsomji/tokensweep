# Iron supplementation trials

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" | B="Participants" | C="Location" | D="Description of intervention" | E="Iron compound" | F="Anemia risk ratio" | G="Age group (GBD)" | H="Weight in anemia prevalence analysis in Low et al. 2013" [note] | I="Date of the study" [note] | J="Source" | K="Proportion of anemia YLDs attributed to dietary iron deficiency for country and date of the trial, GBD 2021 estimates, all ages" | L="Inflammation- exposure rating for country, Petry et al 2016 (as % of max score) Preschool aged children" [note] | M="Adjusment factor for inflammation exposure in children" [note] | N="Adjusted inflammation exposure rating for children <15" | O="Inflammation-exposure rating for country, Petry et al 2016 (as % of max score) Women" [note]
[2] A="Ayoya 2012" | B="7-12 year-old anemia children infected with Schistosoma haemotobium. 105 in iron group and 97 in control group." | C="Mali" | D="Ferrous sulfate 100 mg 5 times per week + treatment for schistosomiasis vs. treatment for schistosomiasis only, 12 weeks" | E="Ferrous sulfate" | F="0.67 [95% CI 0.57 to 0.79]" | G="5 to 14" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H  entered values: H=0.227  fmt 0.00%
    I  entered values: I=2010
    K  =filter('GBD 2021 estimates'!BC4:BC,'GBD 2021 estimates'!AV4:AV="Dietary iron deficiency", 'GBD 2021 estimates'!AX4:AX=G2,'GBD 2021 estimates'!AY4:AY=C2,'GBD 2021 estimates'!BA4:BA="Number",'GBD 2021 estimates'!BB4:BB=I2) / filter('GBD 2021 estimates'!BC4:BC,'GBD 2021 estimates'!AV4:AV="All causes", 'GBD 2021 estimates'!AX4:AX=G2,'GBD 2021 estimates'!AY4:AY=C2,'GBD 2021 estimates'!BA4:BA="Number",'GBD 2021 estimates'!BB4:BB=I2)   <- Google-only formula recovered from the export wrapper, as in K2; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: K=0.460655663
    L  =7.5/9   <- as written in L2  (pattern 2 of 5 in this row)  fmt 0%
        values: L=0.8333333333
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Mali' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Mali' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Mali' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Mali' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Mali' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Mali' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in M2; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: M=0.662743355
    N  =L2*M2   <- as written in N2  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.5522861292
    O  =7.5/15   <- as written in O2  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.5
[3] A="Berger 1997" | B="3.3-8.3 year-old anemic children. 58 in iron group, 57 in placebo group" | C="Bolivia" | D="3-4 mg elemental iron per kg body weight, 5 days per week or 1 day per week, 16 weeks" | E="Ferrous sulfate" | F="0.18 [95% CI 0.10 to 0.32]" | G="5 to 9" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H  entered values: H=0.142  fmt 0.00%
    I  entered values: I=1995
    K  =filter('GBD 2021 estimates'!BC5:BC,'GBD 2021 estimates'!AV5:AV="Dietary iron deficiency", 'GBD 2021 estimates'!AX5:AX=G3,'GBD 2021 estimates'!AY5:AY=C3,'GBD 2021 estimates'!BA5:BA="Number",'GBD 2021 estimates'!BB5:BB=I3) / filter('GBD 2021 estimates'!BC5:BC,'GBD 2021 estimates'!AV5:AV="All causes", 'GBD 2021 estimates'!AX5:AX=G3,'GBD 2021 estimates'!AY5:AY=C3,'GBD 2021 estimates'!BA5:BA="Number",'GBD 2021 estimates'!BB5:BB=I3)   <- Google-only formula recovered from the export wrapper, as in K3; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: K=0.7549345281
    L  =2/9   <- as written in L3  (pattern 2 of 5 in this row)  fmt 0%
        values: L=0.2222222222
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Bolivia (Plurinational State of)' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Bolivia (Plurinational State of)' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Bolivia (Plurinational State of)' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Bolivia (Plurinational State of)' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Bolivia (Plurinational State of)' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Bolivia (Plurinational State of)' AND AM = '<5 years' AND AN = 'Schistosomiasi…   <- Google-only formula recovered from the export wrapper, as in M3; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: M=0.4025672996
    N  =L3*M3   <- as written in N3  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.08945939991
    O  =4/15   <- as written in O3  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.2666666667
[4] A="de Silva 2003" | B="5-10 year-old children" | C="Sri Lanka" | D="60 mg elemental iron for 8 weeks" | E="Ferrous sulfate" | F="0.85 [95% CI 0.63 to 1.15]" | G="5 to 9" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H  entered values: H=0.201  fmt 0.00%
    I  entered values: I=2001
    K  =filter('GBD 2021 estimates'!BC6:BC,'GBD 2021 estimates'!AV6:AV="Dietary iron deficiency", 'GBD 2021 estimates'!AX6:AX=G4,'GBD 2021 estimates'!AY6:AY=C4,'GBD 2021 estimates'!BA6:BA="Number",'GBD 2021 estimates'!BB6:BB=I4) / filter('GBD 2021 estimates'!BC6:BC,'GBD 2021 estimates'!AV6:AV="All causes", 'GBD 2021 estimates'!AX6:AX=G4,'GBD 2021 estimates'!AY6:AY=C4,'GBD 2021 estimates'!BA6:BA="Number",'GBD 2021 estimates'!BB6:BB=I4)   <- Google-only formula recovered from the export wrapper, as in K4; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: K=0.643479114
    L  =0/9   <- as written in L4  (pattern 2 of 5 in this row)  fmt 0%
        values: L=0
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in M4; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: M=0.2289784552
    N  =L4*M4   <- as written in N4  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0
    O  =0/15   <- as written in O4  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0
[5] A="Gebreselassie 1996" | B="5 to 14 year-old children" | C="Ethiopia" | D="300 mg ferrous sulfate (60 mg elemental iron); daily for 7 weeks" | E="Ferrous sulfate" | F="0.54 [95% CI 0.47 to 0.61]" | G="5 to 14" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H  entered values: H=0.232  fmt 0.00%
    I  entered values: I=1994
    K  =filter('GBD 2021 estimates'!BC7:BC,'GBD 2021 estimates'!AV7:AV="Dietary iron deficiency", 'GBD 2021 estimates'!AX7:AX=G5,'GBD 2021 estimates'!AY7:AY=C5,'GBD 2021 estimates'!BA7:BA="Number",'GBD 2021 estimates'!BB7:BB=I5) / filter('GBD 2021 estimates'!BC7:BC,'GBD 2021 estimates'!AV7:AV="All causes", 'GBD 2021 estimates'!AX7:AX=G5,'GBD 2021 estimates'!AY7:AY=C5,'GBD 2021 estimates'!BA7:BA="Number",'GBD 2021 estimates'!BB7:BB=I5)   <- Google-only formula recovered from the export wrapper, as in K5; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: K=0.4892738977
    L  =5/9   <- as written in L5  (pattern 2 of 5 in this row)  fmt 0%
        values: L=0.5555555556
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Ethiopia' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Ethiopia' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Ethiopia' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Ethiopia' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Ethiopia' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Ethiopia' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in M5; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: M=0.7499254369
    N  =L5*M5   <- as written in N5  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.4166252427
    O  =6/15   <- as written in O5  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.4
[6] A="Gopaldas 1985" | B="Not available" | C="India" | D:E="Not available" | F="0.54 [95% CI 0.46 to 0.64]" | G="Not available" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H,K  entered values: H=0, K=0  fmt 0%
    I  entered values: I=1990
    L  =1.5/9   <- as written in L6  (pattern 1 of 4 in this row)  fmt 0%
        values: L=0.1666666667
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in M6; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: M=1.460028975
    N  =L6*M6   <- as written in N6  (pattern 3 of 4 in this row)  fmt 0%
        values: N=0.2433381626
    O  =1.5/15   <- as written in O6  (pattern 4 of 4 in this row)  fmt 0%
        values: O=0.1
[7] A="Seshadri 1989 (study 4)" | B="8-15 year-old children" | C="India" | D="60 mg elemental iron for 12 months" | E="Unknown" | F="0.33 [95% CI 0.23 to 0.48]" | G="5 to 14" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H  entered values: H=0.185  fmt 0.00%
    I  entered values: I=1990
    K  =filter('GBD 2021 estimates'!BC9:BC,'GBD 2021 estimates'!AV9:AV="Dietary iron deficiency", 'GBD 2021 estimates'!AX9:AX=G7,'GBD 2021 estimates'!AY9:AY=C7,'GBD 2021 estimates'!BA9:BA="Number",'GBD 2021 estimates'!BB9:BB=I7) / filter('GBD 2021 estimates'!BC9:BC,'GBD 2021 estimates'!AV9:AV="All causes", 'GBD 2021 estimates'!AX9:AX=G7,'GBD 2021 estimates'!AY9:AY=C7,'GBD 2021 estimates'!BA9:BA="Number",'GBD 2021 estimates'!BB9:BB=I7)   <- Google-only formula recovered from the export wrapper, as in K7; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: K=0.6318949607
    L  =1.5/9   <- as written in L7  (pattern 2 of 5 in this row)  fmt 0%
        values: L=0.1666666667
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in M7; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: M=1.460028975
    N  =L7*M7   <- as written in N7  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.2433381626
    O  =1.5/15   <- as written in O7  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.1
[8] A="Sungthong 2002" | B="6-13 year-old children" | C="Thailand" | D="Ferrous sulfate 60 mg + albendazole for 16 weeks" | E="Ferrous sulfate" | F="0.06 [95% CI 0.00 to 1.02]" | G="5 to 14" | J="Low et al. 2013, Pg e794-e796, Table 1."
    H  entered values: H=0.013  fmt 0.00%
    I  entered values: I=1999
    K  =filter('GBD 2021 estimates'!BC10:BC,'GBD 2021 estimates'!AV10:AV="Dietary iron deficiency", 'GBD 2021 estimates'!AX10:AX=G8,'GBD 2021 estimates'!AY10:AY=C8,'GBD 2021 estimates'!BA10:BA="Number",'GBD 2021 estimates'!BB10:BB=I8) / filter('GBD 2021 estimates'!BC10:BC,'GBD 2021 estimates'!AV10:AV="All causes", 'GBD 2021 estimates'!AX10:AX=G8,'GBD 2021 estimates'!AY10:AY=C8,'GBD 2021 estimates'!BA10:BA="Number",'GBD 2021 estimates'!BB10:BB=I8)   <- Google-only formula recovered from the export wrapper, as in K8; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0%
        values: K=0.5942970322
    L  =1/9   <- as written in L8  (pattern 2 of 5 in this row)  fmt 0%
        values: L=0.1111111111
    M  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Thailand' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Thailand' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Thailand' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Thailand' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Thailand' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Thailand' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in M8; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: M=0.2528393655
    N  =L8*M8   <- as written in N8  (pattern 4 of 5 in this row)  fmt 0%
        values: N=0.02809326284
    O  =2/15   <- as written in O8  (pattern 5 of 5 in this row)  fmt 0%
        values: O=0.1333333333
[10] A="Weighted average"
    K:L,N:O  =AVERAGE.WEIGHTED(K2:K8,$H$2:$H$8)   <- Google-only formula recovered from the export wrapper, as in K10; the stored result is all the export keeps  fmt 0%
        values: K=0.5792468138, L=0.3818888889, N=0.2801120149, O=0.2644
    M  EMPTY (no value, no formula)
```
