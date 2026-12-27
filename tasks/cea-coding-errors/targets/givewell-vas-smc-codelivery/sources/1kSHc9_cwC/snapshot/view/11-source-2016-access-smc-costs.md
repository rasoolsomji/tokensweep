# Source 2016 ACCESS-SMC costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Estimate of total costs and total children targeted, ACCESS-SMC 2016 programs"
[4] A="In-country costs"
[5] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[6] A="Total program costs (includes both recurrent costs AND start-up costs)"
    B:H  entered values: B=4856861, C=1923530, D=1444156, E=3660628, F=3055868, G=5700664, H=623503  fmt "$"#,##0
    I  =sum(B6:H6)   <- as written in I6  fmt "$"#,##0
        values: I=21265210
[7] A="Total recurrent costs (2016, USD)"
    B:H  entered values: B=4856861, C=1923530, D=1443461, E=3660628, F=3055868, G=5700664, H=596168  fmt "$"#,##0
    I  =sum(B7:H7)   <- as written in I7  fmt "$"#,##0
        values: I=21237180
[8] A="Total start-up costs"
    B:H  entered values: B=0, C=0, D=695, E=0, F=0, G=0, H=27335  fmt "$"#,##0
    I  =sum(B8:H8)   <- as written in I8  fmt "$"#,##0
        values: I=28030
[10] A="Source: Table 4, Pg. 16, ACCESS-SMC DRAFT multi-country cost analysis for 2016 (unpublished)"
[12] A="Other costs"
[13] C="Source"
[14] A="Research costs that would be included in future programs (2015-2016)"
    B  ='Source 2015-16 Research costs'!J13   <- as written in B14  fmt "$"#,##0
        values: B=2263333.333
[15] A="Years across which to divide these research costs" | C="ACCESS-SMC did two seasons of SMC distribution"
    B  entered values: B=2
[16] A="Regional costs" | C="http://givewell.org/files/DWDA%202009/Malaria%20Consortium/2015-2016_SMC_costing_summary_consolidated_V3.xlsx"
    B  entered values: B=1788367  fmt "$"#,##0
[17] A="Overheads charged to the program" | C="http://givewell.org/files/DWDA%202009/Malaria%20Consortium/2015-2016_SMC_costing_summary_consolidated_V3.xlsx"
    B  entered values: B=1742815  fmt "$"#,##0
[18] A="Additional overhead (as a rough percentage of other overhead costs)" | C="Arbitrary assumption; Malaria Consortium told us that not all core staff time that supported ACCESS-SMC was included in the above ACCESS-SMC cost estimates. Conversation with Malaria Consortium, November 7, 2016."
    B  =B17*0.25   <- as written in B18  fmt "$"#,##0
        values: B=435703.75
[20] A="Combined"
[21] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[22] A="Implied research costs (weighted by total program costs)"
    B:H  =($B$14/$B$15)*(B6/$I$6)   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=258466.6551, C=102364.1329, D=76853.37726, E=194806.9493, F=162623.5505, G=303371.1601, H=33180.84146
    I  =sum(B22:H22)   <- as written in I22  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=1131666.667
[23] A="Implied regional and global costs (weighted by total program costs)"
    B:H  =sum($B16:$B18)*(B6/$I$6)   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=906015.6326, C=358821.9325, D=269397.8502, E=682866.1955, F=570052.1755, G=1063421.56, H=116310.404
    I  =sum(B23:H23)   <- as written in I23  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=3966885.75
[24] A="Implied total costs of programs"
    B:H  =B6+B22+B23   <- as written in B24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=6021343.288, C=2384716.065, D=1790407.227, E=4538301.145, F=3788543.726, G=7067456.72, H=772994.2454
    I  =sum(B24:H24)   <- as written in I24  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=26363762.42
[26] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[27] A="Target population (3-59 months)"
    B:H  entered values: B=1462033, C=591072, D=438124, E=1479395, F=1119970, G=1783883, H=90925  fmt #,##0
    I  =sum(B27:H27)   <- as written in I27  fmt #,##0
        values: I=6965402
