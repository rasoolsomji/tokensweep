# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Cost per dispenser per year, during grant"
[2] B="Malawi" | C="Uganda" | D="Kenya" | E="Source"
[3] A="# of dispensers, 2019" | E="Dispensers for Safe Water 2019 monitoring data analysis, shared with GiveWell in July and Oct 2021. country program weighted average"
    B:D  entered values: B=3743, C=5389, D=17754  fmt #,##0
[4] A="Current Dispensers for Safe Water footprint"
[5] A="# maintenance years" | E=""The grant covers maintenance of the current footprint for four years in Malawi and Uganda and three years in Kenya" GiveWell, Evidence Action's Dispensers for Safe Water program – General Support (January 2022)"
    B:D  entered values: B=4, C=4, D=3  fmt #,##0
[6] A="Maintenance costs" | E=""Grant size" tab"
    B:D  ='Grant size'!C7   <- as written in B6  fmt "$"#,##0
        values: B=6242251, C=7600052.76, D=10118021.5
[7] A="Exit cost" | E=""Grant size" tab, "Source: Summary" tab"
    B:C  ='Grant size'!C10   <- as written in B7  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2684592.596, C=3173339.521
    D  ='Source Summary'!D11   <- as written in D7  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=5949322.926
[8] A="Exit phase, full scale and adherence equivalent dispenser years" [note] | E="GiveWell, Copy of DSW expansion model, 2021 (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B5")   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.245833333
    C  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "C5")   <- Google-only formula recovered from the export wrapper, as in C8; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.245833333
[9] A="Current footprint, cost per dispenser year" [note] | E="Calc"
    B  =((B6+B7)/(B5+B8))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3")   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=456.4650531
    C  =((C6+C7)/(C5+C8))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3")   <- Google-only formula recovered from the export wrapper, as in C9; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=387.3452743
    D  =((D6+D7)/(D5+D8))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!B3")   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=297.4938331
[11] A="New footprint (expansion)"
[12] A="# new dispensers per country" | E="Source: Summary' tab: "4 year + exit scenario 12,000 new dispensers per country (24,000 total)""
    B:C  entered values: B=12000, C=12000  fmt #,##0
[13] A="Scale up cost" | E="Source: "Summary" tab. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing …"
    B:C  ='Source Summary'!B6-100000   <- as written in B13  fmt "$"#,##0
        values: B=5266821.8, C=5416885.22
[14] A="Scale up phase, full scale and adherence equivalent dispenser/years" | E="MC_copy of expansion model (unpublished)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B4")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=0.2532275794
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "c4")   <- Google-only formula recovered from the export wrapper, as in C14; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=0.2022486111
[15] A="Maintenance costs" | E=""Grant size" tab. Calc. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing…"
    B:C  ='Grant size'!C8-100000   <- as written in B15  fmt "$"#,##0
        values: B=13149095.2, C=12346076.5
[16] A="Exit cost" | E=""Grant size" tab"
    B:C  ='Grant size'!C11   <- as written in B16  fmt "$"#,##0
        values: B=5180011, C=4862397
[17] A="Exit phase, full scale and adherence equivalent dispenser years" | E="MC_copy of expansion model (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B5")   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.245833333
    C  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "C5")   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.245833333
[18] A="New dispensers, cost per dispenser year" [note] | E="Calc"
    B:C  =((B13+B15+B16)/(B14+B17+B5))/(B12)   <- as written in B18  fmt "$"#,##0
        values: B=357.5751141, C=346.0752939
[20] B="Malawi" | C="Uganda" | D="Kenya"
[21] A="Cost per dispenser year, current footprint" | E="Calc"
    B:D  =B9   <- as written in B21  fmt "$"#,##0
        values: B=456.4650531, C=387.3452743, D=297.4938331
[22] A="Cost per dispenser year, new dispensers" | E="Calc"
    B:C  =B18   <- as written in B22  fmt "$"#,##0
        values: B=357.5751141, C=346.0752939
    D  entered values: D=0
