# ILC&DSW

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Set up/exit costs amortised over 10 yrs of maintenance"
[2] B="Kenya" | C="Uganda" | D="Malawi" | E="Source"
[3] A="ILC CE" | E="Sheet 'ILC_long term'"
    B:D  ='ILC_long term'!B125   <- as written in B3  fmt #,##0.0
        values: B=8.455129906, C=5.978466263, D=12.50466775
[4] A="DSW CE" | E="Sheet 'DSW_long term'"
    B:D  ='DSW_long term'!B126   <- as written in B4  fmt #,##0.0
        values: B=5.257867405, C=6.697837826, D=7.214024375
[5] A="ILC budget for May 2022 grant" | E="Sheet 'ILC_costs'"
    B  ='ILC costs'!$J$65   <- as written in B5  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=6540098.784
    C  ='ILC costs'!$J$74   <- as written in C5  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=7334136.583
    D  ='ILC costs'!$J$83   <- as written in D5  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5680208
[6] A="DSW budget for May 2022 grant" | E="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022"
    B:D  entered values: B=14590006, C=2705923, D=0  fmt "$"#,##0
[7] A="DSW budget for January 2022 grant" | E="DSW grant size, costs and RFMF_2021 (redacted). This does not include the costs of scoping new geographies."
    B:D  entered values: B=8030291, C=28324135, D=27593592  fmt "$"#,##0
[8] A="DSW budget for all grants" | E="Calc"
    B:D  =sum(B6:B7)   <- as written in B8  fmt "$"#,##0
        values: B=22620297, C=31030058, D=27593592
[10] A="CE for this grant, by country" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B3:B4,B5:B6)   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  fmt 0.0
        values: B=6.247470287, C=6.172345995, D=12.50466775
[11] A="CE for this grant, all countries"
    B  =AVERAGE.WEIGHTED(B10,(B5+B6),C10,(C5+C6),D10,(D5+D6))   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt 0.0
        values: B=7.191502286
[13] A="CE for all DSW/ILC grants, by country" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B3,B5,B4,B8)   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  fmt 0.0
        values: B=5.974950011, C=6.560314561, D=8.117196084
[14] A="CE for all DSW/ILC grants, all countries" | E="Calc"
    B  =AVERAGE.WEIGHTED(B13,(B5+B8),C13,C5+C8,D13,D5+D8)   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt 0.0
        values: B=6.904902429
[16] A="Set up/exit costs amortised over grant timeline (4 years of maintenance)"
[17] B="Kenya" | C="Uganda" | D="Malawi" | E="Source"
[18] A="ILC CE" | E="Sheet 'ILC_May22 grant'"
    B:D  ='ILC_May22 grant'!B125   <- as written in B18  fmt #,##0.0
        values: B=7.260163472, C=5.121084368, D=10.73133365
[19] A="DSW CE" | E="Sheet 'DSW_May22 grant'"
    B:C  ='DSW_May22 grant'!B126   <- as written in B19  fmt #,##0.0
        values: B=4.758523135, C=5.332972528
[20] A="ILC budget for May 2022 grant" | E="Sheet 'ILC_costs'"
    B  ='ILC costs'!$J$65   <- as written in B20  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=6540098.784
    C  ='ILC costs'!$J$74   <- as written in C20  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=7334136.583
    D  ='ILC costs'!$J$83   <- as written in D20  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5680208
[21] A="DSW budget for May 2022 grant" | E="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022"
    B:C  entered values: B=14590006, C=2705923  fmt "$"#,##0
[22] A="DSW budget for January 2022 grant" | E="DSW grant size, costs and RFMF_2021 (redacted) (public). This does not include the costs of scoping new geographies."
    B:D  entered values: B=8030291, C=28324135, D=27593592  fmt "$"#,##0
[23] A="DSW budget for all grants" | E="Calc"
    B:D  =sum(B21:B22)   <- as written in B23  fmt "$"#,##0
        values: B=22620297, C=31030058, D=27593592
[25] A="CE for this grant, by country" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B18:B19,B20:B21)   <- Google-only formula recovered from the export wrapper, as in B25; the stored result is all the export keeps  fmt 0.0
        values: B=5.532820049, C=5.178190906, D=10.73133365