[29] A="Source: Table 4, Pg. 16, ACCESS-SMC DRAFT multi-country cost analysis for 2016 (unpublished)"
[31] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[32] A="Total cost per child targeted implied by the above"
    B:I  =B24/B27   <- as written in B32  fmt "$"#,##0.00
        values: B=4.118472899, C=4.034561044, D=4.086530816, E=3.067673708, F=3.382718935, G=3.961838708, H=8.501448946, I=3.784959205
[33] A="Variation from average"
    B:H  =B32-$I32   <- as written in B33  fmt "$"#,##0.00
        values: B=0.3335136938, C=0.249601839, D=0.3015716114, E=-0.7172854973, F=-0.4022402697, G=0.1768795029, H=4.716489741
[36] A="More details on UNITAID vs government contributions to recurrent costs"
[37] A="Source: SMC Costing Results 2015-2016, sheet "2016 Cross Country Tables""
[38] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[39] A="Total recurrent costs"
    B:H  entered values: B=4856861, C=1923530, D=1443461, E=3660628, F=3055868, G=5700664, H=596168  fmt "$"#,##0
    I  =sum(B39:H39)   <- as written in I39  fmt "$"#,##0
        values: I=21237180
[40] A="UNITAID contributions"
    B:H  entered values: B=4216563, C=1721965, D=1386686, E=3123431, F=2868276, G=4476871, H=581387  fmt "$"#,##0
    I  =sum(B40:H40)   <- as written in I40  fmt "$"#,##0
        values: I=18375179
[41] A="Percent of total recurrent costs"
    B:H  entered values: B=0.8682, C=0.8952, D=0.9607, E=0.8533, F=0.9386, G=0.7853, H=0.9752  fmt 0.00%
    I  =I40/I39   <- as written in I41  fmt 0%
        values: I=0.8652362979
[42] A="Government contributions"
    B:H  entered values: B=640298, C=201565, D=39068, E=537197, F=187592, G=1223793, H=14781  fmt "$"#,##0
    I  =sum(B42:H42)   <- as written in I42  fmt "$"#,##0
        values: I=2844294
[43] A="Percent of total recurrent costs"
    B:H  entered values: B=0.1318, C=0.1048, D=0.0271, E=0.1467, F=0.0614, G=0.2147, H=0.0254  fmt 0.00%
    I  =I42/I39   <- as written in I43  fmt 0%
        values: I=0.1339299285
[44] A="Other contributions"
    B:H  entered values: B=0, C=0, D=17708, E=0, F=0, G=0, H=0  fmt "$"#,##0
    I  =sum(B44:H44)   <- as written in I44  fmt "$"#,##0
        values: I=17708
[45] A="Percent of total recurrent costs"
    B:H  entered values: B=0, C=0, D=0.0123, E=0, F=0, G=0, H=0  fmt 0.00%
    I  =I44/I39   <- as written in I45  fmt 0%
        values: I=0.0008338206862
[48] A="More details on line items contained in recurrent costs, ACCESS-SMC"
[49] A="Source: SMC Costing Results 2015-2016, sheet "2016 Cross Country Tables""
[51] A="Coverage" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[52] A="Target population (3-59 months)"
    B:H  entered values: B=1462033, C=591072, D=438124, E=1479395, F=1119970, G=1783883, H=90925  fmt #,##0
    I  =sum(B52:H52)   <- as written in I52  fmt #,##0
        values: I=6965402
[53] A="Equivalent number of children who received four monthly cycles (3-59 months)"
    B:H  entered values: B=1445016, C=596317, D=437556, E=1166806, F=952522, G=1575265, H=74363  fmt #,##0
    I  =sum(B53:H53)   <- as written in I53  fmt #,##0
        values: I=6247845
