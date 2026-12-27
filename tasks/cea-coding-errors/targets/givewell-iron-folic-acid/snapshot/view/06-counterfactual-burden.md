# Counterfactual burden

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Years Lived with Disability (YLDs) for anemia, India, both sexes, ages 6 months to 19 years old (total YLDs per 100,000 population)" [note]
[3] B="6 months - 19 years old" | C="Percent decline per year" | D="1 month - 1 year (proxy for 6 months to 1 year)" | E="1-4 years" | H="15-19"
    F:G  entered values: F=44690, G=44848  fmt m-d
[4] A="Weight" [note] | B="-"
    D:H  entered values: D=0.0287717324, E=0.2301738592, F=0.287717324, G=0.287717324, H=0.1656197605  fmt 0%
[5]
    A  entered values: A=2010
    B  =AVERAGE.WEIGHTED(D5:H5,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=1751.072012
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A5)   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: D=2628.3829
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A5)   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: E=2350.7496
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A5)   <- Google-only formula recovered from the export wrapper, as in F5; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: F=1964.3355
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A5)   <- Google-only formula recovered from the export wrapper, as in G5; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: G=1340.9341
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A5)   <- Google-only formula recovered from the export wrapper, as in H5; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: H=1107.2619
    C  EMPTY (no value, no formula)
