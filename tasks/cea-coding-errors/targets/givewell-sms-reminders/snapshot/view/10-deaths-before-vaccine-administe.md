# Deaths before vaccine administe

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="GBD 2021 data, number of deaths by age bracket" [note] | B="Nigeria" | C="Source: Institute for Health Metrics and Evaluation (IHME). Used with permission. All rights reserved. Commercial organizations wishing to acquire a license to access and download IHME data should contact services@healthdata.org."
[2] A="Lower respiratory infections"
[3] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B3; the stored result is all the export keeps  fmt #,##0
        values: B=100224.1986
[4] A="Early neonatal (0 to 6 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B4; the stored result is all the export keeps  fmt #,##0
        values: B=19392.2334
[5] A="Late neonatal (7 to 27 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  fmt #,##0
        values: B=9913.113528
[6] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  fmt #,##0
        values: B=56141.55821
[7] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$2,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  fmt #,##0
        values: B=44082.64044
[8] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B  =(B4+B5)/B3   <- as written in B8  fmt 0%
        values: B=0.2923979172
[9] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B6/B3   <- as written in B9  fmt 0%
        values: B=0.5601597118
[10] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =B8*1.1   <- as written in B10  fmt 0%
        values: B=0.321637709
[11] A="Meningitis"
[12] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  fmt #,##0
        values: B=24800.12775
[13] A="Early neonatal (0 to 6 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  fmt #,##0
        values: B=1756.696812
[14] A="Late neonatal (7 to 27 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt #,##0
        values: B=1167.155425
[15] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt #,##0
        values: B=11521.90912
[16] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$11,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  fmt #,##0
        values: B=13278.21863
[17] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B  =(B13+B14)/B12   <- as written in B17  fmt 0%
        values: B=0.1178966603
[18] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B15/B12   <- as written in B18  fmt 0%
        values: B=0.4645907166
[19] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =B17*1.1   <- as written in B19  fmt 0%
        values: B=0.1296863263
[20] A="Whooping cough"
[21] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48="Pertussis",'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  fmt #,##0
        values: B=7910.124475
[22] A="Early neonatal (0 to 6 days)" | B="Unavailable"
[23] A="Late neonatal (7 to 27 days)" | B="Unavailable"
[24] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48="Pertussis",'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48="Pertussis",'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48="Pertussis",'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B24; the stored result is all the export keeps  fmt #,##0
        values: B=3048.504115
[25] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48="Pertussis",'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B25; the stored result is all the export keeps  fmt #,##0
        values: B=4861.62036
[26] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B="Unavailable"
[27] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B24/B21   <- as written in B27  fmt 0%
        values: B=0.3853926856
[28] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =B27*0.15   <- as written in B28  fmt 0%
        values: B=0.05780890284
[29] A="Diphtheria"
[30] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$29,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  fmt #,##0
        values: B=1702.477769
[31] A="Early neonatal (0 to 6 days)" | B="Unavailable"
[32] A="Late neonatal (7 to 27 days)" | B="Unavailable"
[33] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$29,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$29,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$29,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  fmt #,##0
        values: B=286.701984
[34] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$29,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B34; the stored result is all the export keeps  fmt #,##0
        values: B=1415.775785
[35] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B="Unavailable"
[36] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B33/B30   <- as written in B36  fmt 0%
        values: B=0.168402777
[37] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =B36*0.15   <- as written in B37  fmt 0%
        values: B=0.02526041654
[38] A="Tetanus"
[39] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B39; the stored result is all the export keeps  fmt #,##0
        values: B=922.6269362
[40] A="Early neonatal (0 to 6 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B40; the stored result is all the export keeps  fmt #,##0
        values: B=486.8581443
[41] A="Late neonatal (7 to 27 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  fmt #,##0
        values: B=285.2395733
[42] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  fmt #,##0
        values: B=822.721967
[43] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$38,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B43; the stored result is all the export keeps  fmt #,##0
        values: B=99.90496921
[44] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B  =(B40+B41)/B39   <- as written in B44  fmt 0%
        values: B=0.8368471452
[45] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B42/B39   <- as written in B45  fmt 0%
        values: B=0.8917168302
[46] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =MIN(1,B44*1.1)   <- as written in B46  fmt 0%
        values: B=0.9205318597
[47] A="Measles"
[48] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$47,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B48; the stored result is all the export keeps  fmt #,##0
        values: B=5194.375804
