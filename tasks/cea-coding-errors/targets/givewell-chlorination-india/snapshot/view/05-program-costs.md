# Program costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="unit" | G="type" | H="Overall" | I="Andhra Pradesh" | J="Madhya Pradesh" | K="Rajasthan" | L="Odisha" | M="Jharkhand" | N="Assam" | O="Telangana" | P="Gujarat" | Q="Tamil Nadu" | R="Kerala" | S="Uttarakhand" | T="Maharashtra" | U="Himachal Pradesh" | V="Arunachal Pradesh" | W="Bihar" | X="Chhattisgarh" | Y="Goa" | Z="Haryana" | AA="Karnataka" | AB="Manipur" | AC="Meghalaya" | AD="Mizoram" | AE="Nagaland" | AF="Punjab" | AG="Sikkim" | AH="Tripura" | AI="Uttar Pradesh" | AJ="West Bengal"
[2] A="Expected program budget in states where Evidence Action's program will operate during initial grant period" | F="$" | G="feed"
    H  =sum(I18:M18)   <- as written in H2  fmt "$"#,##0
        values: H=44480389.95
[3] A="Expected program budget in states where Evidence Action's program would operate during follow-up grant period" | F="$" | G="feed"
    H  =sum(M36:T36)   <- as written in H3  fmt "$"#,##0
        values: H=52052777.67
[4] A="Expected program budget in states where Evidence Action's program could open additional funding opportunities" | F="$" | G="feed" | H:J="-"
[5] A="Expected program budget in states where Evidence Action's program will operate during initial grant period, by year" | H="Overall" | I="Year 1" | J="Year 2" | K="Year 3" | L="Year 4" | M="Year 5" | N="Year 6" | O="Year 7" | P="Year 8" | Q="Year 9" | R="Year 10" | S="Year 11" | T="Year 12" | U="Year 13" | V="Year 14" | W="Year 15" | X="Year 16" | Y="Year 17" | Z="Year 18" | AA="Year 19" | AB="Year 20" | AC="Year 21" | AD="Year 22" | AE="Year 23" | AF="Year 24" | AG="Year 25" | AH="Year 26" | AI="Year 27" | AJ="Year 28"
[7] C="Evidence Action budget"
[8] E="Budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="input" | H="-" | N:AJ="-"
    I  =transpose(Inputs!H5:H9)   <- as written in I8  fmt "$"#,##0
        values: I=12066356
    J:M  entered values: J=11904190, K=9258834, L=10896261, M=11747412  fmt "$"#,##0
[9] E="Percentage of budget that is fixed costs" | F="%" | G="input" | I:AJ="-"
    H  =sum(Inputs!H25:H26)   <- as written in H9  fmt 0%
        values: H=0.41
[10] E="Percentage of budget that is variable costs" | F="%" | G="input" | I:AJ="-"
    H  =sum(Inputs!H27:H28)   <- as written in H10  fmt 0%
        values: H=0.42
[11] E="Indirect costs, as a percentage of all other budget costs" | F="%" | G="input" | I:AJ="-"
    H  =Inputs!H29/sum(Inputs!H25:H28)   <- as written in H11  fmt 0%
        values: H=0.2048192771
[12] E="Cumulative number of ILC device installations over grant period, Evidence Action estimate" | F="#" | G="supp" | I:AJ="-"
    H  =sum('Program reach'!I45:M46)   <- as written in H12  fmt #,##0
        values: H=35751
[13] E="Cumulative number of ILC device installations over grant period, GiveWell estimate" | F="#" | G="supp" | I:AJ="-"
    H  =sum('Program reach'!I51:M51)/'Program reach'!I13+sum('Program reach'!I52:M52)/'Program reach'!J13   <- as written in H13  fmt #,##0
        values: H=25812.8482
