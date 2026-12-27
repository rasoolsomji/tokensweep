# Sensitivity analyses

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="The higher/lower parameter estimates represent our subjective 25/75% confidence intervals"
[2] B="type" | C="Nigeria" | D="Kaduna" | E="Katsina" | F="PMI average" | G="Lower non-malaria treatment efficacy" | H="Higher non-malaria treatment efficacy" | I="Lower non-malaria treatment rate" | J="Higher non-malaria treatment rate" | K="Lower non-malaria CFR" | L="Higher non-malaria CFR" | M="Lower malaria CFR" | N="Higher malaria CFR" [note] | O="No adjustment for higher malaria prevalence" | P="No adjustment for higher malaria prevalence and lower non-malaria tx efficacy and rate" | Q="CE if we assume no malaria-related benefits (ie. no difference in ACT use from RDTs)" | R="CE if we assume no non-malaria benefits (ie. no difference in non-malaria tx use from RDTs)" | S="Threshold malaria treatment rate = 6pp" | T="Skew less conservative on key parameters" | U="Assume lower ACT efficacy"
[3] A="Overall CE (pulled from below)"
    C:U  =C150   <- as written in C3  fmt 0
        values: C=#REF!, D=#REF!, E=#REF!, F=13.24492409, G=11.39521558, H=15.88736481, I=11.51366982, J=12.8804495, K=11.95822207, L=28.25644755, M=7.749121621, N=23.32056194, O=10.12922266, P=7.384967111, Q=13.24492409, R=10.60248336, S=13.24492409, T=28.35665037, U=12.26353079
[4] A="Costs per person reached"
[5] A="Budget for RDTs" | B="input"
    C:E  entered values: C=1000000, D=1000000, E=1000000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
    F:U  =Main!$C$5   <- as written in F5  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: F=779629.6296, G=779629.6296, H=779629.6296, I=779629.6296, J=779629.6296, K=779629.6296, L=779629.6296, M=779629.6296, N=779629.6296, O=779629.6296, P=779629.6296, Q=779629.6296, R=779629.6296, S=779629.6296, T=779629.6296, U=779629.6296
[6] A="Cost per mRDT, adjusted" | B="input"
    C:E  entered values: C=0.26, D=0.26, E=0.26  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    F:U  =Main!$C$8   <- as written in F6  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
        values: F=0.299, G=0.299, H=0.299, I=0.299, J=0.299, K=0.299, L=0.299, M=0.299, N=0.299, O=0.299, P=0.299, Q=0.299, R=0.299, S=0.299, T=0.299, U=0.299
[7] A="Cost per ACT treatment" | B="input"
    C:E  entered values: C=0.45, D=0.45, E=0.45  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
    F:U  =Main!$C$9   <- as written in F7  fmt "$"#,##0.00_);[Red]\("$"#,##0.00\)
        values: F=0.45, G=0.45, H=0.45, I=0.45, J=0.45, K=0.45, L=0.45, M=0.45, N=0.45, O=0.45, P=0.45, Q=0.45, R=0.45, S=0.45, T=0.45, U=0.45
[8] A="Total number of fever cases reached with mRDTs" | B="calc"
    C:U  =C5/C6   <- as written in C8  fmt #,##0
        values: C=3846153.846, D=3846153.846, E=3846153.846, F=2607456.955, G=2607456.955, H=2607456.955, I=2607456.955, J=2607456.955, K=2607456.955, L=2607456.955, M=2607456.955, N=2607456.955, O=2607456.955, P=2607456.955, Q=2607456.955, R=2607456.955, S=2607456.955, T=2607456.955, U=2607456.955
[10] A="Program composition"
[11] A="Malaria prevalence"
[12] A="... among children under 5" | B="input"
    C  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C2, 'GBD 2021'!F:F="Rate")/100000   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.25212744
    D  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=D2, 'GBD 2021'!F:F="Rate")/100000   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.31089336
    E  =FILTER('GBD 2021'!$I:$I, 'GBD 2021'!$C:$C="Under 5", 'GBD 2021'!$E:$E="Prevalence", 'GBD 2021'!$D:$D=E2, 'GBD 2021'!$F:$F="Rate")/100000   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.2364516
    F:U  =Main!$C14   <- as written in F12  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.25212744, G=0.25212744, H=0.25212744, I=0.25212744, J=0.25212744, K=0.25212744, L=0.25212744, M=0.25212744, N=0.25212744, O=0.25212744, P=0.25212744, Q=0.25212744, R=0.25212744, S=0.25212744, T=0.25212744, U=0.25212744
[13] A="... among people over the age of 14" | B="input"
    C  =(0.3* FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="5 to 14", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C2, 'GBD 2021'!F:F="Rate") + 0.1*FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="15 to 19", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C2, 'GBD 2021'!F:F="Rate") + 0.6*FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="20 and above", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=C2, 'GBD 2021'!F:F="Rate"))/100000   <- Google-only formula recovered from the export wrapper, as in C13; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.205041078
    D  =(0.3* FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="5 to 14", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=D2, 'GBD 2021'!F:F="Rate") + 0.1*FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="15 to 19", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=D2, 'GBD 2021'!F:F="Rate") + 0.6*FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="20 and above", 'GBD 2021'!E:E="Prevalence", 'GBD 2021'!D:D=D2, 'GBD 2021'!F:F="Rate"))/100000   <- Google-only formula recovered from the export wrapper, as in D13; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.25637349
    E  =(0.3* FILTER('GBD 2021'!$I:$I, 'GBD 2021'!$C:$C="5 to 14", 'GBD 2021'!$E:$E="Prevalence", 'GBD 2021'!$D:$D=E2, 'GBD 2021'!$F:$F="Rate") + 0.1*FILTER('GBD 2021'!$I:$I, 'GBD 2021'!$C:$C="15 to 19", 'GBD 2021'!$E:$E="Prevalence", 'GBD 2021'!$D:$D=E2, 'GBD 2021'!$F:$F="Rate") + 0.6*FILTER('GBD 2021'!$I:$I, 'GBD 2021'!$C:$C="20 and above", 'GBD 2021'!$E:$E="Prevalence", 'GBD 2021'!$D:$D=E2, 'GBD 2021'!$F:$F="Rate"))/100000   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.196034681
    F:U  =Main!$C15   <- as written in F13  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.205041078, G=0.205041078, H=0.205041078, I=0.205041078, J=0.205041078, K=0.205041078, L=0.205041078, M=0.205041078, N=0.205041078, O=0.205041078, P=0.205041078, Q=0.205041078, R=0.205041078, S=0.205041078, T=0.205041078, U=0.205041078
[14] A="Adjustment for higher malaria prevalence in treatment-seeking population" | B="input"
    C:E,O:P  entered values: C=0.5, D=0.5, E=0.5, O=0, P=0  fmt 0%
    F:N,Q:U  =Main!$C16   <- as written in F14  fmt 0%
        values: F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5