[24] A="# old dispensers-years" | E="DSW program and M&E 2021"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3")*(B5+B8)   <- Google-only formula recovered from the export wrapper, as in B24; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=19556.46667
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3")*(C5+C8)   <- Google-only formula recovered from the export wrapper, as in C24; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=27813.40833
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!B3")*(D5+D8)   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=54009
[25] A="# new dispensers-years" | E="Calc"
    B:C  =B12*(B14+B5+B17)   <- as written in B25  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=65988.73095, C=65376.98333
    D  =D11*D12*(D14+D5+D17)   <- as written in D25  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=0
[27] A="Weighted average (cost per dispenser year)" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B21:B22,B24:B25)   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  fmt "$"#,##0
        values: B=380.1823188, C=358.3926455, D=297.4938331
[29] A="Avg. No. of PEOPLE per Household (including <5 children), 2019" | E="DSW program and M&E 2021"
    B:D  entered values: B=4.6, C=5.8, D=5.18
[30] A="Avg. No. of Housholds per Dispenser, 2019" | E="DSW program and M&E 2021"
    B:D  entered values: B=39.43, C=44.85, D=23.06
[32] A="Average ppl per dispenser" | E="Calc"
    B:D  =B29*B30   <- as written in B32  fmt 0
        values: B=181.378, C=260.13, D=119.4508
[33] A="Average cost per person, per year" | E="Calc"
    B:D  =B27/B32   <- as written in B33  fmt "$"#,##0.00
        values: B=2.096077357, C=1.37774438, D=2.490513526
[34] A="Short term cost per dispenser per year, as a % of long term costs" | E="Calc"
    B:D  =B33/B61   <- as written in B34  fmt 0%
        values: B=1.128527514, C=1.132967533, D=1.485957568
[35] A="Cost per dispenser per year, long term" [note]
[36] B="Malawi" | C="Uganda" | D="Kenya"
[37] A="Current footprint"
[38] A="Maintenance cost, per year" | E="Calc"
    B:C  =B6/B5   <- as written in B38  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=1560562.75, C=1900013.19
    D  ='Source Summary'!D10/4   <- as written in D38  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: D=3458361.5
[39] A="# maintenance years" | E="Subjective guess."
    B:D  entered values: B=10, C=10, D=10  fmt #,##0
[40] A="Exit cost" | E="Calc"
    B:D  =B7   <- as written in B40  fmt "$"#,##0
        values: B=2684592.596, C=3173339.521, D=5949322.926
[41] A="Exit phase, full scale and adherence equivalent dispenser years" [note] | E="MC_copy of expansion model (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "B5")   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.245833333
    C:D  =11/12+IMPORTRANGE("https://docs.google.com/spreadsheets/d/1v3XoMNLT4G4iyb_2ROff3Oc-Mn0NNdGNq0TInizK5Nk/edit#gid=0", "c5")   <- Google-only formula recovered from the export wrapper, as in C41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=1.245833333, D=1.245833333
[42] A="Current footprint, cost per dispenser/year" | E="Calc"
    B  =((B38*B39+B40)/(B39+B41))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3")   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=436.2660172
    C  =((C38*C39+C40)/(C39+C41))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3")   <- Google-only formula recovered from the export wrapper, as in C42; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=371.8795735
    D  =((D38*D39+D40)/(D39+D41))/IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!B3")   <- Google-only formula recovered from the export wrapper, as in D42; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=200.203451
[44] A="New footprint"
[45] A="Scale up cost" | E="Calc. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing to handle this ty…"
    B:C  =('Grant size'!C5-100000)   <- as written in B45  fmt "$"#,##0
        values: B=5266821.8, C=5416885.22
[46] A="Scale up phase, full scale and adherence equivalent dispenser years" | E="MC_copy of expansion model (unpublished)"
    B:C  =B14   <- as written in B46  fmt #,##0.00
        values: B=0.2532275794, C=0.2022486111
[47] A="Maintenance cost, per year" | E="Calc. Subtracting $100k from Malawi and Uganda ($200k total) to account for increased management costs needed during the initial grant period to prepare for future scale up. Source: "Is the DSW management/country team as designed set DSW up for 6-10x expansion next year? If not, provide a rough budget for that cost. We think we would need an additional $200k per year for staffing to handle this ty…"
    B:C  =B15/B5-100000   <- as written in B47  fmt "$"#,##0
        values: B=3187273.8, C=2986519.125
[48] A="# maintenance years" | E="Subjective guess"
    B:C  entered values: B=10, C=10  fmt #,##0
