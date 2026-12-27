# Supplementary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Baseline data estimates"
[2] B="GBD2019" [note] | C="Adjustment for fluctuations in burden/population estimates" [note] | D="Adjusted estimates"
[3] A="Total <5 population, Bauchi"
    B  entered values: B=1679356  fmt #,##0
    C  entered values: C=0.9  fmt 0%
    D  =B3*C3   <- as written in D3  fmt #,##0.0
        values: D=1511420.4
[4] A="Number of under-5 deaths related to diarrheal disease, Bauchi"
    B  entered values: B=10840  fmt #,##0
    C  entered values: C=0.9  fmt 0%
    D  =B4*C4   <- as written in D4  fmt #,##0.0
        values: D=9756
[5] A="Diarrheal diseases - DALYs per 100,000 under 5 children, Bauchi"
    B  entered values: B=67666.7  fmt #,##0
    C  entered values: C=0.9  fmt 0%
    D  =B5*C5   <- as written in D5  fmt #,##0.0
        values: D=60900.03
[7] A="Morbidity estimates"
[8] B="Program costs during RCT period; 2024" | C="Program costs at scale; scaled up rotavirus vaccine coverage"
[9] A="Cohort without program"
    B:C  =CEA!B24   <- as written in B9  fmt #,##0
        values: B=689939.0787, C=689939.0787
[10] A="Cohort with program"
    B:C  =CEA!B23   <- as written in B10  fmt #,##0
        values: B=952127.6032, C=952127.6032
[11] A="Zinc - reduction in length of diarrhea episode"
    B  =13.42/AVERAGE(B24:B47)   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1296420032
    C  =B11   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1296420032
[12] A="Years of life lived with disability (YLDs)"
    B  entered values: B=0.188  fmt #,##0.00
    C  =B12   <- as written in C12  fmt #,##0.00
        values: C=0.188
[13] A="Average cases per child per year, 0-59 months"
    B  entered values: B=3.3  fmt #,##0.00
    C  =B13   <- as written in C13  fmt #,##0.00
        values: C=3.3
[14] A="Duration of each case (years)" [note]
    B  =(AVERAGE(B24:B47)/24)/365   <- as written in B14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.01181687595
    C  =B14   <- as written in C14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.01181687595
[15] A="Expected YLDs averted per cohort"
    B:C  =(B10-B9)*B11*B12*B13*B14   <- as written in B15  fmt #,##0.00
        values: B=249.1918752, C=249.1918752
[16] A="Expected YLDs averted per 100,000"
    B:C  =B15/B10*100000   <- as written in B16  fmt 0.00
        values: B=26.17210911, C=26.17210911
[18] A="Units of value per YLD averted" [note]
    B:C  entered values: B=2.3, C=2.3  fmt 0.0
[19] A="Total units of value from YLDs averted per cohort"
    B:C  =B15*B18   <- as written in B19  fmt 0.00
        values: B=573.1413129, C=573.1413129
[23] A="Studies included in Lazzerini and Wanzira 2016" [note] | B="Control group duration of diarrhea (in hours)"
[24] A="Brooks 2005a (20 mg)"
    B  entered values: B=120
[25] A="Brooks 2005a (5 mg)"
    B  entered values: B=120
[26] A="Fischer Walker 2006 ETH"
    B  entered values: B=133.2
[27] A="Fischer Walker 2006 IND"
    B  entered values: B=110.4
[28] A="Fischer Walker 2006 PAK"
    B  entered values: B=97.9
[29] A="Bahl 2002"
    B  entered values: B=40.8
[30] A="Boran 2006"
    B  entered values: B=88.08
[31] A="Dutta 2011"
    B  entered values: B=88.2
[32] A="Fajolu 2008"
    B  entered values: B=108
[33] A="Faruque 1999"
    B  entered values: B=169.5
[34] A="Passariello 2015"
    B  entered values: B=116
[35] A="Patel 2009a (zinc)"
    B  entered values: B=62.2
[36] A="Sachdev 1988"
    B  entered values: B=90.5
[37] A="Tran 2015"
    B  entered values: B=31.2
[38] A="Al-Sonboli 2003"
    B  entered values: B=60
[39] A="Bhatnagar 2004a"
    B  entered values: B=64.6
[40] A="Dalgic 2011"
    B  entered values: B=128.4
[41] A="Dutta 2000"
    B  entered values: B=103.4
[42] A="Jiang 2016"
    B  entered values: B=115.2
[43] A="Patro 2010"
    B  entered values: B=58.4
[44] A="Polat 2003 (low Zn)"
    B  entered values: B=146.4
[45] A="Polat 2003 (normal Zn)"
    B  entered values: B=124.8
[46] A="Roy 1997"
    B  entered values: B=139.2
[47] A="Roy 1998"
    B  entered values: B=168
```
