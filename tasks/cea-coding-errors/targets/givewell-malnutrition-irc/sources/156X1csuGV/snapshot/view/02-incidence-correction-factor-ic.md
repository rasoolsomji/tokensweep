# Incidence correction factor (IC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="ICF estimates"
[2] B="SAM" | C="MAM"
[3] A="Chad"
    B  =B12   <- as written in B3  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=14.03940669
    C  =B13   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=6.141767936
[4] A="DRC"
    B  =B33   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=6.918828024
    C  =B34   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=4.026923537
[5] A="Burkina"
    B  =B53   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=15.68123648
    C  =B54   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=5.754699443
[6] A="Somalia"
    B  =B76   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=9.5
    C  =B77   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=5.59192926
[7] A="Niger"
    B  =B85   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=17.40302884
    C  =B86   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.0
        values: C=7.140779084
[9] A="Incidence correction factor (ICF), Chad, GiveWell estimate"
[11] B="ICF" | C="Mortality ratio" [note] | D="Prevalence" [note] | E="Overall weight" | F="Chad GAM ICF, best guess"
[12] A="SAM"
    B  =C20   <- as written in B12  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=14.03940669
    C  entered values: C=7.01
    D  ='MR ceiling analysis_simple'!$F$8   <- as written in D12  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.01017179359
    E  =C12*D12   <- as written in E12  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.07130427305
    F  =AVERAGE.WEIGHTED(B12,E12,B13,E13)   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: F=8.85631217
[13] A="MAM"
    B  =G20   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=6.141767936
    C  entered values: C=2.58
    D  ='MR ceiling analysis_simple'!$F$7   <- as written in D13  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.05277011691
    E  =C13*D13   <- as written in E13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.1361469016
[15] B="SAM" | C="SAM weights" [note] | F="MAM" | G="MAM weights"
[16] A="ICF, IRC best guess Guera region" | E="ICF, IRC best guess"
    B,F  =2.6-1   <- as written in B16  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=1.6, F=1.6
    C,G  entered values: C=0.2, G=0.2  fmt 0%
    D  =sum(C16:C18)   <- as written in D16  (pattern 2 of 3 in this row)  fmt 0%
        values: D=1
    H  =sum(G16:G19)   <- as written in H16  (pattern 3 of 3 in this row)  fmt 0%
        values: H=1
[17] A="Chad SAM ICF, Isanaka et al. 2021" | E="ICF, best guess based on MAM ICFs in the literature"
    B  entered values: B=14.7
    C,G  entered values: C=0.1, G=0.4  fmt 0%
    F  =average(4.7,5.1,2.59)   <- as written in F17
        values: F=4.13
    D  EMPTY (no value, no formula)
[18] A="Chad SAM ICF, Guera region, 2022 estimate based on round 1 IRC data" | E="ICF, Best guess based on SAM ICF"
    B  =B29   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=17.49915241
    C,G  entered values: C=0.7, G=0.4  fmt 0%
    F  =average(4.7/9.4,5.1/5.7, 2.59/3.11)*C20   <- as written in F18  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=10.42441984
    D  EMPTY (no value, no formula)
[20]
    C,G  =SUMPRODUCT(B16:B18,C16:C18)   <- as written in C20  fmt 0.0
        values: C=14.03940669, G=6.141767936
[22] B="Population 6-59 months, 2021 projection" [note] | C="SAM prevalence" [note] | D="SAM coverage at baseline" [note] | E="SAM coverage inrease in Year 1, best guess" [note] | F="SAM coverage after Year 1, best guess" | G="Total SAM caseload if the ICF were 1"
[23] A="Baro"
    B  entered values: B=11576  fmt #,##0
    C:D  entered values: C=0.025, D=0.451  fmt 0.0%
    E  entered values: E=0.15  fmt 0%
    F  =D23+E23   <- as written in F23  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.601
    G  =B23*C23*F23   <- as written in G23  (pattern 2 of 2 in this row)  fmt 0
        values: G=173.9294
[24] A="Mangalme"
    B  entered values: B=24299  fmt #,##0
    C:D  entered values: C=0.016, D=0.345  fmt 0.0%
    E  entered values: E=0.15  fmt 0%
    F  =D24+E24   <- as written in F24  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.495
    G  =B24*C24*F24   <- as written in G24  (pattern 2 of 2 in this row)  fmt 0
        values: G=192.44808
