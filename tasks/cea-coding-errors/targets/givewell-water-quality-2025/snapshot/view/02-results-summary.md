# Results summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Best-guess cost-effectiveness estimates as of 2025, whole grant term"
[2] B="Kenya" | C="Uganda" | D="Malawi" | E="Overall"
[3] A="Cost-effectiveness estimate (grant)" [note]
    B:D  =DSW!B129   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.269041757, C=5.452890811, D=5.386377323
    E  =average.weighted(B3:D3, B5:D5)   <- Google-only formula recovered from the export wrapper, as in E3; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=5.275528028
[4] A="Cost-effectiveness estimate (long term)" [note]
    B:D  ='DSW_long term'!B128   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.274850169, C=6.147170609, D=6.019653484
    E  =AVERAGE.WEIGHTED(B4:D4, B5:D5)   <- Google-only formula recovered from the export wrapper, as in E4; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=5.85702974
[5] A="Spending per country"
    B:D  entered values: B=8030291, C=28324135, D=27593592  fmt "$"#,##0
    E  =SUM(B5:D5)   <- as written in E5  fmt "$"#,##0
        values: E=63948018
[6] A="Deaths averted" [note]
    B:D  =SUM(DSW!B11+DSW!B26)/100000/DSW!B57*SUM(1+DSW!B89)*SUM(1+'DSW Simple CEA'!I38)*B5   <- as written in B6  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=702.6881553, C=3547.863233, D=3383.628419
    E  =SUM(B6:D6)   <- as written in E6  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=7634.179808
[7] A="Cost per death averted"
    B:E  =B5/B6   <- as written in B7  fmt "$"#,##0
        values: B=11427.95839, C=7983.434856, D=8155.030217, E=8376.540717
[9] A="Estimates excluding adjustment for alternative data on chlorination rates"
[10] B="Kenya" | C="Uganda" | D="Malawi" | E="Overall"
[11] A="Cost-effectiveness estimate (grant)" [note]
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1FtLmBfFnA1xykunvIESqY4y65OFJeUy4BgfvBbc-cQM/","'Results summary'!B3")   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=6.43752688
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1FtLmBfFnA1xykunvIESqY4y65OFJeUy4BgfvBbc-cQM/","'Results summary'!C3")   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: C=7.474844233
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1FtLmBfFnA1xykunvIESqY4y65OFJeUy4BgfvBbc-cQM/","'Results summary'!D3")   <- Google-only formula recovered from the export wrapper, as in D11; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: D=7.46788034
    E  =average.weighted(B11:D11, B13:D13)   <- Google-only formula recovered from the export wrapper, as in E11; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: E=7.341577882
[12] A="Cost-effectiveness estimate (long term)" [note]
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1FtLmBfFnA1xykunvIESqY4y65OFJeUy4BgfvBbc-cQM/","'Results summary'!B4")   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=6.44628571
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1FtLmBfFnA1xykunvIESqY4y65OFJeUy4BgfvBbc-cQM/","'Results summary'!C4")   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: C=8.455180836
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1FtLmBfFnA1xykunvIESqY4y65OFJeUy4BgfvBbc-cQM/","'Results summary'!D4")   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: D=8.375020204
    E  =AVERAGE.WEIGHTED(B12:D12, B13:D13)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: E=8.168323905
[13] A="Spending per country"
    B:E  =B5/$E$5   <- as written in B13  fmt 0%
        values: B=0.1255752915, C=0.4429243608, D=0.4315003477, E=1
[15] A="Best-guess estimates of the impact of program on mortality"
[16] B="Kenya" | C="Uganda" | D="Malawi" | E="Overall"
[17] A="Best estimate of the impact of the program on under-5 mortality"
    B:D  =DSW!B10   <- as written in B17  (pattern 1 of 2 in this row)  fmt 0.0%
        values: B=0.05403290875, C=0.047261873, D=0.07492566748
    E  =average.weighted(B17:D17, B18:D18)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.06004908472
[18] A="Spending per country"
    B:D  =B13   <- as written in B18  fmt 0%
        values: B=0.1255752915, C=0.4429243608, D=0.4315003477
[20] A="Best-guess estimates of under-5 mortality in program areas"
[21] B="Kenya" | C="Uganda" | D="Malawi" | E="Overall"
[22] A="Annual all-cause mortality in under-5s, DSW counties"
    B:D  =DSW!B4   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.01188230598, C=0.01093611839, D=0.01342
    E  =average.weighted(B22:D22, B23:D23)   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.01212673195
