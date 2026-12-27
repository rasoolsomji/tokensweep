# Iron fortification trials

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study name" | B="Study design" | C="Participants" | D="Location" | E="Description of intervention" | F="Iron compound" | G="Anemia risk ratio" | H="Weight in Analysis 1.1 in Field et al. 2021" | I="Weight in GiveWell's meta-analysis" [note] | J="Date of the study" [note] | K="Age group (GBD)" | L="Source" | M="Proportion of anemia YLDs attributed to dietary iron deficiency for country, year, and age group of the trial, GBD 2021 estimates" | N="Proportion of anemia YLDs attributed to dietary iron deficiency for country and date of the trial, GBD 2019 estimates, all ages" | O="Inflammation- exposure rating for country, Petry et al 2016 Preschool aged children" [note] | P="Adjusment factor for inflammation exposure in children" [note] | Q="Adjusted inflammation exposure rating for children <15" | R="Inflammation-exposure rating for country, Petry et al 2016 Women" [note]
[2] A="Trials included in Field et al. 2021, Analysis 1.1"
[3] A="Barbosa et al. 2012" | B="Cluster RCT" | C=""173 children from 2 to 6 years of age with initial haemoglobin exceeding 90/g/L"" | D="Brazil" | E=""Participants were randomly assigned to 1 of 2 groups: Group 1 (n = 88) were given rolls with fortified wheat flour (4 mg iron/day); Group 2 (n = 85) were provided with unfortified rolls, without any added iron or any other micronutrients. The period of the intervention was 24 weeks (considering 5 days as a week). The rolls weighed 20 g and were programmed for a 4 mg elemental iron content per uni…" | F="Microencapsulated iron sulphate" | G="1.3 [0.31, 5.45]" | K="1 to 4" | L="Field et al. 2021, p. 44 (methodology columns and date of the study), p. 68 (meta-analysis results)"
    H  entered values: H=0.035  fmt 0%
    I  =1.857253/100   <- as written in I3  (pattern 1 of 7 in this row)  fmt 0%
        values: I=0.01857253
    J  entered values: J=2007
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D3,'GBD 2021 estimates'!$BB$4:$BB=J3,'GBD 2021 estimates'!$AX$4:$AX=K3,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D3,'GBD 2021 estimates'!$BB$4:$BB=J3,'GBD 2021 estimates'!$AX$4:$AX=K3,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M3; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: M=0.7434974033
    N  =QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Brazil' AND Q = 'All ages' AND R = 'Dietary iron deficiency' AND T = 'Number' AND U = 2007")/ QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Brazil' AND Q = 'All ages' AND R = 'All causes' AND T = 'Number' AND U = 2007")   <- Google-only formula recovered from the export wrapper, as in N3; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: N=0.6555300437
    O  =1.5/9   <- as written in O3  (pattern 4 of 7 in this row)  fmt 0%
        values: O=0.1666666667
    P  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Brazil' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Brazil' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Brazil' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Brazil' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Brazil' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Brazil' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in P3; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: P=0.6261950272
    Q  =O3*P3   <- as written in Q3  (pattern 6 of 7 in this row)  fmt 0%
        values: Q=0.1043658379
    R  =2.5/15   <- as written in R3  (pattern 7 of 7 in this row)  fmt 0%
        values: R=0.1666666667