[16] A="Program composition"
[17] A="% of children under 5" | B="input"
    C:E,T  entered values: C=0.14, D=0.14, E=0.14, T=0.19  fmt 0%
    F:S,U  =Main!$C19   <- as written in F17  fmt 0%
        values: F=0.14, G=0.14, H=0.14, I=0.14, J=0.14, K=0.14, L=0.14, M=0.14, N=0.14, O=0.14, P=0.14, Q=0.14, R=0.14, S=0.14, U=0.14
[18] A="% of children aged 5-14" | B="input"
    C:E  entered values: C=0.11, D=0.11, E=0.11  fmt 0%
    F:U  =Main!$C20   <- as written in F18  fmt 0%
        values: F=0.11, G=0.11, H=0.11, I=0.11, J=0.11, K=0.11, L=0.11, M=0.11, N=0.11, O=0.11, P=0.11, Q=0.11, R=0.11, S=0.11, T=0.11, U=0.11
[19] A="% of people over the age of 14" | B="calc"
    C:U  =1-sum(C17:C18)   <- as written in C19  fmt 0%
        values: C=0.75, D=0.75, E=0.75, F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75, S=0.75, T=0.7, U=0.75
[21] A="number of children under 5" | B="calc"
    C:U  =C17*C$8   <- as written in C21  fmt #,##0
        values: C=538461.5385, D=538461.5385, E=538461.5385, F=365043.9737, G=365043.9737, H=365043.9737, I=365043.9737, J=365043.9737, K=365043.9737, L=365043.9737, M=365043.9737, N=365043.9737, O=365043.9737, P=365043.9737, Q=365043.9737, R=365043.9737, S=365043.9737, T=495416.8215, U=365043.9737
[22] A="number of children aged 5-14" | B="calc"
    C:U  =C18*C$8   <- as written in C22  fmt #,##0
        values: C=423076.9231, D=423076.9231, E=423076.9231, F=286820.2651, G=286820.2651, H=286820.2651, I=286820.2651, J=286820.2651, K=286820.2651, L=286820.2651, M=286820.2651, N=286820.2651, O=286820.2651, P=286820.2651, Q=286820.2651, R=286820.2651, S=286820.2651, T=286820.2651, U=286820.2651
[23] A="number of people over the age of 14" | B="calc"
    C:U  =C19*C$8   <- as written in C23  fmt #,##0
        values: C=2884615.385, D=2884615.385, E=2884615.385, F=1955592.716, G=1955592.716, H=1955592.716, I=1955592.716, J=1955592.716, K=1955592.716, L=1955592.716, M=1955592.716, N=1955592.716, O=1955592.716, P=1955592.716, Q=1955592.716, R=1955592.716, S=1955592.716, T=1825219.869, U=1955592.716
[25] A="Number of true malaria cases seeking treatment at facilities"
[26] A="... among children under 5" | B="calc"
    C:U  =C12*(1+C$14)*C21   <- as written in C26  fmt #,##0
        values: C=203641.3938, D=251106.1754, E=190980.1385, F=138056.4039, G=138056.4039, H=138056.4039, I=138056.4039, J=138056.4039, K=138056.4039, L=138056.4039, M=138056.4039, N=138056.4039, O=92037.60259, P=92037.60259, Q=138056.4039, R=138056.4039, S=138056.4039, T=187362.2624, U=138056.4039
[27] A="... among people over the age of 5" | B="calc"
    C:U  =C13*(1+C$14)*SUM(C22:C23)   <- as written in C27  fmt #,##0
        values: C=1017319.195, D=1272006.931, E=972633.6096, F=689680.1626, G=689680.1626, H=689680.1626, I=689680.1626, J=689680.1626, K=689680.1626, L=689680.1626, M=689680.1626, N=689680.1626, O=459786.7751, P=459786.7751, Q=689680.1626, R=689680.1626, S=689680.1626, T=649582.4787, U=689680.1626
[29] A="Number of true non-malaria cases"
[30] A="... among children under 5" | B="calc"
    C:U  =C21-C26   <- as written in C30  fmt #,##0
        values: C=334820.1446, D=287355.3631, E=347481.4, F=226987.5699, G=226987.5699, H=226987.5699, I=226987.5699, J=226987.5699, K=226987.5699, L=226987.5699, M=226987.5699, N=226987.5699, O=273006.3712, P=273006.3712, Q=226987.5699, R=226987.5699, S=226987.5699, T=308054.5591, U=226987.5699
[31] A="... among people over 5" | B="calc"
    C:U  =sum(C22:C23)-C27   <- as written in C31  fmt #,##0
        values: C=2290373.113, D=2035685.377, E=2335058.698, F=1552732.819, G=1552732.819, H=1552732.819, I=1552732.819, J=1552732.819, K=1552732.819, L=1552732.819, M=1552732.819, N=1552732.819, O=1782626.206, P=1782626.206, Q=1552732.819, R=1552732.819, S=1552732.819, T=1462457.655, U=1552732.819
[33] A="Counterfactual treatment scenario"
[34] A="Rate of presumptive treatment of febrile cases with ACTs" | B="input"
    C:E  entered values: C=0.7, D=0.7, E=0.7  fmt 0%
    F:U  =Main!$C37   <- as written in F34  fmt 0%
        values: F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7
[35] A="Rate of presumptive treatment of febrile cases with antibiotics" | B="input"
    C:E  entered values: C=0.4, D=0.4, E=0.4  fmt 0%
    F:U  =Main!$C38   <- as written in F35  fmt 0%
        values: F=0.4, G=0.4, H=0.4, I=0.4, J=0.4, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4
[36]
    H:T  =Main!$C39   <- as written in H36  fmt 0%
        values: H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=
[37] A="Estimated effectiveness of ACTs used in program, for malaria cases" | B="input"
    C  =E37   <- as written in C37  (pattern 1 of 4 in this row)  fmt 0%
        values: C=#REF!
    D  ='Supplementary calcs'!B49   <- as written in D37  (pattern 2 of 4 in this row)  fmt 0%
        values: D=#REF!
    E  ='Supplementary calcs'!$C49   <- as written in E37  (pattern 3 of 4 in this row)  fmt 0%
        values: E=#REF!
    F:T  =Main!$C40   <- as written in F37  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.84, G=0.84, H=0.84, I=0.84, J=0.84, K=0.84, L=0.84, M=0.84, N=0.84, O=0.84, P=0.84, Q=0.84, R=0.84, S=0.84, T=0.84
    U  entered values: U=0.75  fmt 0%
[38] A="Estimated effectiveness of ACTs used in program, for non-malaria cases" | B="input"
    C:E  entered values: C=0, D=0, E=0  fmt 0%
    F:U  =Main!$C41   <- as written in F38  fmt 0%
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[39]
    T:U  =Main!$C42   <- as written in T39  fmt 0%
        values: T=, U=