[6]
    A  entered values: A=2011
    B  =AVERAGE.WEIGHTED(D6:H6,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1726.401196
    C  =(B6-B5)/B5   <- as written in C6  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01408897857
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A6)   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2628.0155
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A6)   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2303.087
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A6)   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1945.7018
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A6)   <- Google-only formula recovered from the export wrapper, as in G6; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1321.6951
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A6)   <- Google-only formula recovered from the export wrapper, as in H6; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=1090.3984
[7]
    A  entered values: A=2012
    B  =AVERAGE.WEIGHTED(D7:H7,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1699.063683
    C  =(B7-B6)/B6   <- as written in C7  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01583497111
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A7)   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2626.1782
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A7)   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2250.8692
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A7)   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1924.3501
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A7)   <- Google-only formula recovered from the export wrapper, as in G7; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1300.4161
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A7)   <- Google-only formula recovered from the export wrapper, as in H7; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=1072.2853
[8]
    A  entered values: A=2013
    B  =AVERAGE.WEIGHTED(D8:H8,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1670.941948
    C  =(B8-B7)/B7   <- as written in C8  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01655131289
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A8)   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2621.3203
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A8)   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2198.7455
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A8)   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1900.8335
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A8)   <- Google-only formula recovered from the export wrapper, as in G8; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1278.463
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A8)   <- Google-only formula recovered from the export wrapper, as in H8; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=1054.76305
[9]
    A  entered values: A=2014
    B  =AVERAGE.WEIGHTED(D9:H9,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1644.385299
    C  =(B9-B8)/B8   <- as written in C9  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01589322059
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A9)   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2614.6688
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A9)   <- Google-only formula recovered from the export wrapper, as in E9; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2151.12
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A9)   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1878.3849
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A9)   <- Google-only formula recovered from the export wrapper, as in G9; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1256.81115
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A9)   <- Google-only formula recovered from the export wrapper, as in H9; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=1038.3721
[10]
    A  entered values: A=2015
    B  =AVERAGE.WEIGHTED(D10:H10,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1621.192169
    C  =(B10-B9)/B9   <- as written in C10  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01410443758
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A10)   <- Google-only formula recovered from the export wrapper, as in D10; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2605.8435
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A10)   <- Google-only formula recovered from the export wrapper, as in E10; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2112.5251
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A10)   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1857.1692
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A10)   <- Google-only formula recovered from the export wrapper, as in G10; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1237.41925
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A10)   <- Google-only formula recovered from the export wrapper, as in H10; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=1024.04915
[11]
    A  entered values: A=2016
    B  =AVERAGE.WEIGHTED(D11:H11,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1598.278599
    C  =(B11-B10)/B10   <- as written in C11  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.0141337781
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A11)   <- Google-only formula recovered from the export wrapper, as in D11; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2592.9702
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A11)   <- Google-only formula recovered from the export wrapper, as in E11; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2079.4086
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A11)   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1833.5827
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A11)   <- Google-only formula recovered from the export wrapper, as in G11; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1217.2387
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A11)   <- Google-only formula recovered from the export wrapper, as in H11; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=1009.9923
[12]
    A  entered values: A=2017
    B  =AVERAGE.WEIGHTED(D12:H12,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1572.790386
    C  =(B12-B11)/B11   <- as written in C12  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01594729065
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A12)   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2578.6575
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A12)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2047.6254
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A12)   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1803.1571
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A12)   <- Google-only formula recovered from the export wrapper, as in G12; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1194.6569
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A12)   <- Google-only formula recovered from the export wrapper, as in H12; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=994.8395
[13]
    A  entered values: A=2018
    B  =AVERAGE.WEIGHTED(D13:H13,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1547.388012
    C  =(B13-B12)/B12   <- as written in C13  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01615114994
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A13)   <- Google-only formula recovered from the export wrapper, as in D13; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2565.3258
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A13)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=2019.4089
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A13)   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1770.7344
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A13)   <- Google-only formula recovered from the export wrapper, as in G13; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1171.7453
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A13)   <- Google-only formula recovered from the export wrapper, as in H13; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=979.12
[14]
    A  entered values: A=2019
    B  =AVERAGE.WEIGHTED(D14:H14,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1525.076469
    C  =(B14-B13)/B13   <- as written in C14  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01441884206
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A14)   <- Google-only formula recovered from the export wrapper, as in D14; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2555.6931
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A14)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1996.3676
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A14)   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1741.6598
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A14)   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1151.0957
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A14)   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=964.4818
[15]
    A  entered values: A=2020
    B  =AVERAGE.WEIGHTED(D15:H15,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1501.339794
    C  =(B15-B14)/B14   <- as written in C15  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01556425251
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A15)   <- Google-only formula recovered from the export wrapper, as in D15; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2545.8062
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A15)   <- Google-only formula recovered from the export wrapper, as in E15; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1978.2525
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A15)   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1707.2933
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A15)   <- Google-only formula recovered from the export wrapper, as in G15; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1127.4996
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A15)   <- Google-only formula recovered from the export wrapper, as in H15; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=948.7485
[16]
    A  entered values: A=2021
    B  =AVERAGE.WEIGHTED(D16:H16,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1481.297008
    C  =(B16-B15)/B15   <- as written in C16  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.01334993267
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A16)   <- Google-only formula recovered from the export wrapper, as in D16; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2537.9214
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A16)   <- Google-only formula recovered from the export wrapper, as in E16; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1964.919
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A16)   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1677.531
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A16)   <- Google-only formula recovered from the export wrapper, as in G16; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1106.8759
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A16)   <- Google-only formula recovered from the export wrapper, as in H16; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=935.1633
[17]
    A  entered values: A=2022
    B  =AVERAGE.WEIGHTED(D17:H17,$D$4:$H$4)   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1477.323637
    C  =(B17-B16)/B16   <- as written in C17  (pattern 2 of 7 in this row)  fmt 0.0%
        values: C=-0.002682359829
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A17)   <- Google-only formula recovered from the export wrapper, as in D17; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=2547.3913
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A17)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1972.139
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A17)   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1668.1923
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A17)   <- Google-only formula recovered from the export wrapper, as in G17; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=1098.6173
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="All causes",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A17)   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=930.0634
[19] A="Trend best guess" | C="This is a rough guess. In the most recent years for which we have data, anemia declines by 1%-2% per year. Because we anticipate there will be changes over time in iron deficiency due to other policy changes, we apply a stricter downward trend. We're highly uncertain about the appropriate value for this adjustment."
    B  entered values: B=-0.04  fmt 0%
