# Main CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Main calculations" | F="unit" | G="type" | H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal"
[2] A="Cost-effectiveness of the direct benefits of current grant" | F="xcash" | G="feed"
    H  =H33   <- as written in H2  fmt #,##0.0
        values: H=2.552449208
[3] A="Cost-effectiveness of enabling a future cost-effective funding opportunity in Andhra Pradesh and Madhya Pradesh" | F="xcash" | G="feed"
    H  =H60   <- as written in H3  fmt #,##0.0
        values: H=5.237521932
[4] A="Cost-effectiveness of the indirect impact of the current grant on scale-up of ILC by governments in other states" | F="xcash" | G="feed"
    H  =H81   <- as written in H4  fmt #,##0.0
        values: H=6.880379686
[5] A="Cost-effectiveness of enabling future cost-effective funding opportunities in other states" | F="xcash" | G="feed"
    H  =H109   <- as written in H5  fmt #,##0.0
        values: H=6.968903482
[6] A="Final cost-effectiveness estimate" | F="xcash" | G="calc"
    H  =sum(H2:H5)   <- as written in H6  fmt #,##0.0
        values: H=21.63925431
[7] A="Benefit stream: This grant directly supports scale-up of ILC in Andhra Pradesh and Madhya Pradesh over five years, with benefits sustained for an additional five years (total period of 10 years)"
[8] C="Explanation of this benefit stream:" | I="-Rows 10-14 indicate the costs we expect will be incurred by GiveWell and Evidence Action to support scale-up of ILC in Andhra Pradesh and Madhya Pradesh from Year 1 to Year 5 (5 years total). -Rows 15-19 take the total number of people we expect will receive ILC due to Evidence Action's program over a 10 year period (the 5-year grant period plus an additional 5 years over which we expect benefits…"
[10] F="$" | G="input" | I:AJ="-"
    C  ='Program costs'!A2   <- as written in C10  (pattern 1 of 2 in this row)
        values: C=Expected program budget in states where …
    H  ='Program costs'!H2   <- as written in H10  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=44480389.95
[11] F="%" | G="input" | I:AJ="-"
    C  =Inputs!E11   <- as written in C11  (pattern 1 of 2 in this row)
        values: C=Proportion of five-year program supporte…
    H  =Inputs!H11   <- as written in H11  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.6944941777
[12] F="%" | G="input" | I:AJ="-"
    C  =Inputs!E12   <- as written in C12  (pattern 1 of 2 in this row)
        values: C=Proportion of five-year program supporte…
    H  =Inputs!H12   <- as written in H12  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.3055058223
[13] C="Expected GiveWell funds spent to support program" | F="$" | G="calc" | I:AJ="-"
    H  =H10*H11   <- as written in H13  fmt "$"#,##0
        values: H=30891371.84
[14] C="Expected Evidence Action unrestricted funds spent to support program" | F="$" | G="calc" | I:AJ="-"
    H  =H10*H12   <- as written in H14  fmt "$"#,##0
        values: H=13589018.11
[15] C="Total person-years of effective ILC coverage provided" | F="#" | G="supp" | K:AJ="-"
    H  =sum(I15:J15)   <- as written in H15  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=96357708.17
    I  =sum('Program reach'!I68:AJ68)   <- as written in I15  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=43020900.37
    J  =sum('Program reach'!I69:AJ69)   <- as written in J15  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=53336807.8
[16] C="In the absence of Evidence Action's program, expected person-years of effective ILC coverage provided" | F="#" | G="supp" | K:AJ="-"
    H  =sum(I16:J16)   <- as written in H16  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=32187266.84
    I  =sum('Program reach'!I70:AJ70)   <- as written in I16  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=19189849.22
    J  =sum('Program reach'!I71:AJ71)   <- as written in J16  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=12997417.62
[17] C="Probability that Evidence Action's program succeeds" | F="%" | G="supp" | K:AJ="-"
    H  =average.weighted(I17,I15-I16,J17,J15-J16)   <- Google-only formula recovered from the export wrapper, as in H17; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: H=0.5267797815
    I  ='Program reach'!H86   <- as written in I17  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.6087385985
    J  ='Program reach'!H87   <- as written in J17  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.4783614798
[18] C="Discount to expected reach for intertemporal uncertainty" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H82   <- as written in H18  fmt 0%
        values: H=0.9726972221
[19] C="Additional person-years of effective ILC coverage provided due to Evidence Action's program" | F="#" | G="calc" | K:AJ="-"
    H  =(H15-H16)*H17*H18   <- as written in H19  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=32880756.39
    I:J  =(I15-I16)*I17*$H$18   <- as written in I19  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=14110802.54, J=18769953.86
[20] G="supp" | K:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", 'ILC benefits'!D17)), 'ILC benefits'!D17)   <- as written in C20  (pattern 1 of 4 in this row)
        values: C=#NAME?
    F  ='ILC benefits'!E17   <- as written in F20  (pattern 2 of 4 in this row)
        values: F=UoV
    H  =average.weighted(I20:J20,$I$19:$J$19)   <- Google-only formula recovered from the export wrapper, as in H20; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: H=476.7453264
    I:J  ='ILC benefits'!H$17   <- as written in I20  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=240.9905103, J=653.9801605
    D:E  EMPTY (no value, no formula)