[14] E="Adjustment for lower reach estimated by GiveWell compared to Evidence Action" | F="%" | G="calc" | I:AJ="-"
    H  =H13/H12-1   <- as written in H14  fmt 0%
        values: H=-0.2779824844
[15] E="Discount on expected costs due to return of funds in the event that Evidence Action's program is discontinued" [note] | F="%" | G="input" | H:L="-"
    M  =average(Inputs!I69:J69)-1   <- as written in M15  fmt 0%
        values: M=-0.35
[16] E="Fixed costs for a five-year program in Andhra Pradesh and Madhya Pradesh, adjusted for risk that Evidence Action's program is discontinued" | F="$" | G="calc" | H="-"
    I:L  =I8*$H$9   <- as written in I16  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: I=4947205.96, J=4880717.9, K=3796121.94, L=4467467.01
    M  =M8*$H$9*(1+$M$15)   <- as written in M16  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: M=3130685.298
[17] E="Variable costs for a five-year program in Andhra Pradesh and Madhya Pradesh, adjusted for lower expected reach and risk that Evidence Action's program is discontinued" | F="$" | G="calc" | H="-"
    I:L  =I8*$H$10*(1+$H$14)   <- as written in I17  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: I=3659090.56, J=3609914.149, K=2807716.935, L=3304262.344
    M  =M8*$H$10*(1+$H$14)*(1+$M$15)   <- as written in M17  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: M=2315541.563
[18] E="Budget for a five-year program in Andhra Pradesh and Madhya Pradesh, adjusted for lower expected reach and risk that Evidence Action's program is discontinued" | F="$" | G="calc" | H="-"
    I:M  =sum(I16:I17)*(1+$H$11)   <- as written in I18  fmt "$"#,##0
        values: I=10369031.95, J=10229677.17, K=7956432.38, L=9363529.343, M=6561719.109
[20] C="Cost per person-year of effective ILC coverage provided"
[21] E="Expected government costs incurred due to Evidence Action's program per additional person-year of effective ILC coverage provided" [note] | G="calc" | I:AJ="-"
    F  =Inputs!F34   <- as written in F21
        values: F=
    H  entered values: H=1.09203304  fmt "$"#,##0.00
[22] E="Total program cost per additional person-year of effective ILC coverage provided" [note] | F="$" | G="calc" | I:AJ="-"
    H  entered values: H=2.444811833  fmt "$"#,##0.00
[24] A="Expected program budget in states where Evidence Action's program would operate during follow-up grant period, by year" | H="Overall" | I="Year 1" | J="Year 2" | K="Year 3" | L="Year 4" | M="Year 5" | N="Year 6" | O="Year 7" | P="Year 8" | Q="Year 9" | R="Year 10" | S="Year 11" | T="Year 12" | U="Year 13" | V="Year 14" | W="Year 15" | X="Year 16" | Y="Year 17" | Z="Year 18" | AA="Year 19" | AB="Year 20" | AC="Year 21" | AD="Year 22" | AE="Year 23" | AF="Year 24" | AG="Year 25" | AH="Year 26" | AI="Year 27" | AJ="Year 28"
[26] C="Evidence Action budget"
[27] E="Budget for a 12-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | H="-"
    I  =transpose(Inputs!H13:H24)   <- as written in I27  fmt "$"#,##0
        values: I=16860252
    J:T  entered values: J=19450249, K=12587683, L=15059984, M=20078166, N=26278586, O=28508852, P=8073393, Q=8073393, R=8073393, S=7441562, T=7441562  fmt "$"#,##0
[28] E="Budget for a five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="feed" | H="-"
    I:M  =I8   <- as written in I28  fmt "$"#,##0
        values: I=12066356, J=11904190, K=9258834, L=10896261, M=11747412
[29] E="Expected budget for continued scale-up of initial five-year program in Andhra Pradesh and Madhya Pradesh" | F="$" | G="calc" | H:L="-"
    M  =M27/L27*M18-M18   <- as written in M29  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=2186449.914
    N:T  =N27/sum($I$27:$M$27)*sum($I$18:$M$18,$M$29)   <- as written in N29  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: N=14592956.48, O=15831462.03, P=4483295.741, Q=4483295.741, R=4483295.741, S=4132428.983, T=4132428.983