[22] A="Years Lived with Disability (YLDs) for dietary iron deficiency, India, both sexes, ages 6 months to 19 years old (total YLDs per 100,000 population)" [note]
[24] B="6 months - 19 years old" | C="Percent decline per year" | D="1 month - 1 year (proxy for 6 months to 1 year)" | E="1-4 years" | H="15-19"
    F:G  entered values: F=44690, G=44848  fmt m-d
[25] A="Weight" [note]
    D:H  entered values: D=0.0287717324, E=0.2301738592, F=0.287717324, G=0.287717324, H=0.1656197605  fmt 0%
[26]
    A  entered values: A=2010
    B  =AVERAGE.WEIGHTED(D26:H26,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B26; the stored result is all the export keeps  (pattern 1 of 6 in this row)  fmt #,##0
        values: B=1176.141911
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A26)   <- Google-only formula recovered from the export wrapper, as in D26; the stored result is all the export keeps  (pattern 2 of 6 in this row)  fmt #,##0
        values: D=1800.13
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A26)   <- Google-only formula recovered from the export wrapper, as in E26; the stored result is all the export keeps  (pattern 3 of 6 in this row)  fmt #,##0
        values: E=1542.9106
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A26)   <- Google-only formula recovered from the export wrapper, as in F26; the stored result is all the export keeps  (pattern 4 of 6 in this row)  fmt #,##0
        values: F=1307.1488
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A26)   <- Google-only formula recovered from the export wrapper, as in G26; the stored result is all the export keeps  (pattern 5 of 6 in this row)  fmt #,##0
        values: G=902.8647
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A26)   <- Google-only formula recovered from the export wrapper, as in H26; the stored result is all the export keeps  (pattern 6 of 6 in this row)  fmt #,##0
        values: H=805.1708
    C  EMPTY (no value, no formula)