[26] A="CE for this grant, all countries"
    B  =AVERAGE.WEIGHTED(B25,(B20+B21),C25,(C20+C21),D25,(D20+D21))   <- Google-only formula recovered from the export wrapper, as in B26; the stored result is all the export keeps  fmt 0.0
        values: B=6.237511458
[27] A="CE for all DSW/ILC grants, by country" | E="Calc"
    B:C  =AVERAGE.WEIGHTED(B18,B20,B19,B23)   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=5.319591478, C=5.292465573
    D  =AVERAGE.WEIGHTED(D18,D20)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0
        values: D=10.73133365
[28] A="CE for all DSW/ILC grants, all countries" | E="Calc"
    B  =AVERAGE.WEIGHTED(B27,(B19+B22),C27,C19+C22,D27,D19+D22)   <- Google-only formula recovered from the export wrapper, as in B28; the stored result is all the export keeps  fmt 0.0
        values: B=7.642745014
[31] A="Lower-bound treatment costs" | B="The estimates below assume that medical costs averted make up 6% of total benefits, which is a lower bound estimate. While this is not our current best guess, as we have internal disagreement on how to account for benefits deriving from medical costs averted, it allows for comparability with top charities, which also currently use this 6% estimate (for example, see our Malaria Consortium CEA here:…"
[32] A="Set up/exit costs amortised over 10 yrs of maintenance"
[33] B="Kenya" | C="Uganda" | D="Malawi" | E="Source"
[34] A="ILC CE (lower-bound treatment costs)" | E="Sheet 'ILC_long term (lower-bound)'"
    B:D  ='ILC_long term (lower-bound)'!B125   <- as written in B34  fmt #,##0.0
        values: B=7.533844797, C=5.335287068, D=11.12292218
[35] A="DSW CE (lower-bound treatment costs)" | E="Sheet 'DSW_long term (lower-bound)'"
    B:D  ='DSW_long term (lower-bound)'!B126   <- as written in B35  fmt #,##0.0
        values: B=4.750481717, C=5.975667961, D=6.416148134
[36] A="ILC budget for May 2022 grant" | E="Sheet 'ILC_costs'"
    B  ='ILC costs'!$J$65   <- as written in B36  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=6540098.784
    C  ='ILC costs'!$J$74   <- as written in C36  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=7334136.583
    D  ='ILC costs'!$J$83   <- as written in D36  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5680208
[37] A="DSW budget for May 2022 grant" | E="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022"
    B:D  entered values: B=14590006, C=2705923, D=0  fmt "$"#,##0
[38] A="DSW budget for January 2022 grant" | E="DSW grant size, costs and RFMF_2021 (redacted). This does not include the costs of scoping new geographies."
    B:D  entered values: B=8030291, C=28324135, D=27593592  fmt "$"#,##0
[39] A="DSW budget for all grants" | E="Calc"
    B:D  =sum(B37:B38)   <- as written in B39  fmt "$"#,##0
        values: B=22620297, C=31030058, D=27593592
[41] A="CE for this grant, by country" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B34:B35,B36:B37)   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  fmt 0.0
        values: B=5.611976238, C=5.507877815, D=11.12292218
[42] A="CE for this grant, all countries"
    B  =AVERAGE.WEIGHTED(B41,(B36+B37),C41,(C36+C37),D41,(D36+D37))   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  fmt 0.0
        values: B=6.433085033
[44] A="CE for all DSW/ILC grants, by country" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B34,B36,B35,B39)   <- Google-only formula recovered from the export wrapper, as in B44; the stored result is all the export keeps  fmt 0.0
        values: B=5.374734887, C=5.853245452, D=7.21964685
[45] A="CE for all DSW/ILC grants, all countries" | E="Calc"
    B  =AVERAGE.WEIGHTED(B44,(B36+B39),C44,C36+C39,D44,D36+D39)   <- Google-only formula recovered from the export wrapper, as in B45; the stored result is all the export keeps  fmt 0.0
        values: B=6.165867601
[47] A="Set up/exit costs amortised over grant timeline (4 years of maintenance)"
[48] B="Kenya" | C="Uganda" | D="Malawi" | E="Source"
[49] A="ILC CE (lower-bound)" | E="Sheet 'ILC_May22 grant (lower-bound)'"
    B:D  ='ILC_May22 grant (lower-bound)'!B125   <- as written in B49  fmt #,##0.0
        values: B=6.477255137, C=4.57884827, D=9.551413342