[40] A="Rate of non-malaria febrile illness treatment" | B="input"
    C:E  =C35   <- as written in C40  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.4, D=0.4, E=0.4
    F:H,K:O,Q:U  =Main!$C43   <- as written in F40  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.4, G=0.4, H=0.4, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4
    I:J,P  entered values: I=0.1, J=0.65, P=0.1  fmt 0%
[41] A="Efficacy of non-malaria febrile illness treatment (relative mortality reduction)" | B="input"
    C:E,G:H,P  entered values: C=0.1, D=0.1, E=0.1, G=0.03, H=0.2, P=0.03  fmt 0%
    F,I:O,Q:U  =Main!$C44   <- as written in F41  fmt 0%
        values: F=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1
[43] A="RDT use scenario"
[45] A="Rate of ACT treatment for patients with positive mRDT" | B="input"
    C:E  entered values: C=0.8, D=0.8, E=0.8  fmt 0%
    F:U  =Main!$C48   <- as written in F45  fmt 0%
        values: F=0.8054166667, G=0.8054166667, H=0.8054166667, I=0.8054166667, J=0.8054166667, K=0.8054166667, L=0.8054166667, M=0.8054166667, N=0.8054166667, O=0.8054166667, P=0.8054166667, Q=0.8054166667, R=0.8054166667, S=0.8054166667, T=0.8054166667, U=0.8054166667
[46] A="Rate of ACT treatment for patients with negative mRDT" | B="input"
    C:E  entered values: C=0.22, D=0.22, E=0.22  fmt 0%
    F:U  =Main!$C49   <- as written in F46  fmt 0%
        values: F=0.2289655172, G=0.2289655172, H=0.2289655172, I=0.2289655172, J=0.2289655172, K=0.2289655172, L=0.2289655172, M=0.2289655172, N=0.2289655172, O=0.2289655172, P=0.2289655172, Q=0.2289655172, R=0.2289655172, S=0.2289655172, T=0.2289655172, U=0.2289655172
[47]
    F:U  =Main!$C50   <- as written in F47  fmt 0%
        values: F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=
[48] A="Rate of antibiotic prescribing to patients with positive mRDT" | B="input"
    C:E  entered values: C=0.4, D=0.4, E=0.4  fmt 0%
    F:U  =Main!$C51   <- as written in F48  fmt 0%
        values: F=0.4, G=0.4, H=0.4, I=0.4, J=0.4, K=0.4, L=0.4, M=0.4, N=0.4, O=0.4, P=0.4, Q=0.4, R=0.4, S=0.4, T=0.4, U=0.4
[49] A="Rate of antibiotic prescribing to patients with negative mRDT" | B="input"
    C:E  entered values: C=0.69, D=0.69, E=0.69  fmt 0%
    F:U  =Main!$C52   <- as written in F49  fmt 0%
        values: F=0.69, G=0.69, H=0.69, I=0.69, J=0.69, K=0.69, L=0.69, M=0.69, N=0.69, O=0.69, P=0.69, Q=0.69, R=0.69, S=0.69, T=0.69, U=0.69
[50]
    F:U  =Main!$C53   <- as written in F50  fmt 0%
        values: F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=, U=
[51] A="Estimated effectiveness of ACTs used in program, for treating malaria cases" | B="supp"
    C  =E51   <- as written in C51  (pattern 1 of 4 in this row)  fmt 0%
        values: C=#REF!
    D  ='Supplementary calcs'!B49   <- as written in D51  (pattern 2 of 4 in this row)  fmt 0%
        values: D=#REF!
    E  ='Supplementary calcs'!$C49   <- as written in E51  (pattern 3 of 4 in this row)  fmt 0%
        values: E=#REF!
    F:T  =Main!$C54   <- as written in F51  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.84, G=0.84, H=0.84, I=0.84, J=0.84, K=0.84, L=0.84, M=0.84, N=0.84, O=0.84, P=0.84, Q=0.84, R=0.84, S=0.84, T=0.84
    U  entered values: U=0.75  fmt 0%
[52] A="Estimated effectiveness of ACTs used in program, for non-malaria cases" | B="input"
    C:E  entered values: C=0, D=0, E=0  fmt 0%
    F:U  =Main!$C55   <- as written in F52  fmt 0%
        values: F=0, G=0, H=0, I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0
[53]
    F:T  =Main!$C56   <- as written in F53  fmt 0%
        values: F=, G=, H=, I=, J=, K=, L=, M=, N=, O=, P=, Q=, R=, S=, T=
[54] A="Rate of non-malaria febrile illness treatment" | B="input"
    C:E  =C49   <- as written in C54  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.69, D=0.69, E=0.69
    F:H,K:O,Q,S:U  =Main!$C57   <- as written in F54  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.69, G=0.69, H=0.69, K=0.69, L=0.69, M=0.69, N=0.69, O=0.69, Q=0.69, S=0.69, T=0.69, U=0.69
    I:J,P,R  entered values: I=0.2, J=0.9, P=0.2, R=0.4  fmt 0%
[55] A="Efficacy of non-malaria febrile illness treatment (relative mortality reduction)" | B="input"
    C:E,G:H,P  entered values: C=0.1, D=0.1, E=0.1, G=0.03, H=0.2, P=0.03  fmt 0%
    F,I:O,Q:U  =Main!$C58   <- as written in F55  fmt 0%
        values: F=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, Q=0.1, R=0.1, S=0.1, T=0.1, U=0.1
[57] A="Burden and Outcomes"
[58] A="Malaria burden"
[59] A="Empirical case-fatality rate, IHME estimates"
[60] A="... among children under 5" | B="input"
    C  =CFRs!B79   <- as written in C60  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.00416674549
    D  =CFRs!B81   <- as written in D60  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.003734970671
    E  =CFRs!B82   <- as written in E60  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.004899911026
    F:U  =CFRs!$B94   <- as written in F60  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.003921720522, G=0.003921720522, H=0.003921720522, I=0.003921720522, J=0.003921720522, K=0.003921720522, L=0.003921720522, M=0.003921720522, N=0.003921720522, O=0.003921720522, P=0.003921720522, Q=0.003921720522, R=0.003921720522, S=0.003921720522, T=0.003921720522, U=0.003921720522
[61] A="... among people over 5" | B="input"
    C  =CFRs!B99   <- as written in C61  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.00247017228
    D  =CFRs!B101   <- as written in D61  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.002226191939
    E  =CFRs!B102   <- as written in E61  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.001757304107
    F:U  =CFRs!$B114   <- as written in F61  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.002389811316, G=0.002389811316, H=0.002389811316, I=0.002389811316, J=0.002389811316, K=0.002389811316, L=0.002389811316, M=0.002389811316, N=0.002389811316, O=0.002389811316, P=0.002389811316, Q=0.002389811316, R=0.002389811316, S=0.002389811316, T=0.002389811316, U=0.002389811316