[54] A="Recurrent costs" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[55] A="Drugs and supplies"
    B:H  entered values: B=1789281, C=692377, D=526260, E=1432512, F=1199903, G=1888603, H=117070  fmt "$"#,##0
    I  =sum(B55:H55)   <- as written in I55  fmt "$"#,##0
        values: I=7646006
[56] A="SMC distributor remuneration"
    B:H  entered values: B=1206900, C=407563, D=214124, E=855146, F=386701, G=986394, H=108053  fmt "$"#,##0
    I  =sum(B56:H56)   <- as written in I56  fmt "$"#,##0
        values: I=4164881
[57] A="Management"
    B:H  entered values: B=782050, C=240929, D=195086, E=437885, F=882703, G=1426392, H=131060  fmt "$"#,##0
    I  =sum(B57:H57)   <- as written in I57  fmt "$"#,##0
        values: I=4096105
[58] A="Supervision"
    B:H  entered values: B=431810, C=225390, D=122566, E=387202, F=168929, G=557213, H=80148  fmt "$"#,##0
    I  =sum(B58:H58)   <- as written in I58  fmt "$"#,##0
        values: I=1973258
[59] A="Meetings"
    B:H  entered values: B=161301, C=179520, D=36754, E=123227, F=8241, G=127822, H=3840  fmt "$"#,##0
    I  =sum(B59:H59)   <- as written in I59  fmt "$"#,##0
        values: I=640705
[60] A="Training"
    B:H  entered values: B=273756, C=34320, D=149930, E=143404, F=92674, G=428728, H=49881  fmt "$"#,##0
    I  =sum(B60:H60)   <- as written in I60  fmt "$"#,##0
        values: I=1172693
[61] A="SBCC"
    B:H  entered values: B=144607, C=113367, D=112038, E=230844, F=229192, G=148060, H=97437  fmt "$"#,##0
    I  =sum(B61:H61)   <- as written in I61  fmt "$"#,##0
        values: I=1075545
[62] A="Other recurrent program costs"
    B:H  entered values: B=67157, C=30063, D=86702, E=50408, F=87525, G=137452, H=8680  fmt "$"#,##0
    I  =sum(B62:H62)   <- as written in I62  fmt "$"#,##0
        values: I=467987
[63] A="Total recurrent costs"
    B:H  entered values: B=4856861, C=1923530, D=1443461, E=3660628, F=3055868, G=5700664, H=596168  fmt "$"#,##0
    I  =sum(B63:H63)   <- as written in I63  fmt "$"#,##0
        values: I=21237180
[64] A="Percent of recurrent costs by cost category" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[65] A="Drugs and supplies"
    B:H  entered values: B=0.3684, C=0.36, D=0.3646, E=0.3913, F=0.3927, G=0.3313, H=0.1964  fmt 0.00%
    I  =I55/I$63   <- as written in I65  fmt 0%
        values: I=0.3600292506
[66] A="SMC distributor remuneration"
    B:H  entered values: B=0.2485, C=0.2119, D=0.1483, E=0.2336, F=0.1265, G=0.173, H=0.1812  fmt 0.00%
    I  =I56/I$63   <- as written in I66  fmt 0%
        values: I=0.1961127136
[67] A="Management"
    B:H  entered values: B=0.161, C=0.1253, D=0.1352, E=0.1196, F=0.2889, G=0.2502, H=0.2198  fmt 0.00%
    I  =I57/I$63   <- as written in I67  fmt 0%
        values: I=0.1928742422
[68] A="Supervision"
    B:H  entered values: B=0.0889, C=0.1172, D=0.0849, E=0.1058, F=0.0553, G=0.0977, H=0.1344  fmt 0.00%
    I  =I58/I$63   <- as written in I68  fmt 0%
        values: I=0.09291525523
[69] A="Meetings"
    B:H  entered values: B=0.0332, C=0.0933, D=0.0255, E=0.0337, F=0.0027, G=0.0224, H=0.0064  fmt 0.00%
    I  =I59/I$63   <- as written in I69  fmt 0%
        values: I=0.03016902432
