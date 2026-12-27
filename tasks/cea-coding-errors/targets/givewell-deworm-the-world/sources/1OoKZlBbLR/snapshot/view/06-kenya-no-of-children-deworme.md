# Kenya - No. of children deworme

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Kenya"
[2] C="Year 3 (2014-15)" | D="Year 4 (2015-16)" | E="Year 5 (2016-17)" | F="Year 6 (2017-18)" | G="Year 7 (2018-19)" | H="Year 8 (2019-20)" | I="Year 9 (2020-21)" [note]
[3] A="Reported numbers of children dewormed" | G="Analysis not conducted for 2018-19 because previous years' results had been highly consistent and we did not expect including this data to significantly update our estimate." | H="Analysis not conducted for 2019-20 because the deworming campaign was heavily disrupted by the coronavirus pandemic and data was therefore not comparable to previous years." [note]
[4] B="Total children reported dewormed (including enrolled and unenrolled school-aged and preschool-aged children)"
    C:F  entered values: C=6167847, D=6418934, E=5973386, F=6360900  fmt #,##0
    I  ='Kenya targets and treatment num'!BJ49   <- as written in I4  fmt #,##0
        values: I=6413164
    G:H  EMPTY (no value, no formula)
[6] A="Targeted populations"
[7] B="Total children targeted (including enrolled and unenrolled school-aged and preschool-aged children)"
    C:D,F  entered values: C=7469046, D=8071383, F=7881705  fmt #,##0
    E  ='2018 Kenya targets and treatmen'!AF43   <- as written in E7  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=7481655
    I  ='Kenya targets and treatment num'!BI49   <- as written in I7  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=7366667
    G:H  EMPTY (no value, no formula)
[9] A="Adjustment method"
[10] B="Proportion of schools that were implementing deworming on unannounced visits" | E:F="N/A" [note] | I="N/A" [note]
    C:D  entered values: C=0.992, D=0.993  fmt 0%
[11] B="Proportion of children interviewed during coverage validation who reported receiving deworming tablets"
    C:F  entered values: C=0.953, D=0.93, E=0.82, F=0.84  fmt 0%
    I  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1rvdlW8zYqVWeC_boJpYBxSWu2AFc7rtUsqtbnmEwHZs/edit#gid=1951889191", "'Results (Nigeria, Pakistan, Kenya 2021 CV)'!G32")   <- Google-only formula recovered from the export wrapper, as in I11; the stored result is all the export keeps  fmt 0%
        values: I=0.7990807841
    G:H  EMPTY (no value, no formula)
[12] B="Adjustment factor"
    C:D  =1-((C4/C7)-(C10*C11))/(C4/C7)   <- as written in C12  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=1.144817119, D=1.161227314
    E:F,I  =1-((E4/E7)-(E11))/(E4/E7)   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=1.027048495, F=1.040832618, I=0.9178873396
    G:H  EMPTY (no value, no formula)
[14] A="Adjusted numbers of children dewormed"
[15] B="Adjusted number of children dewormed"
    C:F  =C4*C12   <- as written in C15  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=7061056.831, D=7453841.487, E=6134957.1, F=6620632.2
    I  =sum(I4*I12)   <- as written in I15  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=5886562.042
    G:H  EMPTY (no value, no formula)
[17] A="Sources" | H="Deworm the World, Cost per Child Analysis Guide 2020: Deworm the World Initiative (unpublished)" | I="Deworm the World monitoring summary [2022], Results (Nigeria, Pakistan, Kenya 2021 CV) sheet"
    C  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Kenya_STH_and_Schistosomiasis_Treatment_Report_Year_3_2015.xlsx","Deworm the World, Kenya STH and Schistosomiasis Treatment Report Year 3 2015")   <- as written in C17  (pattern 1 of 4 in this row)
        values: C=Deworm the World, Kenya STH and Schistos…
    D  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Kenya_STH_and_Schistosomiasis_Treatment_Report_Year_4_2016.xlsx","Deworm the World, Kenya STH and Schistosomiasis Treatment Report Year 4 2016")   <- as written in D17  (pattern 2 of 4 in this row)
        values: D=Deworm the World, Kenya STH and Schistos…
    E  =HYPERLINK("https://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Kenya_NSBD_Program_Report_Year_5.pdf","Deworm the World, Kenya NSBD Program Report Year 5")   <- as written in E17  (pattern 3 of 4 in this row)
        values: E=Deworm the World, Kenya NSBD Program Rep…
    F  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_target_and_treatment_figures_2018.xlsx","Deworm the World target and treatment figures 2018")   <- as written in F17  (pattern 4 of 4 in this row)
        values: F=Deworm the World target and treatment fi…
[18]
    C:E  =HYPERLINK("https://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Kenya_NSBDP_PMCV_Trends_Years_2-5_CIFF.pdf","Deworm the World, Kenya NSBDP PMCV Trends, Years 2-5, CIFF")   <- as written in C18  (pattern 1 of 3 in this row)
        values: C=Deworm the World, Kenya NSBDP PMCV Trend…, D=Deworm the World, Kenya NSBDP PMCV Trend…, E=Deworm the World, Kenya NSBDP PMCV Trend…
    F  =HYPERLINK("files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Kenya_NSBD_PMCV_report_Y6_2018.pdf","Deworm the World, Kenya Year 6 PMCV report")   <- as written in F18  (pattern 2 of 3 in this row)
        values: F=Deworm the World, Kenya Year 6 PMCV repo…
    I  =HYPERLINK("https://docs.google.com/document/d/1Qiv9Bsb_WlelvqwR1DymkXP1lmQL25ZZPXkBh_karKg/edit?usp=sharing","Grace Morgan, Cost-Benefit Analyst, Evidence Action, email to GiveWell, September 12, 2018")   <- as written in I18  (pattern 3 of 3 in this row)
        values: I=Grace Morgan, Cost-Benefit Analyst, Evid…
    G:H  EMPTY (no value, no formula)
[19] I="Deworm the World, Cost per Child Analysis Guide 2021: Deworm the World Initiative"
    C:D  =HYPERLINK("https://docs.google.com/document/d/1qVZyBK8uwHzdlM06iNwF3QSVysTEuWOL_JQwU5YDKEk/edit","Grace Morgan, Cost-Benefit Analyst, Evidence Action, email to GiveWell, August 3, 2018")   <- as written in C19
        values: C=Grace Morgan, Cost-Benefit Analyst, Evid…, D=Grace Morgan, Cost-Benefit Analyst, Evid…
[20]
    C:E  =HYPERLINK("https://docs.google.com/document/d/1Qiv9Bsb_WlelvqwR1DymkXP1lmQL25ZZPXkBh_karKg/edit?usp=sharing","Grace Morgan, Cost-Benefit Analyst, Evidence Action, email to GiveWell, September 12, 2018")   <- as written in C20
        values: C=Grace Morgan, Cost-Benefit Analyst, Evid…, D=Grace Morgan, Cost-Benefit Analyst, Evid…, E=Grace Morgan, Cost-Benefit Analyst, Evid…
[21] C="Kenya targets and treatment numbers sheet"
```