[62] A="Empirical case-fatality rate, WHO estimates"
[63] A="... among children under 5" | B="input"
    C  =CFRs!B80   <- as written in C63  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.004548540376
    D  =CFRs!B80   <- as written in D63  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.004548540376
    E  =CFRs!B80   <- as written in E63  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.004548540376
    F:U  =CFRs!$B80   <- as written in F63  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.004548540376, G=0.004548540376, H=0.004548540376, I=0.004548540376, J=0.004548540376, K=0.004548540376, L=0.004548540376, M=0.004548540376, N=0.004548540376, O=0.004548540376, P=0.004548540376, Q=0.004548540376, R=0.004548540376, S=0.004548540376, T=0.004548540376, U=0.004548540376
[64] A="... among people over 5" | B="input"
    C  =CFRs!B100   <- as written in C64  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.00132336417
    D  =CFRs!B100   <- as written in D64  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.00132336417
    E  =CFRs!B100   <- as written in E64  (pattern 3 of 4 in this row)  fmt 0.00%
        values: E=0.00132336417
    F:U  =CFRs!$B100   <- as written in F64  (pattern 4 of 4 in this row)  fmt 0.00%
        values: F=0.00132336417, G=0.00132336417, H=0.00132336417, I=0.00132336417, J=0.00132336417, K=0.00132336417, L=0.00132336417, M=0.00132336417, N=0.00132336417, O=0.00132336417, P=0.00132336417, Q=0.00132336417, R=0.00132336417, S=0.00132336417, T=0.00132336417, U=0.00132336417
[65] A="Weight on IHME estimates" | B="input"
    C:E  entered values: C=0.7, D=0.7, E=0.7  fmt 0%
    F:U  =Main!$C68   <- as written in F65  fmt 0%
        values: F=0.7, G=0.7, H=0.7, I=0.7, J=0.7, K=0.7, L=0.7, M=0.7, N=0.7, O=0.7, P=0.7, Q=0.7, R=0.7, S=0.7, T=0.7, U=0.7
[66] A="Weight on WHO estimates" | B="input"
    C:E  =1-C65   <- as written in C66  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.3, D=0.3, E=0.3
    F:U  =Main!$C69   <- as written in F66  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.3, G=0.3, H=0.3, I=0.3, J=0.3, K=0.3, L=0.3, M=0.3, N=0.3, O=0.3, P=0.3, Q=0.3, R=0.3, S=0.3, T=0.3, U=0.3
[67] A="Adjustment for indirect deaths" | B="input"
    C:E  entered values: C=0.5, D=0.5, E=0.5
    F:U  =Main!$C70   <- as written in F67  fmt 0%
        values: F=0.5, G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5, R=0.5, S=0.5, T=0.5, U=0.5
[68] A="Case-fatality rate (at population level, incl indirect deaths)"
[69] A="... among children under 5" | B="calc"
    C:L,O:S,U  =(C60*C$65+C63*C$66)*(1+C$67)   <- as written in C69  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.006421925933, D=0.005968562374, E=0.007191749746, F=0.006164649717, G=0.006164649717, H=0.006164649717, I=0.006164649717, J=0.006164649717, K=0.006164649717, L=0.006164649717, O=0.006164649717, P=0.006164649717, Q=0.006164649717, R=0.006164649717, S=0.006164649717, U=0.006164649717
    M  =(M60*M$65+M63*M$66)*(1+M$67)*0.4   <- as written in M69  (pattern 2 of 4 in this row)  fmt 0.00%
        values: M=0.002465859887
    N  =(N60*N$65+N63*N$66)*(1+N$67)*2.1   <- as written in N69  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.01294576441
    T  =N69   <- as written in T69  (pattern 4 of 4 in this row)  fmt 0.00%
        values: T=0.01294576441
[70] A="... among people over 5" | B="calc"
    C:L,O:S,U  =(C61*C$65+C64*C$66)*(1+C$67)   <- as written in C70  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.003189194771, D=0.002933015413, E=0.002440683189, F=0.003104815758, G=0.003104815758, H=0.003104815758, I=0.003104815758, J=0.003104815758, K=0.003104815758, L=0.003104815758, O=0.003104815758, P=0.003104815758, Q=0.003104815758, R=0.003104815758, S=0.003104815758, U=0.003104815758
    M  =(M61*M$65+M64*M$66)*(1+M$67)*0.4   <- as written in M70  (pattern 2 of 4 in this row)  fmt 0.00%
        values: M=0.001241926303
    N  =(N61*N$65+N64*N$66)*(1+N$67)*2.1   <- as written in N70  (pattern 3 of 4 in this row)  fmt 0.00%
        values: N=0.006520113092
    T  =N70   <- as written in T70  (pattern 4 of 4 in this row)  fmt 0.00%
        values: T=0.006520113092
[71] A="Current treatment levels"
[72] A="Average efficacy of real-world ACTs" | B="input"
    C:E  entered values: C=0.75, D=0.75, E=0.75  fmt 0%
    F:U  =Main!$C75   <- as written in F72  fmt 0%
        values: F=0.75, G=0.75, H=0.75, I=0.75, J=0.75, K=0.75, L=0.75, M=0.75, N=0.75, O=0.75, P=0.75, Q=0.75, R=0.75, S=0.75, T=0.75, U=0.75
[73] A="Share of malaria cases with access to effective treatment" | B="input"
    C:E  entered values: C=0.4756, D=0.4756, E=0.4756  fmt 0%
    F:U  =Main!$C76   <- as written in F73  fmt 0%
        values: F=0.4756, G=0.4756, H=0.4756, I=0.4756, J=0.4756, K=0.4756, L=0.4756, M=0.4756, N=0.4756, O=0.4756, P=0.4756, Q=0.4756, R=0.4756, S=0.4756, T=0.4756, U=0.4756
[74] A="Untreated case-fatality rate (incl. indirect deaths)"
[75] A="... among children under 5" | B="calc"
    C:U  =C69/(1-C$73*C$72)   <- as written in C75  fmt 0.00%
        values: C=0.009982785533, D=0.009278038821, E=0.01117946486, F=0.009582853594, G=0.009582853594, H=0.009582853594, I=0.009582853594, J=0.009582853594, K=0.009582853594, L=0.009582853594, M=0.003833141438, N=0.02012399255, O=0.009582853594, P=0.009582853594, Q=0.009582853594, R=0.009582853594, S=0.009582853594, T=0.02012399255, U=0.009582853594
[76] A="... among people over 5" | B="calc"
    C:U  =C70/(1-C$73*C$72)   <- as written in C76  fmt 0.00%
        values: C=0.004957554439, D=0.00455932755, E=0.003794004646, F=0.004826388556, G=0.004826388556, H=0.004826388556, I=0.004826388556, J=0.004826388556, K=0.004826388556, L=0.004826388556, M=0.001930555422, N=0.01013541597, O=0.004826388556, P=0.004826388556, Q=0.004826388556, R=0.004826388556, S=0.004826388556, T=0.01013541597, U=0.004826388556