[49] A="Early neonatal (0 to 6 days)" | B="Unavailable"
[50] A="Late neonatal (7 to 27 days)" | B="Unavailable"
[51] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$47,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$47,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$47,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B51; the stored result is all the export keeps  fmt #,##0
        values: B=1465.059379
[52] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$47,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B52; the stored result is all the export keeps  fmt #,##0
        values: B=3729.316425
[53] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B="Unavailable"
[54] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B51/B48   <- as written in B54  fmt 0%
        values: B=0.2820472438
[55] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =B54*0.75   <- as written in B55  fmt 0%
        values: B=0.2115354329
[56] A="Tuberculosis"
[57] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$56,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  fmt #,##0
        values: B=10193.13808
[58] A="Early neonatal (0 to 6 days)" | B="Unavailable"
[59] A="Late neonatal (7 to 27 days)" | B="Unavailable"
[60] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$56,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$56,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$56,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  fmt #,##0
        values: B=3810.323075
[61] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$56,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  fmt #,##0
        values: B=6382.815006
[62] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)" | B="Unavailable"
[63] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B60/B57   <- as written in B63  fmt 0%
        values: B=0.3738125634
[64] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  entered values: B=0  fmt 0%
[65] A="Diarrheal diseases"
[66] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="Under 5",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B66; the stored result is all the export keeps  fmt #,##0
        values: B=97592.76361
[67] A="Early neonatal (0 to 6 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B67; the stored result is all the export keeps  fmt #,##0
        values: B=2239.334801
[68] A="Late neonatal (7 to 27 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B68; the stored result is all the export keeps  fmt #,##0
        values: B=2576.226884
[69] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="Early Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="Late Neonatal",'Source GBD data'!$A$3:$A$48=B$1),FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="Post Neonatal",'Source GBD data'!$A$3:$A$48=B$1))   <- Google-only formula recovered from the export wrapper, as in B69; the stored result is all the export keeps  fmt #,##0
        values: B=55491.81639
[70] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$48,'Source GBD data'!$B$3:$B$48=$A$65,'Source GBD data'!$D$3:$D$48="1 to 4",'Source GBD data'!$A$3:$A$48=B$1)   <- Google-only formula recovered from the export wrapper, as in B70; the stored result is all the export keeps  fmt #,##0
        values: B=42100.94723
[71] A="Rotavirus"
[72] A="Under 5 years"
    B  =FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="Under 5",'Source GBD data'!$A$3:$A$53=B$1)   <- Google-only formula recovered from the export wrapper, as in B72; the stored result is all the export keeps  fmt #,##0
        values: B=40012.71104
[73] A="Early neonatal (0 to 6 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="Early Neonatal",'Source GBD data'!$A$3:$A$53=B$1)   <- Google-only formula recovered from the export wrapper, as in B73; the stored result is all the export keeps  fmt #,##0
        values: B=1141.903065
[74] A="Late neonatal (7 to 27 days)"
    B  =FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="Late Neonatal",'Source GBD data'!$A$3:$A$53=B$1)   <- Google-only formula recovered from the export wrapper, as in B74; the stored result is all the export keeps  fmt #,##0
        values: B=1313.497189
[75] A="Under 1 year"
    B  =SUM(FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="Early Neonatal",'Source GBD data'!$A$3:$A$53=B$1),FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="Late Neonatal",'Source GBD data'!$A$3:$A$53=B$1),FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="Post Neonatal",'Source GBD data'!$A$3:$A$53=B$1))   <- Google-only formula recovered from the export wrapper, as in B75; the stored result is all the export keeps  fmt #,##0
        values: B=23897.32711
[76] A="1 to 4 years"
    B  =FILTER('Source GBD data'!$H$3:$H$53,'Source GBD data'!$B$3:$B$53=$A$71,'Source GBD data'!$D$3:$D$53="1 to 4",'Source GBD data'!$A$3:$A$53=B$1)   <- Google-only formula recovered from the export wrapper, as in B76; the stored result is all the export keeps  fmt #,##0
        values: B=16115.38393
[77] A="Percentage of under 5 deaths that occur during the neonatal period (0-27 days)"
    B  =(B73+B74)/B72   <- as written in B77  fmt 0%
        values: B=0.06136550587
[78] A="Percentage of under-5 deaths that occur among children under 1"
    B  =B75/B72   <- as written in B78  fmt 0%
        values: B=0.5972433882
[79] A="Percentage of under-5 deaths that occur before the recommended age of vaccination" [note]
    B  =B77*1.1   <- as written in B79  fmt 0%
        values: B=0.06750205645
```