[21] G="supp" | K:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", 'ILC benefits'!D29)), 'ILC benefits'!D29)   <- as written in C21  (pattern 1 of 4 in this row)
        values: C=#NAME?
    F  ='ILC benefits'!E29   <- as written in F21  (pattern 2 of 4 in this row)
        values: F=UoV
    H  =average.weighted(I21:J21,$I$19:$J$19)   <- Google-only formula recovered from the export wrapper, as in H21; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: H=1031.608808
    I:J  ='ILC benefits'!H$29   <- as written in I21  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=646.0203232, J=1321.485012
    D:E  EMPTY (no value, no formula)
[22] G="supp" | K:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", 'ILC benefits'!D39)), 'ILC benefits'!D39)   <- as written in C22  (pattern 1 of 4 in this row)
        values: C=#NAME?
    F  ='ILC benefits'!E39   <- as written in F22  (pattern 2 of 4 in this row)
        values: F=UoV
    H  =average.weighted(I22:J22,$I$19:$J$19)   <- Google-only formula recovered from the export wrapper, as in H22; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt #,##0
        values: H=168.326958
    I:J  ='ILC benefits'!H$39   <- as written in I22  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=132.186596, J=195.4964181
    D:E  EMPTY (no value, no formula)
[23] C="Total units of value from long-term income increases of children under 15 (per 100,000 total people reached)" | F="UoV" | G="supp" | K:AJ="-"
    H  =average.weighted(I23:J23,$I$19:$J$19)   <- Google-only formula recovered from the export wrapper, as in H23; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=716.7406662
    I:J  =sum('ILC benefits'!H$51:H$52)   <- as written in I23  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=465.3188945, J=905.753543
[24] C="Supplemental unmodeled adjustments to expected program benefits (risk of funging, expected decline in disease burden, medical treatment costs averted, positive spillover effects)" | F="%" | G="input" | I:AJ="-"
    H  =(1+Inputs!H305)*(1+sum(Inputs!H308:H309))*(1+Inputs!H311)   <- as written in H24  fmt 0%
        values: H=0.8671875
[25] C="Total units of value gained before accounting for value lost from leveraging" | F="UoV" | G="calc" | K:AJ="-"
    H:J  =H19*sum(H20:H23)/100000*$H$24   <- as written in H25  fmt #,##0
        values: H=682455.0371, I=181655.9808, J=500799.0563
[26] C="Expected government costs incurred due to Evidence Action's program per person-year of effective ILC coverage provided" | I:AJ="-"
    H  ='Program costs'!H21   <- as written in H26  fmt "$"#,##0.00
        values: H=1.09203304
[27] G="input" | I:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E282)), Inputs!E282)   <- as written in C27  (pattern 1 of 2 in this row)
        values: C=#NAME?
    F,H  =Inputs!F282   <- as written in F27  (pattern 2 of 2 in this row)
        values: F=UoV, H=0.00123
    D:E  EMPTY (no value, no formula)
[28] C="Units of value lost due to diverting government funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =H19*H26*H27   <- as written in H28  fmt #,##0
        values: H=44165.45301
[29] I:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E283)), Inputs!E283)   <- as written in C29  (pattern 1 of 2 in this row)
        values: C=#NAME?
    F:H  =Inputs!F283   <- as written in F29  (pattern 2 of 2 in this row)
        values: F=UoV, G=input, H=0.0275069
    D:E  EMPTY (no value, no formula)
[30] C="Units of value lost due to diverting Evidence Action unrestricted funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =H14*H29   <- as written in H30  fmt #,##0
        values: H=373791.7622
[31] C="Total units of value lost due to diverting funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =sum(H28,H30)   <- as written in H31  fmt #,##0
        values: H=417957.2152
[32] C="Total additional units of value gained" | F="UoV" | G="calc" | I:AJ="-"
    H  =H25-H31   <- as written in H32  fmt #,##0
        values: H=264497.8219
[33] C="Cost-effectiveness of benefit stream" | F="xcash" | G="calc" | I:AJ="-"
    H  =H32/H13/Inputs!H289   <- as written in H33  fmt #,##0
        values: H=2.552449208
[35] A="Benefit stream: If this grant is successful, it enables a highly cost-effective follow-up funding opportunity to continue scaling ILC in Andhra Pradesh and Madhya Pradesh for eight years, with benefits sustained for an additional five years (total period of 13 years)"
[36] C="Explanation of this benefit stream:" | I="-Row 38 indicates the costs we expect will be incurred by GiveWell to continue supporting scale-up of ILC in Andhra Pradesh and Madhya Pradesh from Year 5 through Year 12 (8 years total). -Rows 39-46 take the total number of people we expect will receive ILC due to Evidence Action's program over a 13-year period (the 8-year grant period plus an additional 5 years over which we expect benefits to p…"
[38] C="Expected program budget supported by GiveWell in states where Evidence Action's program will operate during follow-up grant period" | F="$" | G="supp" | I:AJ="-"
    H  =sum('Program costs'!I36:T36)   <- as written in H38  fmt "$"#,##0
        values: H=52052777.67
[39] C="Total person-years of effective ILC coverage provided" | F="#" | G="supp" | K:AJ="-"
    H  =sum(I39:J39)   <- as written in H39  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=408041005.9
    I  =sum('Program reach'!M102:Y102)   <- as written in I39  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=183507009.7
    J  =sum('Program reach'!M103:Y103)   <- as written in J39  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=224533996.3