[4] A="Muthayya et al. 2012" | B="Individual RCT" | C="401 iron depleted school-aged children" | D="India" | E=""Intervention group (n = 200) consumed chapatis made with wheat flour fortified with 60 mg/kg NaFeEDTA, Control group (n = 201) consumed chapatis prepared using unfortified flour. The control group did not receive any added iron or other micronutrients"" | F="NaFeEDTA" | G="0.57 [0.37, 0.89]" | K="5 to 14" | L="Field et al. 2021, p. 51-52 (methodology columns, date of the study) and p. 68 (meta-analysis results)"
    H  entered values: H=0.204  fmt 0%
    I  =13.22499/100   <- as written in I4  (pattern 1 of 7 in this row)  fmt 0%
        values: I=0.1322499
    J  entered values: J=2007
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D4,'GBD 2021 estimates'!$BB$4:$BB=J4,'GBD 2021 estimates'!$AX$4:$AX=K4,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D4,'GBD 2021 estimates'!$BB$4:$BB=J4,'GBD 2021 estimates'!$AX$4:$AX=K4,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M4; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: M=0.6657764061
    N  =QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'India' AND Q = 'All ages' AND R = 'Dietary iron deficiency' AND T = 'Number' AND U = 2007")/ QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'India' AND Q = 'All ages' AND R = 'All causes' AND T = 'Number' AND U = 2007")   <- Google-only formula recovered from the export wrapper, as in N4; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: N=0.6094286306
    O  =1.5/9   <- as written in O4  (pattern 4 of 7 in this row)  fmt 0%
        values: O=0.1666666667
    P  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'India' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in P4; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: P=1.460028975
    Q  =O4*P4   <- as written in Q4  (pattern 6 of 7 in this row)  fmt 0%
        values: Q=0.2433381626
    R  =1.5/15   <- as written in R4  (pattern 7 of 7 in this row)  fmt 0%
        values: R=0.1
[5] A="Cabalda et al. 2009" | B="Individual RCT" | C="250 anaemic 6 to 12-year old children" | D="Philippines" | E=""Participants were randomly assigned to 1 of 4 groups, consuming 2 x 60 g pandesal per day for 8 months: Group 1 (n = 86) consumed pandesal fortified with iron (hydrogen-reduced iron at 80 mg/kg, or elec-trolytic iron at 80 mg/kg, or ferrous fumarate at 40 mg/kg); Group 2 (n = 91) consumed iron and vitamin A (at 490 RE/100g) fortified pandesal; Group 3 (n = 31) received vitamin A-fortified pandesa…" | F="Hydrogen-reduced iron or electrolytic iron" | G="0.64 [0.42, 0.99]" | K="5 to 14" | L="Field et al. 2021, p. 47-48 (methodology columns) and p. 68 (meta-analysis results)"
    H  entered values: H=0.207  fmt 0%
    I  =13.61858/100   <- as written in I5  (pattern 1 of 7 in this row)  fmt 0%
        values: I=0.1361858
    J  entered values: J=2003
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D5,'GBD 2021 estimates'!$BB$4:$BB=J5,'GBD 2021 estimates'!$AX$4:$AX=K5,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D5,'GBD 2021 estimates'!$BB$4:$BB=J5,'GBD 2021 estimates'!$AX$4:$AX=K5,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M5; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: M=0.688321968
    N  =QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Philippines' AND Q = 'All ages' AND R = 'Dietary iron deficiency' AND T = 'Number' AND U = 2003")/ QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Philippines' AND Q = 'All ages' AND R = 'All causes' AND T = 'Number' AND U = 2003")   <- Google-only formula recovered from the export wrapper, as in N5; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: N=0.5536984134
    O  =3/9   <- as written in O5  (pattern 4 of 7 in this row)  fmt 0%
        values: O=0.3333333333
    P  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Philippines' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Philippines' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Philippines' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Philippines' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Philippines' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Philippines' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in P5; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: P=0.2988329555
    Q  =O5*P5   <- as written in Q5  (pattern 6 of 7 in this row)  fmt 0%
        values: Q=0.09961098517
    R  =3/15   <- as written in R5  (pattern 7 of 7 in this row)  fmt 0%
        values: R=0.2
