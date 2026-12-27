# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cost per dispenser per year, during grant"
[2] B="Malawi" | C="Uganda" | D="Kenya" | E="Source"
[3] A="# of dispensers, 2019" | E=""The average number of dispensers present in 2019 is 18,003 dispensers in Kenya, 5,302 dispensers in Uganda, and 3,728 dispensers in Malawi. These figures vary slightly from the figures we previously reported because they provide a monthly average of the number of dispensers present in 2019 rather than a snapshot of the number of dispensers present in December 2019" Evidence Action staff, email to…"
    B:D  entered values: B=3743, C=5389, D=18003  fmt #,##0
[4] A="Current Dispensers for Safe Water footprint"
[5] A="# maintenance years" | E=""The grant covers maintenance of the current footprint for four years in Malawi and Uganda and three years in Kenya" GiveWell, Evidence Action's Dispensers for Safe Water program – General Support (January 2022)"
    B:D  entered values: B=4, C=4, D=3  fmt #,##0
[6] A="Maintenance costs" | E=""Grant size" tab"
    B:D  ='Grant size'!C7   <- as written in B6  fmt "$"#,##0
        values: B=6242251, C=7600052.76, D=10118021.5
[7] A="Exit cost" | E=""Grant size" tab, "Source: Summary" tab"
    B:C  ='Grant size'!C10   <- as written in B7  fmt "$"#,##0
        values: B=2684592.596, C=3173339.521
[8] A="Exit phase, full scale and adherence equivalent dispenser years" [note] | E="GiveWell, Copy of DSW expansion model, 2021 (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B5")   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.245833333
    C  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "C5")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.245833333
[9] A="Current footprint, cost per dispenser year" [note] | E="Calc"
    B  =((B6+B7)/(B5+B8))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3")   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=456.4650531
    C  =((C6+C7)/(C5+C8))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=387.3452743
[11] A="New footprint (expansion)"
[12] A="# new dispensers per country" | E="DSW 2023 M&E"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/15LJvjsE_PaqLE3WpjS_IdKIB0tnMidulllPIiXlOJ-Q/", "Summary of program indicators for lookback!I3")-B3   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=12202
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/15LJvjsE_PaqLE3WpjS_IdKIB0tnMidulllPIiXlOJ-Q/", "Summary of program indicators for lookback!H3")-C3   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=12514
    D  =18910-D3   <- as written in D12  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=907
[13] A="Scale up cost" | E="Source: "Summary" tab. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing …"
    B:C  ='Source Summary'!B6-100000   <- as written in B13  fmt "$"#,##0
        values: B=5266821.8, C=5416885.22
    D  entered values: D=0  fmt "$"#,##0
[14] A="Scale up phase, full scale and adherence equivalent dispenser/years" | E="MC_copy of expansion model (unpublished)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B4")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.2532275794
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "c4")   <- Google-only formula recovered from the export wrapper, as in C14; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2022486111
    D  entered values: D=0
[15] A="Maintenance costs" | E=""Grant size" tab. Calc. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing…"
    B:C  ='Grant size'!C8-100000   <- as written in B15  fmt "$"#,##0
        values: B=13149095.2, C=12346076.5
    D  entered values: D=0  fmt "$"#,##0
[16] A="Exit cost" | E=""Grant size" tab"
    B:C  ='Grant size'!C11   <- as written in B16  fmt "$"#,##0
        values: B=5180011, C=4862397
    D  entered values: D=0  fmt "$"#,##0
[17] A="Exit phase, full scale and adherence equivalent dispenser years" | E="MC_copy of expansion model (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B5")   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.245833333
    C  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "C5")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.245833333
    D  entered values: D=0
[18] A="New dispensers, cost per dispenser year" [note] | E="Calc"
    B:D  =((B13+B15+B16)/(B14+B17+B5))/(B12)   <- as written in B18  fmt "$"#,##0
        values: B=351.6555785, C=331.8605983, D=0