[30] E="Percentage of budget that is fixed costs" | F="%" | G="input" | I:AJ="-"
    H  =sum(Inputs!H25:H26)   <- as written in H30  fmt 0%
        values: H=0.41
[31] E="Percentage of budget that is variable costs" | F="%" | G="input" | I:AJ="-"
    H  =sum(Inputs!H27:H28)   <- as written in H31  fmt 0%
        values: H=0.42
[32] E="Indirect costs, as a percentage of all other budget costs" | F="%" | G="input" | I:AJ="-"
    H  =Inputs!H29/sum(Inputs!H25:H28)   <- as written in H32  fmt 0%
        values: H=0.2048192771
[33] E="Discount on expected costs due to return of funds in the event that Evidence Action's program is discontinued" [note] | F="%" | G="input" | H:R="-" | U:AJ="-"
    S:T  =average(Inputs!$I$74:$J$74)-1   <- as written in S33  fmt 0%
        values: S=-0.275, T=-0.275
[34] E="Fixed costs for continued scale-up of initial five-year program in Andhra Pradesh and Madhya Pradesh, adjusted for risk that Evidence Action's program is discontinued" | I:L="-" | U:AJ="-"
    M:R  =M29*$H$30   <- as written in M34  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=896444.4648, N=5983112.157, O=6490899.433, P=1838151.254, Q=1838151.254, R=1838151.254
    S:T  =S29*$H$30*(1+S$33)   <- as written in S34  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: S=1228364.515, T=1228364.515
[35] E="Variable costs for continued scale-up of initial five-year program in Andhra Pradesh and Madhya Pradesh, adjusted for risk that Evidence Action's program is discontinued" | I:L="-" | U:AJ="-"
    M:R  =M29*$H$31   <- as written in M35  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: M=918308.964, N=6129041.721, O=6649214.053, P=1882984.211, Q=1882984.211, R=1882984.211
    S:T  =S29*$H$31*(1+S$33)   <- as written in S35  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: S=1258324.625, T=1258324.625
[36] E="Expected budget for continued scale-up of initial five-year program in Andhra Pradesh and Madhya Pradesh, adjusted for risk that Evidence Action's program is discontinued" | F="$" | G="calc" | H:L="-" | U:AJ="-"
    M:T  =sum(M34:M35)*(1+$H$32)   <- as written in M36  fmt "$"#,##0
        values: M=2186449.914, N=14592956.48, O=15831462.03, P=4483295.741, Q=4483295.741, R=4483295.741, S=2996011.012, T=2996011.012
[38] C="Cost per person-year of effective ILC coverage provided"
[39] E="Expected government costs incurred due to Evidence Action's program per additional person-year of effective ILC coverage provided" [note] | F="$" | G="calc" | I:AJ="-"
    H  entered values: H=0.7769794461  fmt "$"#,##0.00
[40] E="Total program cost per additional person-year of effective ILC coverage provided" [note] | F="$" | G="calc" | I:AJ="-"
    H  entered values: H=1.044317355  fmt "$"#,##0.00
[42] A="Expected program budget in states where Evidence Action's program could open additional funding opportunities, by year" | H="Overall" | I="Year 1" | J="Year 2" | K="Year 3" | L="Year 4" | M="Year 5" | N="Year 6" | O="Year 7" | P="Year 8" | Q="Year 9" | R="Year 10" | S="Year 11" | T="Year 12" | U="Year 13" | V="Year 14" | W="Year 15" | X="Year 16" | Y="Year 17" | Z="Year 18" | AA="Year 19" | AB="Year 20" | AC="Year 21" | AD="Year 22" | AE="Year 23" | AF="Year 24" | AG="Year 25" | AH="Year 26" | AI="Year 27" | AJ="Year 28"
[44] C="Expected program budget with Evidence Action's support during follow-up grant period"
[45] E="Evidence Action budget for a 7-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="$" | G="input" | H="-"
    I  =transpose(Inputs!H13:H19)   <- as written in I45  fmt "$"#,##0
        values: I=16860252
    J:O  entered values: J=19450249, K=12587683, L=15059984, M=20078166, N=26278586, O=28508852  fmt "$"#,##0