[40] C="In the absence of an initial grant or follow-up grant, expected person-years of effective ILC coverage provided" | F="#" | G="supp" | K:AJ="-"
    H  =sum(I40:J40)   <- as written in H40  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=90326513.02
    I  =sum('Program reach'!I115:AJ115)   <- as written in I40  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=51292095.66
    J  =sum('Program reach'!I116:AJ116)   <- as written in J40  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=39034417.36
[41] C="In the absence of a follow-up grant, expected additional person-years of effective ILC coverage provided due to the initial grant over this 13-year period" | F="#" | G="supp" | K:AJ="-"
    H  =sum(I41:J41)   <- as written in H41  (pattern 1 of 3 in this row)  fmt #,##0
        values: H=44886491.39
    I  =sum('Program reach'!I119:AJ119)   <- as written in I41  (pattern 2 of 3 in this row)  fmt #,##0
        values: I=15515089.05
    J  =sum('Program reach'!I120:AJ120)   <- as written in J41  (pattern 3 of 3 in this row)  fmt #,##0
        values: J=29371402.35
[42] C="Probability that Evidence Action's program supported by a follow-up grant succeeds, assuming program success during the initial grant period" | F="%" | G="supp" | K:AJ="-"
    H  =average.weighted(I42,I39-I41-I40,J42,J39-J41-J40)   <- Google-only formula recovered from the export wrapper, as in H42; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: H=0.7555569473
    I  ='Program reach'!H132   <- as written in I42  (pattern 2 of 3 in this row)  fmt 0%
        values: I=0.7815145328
    J  ='Program reach'!H133   <- as written in J42  (pattern 3 of 3 in this row)  fmt 0%
        values: J=0.7361546476
[43] C="Discount to expected reach for intertemporal uncertainty" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H131   <- as written in H43  fmt 0%
        values: H=0.9445549283
[44] C="Probability that Evidence Action's program succeeds during the initial grant period (5 years total)" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H85   <- as written in H44  fmt 0%
        values: H=0.596014846
[45] C="Probability that we believe Evidence Action's program in Andhra Pradesh and Madhya Pradesh continues to be above our cost-effectiveness bar for funding by end of year 4" | F="%" | G="input" | I:AJ="-"
    H  =Inputs!H76   <- as written in H45  fmt 0%
        values: H=0.85
[46] C="Additional person-years of effective ILC coverage provided due to a follow-up grant" | F="#" | G="calc" | K:AJ="-"
    H:J  =(H39-sum(H40:H41))*H42*$H$43*$H$44*$H$45   <- as written in H46  fmt #,##0
        values: H=98641431.62, I=43642586.84, J=54998844.78
[47] F="UoV" | G="supp" | K:AJ="-"
    C  =C20   <- as written in C47  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(I47:J47,$I$46:$J$46)   <- Google-only formula recovered from the export wrapper, as in H47; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=471.2583936
    I:J  ='ILC benefits'!H$17   <- as written in I47  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=240.9905103, J=653.9801605
    D:E  EMPTY (no value, no formula)
[48] F="UoV" | G="supp" | K:AJ="-"
    C  =C21   <- as written in C48  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(I48:J48,$I$46:$J$46)   <- Google-only formula recovered from the export wrapper, as in H48; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=1022.634662
    I:J  ='ILC benefits'!H$29   <- as written in I48  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=646.0203232, J=1321.485012
    D:E  EMPTY (no value, no formula)
[49] F="UoV" | G="supp" | K:AJ="-"
    C  =C22   <- as written in C49  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(I49:J49,$I$46:$J$46)   <- Google-only formula recovered from the export wrapper, as in H49; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=167.4858311
    I:J  ='ILC benefits'!H$39   <- as written in I49  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=132.186596, J=195.4964181
    D:E  EMPTY (no value, no formula)
[50] F="UoV" | G="supp" | K:AJ="-"
    C  =C23   <- as written in C50  (pattern 1 of 3 in this row)
        values: C=Total units of value from long-term inco…
    H  =average.weighted(I50:J50,$I$46:$J$46)   <- Google-only formula recovered from the export wrapper, as in H50; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=710.8891024
    I:J  =sum('ILC benefits'!H$51:H$52)   <- as written in I50  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=465.3188945, J=905.753543
    D:E  EMPTY (no value, no formula)
[51] C="Supplemental unmodeled adjustments to expected program benefits (risk of funging, expected decline in disease burden, medical treatment costs averted, positive spillover effects)" | F="%" | G="input" | I:AJ="-"
    H  =(1+Inputs!H305)*(1+sum(Inputs!H308:H309))*(1+Inputs!H312)   <- as written in H51  fmt 0%
        values: H=0.66484375
[52] C="Total units of value gained before accounting for value lost from leveraging" | F="UoV" | G="calc" | K:AJ="-"
    H:J  =H46*sum(H47:H50)/100000*$H$51   <- as written in H52  fmt #,##0
        values: H=1555760.375, I=430739.8502, J=1125020.524
[53] C="Expected government costs incurred due to Evidence Action's program per person-year of effective ILC coverage provided" | I:AJ="-"
    H  ='Program costs'!H39   <- as written in H53  fmt "$"#,##0.00
        values: H=0.7769794461
[54] I:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E282)), Inputs!E282)   <- as written in C54  (pattern 1 of 2 in this row)
        values: C=#NAME?
    F:H  =Inputs!F282   <- as written in F54  (pattern 2 of 2 in this row)
        values: F=UoV, G=input, H=0.00123
    D:E  EMPTY (no value, no formula)