[49] A="Exit cost" | E="Calc"
    B:C  =B16   <- as written in B49  fmt "$"#,##0
        values: B=5180011, C=4862397
[50] A="Exit phase, full scale and adherence equivalent dispenser years" | E="MC_copy of expansion model (unpublished). Assumes full scale and adherence for the 11 months (when DSW would be discussing alternative water treatment option with the communities served) and then decreased scale/adherence afterwards, as DSW de-installs dispensers. See note for quote." [note]
    B:C  =B17   <- as written in B50  fmt #,##0.00
        values: B=1.245833333, C=1.245833333
[51] A="New dispensers, cost per dispenser/year" | E="Calc"
    B:C  =((B45+B47*B48+B49)/(B46+B48+B50))/(B12)   <- as written in B51  fmt "$"#,##0
        values: B=306.6886006, C=292.2212477
[53] B="Malawi" | C="Uganda" | D="Kenya"
[54] A="Cost per dispenser year, current footprint" | E="Calc"
    B:D  =B42   <- as written in B54  fmt "$"#,##0
        values: B=436.2660172, C=371.8795735, D=200.203451
[55] A="Cost per dispenser year, new dispensers" | E="Calc"
    B:C  =B51   <- as written in B55  fmt "$"#,##0
        values: B=306.6886006, C=292.2212477
    D  entered values: D=0
[57] A="# old dispenser-years" | E="DSW program and M&E 2021"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3")*(B39+B41)   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=41924.46667
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3")*(C39+C41)   <- Google-only formula recovered from the export wrapper, as in C57; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: C=59625.40833
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!B3")*(D39+D41)   <- Google-only formula recovered from the export wrapper, as in D57; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=202458.7375
[58] A="# new dispenser-years" | E="Calc"
    B:D  =B12*(B46+B48+B50)   <- as written in B58  fmt #,##0
        values: B=137988.731, C=137376.9833, D=0
[60] A="Cost per dispenser year, weighted average" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B54:B55,B57:B58)   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  fmt "$"#,##0
        values: B=336.8835177, C=316.3309052, D=200.203451
[61] A="Average cost per person, per year" | E="Calc"
    B:D  =B60/B32   <- as written in B61  fmt "$"#,##0.00
        values: B=1.857356006, C=1.216049303, D=1.676032735
[63] A="Ministries of Health (MoH) costs"
[64] A="MoH costs, per year, per country" | E=""(i) Using a valuation approach alone, we would estimate the in-kind contribution of health workers in Malawi to be up to $138,701 annually. (ii) Using primarily a valuation approach we would estimate the in-kind contribution of chlorine storage in Uganda and Malawi to be up to $45,374 annually for Uganda and up to $11,334 annually for Malawi." (unpublished source)"
    B  =138701+11334   <- as written in B64  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=150035
    C  =45374   <- as written in C64  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=45374
    D  entered values: D=0  fmt "$"#,##0.00
[65] A="Government costs, per person, per year" | E="Calc"
    B  =B64/(B32*IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!D3"))   <- Google-only formula recovered from the export wrapper, as in B65; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=0.2218871082
    C  =C64/(C32*IMPORTRANGE("https://docs.google.com/spreadsheets/d/1LmUUtZbCH6-cmxAA1RKH3FPTUtwVHLXQj94KbIiqnXo/edit#gid=0", "Program_key figures!C3"))   <- Google-only formula recovered from the export wrapper, as in C65; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=0.03289856102
    D  entered values: D=0  fmt "$"#,##0.00
[67] A="Recurring vs. one-off costs"
[68] A="Recurring costs per person/year (maintenance)" | E="Calc"
    B:C  =(B38/B3/B32)*(B57/sum(B57:B58))+(B47/(B12)/B32)*(B58/sum(B57:B58))   <- as written in B68  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1.658790838, C=1.077390327
    D  =(D38/D3/D32)*(D57/sum(D57:D58))   <- as written in D68  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=1.630741448
[69] A="One off costs per person (set up and exit)" | E="Calc"
    B:C  =(B45+B49)/(B12)/B32   <- as written in B69  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=4.799751899, C=3.29299524
    D  =average(B69:C69)   <- as written in D69  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: D=4.046373569
```
