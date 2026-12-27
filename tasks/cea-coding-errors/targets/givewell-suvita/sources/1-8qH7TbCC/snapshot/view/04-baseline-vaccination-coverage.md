# Baseline vaccination coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="India" | C="Bihar" [note] | D="Maharashtra" [note]
[2] A="DTP-3 rate, NFHS-5" [note]
    B  entered values: B=0.867  fmt 0.0%
    C:D  entered values: C=0.85, D=0.834  fmt 0.00%
[3] A="Vaccination coverage in 2019"
[4] A="BCG"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of live births who received bacille Calmette-Guerin (vaccine against tuberculosis)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B4; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:D  =$B4*(C$2/$B$2)   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9019607843, D=0.884982699
[5] A="DTP1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.94
    C:D  =$B5*(C$2/$B$2)   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9215686275, D=0.9042214533
[6] A="DTP3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.91
    C:D  =$B6*(C$2/$B$2)   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8921568627, D=0.8753633218
[7] A="MCV1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of measles-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B7; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.95
    C:D  =$B7*(C$2/$B$2)   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.931372549, D=0.9138408304
[8] A="HiB3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of Hib-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.91
    C:D  =$B8*(C$2/$B$2)   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8921568627, D=0.8753633218
[9] A="Rotavirus"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=No data
    C:D  =IFERROR((FILTER(#REF!,#REF!=C$1,#REF!=2019,#REF!="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=No data, D=No data
[10] A="PCV3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2019,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.15
    C:D  =$B10*(C$2/$B$2)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1470588235, D=0.1442906574
[11] A="Vaccination coverage in 2018"
[12] A="BCG"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of live births who received bacille Calmette-Guerin (vaccine against tuberculosis)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:D  =$B12*(C$2/$B$2)   <- as written in C12  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9019607843, D=0.884982699
[13] A="DTP1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.93
    C:D  =$B13*(C$2/$B$2)   <- as written in C13  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9117647059, D=0.8946020761
[14] A="DTP3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:D  =$B14*(C$2/$B$2)   <- as written in C14  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8823529412, D=0.8657439446
[15] A="MCV1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of measles-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.93
    C:D  =$B15*(C$2/$B$2)   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9117647059, D=0.8946020761
[16] A="HiB3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of Hib-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:D  =$B16*(C$2/$B$2)   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8823529412, D=0.8657439446
[17] A="Rotavirus"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=No data
    C:D  =IFERROR((FILTER(#REF!,#REF!=C$1,#REF!=2019,#REF!="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=No data, D=No data
[18] A="PCV3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2018,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.06
    C:D  =$B18*(C$2/$B$2)   <- as written in C18  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.05882352941, D=0.05771626298
[19] A="Vaccination coverage in 2017"
[20] A="BCG"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of live births who received bacille Calmette-Guerin (vaccine against tuberculosis)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:D  =$B20*(C$2/$B$2)   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9019607843, D=0.884982699
[21] A="DTP1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.92
    C:D  =$B21*(C$2/$B$2)   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.9019607843, D=0.884982699
[22] A="DTP3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.89
    C:D  =$B22*(C$2/$B$2)   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8725490196, D=0.8561245675
[23] A="MCV1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of measles-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:D  =$B23*(C$2/$B$2)   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8823529412, D=0.8657439446
[24] A="HiB3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of Hib-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B24; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.89
    C:D  =$B24*(C$2/$B$2)   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8725490196, D=0.8561245675
[25] A="Rotavirus"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B25; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=No data
    C:D  =IFERROR((FILTER(#REF!,#REF!=C$1,#REF!=2019,#REF!="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in C25; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=No data, D=No data
[26] A="PCV3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2017,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B26; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:D  =$B26*(C$2/$B$2)   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0
[27] A="Vaccination coverage in 2016"
[28] A="BCG"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of live births who received bacille Calmette-Guerin (vaccine against tuberculosis)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B28; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.89
    C:D  =$B28*(C$2/$B$2)   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8725490196, D=0.8561245675
[29] A="DTP1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.91
    C:D  =$B29*(C$2/$B$2)   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8921568627, D=0.8753633218
[30] A="DTP3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.88
    C:D  =$B30*(C$2/$B$2)   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.862745098, D=0.8465051903
[31] A="MCV1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of measles-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B31; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.88
    C:D  =$B31*(C$2/$B$2)   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.862745098, D=0.8465051903
[32] A="HiB3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of Hib-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B32; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.8
    C:D  =$B32*(C$2/$B$2)   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.7843137255, D=0.769550173
[33] A="Rotavirus"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=No data
    C:D  =IFERROR((FILTER(#REF!,#REF!=C$1,#REF!=2019,#REF!="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in C33; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=No data, D=No data
[34] A="PCV3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2016,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B34; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:D  =$B34*(C$2/$B$2)   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0
[35] A="Vaccination coverage in 2015"
[36] A="BCG"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of live births who received bacille Calmette-Guerin (vaccine against tuberculosis)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.87
    C:D  =$B36*(C$2/$B$2)   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8529411765, D=0.8368858131
[37] A="DTP1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B37; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.9
    C:D  =$B37*(C$2/$B$2)   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8823529412, D=0.8657439446
[38] A="DTP3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of DTP-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B38; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.87
    C:D  =$B38*(C$2/$B$2)   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8529411765, D=0.8368858131
[39] A="MCV1"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the first dose of measles-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B39; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.87
    C:D  =$B39*(C$2/$B$2)   <- as written in C39  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.8529411765, D=0.8368858131
[40] A="HiB3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of Hib-containing vaccine")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B40; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.45
    C:D  =$B40*(C$2/$B$2)   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.4411764706, D=0.4328719723
[41] A="Rotavirus"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=No data
    C:D  =IFERROR((FILTER(#REF!,#REF!=C$1,#REF!=2015,#REF!="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose depending on vaccine used)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in C41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: C=No data, D=No data
[42] A="PCV3"
    B  =IFERROR((FILTER('UNICEF data'!$E$2:$E$676,'UNICEF data'!$A$2:$A$676=B$1,'UNICEF data'!$D$2:$D$676=2015,'UNICEF data'!$B$2:$B$676="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV)")/100),"No data")   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0
    C:D  =$B42*(C$2/$B$2)   <- as written in C42  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0, D=0
[43] A="Average vaccination coverage 2015-2019"
[44] A="BCG"
    B:D  =IFERROR(AVERAGE(B4,B12,B20,B28,B36), "No data")   <- as written in B44  fmt 0%
        values: B=0.904, C=0.8862745098, D=0.8695916955
[45] A="DTP1"
    B:D  =IFERROR(AVERAGE(B5,B13,B21,B29,B37), "No data")   <- as written in B45  fmt 0%
        values: B=0.92, C=0.9019607843, D=0.884982699
[46] A="DTP3"
    B:D  =IFERROR(AVERAGE(B6,B14,B22,B30,B38), "No data")   <- as written in B46  fmt 0%
        values: B=0.89, C=0.8725490196, D=0.8561245675
[47] A="MCV1"
    B:D  =IFERROR(AVERAGE(B7,B15,B23,B31,B39), "No data")   <- as written in B47  fmt 0%
        values: B=0.906, C=0.8882352941, D=0.8715155709
[48] A="HiB3"
    B:D  =IFERROR(AVERAGE(B8,B16,B24,B32,B40), "No data")   <- as written in B48  fmt 0%
        values: B=0.79, C=0.7745098039, D=0.7599307958
[49] A="Rotavirus"
    B:D  =IFERROR(AVERAGE(B9,B17,B25,B33,B41), 0)   <- as written in B49  fmt 0%
        values: B=0, C=0, D=0
[50] A="PCV3"
    B:D  =IFERROR(AVERAGE(B10,B18,B26,B34,B42), AVERAGE(B6,B14,B22,B30,B38,B46))   <- as written in B50  fmt 0%
        values: B=0.042, C=0.04117647059, D=0.04040138408
[51] A="Coverage adjusted for vaccines with multiple doses"
[52] A="PCV (3 doses)"
    B:D  =B50+((B$45-B50)*$B$64)   <- as written in B52  fmt 0%
        values: B=0.63465, C=0.6222058824, D=0.6104937716
[53] A="DTP (3 doses)"
    B:D  =B46+((B$45-B46)*$B$64)   <- as written in B53  fmt 0%
        values: B=0.91025, C=0.8924019608, D=0.8756038062
[54] A="HiB (3 doses)"
    B:D  =B48+((B$45-B48)*$B$64)   <- as written in B54  fmt 0%
        values: B=0.87775, C=0.8605392157, D=0.8443408304
[55] A="Measles"
    B:D  =B47   <- as written in B55  fmt 0%
        values: B=0.906, C=0.8882352941, D=0.8715155709
[56] A="BCG"
    B:D  =B44   <- as written in B56  fmt 0%
        values: B=0.904, C=0.8862745098, D=0.8695916955
[57] A="Rotavirus"
    B:D  =B49   <- as written in B57  fmt 0%
        values: B=0, C=0, D=0
[58] A="Summary"
[59] A="Vaccine efficacy weighted by coverage"
    B:D  =SUMPRODUCT('Vaccine efficacy'!B3:B8,'Vaccine efficacy'!B31:B36,B52:B57)   <- as written in B59  fmt 0%
        values: B=0.6212863457, C=0.6091042605, D=0.5976387686
[60] A="Vaccine efficacy with 100% coverage"
    B:D  =SUMPRODUCT('Vaccine efficacy'!B3:B8,'Vaccine efficacy'!B31:B36)   <- as written in B60  fmt 0%
        values: B=0.7492276947, C=0.7492276947, D=0.7492276947
[61] A="Weighted coverage rate"
    B:D  =AVERAGE.WEIGHTED(B52:B57,'Vaccine efficacy'!B38:B43)   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  fmt 0%
        values: B=0.8292356918, C=0.8059597969, D=0.8199787303
[62] A="Effective coverage rate"
    B:D  =B59/B60   <- as written in B62  fmt 0.000%
        values: B=0.8292356918, C=0.8129761684, D=0.7976730876
[64] A="Percent of vaccine efficacy for those receiving 1 but not 3 doses"
    B  =average(0.4,0.95)   <- as written in B64  fmt 0%
        values: B=0.675
```