[78] A="Malaria deaths averted (counterfactual)"
[79] A="... among children under 5" | B="calc"
    C:U  =C26*C75*C34*C37   <- as written in C79  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=777.908892, G=777.908892, H=777.908892, I=777.908892, J=777.908892, K=777.908892, L=777.908892, M=311.1635568, N=1633.608673, O=518.605928, P=518.605928, Q=777.908892, R=777.908892, S=777.908892, T=2217.040342, U=694.5615107
[80] A="... among people over 5" | B="calc"
    C:U  =C27*C76*C34*C37   <- as written in C80  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=1957.254693, G=1957.254693, H=1957.254693, I=1957.254693, J=1957.254693, K=1957.254693, L=1957.254693, M=782.9018773, N=4110.234856, O=1304.836462, P=1304.836462, Q=1957.254693, R=1957.254693, S=1957.254693, T=3871.267713, U=1747.548833
[82] A="Malaria deaths averted (RDTs)"
[83] A="... among children under 5" | B="calc"
    C:U  =C26*C75*C45*C51   <- as written in C83  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=895.0582668, G=895.0582668, H=895.0582668, I=895.0582668, J=895.0582668, K=895.0582668, L=895.0582668, M=358.0233067, N=1879.62236, O=596.7055112, P=596.7055112, Q=895.0582668, R=895.0582668, S=895.0582668, T=2550.91606, U=799.1591668
[84] A="... among people over 5" | B="calc"
    C:U  =C27*C76*C45*C51   <- as written in C84  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=2252.00793, G=2252.00793, H=2252.00793, I=2252.00793, J=2252.00793, K=2252.00793, L=2252.00793, M=900.8031719, N=4729.216652, O=1501.33862, P=1501.33862, Q=2252.00793, R=2252.00793, S=2252.00793, T=4454.262196, U=2010.721366
[86] A="NET deaths averted"
[87] A="... among children under 5" | B="calc"
    C:U  =C83-C79   <- as written in C87  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=117.1493748, G=117.1493748, H=117.1493748, I=117.1493748, J=117.1493748, K=117.1493748, L=117.1493748, M=46.85974992, N=246.0136871, O=78.09958321, P=78.09958321, Q=117.1493748, R=117.1493748, S=117.1493748, T=333.8757182, U=104.5976561
[88] A="... among people over 5" | B="calc"
    C:U  =C84-C80   <- as written in C88  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=294.7532365, G=294.7532365, H=294.7532365, I=294.7532365, J=294.7532365, K=294.7532365, L=294.7532365, M=117.9012946, N=618.9817967, O=196.5021577, P=196.5021577, Q=294.7532365, R=294.7532365, S=294.7532365, T=582.994483, U=263.1725326
[90] A="Non-malaria disease burden"
[91] A="CFR among under 5s" | B="calc"
    C:E  =#REF!*#REF!   <- as written in C91  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=#REF!, D=#REF!, E=#REF!
    F:S,U  =Main!$C95   <- as written in F91  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.0025, G=0.0025, H=0.0025, I=0.0025, J=0.0025, K=0.0025, L=0.0025, M=0.0025, N=0.0025, O=0.0025, P=0.0025, Q=0.0025, R=0.0025, S=0.0025, U=0.0025
    T  entered values: T=0.005  fmt 0.00%
[92] A="CFR among over 5s" | B="calc"
    C:E  =#REF!*#REF!   <- as written in C92  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=#REF!, D=#REF!, E=#REF!
    F:J,M:S,U  =Main!$C96   <- as written in F92  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.0025, G=0.0025, H=0.0025, I=0.0025, J=0.0025, M=0.0025, N=0.0025, O=0.0025, P=0.0025, Q=0.0025, R=0.0025, S=0.0025, U=0.0025
    K:L,T  entered values: K=0.001, L=0.02, T=0.005  fmt 0.00%
[94] A="Non-malaria deaths averted (counterfactual)"
[95] A="... among children under 5" | B="calc"
    C:U  =C30*C91*C40*C41   <- as written in C95  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=22.69875699, G=6.809627096, H=45.39751397, I=5.674689247, J=36.8854801, K=22.69875699, L=22.69875699, M=22.69875699, N=22.69875699, O=27.30063712, P=2.047547784, Q=22.69875699, R=22.69875699, S=22.69875699, T=61.61091182, U=22.69875699
[96] A="... among people over 5" | B="calc"
    C:U  =C31*C92*C40*C41   <- as written in C96  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=155.2732819, G=46.58198457, H=310.5465638, I=38.81832047, J=252.3190831, K=62.10931276, L=1242.186255, M=155.2732819, N=155.2732819, O=178.2626206, P=13.36969655, Q=155.2732819, R=155.2732819, S=155.2732819, T=292.491531, U=155.2732819
[98] A="Non-malaria deaths averted (RDTs)"
[99] A="... among children under 5" | B="calc"
    C:U  =C30*C91*C54*C55   <- as written in C99  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=39.1553558, G=11.74660674, H=78.3107116, I=11.34937849, J=51.07220322, K=39.1553558, L=39.1553558, M=39.1553558, N=39.1553558, O=47.09359902, P=4.095095567, Q=39.1553558, R=22.69875699, S=39.1553558, T=106.2788229, U=39.1553558
[100] A="... among people over 5" | B="calc"
    C:U  =C31*C92*C54*C55   <- as written in C100  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=267.8464113, G=80.35392338, H=535.6928225, I=77.63664095, J=349.3648843, K=107.1385645, L=2142.77129, M=267.8464113, N=267.8464113, O=307.5030206, P=26.7393931, Q=267.8464113, R=155.2732819, S=267.8464113, T=504.547891, U=267.8464113
[102] A="Deaths counterfactually averted"
[103] A="... among children under 5"
    C:U  =C99-C95   <- as written in C103  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=16.45659881, G=4.936979644, H=32.91319763, I=5.674689247, J=14.18672312, K=16.45659881, L=16.45659881, M=16.45659881, N=16.45659881, O=19.79296191, P=2.047547784, Q=16.45659881, R=0, S=16.45659881, T=44.66791107, U=16.45659881
[104] A="... among people over 5"
    C:U  =C100-C96   <- as written in C104  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=112.5731294, G=33.77193881, H=225.1462587, I=38.81832047, J=97.04580118, K=45.02925175, L=900.585035, M=112.5731294, N=112.5731294, O=129.2404, P=13.36969655, Q=112.5731294, R=0, S=112.5731294, T=212.05636, U=112.5731294