[46] E="Evidence Action estimate of number of people reached by a 7-year program in Andhra Pradesh, Madhya Pradesh, and Rajasthan" | F="#" | G="input"
    H  =sum(Inputs!I65:K65)   <- as written in H46  fmt #,##0.0
        values: H=214971921
[47] E="Percentage of budget that is fixed costs" | F="%" | G="feed" | I:AJ="-"
    H  =H9   <- as written in H47  fmt 0%
        values: H=0.41
[48] E="Percentage of budget that is variable costs" | F="%" | G="feed" | I:AJ="-"
    H  =H10   <- as written in H48  fmt 0%
        values: H=0.42
[49] E="Expected fixed costs for a seven-year program in one state by end of year, beginning in Year 3" | F="$" | G="calc" | I:AJ="-"
    H  =sum(I45:O45)*H47/3   <- as written in H49  fmt "$"#,##0
        values: H=18972582.17
[50] E="Expected variable cost per person reached for a seven-year program in one state by end of year, beginning in Year 3" | F="$" | G="calc" | I:AJ="-"
    H  =sum(I45:O45)*H48/H46   <- as written in H50  fmt "$"#,##0.00
        values: H=0.2712260465
[51] E="Indirect costs, as a percentage of all other budget costs" | F="%" | G="feed" | I:AJ="-"
    H  =H11   <- as written in H51  fmt 0%
        values: H=0.2048192771
[52] I:AJ="-"
    E:H  =Inputs!E30   <- as written in E52
        values: E=Adjustment for efficiency gains in futur…, F=%, G=input, H=-0.25