[27]
    A  entered values: A=2011
    B  =AVERAGE.WEIGHTED(D27:H27,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1163.352454
    C  =(B27-B26)/B26   <- as written in C27  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01087407602
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A27)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1807.5231
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A27)   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1517.7782
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A27)   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1299.092
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A27)   <- Google-only formula recovered from the export wrapper, as in G27; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=892.5323
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A27)   <- Google-only formula recovered from the export wrapper, as in H27; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=793.539
[28]
    A  entered values: A=2012
    B  =AVERAGE.WEIGHTED(D28:H28,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B28; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1149.828614
    C  =(B28-B27)/B27   <- as written in C28  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01162488663
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A28)   <- Google-only formula recovered from the export wrapper, as in D28; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1814.5306
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A28)   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1491.2031
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A28)   <- Google-only formula recovered from the export wrapper, as in F28; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1290.4479
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A28)   <- Google-only formula recovered from the export wrapper, as in G28; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=881.6368
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A28)   <- Google-only formula recovered from the export wrapper, as in H28; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=781.54355
[29]
    A  entered values: A=2013
    B  =AVERAGE.WEIGHTED(D29:H29,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1135.982834
    C  =(B29-B28)/B28   <- as written in C29  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01204160336
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A29)   <- Google-only formula recovered from the export wrapper, as in D29; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1819.4748
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A29)   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1465.3701
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A29)   <- Google-only formula recovered from the export wrapper, as in F29; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1280.4757
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A29)   <- Google-only formula recovered from the export wrapper, as in G29; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=870.3003
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A29)   <- Google-only formula recovered from the export wrapper, as in H29; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=770.00465
[30]
    A  entered values: A=2014
    B  =AVERAGE.WEIGHTED(D30:H30,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1122.730203
    C  =(B30-B29)/B29   <- as written in C30  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01166622503
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A30)   <- Google-only formula recovered from the export wrapper, as in D30; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1822.7698
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A30)   <- Google-only formula recovered from the export wrapper, as in E30; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1441.8141
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A30)   <- Google-only formula recovered from the export wrapper, as in F30; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1270.654
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A30)   <- Google-only formula recovered from the export wrapper, as in G30; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=858.8401
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A30)   <- Google-only formula recovered from the export wrapper, as in H30; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=759.12257
[31]
    A  entered values: A=2015
    B  =AVERAGE.WEIGHTED(D31:H31,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B31; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1110.694263
    C  =(B31-B30)/B30   <- as written in C31  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01072024171
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A31)   <- Google-only formula recovered from the export wrapper, as in D31; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1823.8628
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A31)   <- Google-only formula recovered from the export wrapper, as in E31; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1423.0519
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A31)   <- Google-only formula recovered from the export wrapper, as in F31; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1260.1563
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A31)   <- Google-only formula recovered from the export wrapper, as in G31; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=848.2534
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A31)   <- Google-only formula recovered from the export wrapper, as in H31; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=748.96393
[32]
    A  entered values: A=2016
    B  =AVERAGE.WEIGHTED(D32:H32,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B32; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1097.761669
    C  =(B32-B31)/B31   <- as written in C32  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01164370338
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A32)   <- Google-only formula recovered from the export wrapper, as in D32; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1820.9446
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A32)   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1406.66645
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A32)   <- Google-only formula recovered from the export wrapper, as in F32; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1246.5817
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A32)   <- Google-only formula recovered from the export wrapper, as in G32; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=836.1429
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A32)   <- Google-only formula recovered from the export wrapper, as in H32; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=738.77745
[33]
    A  entered values: A=2017
    B  =AVERAGE.WEIGHTED(D33:H33,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1082.65921
    C  =(B33-B32)/B32   <- as written in C33  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01375750206
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A33)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1816.2096
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A33)   <- Google-only formula recovered from the export wrapper, as in E33; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1390.72575
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A33)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1227.4822
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A33)   <- Google-only formula recovered from the export wrapper, as in G33; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=822.3074
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A33)   <- Google-only formula recovered from the export wrapper, as in H33; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=727.78165
[34]
    A  entered values: A=2018
    B  =AVERAGE.WEIGHTED(D34:H34,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B34; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1067.160162
    C  =(B34-B33)/B33   <- as written in C34  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01431572178
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A34)   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1811.7564
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A34)   <- Google-only formula recovered from the export wrapper, as in E34; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1376.4563
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A34)   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1206.5464
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A34)   <- Google-only formula recovered from the export wrapper, as in G34; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=807.87735
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A34)   <- Google-only formula recovered from the export wrapper, as in H34; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=716.24257
[35]
    A  entered values: A=2019
    B  =AVERAGE.WEIGHTED(D35:H35,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B35; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1053.450854
    C  =(B35-B34)/B34   <- as written in C35  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01284653329
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A35)   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1809.5361
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A35)   <- Google-only formula recovered from the export wrapper, as in E35; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1365.1131
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A35)   <- Google-only formula recovered from the export wrapper, as in F35; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1187.7182
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A35)   <- Google-only formula recovered from the export wrapper, as in G35; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=794.6775
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A35)   <- Google-only formula recovered from the export wrapper, as in H35; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=705.2566
[36]
    A  entered values: A=2020
    B  =AVERAGE.WEIGHTED(D36:H36,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1039.555344
    C  =(B36-B35)/B35   <- as written in C36  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01319046846
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A36)   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1806.8677
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A36)   <- Google-only formula recovered from the export wrapper, as in E36; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1356.3742
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A36)   <- Google-only formula recovered from the export wrapper, as in F36; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1167.1683
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A36)   <- Google-only formula recovered from the export wrapper, as in G36; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=780.52846
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A36)   <- Google-only formula recovered from the export wrapper, as in H36; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=694.24473
[37]
    A  entered values: A=2021
    B  =AVERAGE.WEIGHTED(D37:H37,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B37; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1028.252577
    C  =(B37-B36)/B36   <- as written in C37  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.01087269339
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A37)   <- Google-only formula recovered from the export wrapper, as in D37; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1807.5548
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A37)   <- Google-only formula recovered from the export wrapper, as in E37; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1352.2439
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A37)   <- Google-only formula recovered from the export wrapper, as in F37; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1148.9512
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A37)   <- Google-only formula recovered from the export wrapper, as in G37; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=768.28445
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A37)   <- Google-only formula recovered from the export wrapper, as in H37; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=684.5378
[38]
    A  entered values: A=2022
    B  =AVERAGE.WEIGHTED(D38:H38,$D$25:$H$25)   <- Google-only formula recovered from the export wrapper, as in B38; the stored result is all the export keeps  (pattern 1 of 7 in this row)  fmt #,##0
        values: B=1025.004122
    C  =(B38-B37)/B37   <- as written in C38  (pattern 2 of 7 in this row)  fmt 0.00%
        values: C=-0.003159199358
    D  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="28 to 364 days (post neonatal)",'Addl GBD 2021 estimates'!$H$2:$H=$A38)   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  (pattern 3 of 7 in this row)  fmt #,##0
        values: D=1815.3727
    E  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="1 to 4",'Addl GBD 2021 estimates'!$H$2:$H=$A38)   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 4 of 7 in this row)  fmt #,##0
        values: E=1357.9776
    F  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="5 to 9",'Addl GBD 2021 estimates'!$H$2:$H=$A38)   <- Google-only formula recovered from the export wrapper, as in F38; the stored result is all the export keeps  (pattern 5 of 7 in this row)  fmt #,##0
        values: F=1140.8283
    G  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="10 to 14",'Addl GBD 2021 estimates'!$H$2:$H=$A38)   <- Google-only formula recovered from the export wrapper, as in G38; the stored result is all the export keeps  (pattern 6 of 7 in this row)  fmt #,##0
        values: G=762.28012
    H  =filter('Addl GBD 2021 estimates'!$I$2:$I,'Addl GBD 2021 estimates'!$B$2:$B="Dietary iron deficiency",'Addl GBD 2021 estimates'!$D$2:$D="15 to 19",'Addl GBD 2021 estimates'!$H$2:$H=$A38)   <- Google-only formula recovered from the export wrapper, as in H38; the stored result is all the export keeps  (pattern 7 of 7 in this row)  fmt #,##0
        values: H=680.13924