[106] A="Net deaths averted by mRDTs (malaria and non-malaria)"
[107] A="... among children under 5" | B="calc"
    C:U  =C103+C87   <- as written in C107  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=133.6059736, G=122.0863545, H=150.0625724, I=122.8240641, J=131.3360979, K=133.6059736, L=133.6059736, M=63.31634874, N=262.4702859, O=97.89254511, P=80.14713099, Q=133.6059736, R=117.1493748, S=133.6059736, T=378.5436293, U=121.0542549
[108] A="... among people over 5" | B="calc"
    C:U  =C104+C88   <- as written in C108  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=407.3263659, G=328.5251753, H=519.8994953, I=333.571557, J=391.7990377, K=339.7824883, L=1195.338272, M=230.474424, N=731.5549261, O=325.7425577, P=209.8718542, Q=407.3263659, R=294.7532365, S=407.3263659, T=795.0508429, U=375.745662
[110] A="Moral weights"
[111] A="Moral weight for averting the death of"
[112] A="... children under 5" | B="input"
    C:E  entered values: C=116, D=116, E=116
    F:U  =Main!$C116   <- as written in F112  fmt 0
        values: F=116.2526158, G=116.2526158, H=116.2526158, I=116.2526158, J=116.2526158, K=116.2526158, L=116.2526158, M=116.2526158, N=116.2526158, O=116.2526158, P=116.2526158, Q=116.2526158, R=116.2526158, S=116.2526158, T=116.2526158, U=116.2526158
[113] A="... people over the age of 5" | B="input"
    C:E  entered values: C=73, D=73, E=73
    F:U  =Main!$C117   <- as written in F113  fmt 0
        values: F=73.19140463, G=73.19140463, H=73.19140463, I=73.19140463, J=73.19140463, K=73.19140463, L=73.19140463, M=73.19140463, N=73.19140463, O=73.19140463, P=73.19140463, Q=73.19140463, R=73.19140463, S=73.19140463, T=73.19140463, U=73.19140463
[114] A="Total units of value for under 5 deaths averted" | B="calc"
    C:U  =C112*C107   <- as written in C114  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=15532.04392, G=14192.85806, H=17445.16658, I=14278.61873, J=15268.16493, K=15532.04392, L=15532.04392, M=7360.691163, N=30512.8573, O=11380.26444, P=9317.313626, Q=15532.04392, R=13618.92126, S=15532.04392, T=44006.68709, U=14072.87378
[115] A="Total units of value for over 5 deaths averted" | B="calc"
    C:U  =C113*C108   <- as written in C115  fmt #,##0
        values: C=#REF!, D=#REF!, E=#REF!, F=29812.78886, G=24045.21904, H=38052.17432, I=24414.5708, J=28676.3219, K=24869.15758, L=87488.4871, M=16868.74682, N=53543.5326, O=23841.55534, P=15360.8158, Q=29812.78886, R=21573.4034, S=29812.78886, T=58190.88794, U=27501.35278
[116] A="Cost per death averted" | B="calc"
    C:E  =C5/SUM(C107:C108)   <- as written in C116  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: C=#REF!, D=#REF!, E=#REF!
    F:U  =F5/SUM(F107:F108)*1.08   <- as written in F116  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: F=1556.571753, G=1868.571806, H=1256.787571, I=1844.890619, J=1609.52676, K=1778.66608, L=633.5856475, M=2865.985178, N=847.06101, O=1987.559564, P=2903.25821, Q=1556.571753, R=2044.172522, S=1556.571753, T=717.4539587, U=1694.847304
[117] A="Units of value generated per dollar spent" | B="calc"
    C:E  =SUM(C114,C115)/C5   <- as written in C117  (pattern 1 of 2 in this row)  fmt 0.0000
        values: C=#REF!, D=#REF!, E=#REF!
    F:U  =SUM(F114,F115)/F5/1.08   <- as written in F117  (pattern 2 of 2 in this row)  fmt 0.0000
        values: F=0.05385372064, G=0.04541339323, H=0.06591133124, I=0.0459539068, J=0.05219060194, K=0.04798242459, L=0.1223521746, M=0.02877605461, N=0.09982944169, O=0.04183113988, P=0.02930894231, Q=0.05385372064, R=0.04179611005, S=0.05385372064, T=0.1213747922, U=0.04937556599
[118] A="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program" | B="input"
    C:E  entered values: C=0.0033545, D=0.0033545, E=0.0033545  fmt 0.000
    F:U  =Main!$C122   <- as written in F118  fmt 0.000
        values: F=0.0033545, G=0.0033545, H=0.0033545, I=0.0033545, J=0.0033545, K=0.0033545, L=0.0033545, M=0.0033545, N=0.0033545, O=0.0033545, P=0.0033545, Q=0.0033545, R=0.0033545, S=0.0033545, T=0.0033545, U=0.0033545
[119] A="Initial cost-effectiveness" | B="calc"
    C:U  =C117/C118   <- as written in C119  fmt 0
        values: C=#REF!, D=#REF!, E=#REF!, F=16.0541722, G=13.53805134, H=19.64863057, I=13.69918223, J=15.55838484, K=14.30389763, L=36.47404221, M=8.5783439, N=29.75985741, O=12.47015647, P=8.737201465, Q=16.0541722, R=12.45971383, S=16.0541722, T=36.18267766, U=14.71920286
[121] A="% of units of value coming from"
[122] A="...malaria deaths averted" | B="calc"
    C:U  =(C87*C112+C88*C113)/(C114+C115)   <- as written in C122  fmt 0%
        values: C=#REF!, D=#REF!, E=#REF!, F=0.7761044093, G=0.9203476569, H=0.6341263219, I=0.9095224531, J=0.8008359454, K=0.8710712392, L=0.3416049627, M=0.5809845805, N=0.8792178901, O=0.6661083931, P=0.9507021122, Q=0.7761044093, R=1, S=0.7761044093, T=0.7973194144, U=0.7557980278
[123] A="...non-malaria deaths averted" | B="calc"
    C:U  =(C103*C112+C104*C113)/(C114+C115)   <- as written in C123  fmt 0%
        values: C=#REF!, D=#REF!, E=#REF!, F=0.2238955907, G=0.0796523431, H=0.3658736781, I=0.09047754688, J=0.1991640546, K=0.1289287608, L=0.6583950373, M=0.4190154195, N=0.1207821099, O=0.3338916069, P=0.0492978878, Q=0.2238955907, R=0, S=0.2238955907, T=0.2026805856, U=0.2442019722
[125] A="Income effects"
[126] A="Number of cases successfully treated among children under 5" | B="feed"
    C:U  =(C45-C34)*C26   <- as written in C126  fmt #,##0
        values: C=20364.13938, D=25110.61754, E=19098.01385, F=14553.44591, G=14553.44591, H=14553.44591, I=14553.44591, J=14553.44591, K=14553.44591, L=14553.44591, M=14553.44591, N=14553.44591, O=9702.297273, P=9702.297273, Q=14553.44591, R=14553.44591, S=14553.44591, T=19751.10516, U=14553.44591