[53] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E279)), 'Program reach'!E279)   <- as written in E53  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K279:Q279)   <- as written in H53  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=57447266.4
[54] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E280)), 'Program reach'!E280)   <- as written in E54  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K280:Q280)   <- as written in H54  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=28636886.37
[55] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E281)), 'Program reach'!E281)   <- as written in E55  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K281:Q281)   <- as written in H55  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=24165927.03
[56] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E282)), 'Program reach'!E282)   <- as written in E56  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K282:Q282)   <- as written in H56  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=40918244.75
[57] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E283)), 'Program reach'!E283)   <- as written in E57  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K283:Q283)   <- as written in H57  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=24606612.43
[58] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E284)), 'Program reach'!E284)   <- as written in E58  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K284:Q284)   <- as written in H58  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=8201.313521
[59] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E285)), 'Program reach'!E285)   <- as written in E59  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K285:Q285)   <- as written in H59  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=69443607.02
[60] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E286)), 'Program reach'!E286)   <- as written in E60  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K286:Q286)   <- as written in H60  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=8407938.816
[61] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E287)), 'Program reach'!E287)   <- as written in E61  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K287:Q287)   <- as written in H61  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=8686228.358
[62] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E288)), 'Program reach'!E288)   <- as written in E62  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K288:Q288)   <- as written in H62  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=119323129.8
[63] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E289)), 'Program reach'!E289)   <- as written in E63  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K289:Q289)   <- as written in H63  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=503331.9342
[64] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E290)), 'Program reach'!E290)   <- as written in E64  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K290:Q290)   <- as written in H64  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=2174280.078
[65] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E291)), 'Program reach'!E291)   <- as written in E65  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K291:Q291)   <- as written in H65  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=59105899.26
[66] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E292)), 'Program reach'!E292)   <- as written in E66  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K292:Q292)   <- as written in H66  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=36947415.35
[67] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E293)), 'Program reach'!E293)   <- as written in E67  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K293:Q293)   <- as written in H67  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=0
[68] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E294)), 'Program reach'!E294)   <- as written in E68  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K294:Q294)   <- as written in H68  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=29886166.96
[69] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E295)), 'Program reach'!E295)   <- as written in E69  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K295:Q295)   <- as written in H69  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=65465601.77
[70] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E296)), 'Program reach'!E296)   <- as written in E70  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K296:Q296)   <- as written in H70  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=3491378.912
[71] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E297)), 'Program reach'!E297)   <- as written in E71  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K297:Q297)   <- as written in H71  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=3815276.751
[72] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E298)), 'Program reach'!E298)   <- as written in E72  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K298:Q298)   <- as written in H72  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1143338.456
[73] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E299)), 'Program reach'!E299)   <- as written in E73  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K299:Q299)   <- as written in H73  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=3870481.171
[74] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E300)), 'Program reach'!E300)   <- as written in E74  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K300:Q300)   <- as written in H74  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=19152377.79
[75] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E301)), 'Program reach'!E301)   <- as written in E75  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K301:Q301)   <- as written in H75  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=1036234.641
[76] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E302)), 'Program reach'!E302)   <- as written in E76  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K302:Q302)   <- as written in H76  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=6019699.311
[77] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E303)), 'Program reach'!E303)   <- as written in E77  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K303:Q303)   <- as written in H77  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=119057167.2
[78] F="#" | G="supp" | I:AJ="-"
    E  =HYPERLINK(buildUrl(CELL("address", 'Program reach'!E304)), 'Program reach'!E304)   <- as written in E78  (pattern 1 of 2 in this row)
        values: E=#NAME?
    H  =SUM('Program reach'!K304:Q304)   <- as written in H78  (pattern 2 of 2 in this row)  fmt #,##0
        values: H=6953271.699
[79] E="Expected program budget for a seven-year program with Evidence Action's support, Rajasthan" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H53))*(1+$H$51)*(1+$H$52)   <- as written in H79  fmt "$"#,##0
        values: H=31223292.58
[80] E="Expected program budget for a seven-year program with Evidence Action's support, Odisha" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H54))*(1+$H$51)*(1+$H$52)   <- as written in H80  fmt "$"#,##0
        values: H=24162335.83
[81] E="Expected program budget for a seven-year program with Evidence Action's support, Jharkhand" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H55))*(1+$H$51)*(1+$H$52)   <- as written in H81  fmt "$"#,##0
        values: H=23066576.22
[82] E="Expected program budget for a seven-year program with Evidence Action's support, Assam" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H56))*(1+$H$51)*(1+$H$52)   <- as written in H82  fmt "$"#,##0
        values: H=27172297.52
[83] E="Expected program budget for a seven-year program with Evidence Action's support, Telangana" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H57))*(1+$H$51)*(1+$H$52)   <- as written in H83  fmt "$"#,##0
        values: H=23174581.07
[84] E="Expected program budget for a seven-year program with Evidence Action's support, Gujarat" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H58))*(1+$H$51)*(1+$H$52)   <- as written in H84  fmt "$"#,##0
        values: H=17145909.56
[85] E="Expected program budget for a seven-year program with Evidence Action's support, Tamil Nadu" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H59))*(1+$H$51)*(1+$H$52)   <- as written in H85  fmt "$"#,##0
        values: H=34163401.05
[86] E="Expected program budget for a seven-year program with Evidence Action's support, Kerala" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H60))*(1+$H$51)*(1+$H$52)   <- as written in H86  fmt "$"#,##0
        values: H=19204548.96
[87] E="Expected program budget for a seven-year program with Evidence Action's support, Uttarakhand" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H61))*(1+$H$51)*(1+$H$52)   <- as written in H87  fmt "$"#,##0
        values: H=19272753.21