[40] A="Trend best guess" | C="This is a rough guess. In the most recent years for which we have data, iron deficiency declines by 1%-2% per year. Because we anticipate there will be changes over time in iron deficiency due to other policy changes, we apply a stricter downward trend. We're highly uncertain about the appropriate value for this adjustment."
    B  entered values: B=-0.04  fmt 0%
[43] A="Anemia YLDs forecast"
[44] B="Bihar" | C="Uttar Pradesh"
[45]
    A  entered values: A=2021
    B:C  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="All causes", 'GBD 2021 estimates'!$E$4:$E="Under 20",'GBD 2021 estimates'!$F$4:$F=B$44,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Rate (per 100,000)")   <- Google-only formula recovered from the export wrapper, as in B45; the stored result is all the export keeps  fmt #,##0
        values: B=1687.7143, C=1618.2546
[46]
    A  entered values: A=2022
    B:C  =B45*(1+$B$19)   <- as written in B46  fmt #,##0
        values: B=1620.205728, C=1553.524416
[47]
    A  entered values: A=2023
    B:C  =B46*(1+$B$19)   <- as written in B47  fmt #,##0
        values: B=1555.397499, C=1491.383439
[48]
    A  entered values: A=2024
    B:C  =B47*(1+$B$19)   <- as written in B48  fmt #,##0
        values: B=1493.181599, C=1431.728102