[127] A="Number of cases successfully treated among children aged 5-14" | B="feed"
    C:U  =C22*C13*(1+C14)*(C45-C34)   <- as written in C127  fmt #,##0
        values: C=13012.22226, D=16269.8561, E=12440.66245, F=9299.321184, G=9299.321184, H=9299.321184, I=9299.321184, J=9299.321184, K=9299.321184, L=9299.321184, M=9299.321184, N=9299.321184, O=6199.547456, P=6199.547456, Q=9299.321184, R=9299.321184, S=9299.321184, T=9299.321184, U=9299.321184
[128] A="Increase in annual income per malaria case averted among people under age 15" | B="input"
    C:E  entered values: C=0.00645, D=0.00645, E=0.00645  fmt 0.00%
    F:U  =Main!$C132   <- as written in F128  fmt 0.00%
        values: F=0.0058088, G=0.0058088, H=0.0058088, I=0.0058088, J=0.0058088, K=0.0058088, L=0.0058088, M=0.0058088, N=0.0058088, O=0.0058088, P=0.0058088, Q=0.0058088, R=0.0058088, S=0.0058088, T=0.0058088, U=0.0058088
[129] A="Adjusted increase in ln(income) per malaria case averted among people under age 15" | B="calc"
    C:U  =ln(1+C128)-ln(1)   <- as written in C129  fmt 0.000
        values: C=0.006429287765, D=0.006429287765, E=0.006429287765, F=0.005791993972, G=0.005791993972, H=0.005791993972, I=0.005791993972, J=0.005791993972, K=0.005791993972, L=0.005791993972, M=0.005791993972, N=0.005791993972, O=0.005791993972, P=0.005791993972, Q=0.005791993972, R=0.005791993972, S=0.005791993972, T=0.005791993972, U=0.005791993972
[130] A="Average number of years between getting treated and the beginning of long-term benefits" | B="input"
    C:E  entered values: C=15, D=15, E=15
    F:U  =Main!$C134   <- as written in F130  fmt #,##0
        values: F=10, G=10, H=10, I=10, J=10, K=10, L=10, M=10, N=10, O=10, P=10, Q=10, R=10, S=10, T=10, U=10
[131] A="Discount rate for future benefits" | B="input"
    C:E  entered values: C=0.04, D=0.04, E=0.04  fmt 0%
    F:U  =Main!$C135   <- as written in F131  fmt 0%
        values: F=0.04, G=0.04, H=0.04, I=0.04, J=0.04, K=0.04, L=0.04, M=0.04, N=0.04, O=0.04, P=0.04, Q=0.04, R=0.04, S=0.04, T=0.04, U=0.04
[132] A="Discounted increase in ln(income) per malaria case averted among people under age 15" | B="calc"
    C:E  =C129/(1+C131)^C130   <- as written in C132  (pattern 1 of 2 in this row)  fmt 0.000
        values: C=0.003569955274, D=0.003569955274, E=0.003569955274
    F:U  =Main!$C136   <- as written in F132  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.003912863593, G=0.003912863593, H=0.003912863593, I=0.003912863593, J=0.003912863593, K=0.003912863593, L=0.003912863593, M=0.003912863593, N=0.003912863593, O=0.003912863593, P=0.003912863593, Q=0.003912863593, R=0.003912863593, S=0.003912863593, T=0.003912863593, U=0.003912863593
[133] A="Expected number of years long-term benefits of receivign proper treatment will last" | B="input"
    C:E  entered values: C=40, D=40, E=40
    F:U  =Main!$C137   <- as written in F133  fmt #,##0
        values: F=40, G=40, H=40, I=40, J=40, K=40, L=40, M=40, N=40, O=40, P=40, Q=40, R=40, S=40, T=40, U=40
[134] A="Present value of individual lifetime benefits per malaria case averted among people under age 15" | B="calc"
    C:U  =pv(C131,C133,-C132,0,1)   <- as written in C134  fmt #,##0.00
        values: C=0.0734856902, D=0.0734856902, E=0.0734856902, F=0.08054428131, G=0.08054428131, H=0.08054428131, I=0.08054428131, J=0.08054428131, K=0.08054428131, L=0.08054428131, M=0.08054428131, N=0.08054428131, O=0.08054428131, P=0.08054428131, Q=0.08054428131, R=0.08054428131, S=0.08054428131, T=0.08054428131, U=0.08054428131
[135] A="Multiplier for resource sharing within households" | B="input"
    C:E  entered values: C=2, D=2, E=2
    F:U  =Main!$C139   <- as written in F135  fmt #,##0
        values: F=2, G=2, H=2, I=2, J=2, K=2, L=2, M=2, N=2, O=2, P=2, Q=2, R=2, S=2, T=2, U=2
[136] A="Present value of total lifetime benefits per malaria case averted among people under age 15" | B="calc"
    C:U  =C134*C135   <- as written in C136  fmt 0.00
        values: C=0.1469713804, D=0.1469713804, E=0.1469713804, F=0.1610885626, G=0.1610885626, H=0.1610885626, I=0.1610885626, J=0.1610885626, K=0.1610885626, L=0.1610885626, M=0.1610885626, N=0.1610885626, O=0.1610885626, P=0.1610885626, Q=0.1610885626, R=0.1610885626, S=0.1610885626, T=0.1610885626, U=0.1610885626
[137] A="Present value of increase in units of annual ln(income) among people under age 5" | B="calc"
    C:U  =C126*C$136   <- as written in C137  fmt #,##0
        values: C=2992.945676, D=3690.542123, E=2806.861458, F=2344.393683, G=2344.393683, H=2344.393683, I=2344.393683, J=2344.393683, K=2344.393683, L=2344.393683, M=2344.393683, N=2344.393683, O=1562.929122, P=1562.929122, Q=2344.393683, R=2344.393683, S=2344.393683, T=3181.677141, U=2344.393683
[138] A="Present value of increase in units of annual ln(income) among people age 5 to 14" | B="calc"
    C:U  =C127*C$136   <- as written in C138  fmt #,##0
        values: C=1912.424267, D=2391.203209, E=1828.421333, F=1498.014283, G=1498.014283, H=1498.014283, I=1498.014283, J=1498.014283, K=1498.014283, L=1498.014283, M=1498.014283, N=1498.014283, O=998.6761887, P=998.6761887, Q=1498.014283, R=1498.014283, S=1498.014283, T=1498.014283, U=1498.014283
[139] A="Total present value of increase in units of annual ln(income) among people under age 15" | B="calc"
    C:U  =sum(C137:C138)   <- as written in C139  fmt #,##0
        values: C=4905.369944, D=6081.745332, E=4635.282791, F=3842.407966, G=3842.407966, H=3842.407966, I=3842.407966, J=3842.407966, K=3842.407966, L=3842.407966, M=3842.407966, N=3842.407966, O=2561.605311, P=2561.605311, Q=3842.407966, R=3842.407966, S=3842.407966, T=4679.691424, U=3842.407966