[55] C="Units of value lost due to diverting government funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =H46*H53*H54   <- as written in H55  fmt #,##0
        values: H=94270.10883
[56] F="UoV" | G="input" | I:AJ="-"
    C  =Inputs!E281   <- as written in C56  (pattern 1 of 2 in this row)
        values: C=Counterfactual value per dollar spent by…
    H  =Inputs!H281   <- as written in H56  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: H=0.03484
[57] C="Units of value lost due to diverting GiveWell funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =H38*H56*$H$44*$H$45   <- as written in H57  fmt #,##0
        values: H=918751.496
[58] C="Total units of value lost due to diverting funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =sum(H55,H57)   <- as written in H58  fmt #,##0
        values: H=1013021.605
[59] C="Total additional units of value gained" | F="UoV" | G="calc" | I:AJ="-"
    H  =H52-H58   <- as written in H59  fmt #,##0
        values: H=542738.7698
[60] C="Cost-effectiveness of benefit stream" | F="xcash" | G="calc" | I:AJ="-"
    H  =H59/H13/Inputs!H289   <- as written in H60  fmt #,##0
        values: H=5.237521932
[62] A="Benefit stream: If this grant is successful, it causes governments in states beyond Andhra Pradesh and Madhya Pradesh to begin adopting and scaling ILC without Evidence Action support, beginning in Year 3 and persisting through Year 14 (12 years total)"
[63] C="Explanation of this benefit stream:" | I="-Rows 65-66 are the total additional number of people we expect will receive ILC due to the influence that Evidence Action's program in Andhra Pradesh and Madhya Pradesh has on adoption of ILC by governments in other states. Note that unlike for other benefit streams, these figures already incorporate expected reach in the absence of Evidence Action's program because they were modeled based on an …"
[65] C="Conditional on success, additional person-years of effective ILC coverage provided via devices installed at SVS sites in other states" | F="#" | G="supp" | I:J="-"
    H  =sum(K65:AJ65)   <- as written in H65  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=96199134.15
    K  =transpose('Program reach'!H210:H235)   <- as written in K65  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=4677994.027
    L:AJ  entered values: L=2319430.626, M=1968268.908, N=3330177.926, O=1991500.358, P=663.7613712, Q=5623595.432, R=2565464.236, S=2638854.185, T=36250064.76, U=152910.9674, V=175972.193, W=4783649.917, X=3010290.066, Y=0, Z=2418793.418, AA=5300101.148, AB=282569.6699, AC=310265.7777, AD=92534.4336, AE=313278.5972, AF=5818443.886, AG=83866.14222, AH=1830489.589, AI=9693035.755, AJ=566918.3663  fmt #,##0
[66] C="Conditional on success, additional person-years of effective ILC coverage provided via devices installed at MVS sites in other states" | F="#" | G="supp" | I:J="-"
    H  =sum(K66:AJ66)   <- as written in H66  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=34151267.89
    K  =transpose('Program reach'!H236:H261)   <- as written in K66  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=827179.9708
    L:AJ  entered values: L=1822409.778, M=653615.8369, N=900404.9894, O=612069.6382, P=3396789.376, Q=1015946.578, R=3516842.766, S=532412.0864, T=1289547.959, U=1452976.008, V=15657.72684, W=4993271.115, X=95284.89088, Y=88348.0645, Z=172049.4195, AA=807506.8395, AB=47038.65611, AC=122735.7113, AD=5461.357472, AE=0, AF=1643728.04, AG=632.9787278, AH=23377.42887, AI=5962714.533, AJ=4153266.145  fmt #,##0
[67] C="Probability that government programs succeed during the period over which benefits are estimated (years 3-14)" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H269   <- as written in H67  fmt 0%
        values: H=0.7444007197
[68] C="Discount to expected reach for intertemporal uncertainty" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H268   <- as written in H68  fmt 0%
        values: H=0.9546883172
[69] C="Probability of program success in Andhra Pradesh and Madhya Pradesh by end of year 2" | F="%" | G="supp" | I:AJ="-"
    H  =average('Program reach'!J76:J77)   <- as written in H69  fmt 0%
        values: H=0.65
[70] C="Additional person-years of effective ILC coverage provided due to indirect impact on adoption of ILC in other states" | F="#" | G="calc" | I:J="-"
    H,K:AJ  =sum(H65:H66)*$H$68*$H$67*$H$69   <- as written in H70  fmt #,##0
        values: H=60213534.94, K=2543037.702, L=1913264.923, M=1211142.783, N=1954258.278, O=1202682.542, P=1569405.694, Q=3067043.051, R=2809636.176, S=1464921.852, T=17340896.13, U=741816.9028, V=88520.74634, W=4516311.165, X=1434576.674, Y=40811.14584, Z=1196803.41, AA=2821323.611, AB=152257.9305, AC=200018.948, AD=45267.77745, AE=144714.6419, AF=3447045.371, AG=39033.1805, AH=856367.7958, AI=7231953.659, AJ=2180422.849
[71] F="UoV" | G="supp" | I:J="-"
    C  =C20   <- as written in C71  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(K71:AJ71,$K$70:$AJ$70)   <- Google-only formula recovered from the export wrapper, as in H71; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=368.6318939
    K:AJ  ='ILC benefits'!J$17   <- as written in K71  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=482.2738645, L=401.6679694, M=578.1276729, N=501.7427569, O=285.0465191, P=243.7951266, Q=59.56116428, R=1.19723597, S=232.0877428, T=125.1235735, U=112.7175815, V=95.50421498, W=1256.899694, X=218.2851434, Y=6.398257164, Z=296.1609006, AA=103.2972616, AB=205.6985041, AC=282.1912156, AD=101.2263572, AE=28.15242659, AF=193.6692915, AG=22.45356334, AH=81.42863345, AI=991.4092953, AJ=168.4953437
    D:E  EMPTY (no value, no formula)