[50] A="DSW CE (lower-bound)" | E="Sheet 'DSW_May22 grant (lower-bound)'"
    B:D  ='DSW_May22 grant (lower-bound)'!B126   <- as written in B50  fmt #,##0.0
        values: B=4.319823547, C=4.773452949, D=
[51] A="ILC budget for May 2022 grant" | E="Sheet 'ILC_costs'"
    B  ='ILC costs'!$J$65   <- as written in B51  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=6540098.784
    C  ='ILC costs'!$J$74   <- as written in C51  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=7334136.583
    D  ='ILC costs'!$J$83   <- as written in D51  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=5680208
[52] A="DSW budget for May 2022 grant" | E="Evidence Action, Kenya and Uganda ILC and DSW budget (condensed), Oct 2022"
    B:C  entered values: B=14590006, C=2705923  fmt "$"#,##0
[53] A="DSW budget for January 2022 grant" | E="DSW grant size, costs and RFMF_2021 (redacted) (public). This does not include the costs of scoping new geographies."
    B:D  entered values: B=8030291, C=28324135, D=27593592  fmt "$"#,##0
[54] A="DSW budget for all grants" | E="Calc"
    B:D  =sum(B52:B53)   <- as written in B54  fmt "$"#,##0
        values: B=22620297, C=31030058, D=27593592
[56] A="CE for this grant, by country" | E="Calc"
    B:D  =AVERAGE.WEIGHTED(B49:B50,B51:B52)   <- Google-only formula recovered from the export wrapper, as in B56; the stored result is all the export keeps  fmt 0.0
        values: B=4.987582456, C=4.631296691, D=9.551413342
[57] A="CE for this grant, all countries"
    B  =AVERAGE.WEIGHTED(B56,(B51+B52),C56,(C51+C52),D56,(D51+D52))   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  fmt 0.0
        values: B=5.593990939
[58] A="CE for all DSW/ILC grants, by country" | E="Calc"
    B:C  =AVERAGE.WEIGHTED(B49,B51,B50,B54)   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=4.80369269, C=4.736250101
    D  =AVERAGE.WEIGHTED(D49,D51)   <- Google-only formula recovered from the export wrapper, as in D58; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0
        values: D=9.551413342
[59] A="CE for all DSW/ILC grants, all countries" | E="Calc"
    B  =AVERAGE.WEIGHTED(B58,(B50+B53),C58,C50+C53,D58,D50+D53)   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  fmt 0.0
        values: B=6.822463544
[61] A="Comparison table"
[62] A="Set up/exit costs amortised over 10 years"
[63] C="Kenya" | D="Uganda" | E="Malawi"
[64] A="Grant" | B="Assuming medical costs averted make up 6% of total benefits"
    C:E  =B41   <- as written in C64  fmt 0.0
        values: C=5.611976238, D=5.507877815, E=11.12292218
[65] B="Assuming medical costs averted make up 20% of total benefits"
    C:E  =B10   <- as written in C65  fmt 0.0
        values: C=6.247470287, D=6.172345995, E=12.50466775
[66] A="Program" | B="Assuming medical costs averted make up 6% of total benefits"
    C:E  =B44   <- as written in C66  fmt 0.0
        values: C=5.374734887, D=5.853245452, E=7.21964685
[67] B="Assuming medical costs averted make up 20% of total benefits"
    C:E  =B13   <- as written in C67  fmt 0.0
        values: C=5.974950011, D=6.560314561, E=8.117196084
[68]
    D  =C14   <- as written in D68  fmt 0.0
        values: D=
[69] A="Set up/exit costs amortised over grant timeline"
[70] A="Grant" | B="Assuming medical costs averted make up 6% of total benefits"
    C:E  =B56   <- as written in C70  fmt 0.0
        values: C=4.987582456, D=4.631296691, E=9.551413342
[71] B="Assuming medical costs averted make up 20% of total benefits"
    C:E  =B25   <- as written in C71  fmt 0.0
        values: C=5.532820049, D=5.178190906, E=10.73133365
[72] A="Program" | B="Assuming medical costs averted make up 6% of total benefits"
    C:E  =B58   <- as written in C72  fmt 0.0
        values: C=4.80369269, D=4.736250101, E=9.551413342
[73] B="Assuming medical costs averted make up 20% of total benefits"
    C:E  =B27   <- as written in C73  fmt 0.0
        values: C=5.319591478, D=5.292465573, E=10.73133365
```