[140] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" | B="input"
    C:E  =1/ln(2)   <- as written in C140  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=1.442695041, D=1.442695041, E=1.442695041
    F:U  =Main!$C144   <- as written in F140  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: F=1.442695041, G=1.442695041, H=1.442695041, I=1.442695041, J=1.442695041, K=1.442695041, L=1.442695041, M=1.442695041, N=1.442695041, O=1.442695041, P=1.442695041, Q=1.442695041, R=1.442695041, S=1.442695041, T=1.442695041, U=1.442695041
[141] A="Units of value for long-term income increases" | B="calc"
    C:U  =C140*C139   <- as written in C141  fmt #,##0
        values: C=7076.952891, D=8774.10383, E=6687.299496, F=5543.422917, G=5543.422917, H=5543.422917, I=5543.422917, J=5543.422917, K=5543.422917, L=5543.422917, M=5543.422917, N=5543.422917, O=3695.615278, P=3695.615278, Q=5543.422917, R=5543.422917, S=5543.422917, T=6751.36761, U=5543.422917
[143] A="Supplemental adjustments"
[144] A="Adjustment for income effects" | B="calc"
    C:U  =C141/SUM(C114:C115)   <- as written in C144  fmt 0%
        values: C=#REF!, D=#REF!, E=#REF!, F=0.1222503773, G=0.1449712783, H=0.09988627973, I=0.1432661144, J=0.1261460383, K=0.1372093579, L=0.05380891423, M=0.2287887536, N=0.06594885795, O=0.1049240301, P=0.14975265, Q=0.1222503773, R=0.1575179523, S=0.1222503773, T=0.06606191593, U=0.1333379686
[145] A="Adjustment for additional program benefits and downsides" | B="supp"
    C  =E145   <- as written in C145  (pattern 1 of 4 in this row)  fmt 0%
        values: C=0.3918541667
    D  ='GW adjustments'!B26   <- as written in D145  (pattern 2 of 4 in this row)  fmt 0%
        values: D=0.3918541667
    E  =D145   <- as written in E145  (pattern 3 of 4 in this row)  fmt 0%
        values: E=0.3918541667
    F:U  =Main!$C149   <- as written in F145  (pattern 4 of 4 in this row)  fmt 0%
        values: F=0.3918541667, G=0.3918541667, H=0.3918541667, I=0.3918541667, J=0.3918541667, K=0.3918541667, L=0.3918541667, M=0.3918541667, N=0.3918541667, O=0.3918541667, P=0.3918541667, Q=0.3918541667, R=0.3918541667, S=0.3918541667, T=0.3918541667, U=0.3918541667
[146] A="Adjustment for grantee-level factors" | B="supp"
    C  =E146   <- as written in C146  (pattern 1 of 4 in this row)  fmt 0%
        values: C=-0.07828571429
    D  ='GW adjustments'!B27   <- as written in D146  (pattern 2 of 4 in this row)  fmt 0%
        values: D=-0.07828571429
    E  =D146   <- as written in E146  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.07828571429
    F:U  =Main!$C150   <- as written in F146  (pattern 4 of 4 in this row)  fmt 0%
        values: F=-0.4, G=-0.4, H=-0.4, I=-0.4, J=-0.4, K=-0.4, L=-0.4, M=-0.4, N=-0.4, O=-0.4, P=-0.4, Q=-0.4, R=-0.4, S=-0.4, T=-0.4, U=-0.4
[147] A="Adjustment for leverage" | B="supp"
    C  =E147   <- as written in C147  (pattern 1 of 4 in this row)  fmt 0%
        values: C=-0.03002236165
    D  ='GW adjustments'!B28   <- as written in D147  (pattern 2 of 4 in this row)  fmt 0%
        values: D=-0.03002236165
    E  =D147   <- as written in E147  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.03002236165
    F:U  =Main!$C151   <- as written in F147  (pattern 4 of 4 in this row)  fmt 0%
        values: F=-0.03002236165, G=-0.03002236165, H=-0.03002236165, I=-0.03002236165, J=-0.03002236165, K=-0.03002236165, L=-0.03002236165, M=-0.03002236165, N=-0.03002236165, O=-0.03002236165, P=-0.03002236165, Q=-0.03002236165, R=-0.03002236165, S=-0.03002236165, T=-0.03002236165, U=-0.03002236165
[148] A="Adjustment for funging" | B="supp"
    C  =E148   <- as written in C148  (pattern 1 of 4 in this row)  fmt 0%
        values: C=-0.1681534213
    D  ='GW adjustments'!B29   <- as written in D148  (pattern 2 of 4 in this row)  fmt 0%
        values: D=-0.1681534213
    E  =D148   <- as written in E148  (pattern 3 of 4 in this row)  fmt 0%
        values: E=-0.1681534213
    F:U  =Main!$C152   <- as written in F148  (pattern 4 of 4 in this row)  fmt 0%
        values: F=-0.1681534213, G=-0.1681534213, H=-0.1681534213, I=-0.1681534213, J=-0.1681534213, K=-0.1681534213, L=-0.1681534213, M=-0.1681534213, N=-0.1681534213, O=-0.1681534213, P=-0.1681534213, Q=-0.1681534213, R=-0.1681534213, S=-0.1681534213, T=-0.1681534213, U=-0.1681534213
[149] A="Adjustment for preserving ACT stocks" | B="supp"
    C  =average('ACT stock savings'!$C22,'ACT stock savings'!$C55)   <- as written in C149  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.007054638111
    F:U  =Main!$C153   <- as written in F149  (pattern 2 of 2 in this row)  fmt 0%
        values: F=0.09786172196, G=0.09786172196, H=0.09786172196, I=0.09786172196, J=0.09786172196, K=0.09786172196, L=0.09786172196, M=0.09786172196, N=0.09786172196, O=0.09786172196, P=0.09786172196, Q=0.09786172196, R=0.09786172196, S=0.09786172196, T=0.09786172196, U=0.09786172196
    D:E  EMPTY (no value, no formula)
[150] A="Final CE estimate" | B="calc"
    C:E  =C119*(1+C144)*(1+C145)*(1+C146)*(1+SUM(C147:C148))   <- as written in C150  (pattern 1 of 2 in this row)  fmt 0
        values: C=#REF!, D=#REF!, E=#REF!
    F:U  =F119*(1+F144)*(1+F145)*(1+F146)*(1+SUM(F147:F148))*(1+F149)   <- as written in F150  (pattern 2 of 2 in this row)  fmt 0
        values: F=13.24492409, G=11.39521558, H=15.88736481, I=11.51366982, J=12.8804495, K=11.95822207, L=28.25644755, M=7.749121621, N=23.32056194, O=10.12922266, P=7.384967111, Q=13.24492409, R=10.60248336, S=13.24492409, T=28.35665037, U=12.26353079
```