[72] F="UoV" | G="supp" | I:J="-"
    C  =C21   <- as written in C72  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(K72:AJ72,$K$70:$AJ$70)   <- Google-only formula recovered from the export wrapper, as in H72; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=616.6509956
    K:AJ  ='ILC benefits'!J$29   <- as written in K72  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=979.3163484, L=1298.989745, M=828.2297592, N=589.8021061, O=585.0582729, P=488.9317519, Q=252.8743841, R=18.78944446, S=594.8488217, T=429.2650317, U=276.5160305, V=111.7107894, W=1123.58729, X=737.2612724, Y=20.68329321, Z=530.2913959, AA=417.8728705, AB=284.0168848, AC=321.0279155, AD=195.3890467, AE=44.84276522, AF=337.4426414, AG=55.3006649, AH=189.7189895, AI=1188.480293, AJ=540.0068061
    D:E  EMPTY (no value, no formula)
[73] F="UoV" | G="supp" | I:J="-"
    C  =C22   <- as written in C73  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(K73:AJ73,$K$70:$AJ$70)   <- Google-only formula recovered from the export wrapper, as in H73; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=118.3754229
    K:AJ  ='ILC benefits'!J$39   <- as written in K73  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=142.6049856, L=178.8833842, M=141.979382, N=83.10833415, O=111.0172119, P=121.6896512, Q=67.38271833, R=10.43694574, S=128.1153875, T=125.5989513, U=84.37338806, V=32.79475212, W=163.075715, X=94.62077219, Y=14.37899784, Z=108.6423245, AA=97.66515092, AB=66.01344091, AC=66.71964272, AD=49.86378274, AE=10.48911485, AF=83.60099066, AG=17.52092627, AH=54.9752256, AI=163.7598711, AJ=124.3149402
    D:E  EMPTY (no value, no formula)
[74] F="UoV" | G="supp" | I:J="-"
    C  =C23   <- as written in C74  (pattern 1 of 3 in this row)
        values: C=Total units of value from long-term inco…
    H  =average.weighted(K74:AJ74,$K$70:$AJ$70)   <- Google-only formula recovered from the export wrapper, as in H74; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=606.4498448
    K:AJ  =sum('ILC benefits'!J$51:J$52)   <- as written in K74  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=675.9864319, L=572.9033797, M=933.7919918, N=665.5644708, O=646.2790855, P=500.5684679, Q=206.8614645, R=7.661324646, S=564.078051, T=362.3140294, U=281.8028841, V=231.9638911, W=1792.625744, X=357.7896885, Y=29.85595048, Z=591.8647986, AA=270.8552152, AB=429.3408703, AC=469.9144941, AD=220.5975321, AE=52.86370139, AF=529.3871295, AG=82.48775629, AH=191.0961106, AI=1178.471869, AJ=430.0370107
    D:E  EMPTY (no value, no formula)
[75] C="Supplemental unmodeled adjustments to expected program benefits (risk of funging, expected decline in disease burden, medical treatment costs averted, positive spillover effects)" | F="%" | G="input" | I:AJ="-"
    H  =(1+Inputs!H305)*(1+sum(Inputs!H308:H309))*(1+Inputs!H313)   <- as written in H75  fmt 0%
        values: H=0.7515625
[76] C="Total units of value gained before accounting for value lost from leveraging" | F="UoV" | G="calc" | I:J="-"
    H,K:AJ  =H70*sum(H71:H74)/100000*$H$75   <- as written in H76  fmt #,##0
        values: H=773896.3617, K=43580.01184, L=35264.63522, M=22593.56499, N=27028.14615, O=14709.93358, P=15982.13567, Q=13523.40513, R=804.2083679, S=16725.32252, T=135840.7397, U=4211.574527, V=313.9987506, W=147182.8155, X=15180.22541, Y=21.87428691, Z=13734.58103, AA=18865.00645, AB=1127.228565, AC=1713.504265, AD=192.9283687, AE=148.2949542, AF=29639.85726, AG=52.14830481, AH=3328.893226, AI=191436.6339, AJ=20694.69383
[77] C="Expected government costs incurred due to the indirect effect of Evidence Action's program per person-year of effective ILC coverage provided" [note] | F="$" | G="calc" | I:AJ="-"
    H  entered values: H=0.8224966741  fmt "$"#,##0.00
[78] I:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E282)), Inputs!E282)   <- as written in C78  (pattern 1 of 2 in this row)
        values: C=#NAME?
    F:H  =Inputs!F282   <- as written in F78  (pattern 2 of 2 in this row)
        values: F=UoV, G=input, H=0.00123
    D:E  EMPTY (no value, no formula)
[79] C="Units of value lost due to diverting government funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:AJ="-"
    H  =H70*H77*H78   <- as written in H79  fmt #,##0
        values: H=60916.28163
[80] C="Total additional units of value gained" | F="UoV" | G="calc" | I:AJ="-"
    H  =H76-H79   <- as written in H80  fmt #,##0
        values: H=712980.0801