[70] A="Training"
    B:H  entered values: B=0.0564, C=0.0178, D=0.1039, E=0.0392, F=0.0303, G=0.0752, H=0.0837  fmt 0.00%
    I  =I60/I$63   <- as written in I70  fmt 0%
        values: I=0.05521886616
[71] A="SBCC"
    B:H  entered values: B=0.0298, C=0.0589, D=0.0776, E=0.0631, F=0.075, G=0.026, H=0.1634  fmt 0%
    I  =I61/I$63   <- as written in I71  fmt 0%
        values: I=0.05064443584
[72] A="Other recurrent program costs"
    B:H  entered values: B=0.0138, C=0.0156, D=0.0601, E=0.0138, F=0.0286, G=0.0241, H=0.0146  fmt 0.00%
    I  =I62/I$63   <- as written in I72  fmt 0%
        values: I=0.02203621196
[73] A="Total"
    B:H  entered values: B=1, C=1, D=1, E=1, F=1, G=1, H=1  fmt 0%
    I  =I63/I$63   <- as written in I73  fmt 0%
        values: I=1
[74] A="Average recurrent cost per child receiving four monthly doses of SMC (3-59 months) (2016, USD)" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[75] A="Drugs and supplies"
    B:H  entered values: B=1.24, C=1.16, D=1.2, E=1.23, F=1.26, G=1.2, H=1.57  fmt "$"#,##0.00
    I  =I55/I$53   <- as written in I75  fmt "$"#,##0.00
        values: I=1.22378292
[76] A="SMC distributor remuneration"
    B:H  entered values: B=0.84, C=0.68, D=0.49, E=0.73, F=0.41, G=0.63, H=1.45  fmt "$"#,##0.00
    I  =I56/I$53   <- as written in I76  fmt "$"#,##0.00
        values: I=0.6666108074
[77] A="Management"
    B:H  entered values: B=0.54, C=0.4, D=0.45, E=0.38, F=0.93, G=0.91, H=1.76  fmt "$"#,##0.00
    I  =I57/I$53   <- as written in I77  fmt "$"#,##0.00
        values: I=0.6556028519
[78] A="Supervision"
    B:H  entered values: B=0.3, C=0.38, D=0.28, E=0.33, F=0.18, G=0.35, H=1.08  fmt "$"#,##0.00
    I  =I58/I$53   <- as written in I78  fmt "$"#,##0.00
        values: I=0.3158301782
[79] A="Meetings"
    B:H  entered values: B=0.11, C=0.3, D=0.08, E=0.11, F=0.01, G=0.08, H=0.05  fmt "$"#,##0.00
    I  =I59/I$53   <- as written in I79  fmt "$"#,##0.00
        values: I=0.1025481586
[80] A="Training"
    B:H  entered values: B=0.19, C=0.06, D=0.34, E=0.12, F=0.1, G=0.27, H=0.67  fmt "$"#,##0.00
    I  =I60/I$53   <- as written in I80  fmt "$"#,##0.00
        values: I=0.1876955974
[81] A="SBCC"
    B:H  entered values: B=0.1, C=0.19, D=0.26, E=0.2, F=0.24, G=0.09, H=1.31  fmt "$"#,##0.00
    I  =I61/I$53   <- as written in I81  fmt "$"#,##0.00
        values: I=0.1721465561
[82] A="Other recurrent program costs"
    B:H  entered values: B=0.05, C=0.05, D=0.2, E=0.04, F=0.09, G=0.09, H=0.12  fmt "$"#,##0.00
    I  =I62/I$53   <- as written in I82  fmt "$"#,##0.00
        values: I=0.07490374681
[83] A="Total"
    B:H  entered values: B=3.36, C=3.23, D=3.3, E=3.14, F=3.21, G=3.62, H=8.02  fmt "$"#,##0.00
    I  =I63/I$53   <- as written in I83  fmt "$"#,##0.00
        values: I=3.399120817
```