[6] A="Dad et al. 2017" | B="Individual RCT" | C=""200 adolescent girls selected randomly from different union councils of district Buner who were free of chronic infectious diseases and were not taking any medication or iron supplementation."" | D="Pakistan" | E=""Participants were randomly divided into 1 of 2 groups: Group 1 (n = 100) was fed with iron-fortified wheat flour; Group 2 (n = 100) was fed with non-fortified wheat flour. Non-fortified flour group did not have any added iron or other micronutrients For composite-flour preparation, the flour was collected from one flour shop of the same flour mill, brand and with 75% extraction rate to maintain t…" | F="Ferrous sulphate" | G="0.63 [0.44, 0.89]" | K="10 to 19" | L="Field et al. 2021, p. 49 (methodology columns, date of the study) and p. 68 (meta-analysis results)"
    H  entered values: H=0.249  fmt 0%
    I  =17.07081/100   <- as written in I6  (pattern 1 of 7 in this row)  fmt 0%
        values: I=0.1707081
    J  entered values: J=2017
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D6,'GBD 2021 estimates'!$BB$4:$BB=J6,'GBD 2021 estimates'!$AX$4:$AX=K6,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D6,'GBD 2021 estimates'!$BB$4:$BB=J6,'GBD 2021 estimates'!$AX$4:$AX=K6,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M6; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: M=0.7171534656
    N  =QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Pakistan' AND Q = 'All ages' AND R = 'Dietary iron deficiency' AND T = 'Number' AND U = 2017")/ QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Pakistan' AND Q = 'All ages' AND R = 'All causes' AND T = 'Number' AND U = 2017")   <- Google-only formula recovered from the export wrapper, as in N6; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: N=0.6464084172
    O  =1.5/9   <- as written in O6  (pattern 4 of 7 in this row)  fmt 0%
        values: O=0.1666666667
    P  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Pakistan' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Pakistan' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Pakistan' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Pakistan' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Pakistan' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Pakistan' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in P6; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: P=0.8813203174
    Q  =O6*P6   <- as written in Q6  (pattern 6 of 7 in this row)  fmt 0%
        values: Q=0.1468867196
    R  =1.5/15   <- as written in R6  (pattern 7 of 7 in this row)  fmt 0%
        values: R=0.1
[7] A="Nestel et al. 2004" | B="Cluster RCT" | C=""3229 participants: preschool-age children (9 - 71 months of age); school-age children (6 - 11 years of age); adult, non-pregnant women"" | D="Sri Lanka" | E=""Participants were randomly assigned to 1 of 3 groups within the 6 estates; Group 1 (n = 1011) received wheat flour fortified with electrolytic iron; Group 2 (n = 1103) received wheat flour fortified with reduced iron; Group 3 (n = 1114) received unfortified flour, without any added iron or micronutrients. Each of the intervention arms was further divided depending on the age characteristics as pr…" | F="Electrolytic iron or reduced iron" | G="1.01 [0.79, 1.29]" | K="All Ages" | L="Field et al. 2021, pp. 52-53 (methodology columns) and p. 68 (meta-analysis results)"
    H  entered values: H=0.305  fmt 0%
    I  =23.42726/100   <- as written in I7  (pattern 1 of 7 in this row)  fmt 0%
        values: I=0.2342726
    J  entered values: J=1998
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D7,'GBD 2021 estimates'!$BB$4:$BB=J7,'GBD 2021 estimates'!$AX$4:$AX=K7,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D7,'GBD 2021 estimates'!$BB$4:$BB=J7,'GBD 2021 estimates'!$AX$4:$AX=K7,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M7; the stored result is all the export keeps  (pattern 2 of 7 in this row)  fmt 0%
        values: M=0.6837460927
    N  =QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Sri Lanka' AND Q = 'All ages' AND R = 'Dietary iron deficiency' AND T = 'Number' AND U = 1998")/ QUERY('GBD 2021 estimates'!$N$4:$X$1000, "SELECT V WHERE N = 'YLDs (Years Lived with Disability)' AND O = 'Sri Lanka' AND Q = 'All ages' AND R = 'All causes' AND T = 'Number' AND U = 1998")   <- Google-only formula recovered from the export wrapper, as in N7; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt 0%
        values: N=0.6615528212
    O  =0/9   <- as written in O7  (pattern 4 of 7 in this row)  fmt 0%
        values: O=0
    P  =sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '5-14 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '5-14 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '5-14 years' AND AN = 'Schistosomiasis'")) / sum(QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '<5 years' AND AN = 'Malaria'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '<5 years' AND AN = 'Enteric infections'"), QUERY('GBD 2021 estimates'!$AJ$4:$AS$1000, "SELECT AQ WHERE AK = 'Sri Lanka' AND AM = '<5 years' AND AN = 'Schistosomiasis'"))   <- Google-only formula recovered from the export wrapper, as in P7; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt 0%
        values: P=0.2289784552
    Q  =O7*P7   <- as written in Q7  (pattern 6 of 7 in this row)  fmt 0%
        values: Q=0
    R  =0/15   <- as written in R7  (pattern 7 of 7 in this row)  fmt 0%
        values: R=0
