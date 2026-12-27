# 5. IHME Data - Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cause" | B="Year" | C="Value" | D="Upper" | E="Lower"
[2] A="Ischemic heart disease"
    B  entered values: B=2019
    C:E  entered values: C=300.0807651, D=634.0422098, E=53.9382303  fmt #,##0
[3] A="Stroke"
    B  entered values: B=2019
    C:E  entered values: C=440.4492595, D=912.8306518, E=76.60353012  fmt #,##0
[4] A="Hypertensive heart disease"
    B  entered values: B=2019
    C:E  entered values: C=87.34411843, D=199.1224802, E=23.59559962  fmt #,##0
[5] A="Annualised RoC for Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease" | B="1990-2019"
    C  =((C6/C35)^(1/29)-1)   <- as written in C5  fmt 0.00%
        values: C=0.005345028972
[6] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2019
    C:E  =SUM(C2:C4)   <- as written in C6  fmt #,##0
        values: C=827.8741431, D=1745.995342, E=154.13736
[7] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2018
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B7,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B7,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B7,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C7  fmt #,##0
        values: C=820.4787973
[8] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2017
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B8,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B8,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B8,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C8  fmt #,##0
        values: C=811.1886145
[9] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2016
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B9,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B9,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B9,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C9  fmt #,##0
        values: C=798.3265634
[10] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2015
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B10,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B10,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B10,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C10  fmt #,##0
        values: C=791.695463
[11] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2014
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B11,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B11,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B11,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C11  fmt #,##0
        values: C=781.884687
[12] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2013
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B12,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B12,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B12,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C12  fmt #,##0
        values: C=777.8839879
[13] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2012
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B13,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B13,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B13,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C13  fmt #,##0
        values: C=773.0800953
[14] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2011
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B14,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B14,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B14,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C14  fmt #,##0
        values: C=768.7575016
[15] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2010
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B15,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B15,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B15,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C15  fmt #,##0
        values: C=769.8902472
[16] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2009
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B16,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B16,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B16,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C16  fmt #,##0
        values: C=772.412063
[17] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2008
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B17,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B17,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B17,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C17  fmt #,##0
        values: C=773.6570385
[18] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2007
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B18,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B18,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B18,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C18  fmt #,##0
        values: C=772.0091843
[19] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2006
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B19,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B19,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B19,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C19  fmt #,##0
        values: C=772.493345
[20] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2005
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B20,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B20,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B20,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C20  fmt #,##0
        values: C=771.7848101
[21] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2004
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B21,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B21,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B21,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C21  fmt #,##0
        values: C=767.2610099
[22] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2003
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B22,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B22,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B22,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C22  fmt #,##0
        values: C=762.6419378
[23] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2002
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B23,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B23,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B23,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C23  fmt #,##0
        values: C=758.2145055
[24] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2001
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B24,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B24,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B24,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C24  fmt #,##0
        values: C=750.8059627
[25] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=2000
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B25,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B25,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B25,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C25  fmt #,##0
        values: C=741.441753
[26] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1999
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B26,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B26,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B26,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C26  fmt #,##0
        values: C=733.8882179
[27] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1998
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B27,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B27,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B27,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C27  fmt #,##0
        values: C=730.9855713
[28] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1997
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B28,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B28,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B28,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C28  fmt #,##0
        values: C=727.550785
[29] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1996
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B29,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B29,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B29,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C29  fmt #,##0
        values: C=724.9509752
[30] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1995
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B30,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B30,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B30,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C30  fmt #,##0
        values: C=722.52396
[31] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1994
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B31,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B31,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B31,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C31  fmt #,##0
        values: C=721.5301617
[32] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1993
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B32,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B32,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B32,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C32  fmt #,##0
        values: C=720.6049047
[33] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1992
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B33,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B33,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B33,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C33  fmt #,##0
        values: C=716.9939759
[34] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1991
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B34,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B34,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B34,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C34  fmt #,##0
        values: C=712.891185
[35] A="Sum of= Ischemic heart disease, Stroke, Hypertensive heart disease"
    B  entered values: B=1990
    C  =SUM(SUMIF('5.1 DALY rate - Stroke'!$H:$H,B35,'5.1 DALY rate - Stroke'!$I:$I),SUMIF('5.2 DALY rate - Hypertensive He'!$H:$H,B35,'5.2 DALY rate - Hypertensive He'!$I:$I),SUMIF('5.3 DALY rate - Ischemic Heart '!$H:$H,B35,'5.3 DALY rate - Ischemic Heart '!$I:$I))   <- as written in C35  fmt #,##0
        values: C=709.2925655
```