[19] A="All dispensers, cost per dispenser year"
    D  =D6/(D3+D12)/D5   <- as written in D19  fmt "$"#,##0
        values: D=178.3539839
[21] B="Malawi" | C="Uganda" | D="Kenya"
[22] A="Cost per dispenser year, current footprint" | E="Calc"
    B:C  =B9   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=456.4650531, C=387.3452743
    D  =D19   <- as written in D22  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=178.3539839
[23] A="Cost per dispenser year, new dispensers" | E="Calc"
    B:C  =B18   <- as written in B23  fmt "$"#,##0
        values: B=351.6555785, C=331.8605983
    D  entered values: D=0
[24] A="Evidence Action spending to date, compared to expectations" | E="See this section of our report on the DSW program for more."
    B:D  entered values: B=0.92, C=0.92, D=0.92  fmt 0%
[25] A="Cost per dispenser year, current footprint, adjusted" | E="Calc"
    B:D  =sum(B22*$B$24)   <- as written in B25  fmt "$"#,##0
        values: B=419.9478489, C=356.3576524, D=164.0856652
[26] A="Cost per dispenser year, new dispensers, adjusted" | E="Calc"
    B:D  =sum(B23*$B$24)   <- as written in B26  fmt "$"#,##0
        values: B=323.5231323, C=305.3117504, D=0
[28] A="# old dispensers-years" | E="DSW program and M&E 2021"
    B:D  =B3*(B5+B8)   <- as written in B28  fmt #,##0
        values: B=19635.15417, C=28269.79583, D=54009
[29] A="# new dispensers-years" | E="Calc"
    B:C  =B12*(B14+B5+B17)   <- as written in B29  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=67099.54126, C=68177.29745
    D  =D11*D12*(D14+D5+D17)   <- as written in D29  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=0
[31] A="Weighted average (cost per dispenser year)" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B25:B26,B28:B29)   <- Google-only formula recovered from the export wrapper, as in B31; the stored result is all the export keeps  fmt "$"#,##0
        values: B=345.3519306, C=320.2739144, D=164.0856652
[33] A="Avg. No. of PEOPLE per Household (including <5 children)" | E="DSW 2023 M&E"
    B:D  entered values: B=4.71, C=6.53, D=4.96
[34] A="Avg. No. of Housholds per Dispenser" | E="DSW 2023 M&E"
    B:D  entered values: B=34.97, C=37.79, D=21.1
[36] A="Average ppl per dispenser" | E="Calc"
    B:D  =B33*B34   <- as written in B36  fmt 0
        values: B=164.7087, C=246.7687, D=104.656
[37] A="Average cost per person, per year" | E="Calc"
    B:D  =B31/B36   <- as written in B37  fmt "$"#,##0.00
        values: B=2.096743709, C=1.297870899, D=1.567857219
[38] A="Short term cost per dispenser per year, as a % of long term costs" | E="Calc"
    B:D  =B37/B68   <- as written in B38  fmt 0%
        values: B=1.130032658, C=1.139924498, D=1.044116481
[39] A="Cost per dispenser per year, long term" [note]
[40] B="Malawi" | C="Uganda" | D="Kenya"
[41] A="Current footprint"
[42] A="Maintenance cost, per year" | E="Calc"
    B:C  =B6/B5   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1560562.75, C=1900013.19
    D  ='Source Summary'!D10/4   <- as written in D42  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=3458361.5
[43] A="# maintenance years" | E="Subjective guess."
    B:D  entered values: B=10, C=10, D=10  fmt #,##0
[44] A="Exit cost" | E="Calc"
    B:D  =B7   <- as written in B44  fmt "$"#,##0
        values: B=2684592.596, C=3173339.521, D=