[8] A="Weighted average"
    M:O,Q:R  =AVERAGE.WEIGHTED(M3:M7,$H$3:$H$7)   <- Google-only formula recovered from the export wrapper, as in M8; the stored result is all the export keeps  fmt 0%
        values: M=0.6914372145, N=0.6246118701, O=0.1503333333, Q=0.1104880566, R=0.09253333333
    P  EMPTY (no value, no formula)
[10] A="Additional trials included in GiveWell's meta-analysis"
[11] A="Rahman et al. 2015" | B="Cluster RCT" | C="352 children in 43 baris (clusters of adjoining households) in Bangladesh" | D="Bangladesh" | E="Distribution of chapatti made from flour fortified with iron and vitamin A (intervention group) vs. chapatti made from unfortified flour (control group) daily for six months." | F="Hydrogen-reduced elemental iron" | G="1.04 [0.64, 1.68]" | H="N/A" | K="5 to 14" | L="Field et al. 2021, pp. 55-57 (methodology columns) and p. 76 (meta-analysis results)"
    I  =11.67977/100   <- as written in I11  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1167977
    J  entered values: J=2002
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D11,'GBD 2021 estimates'!$BB$4:$BB=J11,'GBD 2021 estimates'!$AX$4:$AX=K11,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D11,'GBD 2021 estimates'!$BB$4:$BB=J11,'GBD 2021 estimates'!$AX$4:$AX=K11,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M11; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.6361470166
[12] A="Tetanye et al. 2020" | B="Cluster RCT" | C="205 anemic children aged 18-59 months in two clusters" [note] | D="Cameroon" [note] | E=""A 6-month double-blind, cluster-randomized controlled trial was conducted in 2017 among anemic (hemoglobin 7–11 g/dl) but otherwise healthy children. In conjunction with usual diet, children received two 50 g servings/day of a standard, micronutrient-fortified IC (providing 3.75 mg iron/serving; n = 106) or the same IC without iron fortification (n = 99)."" [note] | F="Ferrous fumarate" [note] | G="0.77 [0.56, 1.05]" | H="N/A" | K="1 to 4" | L="Tetanye et al. 2020"
    I  =19.12134/100   <- as written in I12  (pattern 1 of 2 in this row)  fmt 0%
        values: I=0.1912134
    J  entered values: J=2017
    M  =filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D12,'GBD 2021 estimates'!$BB$4:$BB=J12,'GBD 2021 estimates'!$AX$4:$AX=K12,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="Dietary iron deficiency") / filter('GBD 2021 estimates'!$BC$4:$BC,'GBD 2021 estimates'!$AY$4:$AY=D12,'GBD 2021 estimates'!$BB$4:$BB=J12,'GBD 2021 estimates'!$AX$4:$AX=K12,'GBD 2021 estimates'!$BA$4:$BA="Number",'GBD 2021 estimates'!$AV$4:$AV="All causes")   <- Google-only formula recovered from the export wrapper, as in M12; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.5229076191
[13] A="Weighted average"
    M  =AVERAGE.WEIGHTED({M3:M7;M11:M12},{I3:I7;I11:I12})   <- Google-only formula recovered from the export wrapper, as in M13; the stored result is all the export keeps  fmt 0%
        values: M=0.6524914818
```