[25] A="Melfi"
    B  entered values: B=19296  fmt #,##0
    C:D  entered values: C=0.018, D=0.132  fmt 0.0%
    E  entered values: E=0.15  fmt 0%
    F  =D25+E25   <- as written in F25  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.282
    G  =B25*C25*F25   <- as written in G25  (pattern 2 of 2 in this row)  fmt 0
        values: G=97.946496
[26] A="SAM caseload, 2022, Guera (Baro, Mangalme, Melfi)"
    B  entered values: B=10737  fmt #,##0
[27] A="Out of catchment (OOC) SAM caseload adjustment, best guess"
    B  entered values: B=0.2  fmt 0%
[28] A="SAM caseload, 2022, Guera (Baro, Mangalme, Melfi), excluding OOC"
    B  =B26*(1-B27)   <- as written in B28  fmt #,##0
        values: B=8589.6
[29] A="SAM ICF, estimate based on Round 1 IRC data from Guera"
    B  =B28/sum(G23:G25)-1   <- as written in B29  fmt 0.00
        values: B=17.49915241
[31] A="Incidence correction factor (ICF), DRC, GiveWell estimate"
[32] B="ICF" | C="Mortality ratio" [note] | D="Prevalence" [note] | E="Overall weight" | F="DRC GAM ICF, best guess"
[33] A="SAM"
    B  =C40   <- as written in B33  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=6.918828024
    C  entered values: C=7.6  fmt 0.00
    D  ='MR ceiling analysis_simple'!B8   <- as written in D33  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.01428590406
    E  =C33*D33   <- as written in E33  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.1085728709
    F  =AVERAGE.WEIGHTED(B33,E33,B34,E34)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: F=5.355696858
[34] A="MAM"
    B  =G40   <- as written in B34  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=4.026923537
    C  entered values: C=2.61  fmt 0.00
    D  ='MR ceiling analysis_simple'!B7   <- as written in D34  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.04893564724
    E  =C34*D34   <- as written in E34  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.1277220393
[36] B="SAM" | C="SAM weights" [note] | F="MAM" | G="MAM weights"
[37] A="ICF, IRC best guess" | E="ICF, IRC best guess"
    B,F  =2.6-1   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=1.6, F=1.6
    C,G  entered values: C=0.2, G=0.2  fmt 0%
    D,H  =sum(C37:C39)   <- as written in D37  (pattern 2 of 2 in this row)  fmt 0%
        values: D=1, H=1
[38] A="DRC SAM ICF, Isanaka et al. 2021" | E="ICF, best guess based on MAM ICFs in the literature"
    B  entered values: B=4.9
    C,G  entered values: C=0.1, G=0.4  fmt 0%
    F  =average(4.7,5.1,2.59)   <- as written in F38
        values: F=4.13
    D  EMPTY (no value, no formula)
[39] A="DRC SAM ICF, 2022 estimate based on round 1 IRC data" | E="ICF, Best guess based on SAM ICF"
    B  =B49   <- as written in B39  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=8.726897177
    C,G  entered values: C=0.7, G=0.4  fmt 0%
    F  =average(4.7/9.4,5.1/5.7, 2.59/3.11)*C40   <- as written in F39  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=5.137308843
    D  EMPTY (no value, no formula)
[40]
    C,G  =SUMPRODUCT(B37:B39,C37:C39)   <- as written in C40  fmt 0.0
        values: C=6.918828024, G=4.026923537
[42] B="Population 6-59 months, 2021 projection" [note] | C="SAM prevalence" [note] | D="SAM coverage at baseline" [note] | E="SAM coverage inrease in Year 1, best guess" [note] | F="SAM coverage after Year 1, best guess" | G="Total SAM caseload if the ICF were 1"
[43] A="Kalemie"
    B  ='Prevalence estimates'!F8   <- as written in B43  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=48357
    C  ='Prevalence estimates'!D8   <- as written in C43  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.027
    D  entered values: D=0.064  fmt 0.0%
    E  entered values: E=0.3  fmt 0%
    F  =D43+E43   <- as written in F43  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.364
    G  =B43*C43*F43   <- as written in G43  (pattern 4 of 4 in this row)  fmt 0
        values: G=475.252596