[45] A="Exit phase, full scale and adherence equivalent dispenser years" [note] | E="MC_copy of expansion model (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B5")   <- Google-only formula recovered from the export wrapper, as in B45; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.245833333
    C:D  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "c5")   <- Google-only formula recovered from the export wrapper, as in C45; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.245833333, D=1.245833333
[46] A="Current footprint, cost per dispenser/year" | E="Calc"
    B:C  =((B42*B43+B44)/(B43+B45))/B3   <- as written in B46  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=434.5176896, C=365.8759508
    D  =((D42*D43+D44)/(D43+D45))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!B3")   <- Google-only formula recovered from the export wrapper, as in D46; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=170.8180908
[48] A="New footprint"
[49] A="Scale up cost" | E="Calc. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing to handle this ty…"
    B:C  =('Grant size'!C5-100000)   <- as written in B49  fmt "$"#,##0
        values: B=5266821.8, C=5416885.22
[50] A="Scale up phase, full scale and adherence equivalent dispenser years" | E="MC_copy of expansion model (unpublished)"
    B:C  =B14   <- as written in B50  fmt #,##0.00
        values: B=0.2532275794, C=0.2022486111
[51] A="Maintenance cost, per year" | E="Calc. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing to handle this ty…"
    B:C  =B15/B5-100000   <- as written in B51  fmt "$"#,##0
        values: B=3187273.8, C=2986519.125
[52] A="# maintenance years" | E="Subjective guess"
    B:C  entered values: B=10, C=10  fmt #,##0
[53] A="Exit cost" | E="Calc"
    B:C  =B16   <- as written in B53  fmt "$"#,##0
        values: B=5180011, C=4862397
[54] A="Exit phase, full scale and adherence equivalent dispenser years" | E="MC_copy of expansion model (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B:C  =B17   <- as written in B54  fmt #,##0.00
        values: B=1.245833333, C=1.245833333
[55] A="New dispensers, cost per dispenser/year" | E="Calc"
    B:C  =((B49+B51*B52+B53)/(B50+B52+B54))/(B12)   <- as written in B55  fmt "$"#,##0
        values: B=301.6114742, C=280.218553
[57] B="Malawi" | C="Uganda" | D="Kenya"
[58] A="Cost per dispenser year, current footprint" | E="Calc"
    B:D  =B46   <- as written in B58  fmt "$"#,##0
        values: B=434.5176896, C=365.8759508, D=170.8180908
[59] A="Cost per dispenser year, new dispensers" | E="Calc"
    B:C  =B55   <- as written in B59  fmt "$"#,##0
        values: B=301.6114742, C=280.218553
    D  entered values: D=0
[60] A="Evidence Action spending to date, compared to expectations" | E="See table of spending to date in this section of our report on DSW."
    B:D  entered values: B=0.92, C=0.92, D=0.92  fmt 0%
[61] A="Cost per dispenser year, current footprint, adjusted" | E="Calc"
    B:D  =sum(B58*$B$60)   <- as written in B61  fmt "$"#,##0
        values: B=399.7562744, C=336.6058747, D=157.1526435
[62] A="Cost per dispenser year, new dispensers, adjusted" | E="Calc"
    B:D  =sum(B59*$B$60)   <- as written in B62  fmt "$"#,##0
        values: B=277.4825562, C=257.8010687, D=0
[64] A="# old dispenser-years" | E="DSW program and M&E 2021"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3")*(B43+B45)   <- Google-only formula recovered from the export wrapper, as in B64; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=41924.46667
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3")*(C43+C45)   <- Google-only formula recovered from the export wrapper, as in C64; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=59625.40833
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!B3")*(D43+D45)   <- Google-only formula recovered from the export wrapper, as in D64; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=202458.7375
[65] A="# new dispenser-years" | E="Calc"
    B:D  =B12*(B50+B52+B54)   <- as written in B65  fmt #,##0
        values: B=140311.5413, C=143261.2975, D=0