[81] C="Cost-effectiveness of benefit stream" | F="xcash" | G="calc" | I:AJ="-"
    H  =H80/(H13)/Inputs!H289   <- as written in H81  fmt #,##0
        values: H=6.880379686
[83] A="Benefit stream: If this grant is successful, it enables highly cost-effective funding opportunities to scale ILC in states beyond Andhra Pradesh and Madhya Pradesh over a grant period of seven years, with benefits sustained for an additional five years (total period of 12 years)"
[84] C="Explanation of this benefit stream:" | I="-Row 86 indicates the costs we expect would be incurred by GiveWell to support scale-up of ILC in states beyond Andhra Pradesh and Madhya Pradesh from Year 3 to Year 9 (7 years total). -Rows 87-96 take the total number of people we expect would receive ILC due to Evidence Action's program over a 12-year period in other states (the 7-year grant period plus an additional 5 years over which we expect…"
[86] C="Expected program budget supported by GiveWell in states where Evidence Action's program could open additional funding opportunities (Rajasthan, Bihar, and Uttar Pradesh)" [note] | F="$" | G="supp" | I:J="-"
    H  =sum(K86,W86,AI86)   <- as written in H86  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: H=109175968.9
    K  =transpose('Program costs'!H79:H104)   <- as written in K86  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=31223292.58
    L:AJ  entered values: L=24162335.83, M=23066576.22, N=27172297.52, O=23174581.07, P=17145909.56, Q=34163401.05, R=19204548.96, S=19272753.21, T=46388062.9, U=17267258.05, V=17676780.33, W=31629796.59, X=26199111.66, Y=17143899.55, Z=24468514.23, AA=33188456.5, AB=17999579.88, AC=18078961.99, AD=17424113.26, AE=18092491.7, AF=21837836.64, AG=17397863.85, AH=18619230.2, AI=46322879.77, AJ=18848033.64  fmt "$"#,##0
[87] C="Total person-years of effective ILC coverage provided" | F="#" | G="supp" | I:J="-"
    H  =sum(K87,W87,AI87)   <- as written in H87  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=460723417.9
    K  =transpose('Program reach'!H279:H304)   <- as written in K87  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=112462434.5
    L:AJ  entered values: L=55856346.49, M=47315612.86, N=80076267.5, O=47967320.44, P=15987.37066, Q=135432185.2, R=16446820.09, S=16932647.68, T=232604582.2, U=981178.7072, V=4238470.025, W=115219094.8, X=72357655.43, Y=0, Z=58259110.27, AA=127648884.1, AB=6805979.145, AC=7462468.442, AD=2228786.358, AE=7545488.851, AF=37335014.94, AG=2020001.705, AH=11740862.17, AI=233041888.6, AJ=13623937.79  fmt #,##0
[88] C="In the absence of Evidence Action's program, expected person-years of effective ILC coverage provided" | F="#" | G="supp" | I:J="-"
    H  =sum(K88,W88,AI88)   <- as written in H88  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=57963584.85
    K  =transpose('Program reach'!H312:H337)   <- as written in K88  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=9515880.716
    L:AJ  entered values: L=7757546.133, M=6591108.2, N=11151023.17, O=6657801.782, P=2219.026285, Q=18806744.79, R=6107328.005, S=6300264.366, T=86547029.62, U=365074.9346, V=588294.135, W=15992260.72, X=10081377.3, Y=0, Z=8086288.845, AA=17722235.45, AB=944661.0664, AC=1038771.427, AD=309352.6519, AE=1047377.189, AF=13891534.78, AG=280373.6133, AH=4366222.016, AI=32455443.42, AJ=1898944.939  fmt #,##0
[89] C="In the absence of Evidence Action's program, expected additional person-years of effective ILC coverage provided due to Evidence Action's indirect impact" | F="#" | G="supp" | I:J="-"
    H  =sum(K89,W89,AI89)   <- as written in H89  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=19154679.7
    K  =transpose('Program reach'!H340:H365)   <- as written in K89  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=4677994.027
    L:AJ  entered values: L=2319430.626, M=1968268.908, N=3330177.926, O=1991500.358, P=663.7613712, Q=5623595.432, R=2565464.236, S=2638854.185, T=36250064.76, U=152910.9674, V=175972.193, W=4783649.917, X=3010290.066, Y=0, Z=2418793.418, AA=5300101.148, AB=282569.6699, AC=310265.7777, AD=92534.4336, AE=313278.5972, AF=5818443.886, AG=83866.14222, AH=1830489.589, AI=9693035.755, AJ=566918.3663  fmt #,##0
[90] C="Probability that Evidence Action-supported government programs succeed during the period over which benefits are estimated (years 3-14)" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H399   <- as written in H90  fmt 0%
        values: H=0.7758348235
[91] C="Discount to expected reach for intertemporal uncertainty" | F="%" | G="supp" | I:AJ="-"
    H  ='Program reach'!H398   <- as written in H91  fmt 0%
        values: H=0.9564005724
[92] F="%" | G="input" | I:J="-"
    C  =Inputs!E75   <- as written in C92  (pattern 1 of 3 in this row)
        values: C=Likelihood of additional states being in…
    H  =(((K87-K88-K89)*K92)+((W87-W88-W89)*W92)+((AI87-AI88-AI89)*AI92))/SUM(K87-K88-K89,W87-W88-W89,AI87-AI88-AI89)   <- as written in H92  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7020190304
    K:AJ  =Inputs!K75   <- as written in K92  (pattern 3 of 3 in this row)  fmt 0%
        values: K=0.85, L=0.85, M=0.85, N=0.5, O=0.85, P=0.85, Q=0.85, R=0.85, S=0.85, T=0.85, U=0.85, V=0.85, W=0.35, X=0.75, Y=0.85, Z=0.75, AA=0.85, AB=0.85, AC=0.85, AD=0.85, AE=0.85, AF=0.85, AG=0.85, AH=0.85, AI=0.8, AJ=0.35
    D:E  EMPTY (no value, no formula)