[44] A="Nyemba"
    B  ='Prevalence estimates'!F9   <- as written in B44  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=21958
    C  ='Prevalence estimates'!D9   <- as written in C44  (pattern 2 of 4 in this row)  fmt 0.0%
        values: C=0.013
    D  entered values: D=0.09  fmt 0.0%
    E  entered values: E=0.3  fmt 0%
    F  =D44+E44   <- as written in F44  (pattern 3 of 4 in this row)  fmt 0%
        values: F=0.39
    G  =B44*C44*F44   <- as written in G44  (pattern 4 of 4 in this row)  fmt 0
        values: G=111.32706
[46] A="SAM caseload, 2022, DRC"
    B  entered values: B=7132  fmt #,##0
[47] A="Out of catchment (OOC) SAM caseload adjustment, best guess"
    B  entered values: B=0.2  fmt 0%
[48] A="SAM caseload, 2022, DRC, excluding OOC"
    B  =B46*(1-B47)   <- as written in B48  fmt #,##0
        values: B=5705.6
[49] A="SAM ICF, estimate based on Round 1 IRC data"
    B  =B48/sum(G43:G45)-1   <- as written in B49  fmt 0.00
        values: B=8.726897177
[51] A="Incidence correction factor (ICF), Burkina Faso, GiveWell estimate"
[52] B="ICF" | C="Mortality ratio" [note] | D="Prevalence" [note] | E="Overall weight" | F="Burkina Faso GAM ICF, best guess"
[53] A="SAM"
    B  =C61   <- as written in B53  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=15.68123648
    C  entered values: C=7.12
    D  ='MR ceiling analysis_simple'!$C$8   <- as written in D53  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.001338159767
    E  =C53*D53   <- as written in E53  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.009527697544
    F  =AVERAGE.WEIGHTED(B53,E53,B54,E54)   <- Google-only formula recovered from the export wrapper, as in F53; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: F=7.080276212
[54] A="MAM"
    B  =G61   <- as written in B54  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=5.754699443
    C  entered values: C=2.51
    D  ='MR ceiling analysis_simple'!$C$7   <- as written in D54  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.02462953982
    E  =C54*D54   <- as written in E54  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.06182014496
[56] B="SAM" | C="SAM weights" [note] | F="MAM" | G="MAM weights"
[57] A="ICF, IRC best guess" | E="ICF, IRC best guess"
    B,F  =average(2.6-1,9.4-1)   <- as written in B57  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=5, F=5
    C,G  entered values: C=0.2, G=0.2  fmt 0%
    D  =sum(C57:C59)   <- as written in D57  (pattern 2 of 3 in this row)  fmt 0%
        values: D=1
    H  =sum(G57:G60)   <- as written in H57  (pattern 3 of 3 in this row)  fmt 0%
        values: H=1
[58] A="BF SAM ICF, Isanaka et al. 2021" | E="ICF, best guess based on MAM ICFs in the literature"
    B  entered values: B=4
    C,G  entered values: C=0.1, G=0.2  fmt 0%
    F  =average(4.7,5.1,2.59)   <- as written in F58
        values: F=4.13
    D  EMPTY (no value, no formula)
[59] A="BF SAM ICF, 2022 estimate based on round 1 IRC data" | E="ICF, Best guess based on SAM ICF"
    B  =B71   <- as written in B59  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=20.4017664
    C,G  entered values: C=0.7, G=0.2  fmt 0%
    F  =average(4.7/9.4,5.1/5.7, 2.59/3.11)*C61   <- as written in F59  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=11.64349722
    D  EMPTY (no value, no formula)
[60] E="BF MAM ICF, Barba et al. 2011"
    F  entered values: F=4  fmt 0.0
    G  entered values: G=0.4  fmt 0%
[61]
    C  =SUMPRODUCT(B57:B59,C57:C59)   <- as written in C61  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=15.68123648
    G  =SUMPRODUCT(F57:F60,G57:G60)   <- as written in G61  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=5.754699443
[63] B="Population 6-59 months, 2021 projection" [note] | C="SAM prevalence" | D="SAM coverage at baseline" [note] | E="SAM coverage inrease in Year 1, best guess" [note] | F="SAM coverage after Year 1, best guess" | G="Total MAM caseload if the ICF were 1"
[64] A="Bogodogo"
    B  ='Prevalence estimates'!F2   <- as written in B64  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=111258
    C  ='Prevalence estimates'!D2   <- as written in C64  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.0015
    D  entered values: D=0.13  fmt 0.0%
    E  =E65   <- as written in E64  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.363
    F  =D64+E64   <- as written in F64  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.493
    G  =B64*C64*F64   <- as written in G64  (pattern 5 of 5 in this row)  fmt 0
        values: G=82.275291