[88] E="Expected program budget for a seven-year program with Evidence Action's support, Maharashtra" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H62))*(1+$H$51)*(1+$H$52)   <- as written in H88  fmt "$"#,##0
        values: H=46388062.9
[89] E="Expected program budget for a seven-year program with Evidence Action's support, Himachal Pradesh" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H63))*(1+$H$51)*(1+$H$52)   <- as written in H89  fmt "$"#,##0
        values: H=17267258.05
[90] E="Expected program budget for a seven-year program with Evidence Action's support, Arunachal Pradesh" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H64))*(1+$H$51)*(1+$H$52)   <- as written in H90  fmt "$"#,##0
        values: H=17676780.33
[91] E="Expected program budget for a seven-year program with Evidence Action's support, Bihar" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H65))*(1+$H$51)*(1+$H$52)   <- as written in H91  fmt "$"#,##0
        values: H=31629796.59
[92] E="Expected program budget for a seven-year program with Evidence Action's support, Chhattisgarh" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H66))*(1+$H$51)*(1+$H$52)   <- as written in H92  fmt "$"#,##0
        values: H=26199111.66
[93] E="Expected program budget for a seven-year program with Evidence Action's support, Goa" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H67))*(1+$H$51)*(1+$H$52)   <- as written in H93  fmt "$"#,##0
        values: H=17143899.55
[94] E="Expected program budget for a seven-year program with Evidence Action's support, Haryana" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H68))*(1+$H$51)*(1+$H$52)   <- as written in H94  fmt "$"#,##0
        values: H=24468514.23
[95] E="Expected program budget for a seven-year program with Evidence Action's support, Karnataka" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H69))*(1+$H$51)*(1+$H$52)   <- as written in H95  fmt "$"#,##0
        values: H=33188456.5
[96] E="Expected program budget for a seven-year program with Evidence Action's support, Manipur" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H70))*(1+$H$51)*(1+$H$52)   <- as written in H96  fmt "$"#,##0
        values: H=17999579.88
[97] E="Expected program budget for a seven-year program with Evidence Action's support, Meghalaya" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H71))*(1+$H$51)*(1+$H$52)   <- as written in H97  fmt "$"#,##0
        values: H=18078961.99
[98] E="Expected program budget for a seven-year program with Evidence Action's support, Mizoram" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H72))*(1+$H$51)*(1+$H$52)   <- as written in H98  fmt "$"#,##0
        values: H=17424113.26
[99] E="Expected program budget for a seven-year program with Evidence Action's support, Nagaland" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H73))*(1+$H$51)*(1+$H$52)   <- as written in H99  fmt "$"#,##0
        values: H=18092491.7
[100] E="Expected program budget for a seven-year program with Evidence Action's support, Punjab" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H74))*(1+$H$51)*(1+$H$52)   <- as written in H100  fmt "$"#,##0
        values: H=21837836.64
[101] E="Expected program budget for a seven-year program with Evidence Action's support, Sikkim" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H75))*(1+$H$51)*(1+$H$52)   <- as written in H101  fmt "$"#,##0
        values: H=17397863.85
[102] E="Expected program budget for a seven-year program with Evidence Action's support, Tripura" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H76))*(1+$H$51)*(1+$H$52)   <- as written in H102  fmt "$"#,##0
        values: H=18619230.2
[103] E="Expected program budget for a seven-year program with Evidence Action's support, Uttar Pradesh" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H77))*(1+$H$51)*(1+$H$52)   <- as written in H103  fmt "$"#,##0
        values: H=46322879.77
[104] E="Expected program budget for a seven-year program with Evidence Action's support, West Bengal" | F="$" | G="calc" | I:AJ="-"
    H  =($H$49+($H$50*H78))*(1+$H$51)*(1+$H$52)   <- as written in H104  fmt "$"#,##0
        values: H=18848033.64
```