[49]
    A  entered values: A=2025
    B:C  =B48*(1+$B$19)   <- as written in B49  fmt #,##0
        values: B=1433.454335, C=1374.458978
[50]
    A  entered values: A=2026
    B:C  =B49*(1+$B$19)   <- as written in B50  fmt #,##0
        values: B=1376.116162, C=1319.480619
[51]
    A  entered values: A=2027
    B:C  =B50*(1+$B$19)   <- as written in B51  fmt #,##0
        values: B=1321.071515, C=1266.701394
[52]
    A  entered values: A=2028
    B:C  =B51*(1+$B$19)   <- as written in B52  fmt #,##0
        values: B=1268.228655, C=1216.033338
[53]
    A  entered values: A=2029
    B:C  =B52*(1+$B$19)   <- as written in B53  fmt #,##0
        values: B=1217.499508, C=1167.392005
[56] A="Dietary iron deficiency YLDs forecast"
[57] B="Bihar" | C="Uttar Pradesh"
[58]
    A  entered values: A=2021
    B:C  =filter('GBD 2021 estimates'!$J$4:$J,'GBD 2021 estimates'!$C$4:$C="Dietary iron deficiency", 'GBD 2021 estimates'!$E$4:$E="Under 20",'GBD 2021 estimates'!$F$4:$F=B$44,'GBD 2021 estimates'!$G$4:$G="YLDs",'GBD 2021 estimates'!$H$4:$H="Rate (per 100,000)")   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  fmt #,##0
        values: B=1148.7393, C=1121.6392
[59]
    A  entered values: A=2022
    B:C  =B58*(1+$B$40)   <- as written in B59  fmt #,##0
        values: B=1102.789728, C=1076.773632
[60]
    A  entered values: A=2023
    B:C  =B59*(1+$B$40)   <- as written in B60  fmt #,##0
        values: B=1058.678139, C=1033.702687
[61]
    A  entered values: A=2024
    B:C  =B60*(1+$B$40)   <- as written in B61  fmt #,##0
        values: B=1016.331013, C=992.3545793
[62]
    A  entered values: A=2025
    B:C  =B61*(1+$B$40)   <- as written in B62  fmt #,##0
        values: B=975.6777728, C=952.6603961
[63]
    A  entered values: A=2026
    B:C  =B62*(1+$B$40)   <- as written in B63  fmt #,##0
        values: B=936.6506619, C=914.5539802
[64]
    A  entered values: A=2027
    B:C  =B63*(1+$B$40)   <- as written in B64  fmt #,##0
        values: B=899.1846354, C=877.971821
[65]
    A  entered values: A=2028
    B:C  =B64*(1+$B$40)   <- as written in B65  fmt #,##0
        values: B=863.21725, C=842.8529482
[66]
    A  entered values: A=2029
    B:C  =B65*(1+$B$40)   <- as written in B66  fmt #,##0
        values: B=828.68856, C=809.1388303
[68] B="Bihar" | C="Uttar Pradesh"
[69] A="Average anemia YLDs per 100,000 people per year during program period (2025-2029)"
    B:C  =average(B49:B53)   <- as written in B69  fmt #,##0
        values: B=1323.274035, C=1268.813267
[70] A="Average dietary iron deficiency YLDs per 100,000 people per year during program period (2025-2029)"
    B:C  =average(B62:B66)   <- as written in B70  fmt #,##0
        values: B=900.683776, C=879.4355952
[72] A="Adjustment for higher iron deficiency among children not receiving supplementation" [note]
    B:C  entered values: B=1.21, C=1.21
[74] A="Average anemia YLD rate during program period, with adjustments"
    B  =B69*$B$72   <- as written in B74  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1601.161582
    C  =C69*$C$72   <- as written in C74  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1535.264053
[75] A="Average dietary iron deficiency YLD rate during program period, with adjustments"
    B  =B70*$B$72   <- as written in B75  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1089.827369
    C  =C70*$C$72   <- as written in C75  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=1064.11707
```