[65] A="Boulmiougou"
    B  ='Prevalence estimates'!F3   <- as written in B65  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=133775
    C  ='Prevalence estimates'!D3   <- as written in C65  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.003
    D  entered values: D=0.053  fmt 0.0%
    E  =41.6%-D65   <- as written in E65  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.363
    F  =D65+E65   <- as written in F65  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.416
    G  =B65*C65*F65   <- as written in G65  (pattern 5 of 5 in this row)  fmt 0
        values: G=166.9512
[66] A="Sig-Noghin"
    B  ='Prevalence estimates'!F4   <- as written in B66  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=48719
    C  ='Prevalence estimates'!D4   <- as written in C66  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.003
    D  entered values: D=0.13  fmt 0.0%
    E  =E65   <- as written in E66  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.363
    F  =D66+E66   <- as written in F66  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.493
    G  =B66*C66*F66   <- as written in G66  (pattern 5 of 5 in this row)  fmt 0
        values: G=72.055401
[68] A="SAM caseload, 2022, BF"
    B  entered values: B=8595  fmt #,##0
[69] A="Out of catchment (OOC) SAM caseload adjustment, best guess"
    B  entered values: B=0.2  fmt 0%
[70] A="SAM caseload, 2022, BF"
    B  =B68*(1-B69)   <- as written in B70  fmt #,##0
        values: B=6876
[71] A="SAM ICF, estimate based on Round 1 IRC data"
    B  =B70/sum(G64:G66)-1   <- as written in B71  fmt 0.00
        values: B=20.4017664
[74] A="Incidence correction factor (ICF), Somalia, GiveWell estimate"
[75] B="ICF" | C="Mortality ratio" [note] | D="Prevalence" [note] | E="Overall weight" | F="Somalia GAM ICF, best guess"
[76] A="SAM"
    B  =C82   <- as written in B76  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=9.5
    C  entered values: C=7.07
    D  ='MR ceiling analysis_simple'!$D$8   <- as written in D76  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.009
    E  =C76*D76   <- as written in E76  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.06363
    F  =AVERAGE.WEIGHTED(B76,E76,B77,E77)   <- Google-only formula recovered from the export wrapper, as in F76; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: F=6.515902046
[77] A="MAM"
    B  =G82   <- as written in B77  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=5.59192926
    C  entered values: C=2.44
    D  ='MR ceiling analysis_simple'!$D$7   <- as written in D77  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.0842220857
    E  =C77*D77   <- as written in E77  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.2055018891
[79] B="SAM" | C="SAM weights" [note] | F="MAM" | G="MAM weights"
[80] A="Somalia SAM ICF, Isanaka et al. 2021" | E="ICF, best guess based on MAM ICFs in the literature"
    B  entered values: B=9.5
    C,G  entered values: C=1, G=0.5  fmt 0%
    F  =average(4.7,5.1,2.59)   <- as written in F80
        values: F=4.13
    D  EMPTY (no value, no formula)
[81] E="ICF, Best guess based on SAM ICF"
    F  =average(4.7/9.4,5.1/5.7, 2.59/3.11)*C82   <- as written in F81  fmt 0.0
        values: F=7.053858521
    G  entered values: G=0.5  fmt 0%
[82]
    C  =AVERAGE.WEIGHTED(B80,C80)   <- Google-only formula recovered from the export wrapper, as in C82; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=9.5
    G  =AVERAGE.WEIGHTED(F80:F81,G80:G81)   <- Google-only formula recovered from the export wrapper, as in G82; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=5.59192926
[83] A="Incidence correction factor (ICF), Niger, GiveWell estimate"
[84] B="ICF" | C="Mortality ratio" [note] | D="Prevalence" [note] | E="Overall weight" | F="Niger GAM ICF, best guess"
[85] A="SAM"
    B  =C92   <- as written in B85  (pattern 1 of 4 in this row)  fmt 0.0
        values: B=17.40302884
    C  entered values: C=6.9
    D  ='MR ceiling analysis_simple'!$E$8   <- as written in D85  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.006368780619
    E  =C85*D85   <- as written in E85  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.04394458627
    F  =AVERAGE.WEIGHTED(B85,E85,B86,E86)   <- Google-only formula recovered from the export wrapper, as in F85; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0.00
        values: F=11.49227645