[67] A="Cost per dispenser year, weighted average" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B61:B62,B64:B65)   <- Google-only formula recovered from the export wrapper, as in B67; the stored result is all the export keeps  fmt "$"#,##0
        values: B=305.6123451, C=280.9606381, D=157.1526435
[68] A="Average cost per person, per year" | E="Calc"
    B:D  =B67/B36   <- as written in B68  fmt "$"#,##0.00
        values: B=1.855471782, C=1.138558651, D=1.501611408
[70] A="Ministries of Health (MoH) costs"
[71] A="MoH costs, per year, per country" | E=""(i) Using a valuation approach alone, we would estimate the in-kind contribution of health workers in Malawi to be up to $138,701 annually. (ii) Using primarily a valuation approach we would estimate the in-kind contribution of chlorine storage in Uganda and Malawi to be up to $45,374 annually for Uganda and up to $11,334 annually for Malawi." (unpublished source)"
    B  =138701+11334   <- as written in B71  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=150035
    C  =45374   <- as written in C71  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=45374
    D  entered values: D=0  fmt "$"#,##0.00
[72] A="Government costs, per person, per year" | E="Calc"
    B  =B71/(B36*IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3"))   <- Google-only formula recovered from the export wrapper, as in B72; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2443431338
    C  =C71/(C36*IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3"))   <- Google-only formula recovered from the export wrapper, as in C72; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.03467985477
    D  entered values: D=0  fmt "$"#,##0.00
[74] A="Recurring vs. one-off costs"
[75] A="Recurring costs per person/year (maintenance)" | E="Calc"
    B:C  =(B42/B3/B36)*(B64/sum(B64:B65))+(B51/(B12)/B36)*(B65/sum(B64:B65))   <- as written in B75  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.803385305, C=1.102786264
    D  =(D42/D3/D36)*(D64/sum(D64:D65))   <- as written in D75  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=1.835529524
[76] A="One off costs per person (set up and exit)" | E="Calc"
    B:C  =(B49+B53)/(B12)/B36   <- as written in B76  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=5.198009679, C=3.32871464
    D  =average(B76:C76)   <- as written in D76  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=4.263362159
[78] A="Cost per dispenser per year, beginning of grant through 2023, GiveWell's best guesses as of 2025" [note]
[79] A="Pre expansion footprint"
[80] A="# of dispensers maintained as of the beginning of the grant" | E="Note that we use the number of dispensers maintained in 2019 as a proxy for the number maintained at the beginning of GiveWell's grant, because Evidence Action did not expand the program between 2019 and 2022"
    B:D  =B3   <- as written in B80  fmt #,##0
        values: B=3743, C=5389, D=18003
[81] A="Number of years dispensers were maintained from the beginning of the grant through the end of 2023" | E="January 2022 to December 2023"
    B:D  entered values: B=2, C=2, D=2
[82] A="Expansion footprint"
[83] A="# new dispensers per country" | E="DSW 2023 M&E"
    B:D  =B12   <- as written in B83  fmt #,##0
        values: B=12202, C=12514, D=907
[84] A="Scale up phase, full scale and adherence equivalent dispenser/years" | E="This parameter accounts for the time it took Evidence Action to install new dispensers. At the time we made the grant, Evidence Action projected installations would be completed by May 2023. In fact, installations were completed in June 2023. Because this difference is so small, we have not updated these calculations since the point we made the initial grant." [note]
    B:D  =B14   <- as written in B84  fmt #,##0.00
        values: B=0.2532275794, C=0.2022486111, D=0
[85] A="Maintenance phase, equivalent dispenser years" | E="Evidence Action completed installations in June 2023. We therefore account for a half year of dispensers operating at full scale, from July to December 2023" [note]
    B:D  =6/12   <- as written in B85
        values: B=0.5, C=0.5, D=0.5
[86] A="Totals"
[87] A="Total dispenser years provided from the beginning of the grant through the end of 2023" | E="Calculation"
    B:D  =SUM(B80*B81)+(B83*(B84+B85))   <- as written in B87  fmt #,##0
        values: B=16676.88292, C=19565.93912, D=36459.5
[88] A="Total costs incurred" | E="Source: Evidence Action, DSW Annual GiveWell report (2023). Available here"
    B  =SUM(6042914+5366822)   <- as written in B88  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=11409736
    C  =SUM(6502407+5516885)   <- as written in C88  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=12019292
    D  =6579522   <- as written in D88  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=6579522
[89] A="Cost per dispenser per year" | E="Calculation"
    B:D  =B88/B87   <- as written in B89  fmt "$"#,##0
        values: B=684.1647838, C=614.2967085, D=180.4611144
[90] A="Average people served per dispenser" | E="Source: DSW 2023 M&E"
    B:D  =B36   <- as written in B90  fmt 0
        values: B=164.7087, C=246.7687, D=104.656
[91] A="Average cost per person, per year" | E="Calculation"
    B:D  =B89/B90   <- as written in B91  fmt "$"#,##0.00
        values: B=4.153786557, C=2.48936234, D=1.724326502
[93] A="Cost per dispenser per year, beginning of grant through 2023, GiveWell's best guesses at the point we made the grant" [note]
[94] A="Pre expansion footprint"
[95] A="# of dispensers maintained as of the beginning of the grant" | E="Note that we use the number of dispensers maintained in 2019 as a proxy for the number maintained at the beginning of GiveWell's grant, because Evidence Action did not expand the program between 2019 and 2022"
    B:D  =B3   <- as written in B95  fmt #,##0
        values: B=3743, C=5389, D=18003
[96] A="Number of years dispensers were maintained from the beginning of the grant through the end of 2023" | E="January 2022 to December 2023"
    B:D  entered values: B=2, C=2, D=2
[97] A="Expansion footprint"
[98] A="# new dispensers per country" | E=""Source: Summary" tab"
    B:C  entered values: B=12000, C=12000  fmt #,##0
[99] A="Scale up phase, full scale and adherence equivalent dispenser/years" | E="MC_copy of expansion model (unpublished)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B4")   <- Google-only formula recovered from the export wrapper, as in B99; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.2532275794
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "c4")   <- Google-only formula recovered from the export wrapper, as in C99; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2022486111
    D  entered values: D=0