[93] C="Adjustment for reduced indirect impact from ILC scale-up in two instead of three states" | F="%" | G="input" | I:AJ="-"
    H  =Inputs!H118   <- as written in H93  fmt 0%
        values: H=0.6
[94] C="Probability of program success in Andhra Pradesh and Madhya Pradesh by end of year 2" | F="%" | G="supp" | I:AJ="-"
    H  =average('Program reach'!J76:J77)   <- as written in H94  fmt 0%
        values: H=0.65
[95] C="Probability that we believe Evidence Action's program in additional states is above our cost-effectiveness bar for funding by end of year 2" | F="%" | G="input" | I:AJ="-"
    H  =Inputs!H77   <- as written in H95  fmt 0%
        values: H=0.9
[96] C="Additional person-years of effective ILC coverage provided due to follow-up grants in other states" | F="#" | G="calc" | I:J="-"
    H  =(H87-sum(H88:H89))*$H$90*$H$91*$H$92*$H$93*$H$94*$H$95   <- as written in H96  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=70137378.76
    K:AJ  =(K87-sum(K88:K89))*$H$90*$H$91*K92*$H$93*$H$94*$H$95   <- as written in K96  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=21754531.25, L=10134561.16, M=8579791.374, N=8541957.245, O=8704157.865, P=2901.070913, Q=24573404.87, R=1721001.428, S=1769594.26, T=24309000.05, U=102540.8572, V=769113.4687, W=8609043.021, X=11576652.72, Y=0, Z=9327977.42, AA=23162052.04, AB=1235014.096, AC=1353381.297, AD=404435.9395, AE=1369188.115, AF=3901801.381, AG=366549.842, AH=1227354.882, AI=39773804.49, AJ=1017123.09
[97] F="UoV" | G="supp" | I:J="-"
    C  =C20   <- as written in C97  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(K97,$K$96,W97,$W$96,AI97,$AI$96)   <- Google-only formula recovered from the export wrapper, as in H97; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=866.0783444
    K:AJ  ='ILC benefits'!J$17   <- as written in K97  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=482.2738645, L=401.6679694, M=578.1276729, N=501.7427569, O=285.0465191, P=243.7951266, Q=59.56116428, R=1.19723597, S=232.0877428, T=125.1235735, U=112.7175815, V=95.50421498, W=1256.899694, X=218.2851434, Y=6.398257164, Z=296.1609006, AA=103.2972616, AB=205.6985041, AC=282.1912156, AD=101.2263572, AE=28.15242659, AF=193.6692915, AG=22.45356334, AH=81.42863345, AI=991.4092953, AJ=168.4953437
    D:E  EMPTY (no value, no formula)
[98] F="UoV" | G="supp" | I:J="-"
    C  =C21   <- as written in C98  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(K98,$K$96,W98,$W$96,AI98,$AI$96)   <- Google-only formula recovered from the export wrapper, as in H98; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=1115.638531
    K:AJ  ='ILC benefits'!J$29   <- as written in K98  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=979.3163484, L=1298.989745, M=828.2297592, N=589.8021061, O=585.0582729, P=488.9317519, Q=252.8743841, R=18.78944446, S=594.8488217, T=429.2650317, U=276.5160305, V=111.7107894, W=1123.58729, X=737.2612724, Y=20.68329321, Z=530.2913959, AA=417.8728705, AB=284.0168848, AC=321.0279155, AD=195.3890467, AE=44.84276522, AF=337.4426414, AG=55.3006649, AH=189.7189895, AI=1188.480293, AJ=540.0068061
    D:E  EMPTY (no value, no formula)
[99] F="UoV" | G="supp" | I:J="-"
    C  =C22   <- as written in C99  (pattern 1 of 3 in this row)
        values: C=#NAME?
    H  =average.weighted(K99,$K$96,W99,$W$96,AI99,$AI$96)   <- Google-only formula recovered from the export wrapper, as in H99; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=157.114277
    K:AJ  ='ILC benefits'!J$39   <- as written in K99  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=142.6049856, L=178.8833842, M=141.979382, N=83.10833415, O=111.0172119, P=121.6896512, Q=67.38271833, R=10.43694574, S=128.1153875, T=125.5989513, U=84.37338806, V=32.79475212, W=163.075715, X=94.62077219, Y=14.37899784, Z=108.6423245, AA=97.66515092, AB=66.01344091, AC=66.71964272, AD=49.86378274, AE=10.48911485, AF=83.60099066, AG=17.52092627, AH=54.9752256, AI=163.7598711, AJ=124.3149402
    D:E  EMPTY (no value, no formula)