[86] A="MAM"
    B  =G92   <- as written in B86  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=7.140779084
    C  entered values: C=2.54
    D  ='MR ceiling analysis_simple'!$E$7   <- as written in D86  (pattern 2 of 3 in this row)  fmt 0.00%
        values: D=0.02350042436
    E  =C86*D86   <- as written in E86  (pattern 3 of 3 in this row)  fmt 0.00%
        values: E=0.05969107787
[88] B="SAM" | C="SAM weights" [note] | F="MAM" | G="MAM weights"
[89] A="ICF, IRC best guess" | E="ICF, IRC best guess"
    B,F  entered values: B=1.6, F=1.6  fmt 0.0
    C,G  entered values: C=0.2, G=0.2  fmt 0%
    D,H  =sum(C89:C91)   <- as written in D89  fmt 0%
        values: D=1, H=1
[90] A="BF SAM ICF, Isanaka et al. 2021" | E="ICF, best guess based on MAM ICFs in the literature"
    B  entered values: B=8.4
    C,G  entered values: C=0.1, G=0.4  fmt 0%
    F  =average(4.7,5.1,2.59)   <- as written in F90
        values: F=4.13
    D  EMPTY (no value, no formula)
[91] A="BF SAM ICF, 2022 estimate based on round 1 IRC data" | E="ICF, Best guess based on SAM ICF"
    B  =B102   <- as written in B91  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=23.20432691
    C,G  entered values: C=0.7, G=0.4  fmt 0%
    F  =average(4.7/9.4,5.1/5.7, 2.59/3.11)*C92   <- as written in F91  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=12.92194771
    D  EMPTY (no value, no formula)
[92]
    C,G  =SUMPRODUCT(B89:B91,C89:C91)   <- as written in C92  fmt 0.0
        values: C=17.40302884, G=7.140779084
[94] B="Population 6-59 months, 2021 projection" [note] | C="SAM prevalence" | D="SAM coverage at baseline" [note] | E="SAM coverage inrease in Year 1, best guess" [note] | F="SAM coverage after Year 1, best guess" | G="Total MAM caseload if the ICF were 1"
[95] A="Balleyara"
    B  ='Prevalence estimates'!F10   <- as written in B95  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=26661
    C  ='Prevalence estimates'!D10   <- as written in C95  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.0075
    D  entered values: D=0.135  fmt 0.0%
    E  =E64/2   <- as written in E95  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.1815
    F  =D95+E95   <- as written in F95  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.3165
    G  =B95*C95*F95   <- as written in G95  (pattern 5 of 5 in this row)  fmt 0
        values: G=63.28654875
[96] A="Filingué"
    B  ='Prevalence estimates'!F11   <- as written in B96  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=63759
    C  ='Prevalence estimates'!D11   <- as written in C96  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.008
    D  entered values: D=0.022  fmt 0.0%
    E  =E65/2   <- as written in E96  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.1815
    F  =D96+E96   <- as written in F96  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.2035
    G  =B96*C96*F96   <- as written in G96  (pattern 5 of 5 in this row)  fmt 0
        values: G=103.799652
[97] A="Ouallam"
    B  ='Prevalence estimates'!F12   <- as written in B97  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=54106
    C  ='Prevalence estimates'!D12   <- as written in C97  (pattern 2 of 5 in this row)  fmt 0.0%
        values: C=0.0105
    D  entered values: D=0.154  fmt 0.0%
    E  =E66/2   <- as written in E97  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.1815
    F  =D97+E97   <- as written in F97  (pattern 4 of 5 in this row)  fmt 0%
        values: F=0.3355
    G  =B97*C97*F97   <- as written in G97  (pattern 5 of 5 in this row)  fmt 0
        values: G=190.6019115
[99] A="SAM caseload, 2022, Niger"
    B  entered values: B=10822  fmt #,##0
[100] A="Out of catchment (OOC) SAM caseload adjustment, best guess"
    B  entered values: B=0.2  fmt 0%
[101] A="SAM caseload, 2022, Niger"
    B  =B99*(1-B100)   <- as written in B101  fmt #,##0
        values: B=8657.6
[102] A="SAM ICF, estimate based on Round 1 IRC data"
    B  =B101/sum(G95:G97)-1   <- as written in B102  fmt 0.00
        values: B=23.20432691
```