[100] A="Maintenance phase, equivalent dispenser years" | E="Evidence Action planned to complete installations in May 2023. We therefore account for 7 months of dispensers operating at full scale, from June to December 2023"
    B:D  =7/12   <- as written in B100  fmt 0.00
        values: B=0.5833333333, C=0.5833333333, D=0.5833333333
[101] A="Totals"
[102] A="Total dispenser years provided from the beginning of the grant through the end of 2023" | E="Calculation"
    B:D  =SUM(B95*B96)+(B98*(B99+B100))   <- as written in B102  fmt #,##0
        values: B=17524.73095, C=20204.98333, D=36006
[103] A="Total costs incurred" | E="Source: Evidence Action, DSW Annual GiveWell report (2023). Available here."
    B  =SUM(6042914+5366822)   <- as written in B103  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=11409736
    C  =SUM(6502407+5516885)   <- as written in C103  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=12019292
    D  =6579522   <- as written in D103  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=6579522
[104] A="Cost per dispenser per year" | E="Calculation"
    B:D  =B103/B102   <- as written in B104  fmt "$"#,##0
        values: B=651.0648312, C=594.8677018, D=182.7340443
[105] A="Average people served per dispenser" | E="Source: GiveWell, Dispensers for Safe Water grant size, costs and room for more funding 2021 (redacted) (public)"
    B:D  entered values: B=181, C=260, D=119
[106] A="Average cost per person, per year"
    B:D  =B104/B105   <- as written in B106  fmt "$"#,##0.00
        values: B=3.597043267, C=2.287952699, D=1.535580204
```