[100] F="UoV" | G="supp" | I:J="-"
    C  =C23   <- as written in C100  (pattern 1 of 3 in this row)
        values: C=Total units of value from long-term inco…
    H  =average.weighted(K100,$K$96,W100,$W$96,AI100,$AI$96)   <- Google-only formula recovered from the export wrapper, as in H100; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: H=1098.000398
    K:AJ  =sum('ILC benefits'!J$51:J$52)   <- as written in K100  (pattern 3 of 3 in this row)  fmt #,##0
        values: K=675.9864319, L=572.9033797, M=933.7919918, N=665.5644708, O=646.2790855, P=500.5684679, Q=206.8614645, R=7.661324646, S=564.078051, T=362.3140294, U=281.8028841, V=231.9638911, W=1792.625744, X=357.7896885, Y=29.85595048, Z=591.8647986, AA=270.8552152, AB=429.3408703, AC=469.9144941, AD=220.5975321, AE=52.86370139, AF=529.3871295, AG=82.48775629, AH=191.0961106, AI=1178.471869, AJ=430.0370107
    D:E  EMPTY (no value, no formula)
[101] C="Supplemental unmodeled adjustments to expected program benefits (risk of funging, expected decline in disease burden, medical treatment costs averted, positive spillover effects)" | F="%" | G="input" | I:AJ="-"
    H  =(1+Inputs!H305)*(1+sum(Inputs!H308:H309))*(1+Inputs!H314)   <- as written in H101  fmt 0%
        values: H=0.7515625
[102] C="Total units of value gained before accounting for value lost from leveraging" | F="UoV" | G="calc" | I:J="-"
    H,K:AJ  =H96*sum(H97:H100)/100000*$H$101   <- as written in H102  fmt #,##0
        values: H=1706218.836, K=372807.1859, L=186796.7149, M=160053.8572, N=118138.5651, O=106460.0005, P=29.54322716, Q=108350.6504, R=492.6060395, S=20203.83181, T=190425.7153, U=582.1631462, V=2728.181565, W=280561.5344, X=122500.3871, Y=0, Z=107048.3762, AA=154874.9174, AB=9143.321226, AC=11594.0247, AD=1723.680076, AE=1403.062511, AF=33550.13455, AG=489.7103604, AH=4771.003034, AI=1052850.116, AJ=9653.655459
[103] C="Expected government costs incurred due to Evidence Action's program per person-year of effective ILC coverage provided" [note] | F="$" | G="feed" | I:AJ="-"
    H  =H77   <- as written in H103  fmt "$"#,##0.00
        values: H=0.8224966741
[104] I:AJ="-"
    C  =HYPERLINK(buildUrl(CELL("address", Inputs!E282)), Inputs!E282)   <- as written in C104  (pattern 1 of 2 in this row)
        values: C=#NAME?
    F:H  =Inputs!F282   <- as written in F104  (pattern 2 of 2 in this row)
        values: F=UoV, G=input, H=0.00123
    D:E  EMPTY (no value, no formula)
[105] C="Units of value lost due to diverting government funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:J="-"
    H,K:AJ  =H96*$H$103*$H$104   <- as written in H105  fmt #,##0
        values: H=70955.94573, K=22008.4264, L=10252.8407, M=8679.925339, N=8641.649652, O=8805.743301, P=2.934929048, Q=24860.19884, R=1741.087079, S=1790.247033, T=24592.70819, U=103.7376022, V=778.0897221, W=8709.51838, X=11711.76279, Y=0, Z=9436.843397, AA=23432.37424, AB=1249.427834, AC=1369.176487, AD=409.1560746, AE=1385.167785, AF=3947.33895, AG=370.8278119, AH=1241.679229, AI=40238.00095, AJ=1028.993841
[106] F="UoV" | G="input" | I:AJ="-"
    C  =Inputs!E281   <- as written in C106  (pattern 1 of 2 in this row)
        values: C=Counterfactual value per dollar spent by…
    H  =Inputs!H281   <- as written in H106  (pattern 2 of 2 in this row)  fmt #,##0.0000
        values: H=0.03484
[107] C="Units of value lost due to diverting GiveWell funds away from alternative spending opportunities" | F="UoV" | G="calc" | I:J="-"
    H  =$H$106*H86*average.weighted(K92,K86,W92,W86,AI92,AI86)*$H$93*$H$94*$H$95   <- Google-only formula recovered from the export wrapper, as in H107; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=913109.5224
    K:AJ  =$H$106*K86*K92*$H$93*$H$94*$H$95   <- as written in K107  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=324550.9518, L=251155.738, M=239765.8495, N=166142.8394, O=240888.5074, P=178223.397, Q=355111.9505, R=199621.953, S=200330.903, T=482181.3692, U=179484.7555, V=183741.5406, W=135378.5026, X=240288.5584, Y=178202.5039, Z=224416.1592, AA=344977.8757, AB=187096.8851, AC=187922.0235, AD=181115.1892, AE=188062.6583, AF=226993.6987, AG=180842.3394, AH=193537.849, AI=453180.068, AJ=80671.35571
[108] C="Total additional units of value gained" | F="UoV" | G="calc" | I:J="-"
    H  =H102-H105-H107   <- as written in H108  (pattern 1 of 2 in this row)  fmt #,##0
        values: H=722153.368
    K:AJ  =if(K102-K105-K107>0,K102-K105-K107,"-")   <- as written in K108  (pattern 2 of 2 in this row)  fmt #,##0
        values: K=26247.80763, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=136473.5134, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=559432.0469, AJ=-
[109] C="Cost-effectiveness of benefit stream" | F="xcash" | G="calc" | I:AJ="-"
    H  =H108/(H13)/Inputs!H289   <- as written in H109  fmt #,##0
        values: H=6.968903482
```