[23] A="Spending per country"
    B:D  =B13   <- as written in B23  fmt 0%
        values: B=0.1255752915, C=0.4429243608, D=0.4315003477
[25] A="Best-guess cost-effectiveness estimates at the point GiveWell made the grant, whole grant term"
[26] B="Kenya" | C="Uganda" | D="Malawi" | E="Overall"
[27] A="Cost-effectiveness estimate (grant)" [note]
    B:D  ='DSW estimates as of 2022'!B146   <- as written in B27  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=4.628516597, C=6.261619971, D=7.737402198
    E  =average.weighted(B27:D27, B29:D29)   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=6.693343083
[28] A="Cost-effectiveness estimate (long term)" [note]
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1dxRfhPnTBJ_UYAeoAyVd8u6Orxh4pR9hB3wvdfZcXFs/", "Results summary!B10")   <- Google-only formula recovered from the export wrapper, as in B28; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=4.421618553
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1dxRfhPnTBJ_UYAeoAyVd8u6Orxh4pR9hB3wvdfZcXFs/", "Results summary!C10")   <- Google-only formula recovered from the export wrapper, as in C28; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: C=7.015706986
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1dxRfhPnTBJ_UYAeoAyVd8u6Orxh4pR9hB3wvdfZcXFs/", "Results summary!D10")   <- Google-only formula recovered from the export wrapper, as in D28; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: D=8.657297146
    E  =AVERAGE.WEIGHTED(B28:D28, B29:D29)   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.0
        values: E=7.3983003
[29] A="Spending per country"
    B:D  entered values: B=8030291, C=28324135, D=27593592  fmt "$"#,##0
    E  =SUM(B29:D29)   <- as written in E29  fmt "$"#,##0
        values: E=63948018
[30] A="Deaths averted" [note]
    B:D  ='DSW estimates as of 2022'!B158   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0
        values: B=618.7534719, C=4027.504591, D=4416.868653
    E  =SUM(B30:D30)   <- as written in E30  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=9063.126715
[31] A="Cost per death averted"
    B:E  =B29/B30   <- as written in B31  fmt "$"#,##0
        values: B=12978.17526, C=7032.676031, D=6247.320029, E=7055.845075
[33] A="Estimates of deaths averted, beginning of the grant through 2023"
[34] A="Best-guess estimates as of 2025"
[35] A="Costs projected, 2022 to 2023, whole program" [note]
    B  =6579522   <- as written in B35  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=6579522
    C  =SUM(6502407+5516885)   <- as written in C35  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=12019292
    D  =SUM(6042914+5366822)   <- as written in D35  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=11409736
    E  =SUM(B35:D35)   <- as written in E35  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=30008550
[36] A="Spending per country, 2022 through 2023, costs attributed to GiveWell" [note]
    B:D  =(64723380/77416486)*B35   <- as written in B36  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5500752.161, C=10048624.57, D=9539010.578
    E  =SUM(64723380/77416486)*E35   <- as written in E36  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=25088387.31
[37] A="Deaths averted, 2022 through 2023"
    B:D  ='DSW 2022 to 2023 estimates'!B140   <- as written in B37  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=452.267178, C=753.9213475, D=710.4393261
    E  =SUM(B37:D37)   <- as written in E37  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=1916.627852
[38] A="Implied best-guess estimates at the point GiveWell made the grant" [note]
[39] A="Costs projected, 2022 to 2023, whole program" [note]
    B  =6579522   <- as written in B39  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=6579522
    C  =SUM(6502407+5516885)   <- as written in C39  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=12019292
    D  =SUM(6042914+5366822)   <- as written in D39  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=11409736
    E  =SUM(B39:D39)   <- as written in E39  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=30008550
[40] A="Spending per country, 2022 through 2023, costs attributed to GiveWell" [note]
    B:D  =(64723380/77416486)*B39   <- as written in B40  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5500752.161, C=10048624.57, D=9539010.578
    E  =SUM(64723380/77416486)*E39   <- as written in E40  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=25088387.31
[41] A="Deaths averted, 2022 through 2023"
    B:D  ='DSW 2022 to 2023 estimates as o'!B158   <- as written in B41  (pattern 1 of 2 in this row)  fmt 0
        values: B=430.2561725, C=938.0620449, D=971.0299383
    E  =SUM(B41:D41)   <- as written in E41  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=2339.348156
```
