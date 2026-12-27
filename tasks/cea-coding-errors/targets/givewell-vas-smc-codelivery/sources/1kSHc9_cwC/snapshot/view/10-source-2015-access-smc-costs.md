# Source 2015 ACCESS-SMC costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Estimate of total costs and total children targeted, ACCESS-SMC 2015 programs"
[4] A="In-country costs"
[5] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[6] A="Total program costs (includes both recurrent costs AND start-up costs)"
    B:H  entered values: B=2808875, C=1280489, D=1082096, E=2846692, F=1501826, G=3842413, H=564323  fmt "$"#,##0
    I  =sum(B6:H6)   <- as written in I6  fmt "$"#,##0
        values: I=13926714
[7] A="Total recurrent costs (2015, USD)"
    B:H  entered values: B=2671886, C=1230840, D=1032149, E=2786611, F=1452554, G=3633004, H=508312  fmt "$"#,##0
    I  =sum(B7:H7)   <- as written in I7  fmt "$"#,##0
        values: I=13315356
[8] A="Total start-up costs"
    B:H  =B6-B7   <- as written in B8  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=136989, C=49649, D=49947, E=60081, F=49272, G=209409, H=56011
    I  =sum(B8:H8)   <- as written in I8  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=611358
[10] A="Source: Table 4, Pg. 14, ACCESS-SMC multi-country cost analysis, January 2017"
[12] A="Other costs"
[13] C="Source"
[14] A="Research costs that would be included in future programs (2015-2016)"
    B  ='Source 2015-16 Research costs'!J13   <- as written in B14  fmt "$"#,##0
        values: B=2263333.333
[15] A="Years across which to divide these research costs" | C="ACCESS-SMC did two seasons of SMC distribution"
    B  entered values: B=2
[16] A="Regional costs" | C="http://givewell.org/files/DWDA%202009/Malaria%20Consortium/2015-2016_SMC_costing_summary_consolidated_V3.xlsx"
    B  entered values: B=1982967  fmt "$"#,##0
[17] A="Overheads charged to the program" | C="http://givewell.org/files/DWDA%202009/Malaria%20Consortium/2015-2016_SMC_costing_summary_consolidated_V3.xlsx"
    B  entered values: B=1226113  fmt "$"#,##0
[18] A="Additional overhead (as a rough percentage of other overhead costs)" | C="Arbitrary assumption; Malaria Consortium told us that not all core staff time that supported ACCESS-SMC was included in the above ACCESS-SMC cost estimates. Conversation with Malaria Consortium, November 7, 2016."
    B  =B17*0.25   <- as written in B18  fmt "$"#,##0
        values: B=306528.25
[20] A="Combined"
[21] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[22] A="Implied research costs (weighted by total program costs)"
    B:H  =($B$14/$B$15)*(B6/$I$6)   <- as written in B22  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=228245.5293, C=104050.8707, D=87929.71359, E=231318.4895, F=122036.4275, G=312229.483, H=45856.15303
    I  =sum(B22:H22)   <- as written in I22  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=1131666.667
[23] A="Implied regional and global costs (weighted by total program costs)"
    B:H  =sum($B16:$B18)*(B6/$I$6)   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=709062.0317, C=323241.9142, D=273160.318, E=718608.4155, F=379115.4091, G=969964.5475, H=142455.614
    I  =sum(B23:H23)   <- as written in I23  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=3515608.25
[24] A="Implied total costs of programs"
    B:H  =B6+B22+B23   <- as written in B24  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=3746182.561, C=1707781.785, D=1443186.032, E=3796618.905, F=2002977.837, G=5124607.03, H=752634.7671
    I  =sum(B24:H24)   <- as written in I24  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=18573988.92
[26] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[27] A="Target population (3-59 months)"
    B:H  entered values: B=649693, C=275000, D=210047, E=809638, F=595901, G=792133, H=90925  fmt #,##0
    I  =sum(B27:H27)   <- as written in I27  fmt #,##0
        values: I=3423337
[29] A="Source: Table 2, Pg. 10, ACCESS-SMC multi-country cost analysis, January 2017"
[31] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[32] A="Total cost per child targeted implied by the above"
    B:I  =B24/B27   <- as written in B32  fmt "$"#,##0.00
        values: B=5.766081151, C=6.210115582, D=6.870776691, E=4.689279536, F=3.361259398, G=6.469377024, H=8.277533869, I=5.425696891
[35] A="More details on UNITAID vs government contributions to recurrent costs"
[37] B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[38] A="Total recurrent costs (2015, USD)"
    B:H  entered values: B=2671886, C=1230840, D=1032149, E=2786611, F=1452554, G=3633004, H=508312  fmt "$"#,##0
    I  =sum(B38:H38)   <- as written in I38  fmt "$"#,##0
        values: I=13315356
[39] A="UNITAID contributions to recurrent costs"
    B:H  entered values: B=2550391, C=1217089, D=974118, E=2557223, F=1116297, G=3176562, H=478112  fmt "$"#,##0
    I  =sum(B39:H39)   <- as written in I39  fmt "$"#,##0
        values: I=12069792
[40] A="Government contributions to recurrent costs"
    B:H  entered values: B=121494, C=13751, D=58031, E=214144, F=336257, G=456442, H=30201  fmt "$"#,##0
    I  =sum(B40:H40)   <- as written in I40  fmt "$"#,##0
        values: I=1230320
[41] A="Other contributions"
    B:H  entered values: B=0, C=0, D=0, E=15244, F=0, G=0, H=0  fmt "$"#,##0
    I  =sum(B41:H41)   <- as written in I41  fmt "$"#,##0
        values: I=15244
[43] A="Source: Table 7, Pg. 19, ACCESS-SMC multi-country cost analysis, January 2017"
[45] A="Government contribution per targeted child"
    B:I  =B40/B27   <- as written in B45  fmt "$"#,##0.00
        values: B=0.1870021687, C=0.05000363636, D=0.276276262, E=0.2644935144, F=0.5642833289, G=0.5762188925, H=0.3321528732, I=0.3593920201
[47] C="More details on line items contained in recurrent costs, ACCESS-SMC"
[48] A="Source: Table 6, Pg. 17, ACCESS-SMC multi-country cost analysis, January 2017"
[50] A="Coverage" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[51] A="Target population (3-59 months)"
    B:H  entered values: B=649693, C=275000, D=210047, E=809638, F=595901, G=792133, H=90925  fmt #,##0
    I  =sum(B51:H51)   <- as written in I51  fmt #,##0
        values: I=3423337
[52] A="Equivalent number of children (3-59 months) who received four cycles of SMC"
    B:H  entered values: B=680433, C=265354, D=201283, E=687838, F=416973, G=787467, H=77208  fmt #,##0
    I  =sum(B52:H52)   <- as written in I52  fmt #,##0
        values: I=3116556
[53] A="Recurrent costs" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[54] A="Medicines and supplies"
    B:H  entered values: B=1000101, C=355291, D=305396, E=890239, F=542200, G=969070, H=112080  fmt "$"#,##0
    I  =sum(B54:H54)   <- as written in I54  fmt "$"#,##0
        values: I=4174377
[55] A="SMC distributor remuneration"
    B:H  entered values: B=603904, C=169482, D=118019, E=1063617, F=215740, G=993805, H=101850  fmt "$"#,##0
    I  =sum(B55:H55)   <- as written in I55  fmt "$"#,##0
        values: I=3266417
[56] A="Management"
    B:H  entered values: B=352709, C=115976, D=169355, E=366246, F=501429, G=534894, H=64376  fmt "$"#,##0
    I  =sum(B56:H56)   <- as written in I56  fmt "$"#,##0
        values: I=2104985
[57] A="Supervision"
    B:H  entered values: B=161864, C=388662, D=203185, E=266252, F=106955, G=159963, H=88221  fmt "$"#,##0
    I  =sum(B57:H57)   <- as written in I57  fmt "$"#,##0
        values: I=1375102
[58] A="Meetings"
    B:H  entered values: B=210639, C=33433, D=21945, E=56645, F=13538, G=181387, H=4231  fmt "$"#,##0
    I  =sum(B58:H58)   <- as written in I58  fmt "$"#,##0
        values: I=521818
[59] A="Trainings - recurrent"
    B:H  entered values: B=136287, C=83399, D=36304, E=46509, F=43548, G=619645, H=101203  fmt "$"#,##0
    I  =sum(B59:H59)   <- as written in I59  fmt "$"#,##0
        values: I=1066895
[60] A="Other recurrent program costs including social mobilization"
    B:H  entered values: B=206381, C=84597, D=177946, E=97103, F=29143, G=174242, H=36351  fmt "$"#,##0
    I  =sum(B60:H60)   <- as written in I60  fmt "$"#,##0
        values: I=805763
[61] A="Total"
    B  =sum(B54:B60)   <- as written in B61  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2671885
    C:H  entered values: C=1230840, D=1032149, E=2786611, F=1452554, G=3633004, H=508312  fmt "$"#,##0
    I  =sum(B61:H61)   <- as written in I61  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: I=13315355
[62] A="Percent of recurrent costs" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[63] A="Medicines and supplies"
    B:I  =B54/B$61   <- as written in B63  fmt 0.00%
        values: B=0.3743054061, C=0.2886573397, D=0.295883637, E=0.3194701377, F=0.3732735582, G=0.2667406917, H=0.2204944994, I=0.3135009919
[64] A="SMC distributor remuneration"
    B:I  =B55/B$61   <- as written in B64  fmt 0.00%
        values: B=0.2260217038, C=0.1376962075, D=0.1143429873, E=0.3816883663, F=0.1485245987, G=0.273549107, H=0.2003690647, I=0.2453120476
[65] A="Management"
    B:I  =B56/B$61   <- as written in B65  fmt 0.00%
        values: B=0.1320075527, C=0.09422508206, D=0.1640799923, E=0.1314306159, F=0.3452050664, G=0.1472318775, H=0.1266466265, I=0.1580870356
[66] A="Supervision"
    B:I  =B57/B$61   <- as written in B66  fmt 0.00%
        values: B=0.06058045163, C=0.3157697182, D=0.1968562678, E=0.09554688473, F=0.07363237442, G=0.04403050478, H=0.1735567919, I=0.1032718992
[67] A="Meetings"
    B:I  =B58/B$61   <- as written in B67  fmt 0.00%
        values: B=0.07883535407, C=0.02716275064, D=0.02126146516, E=0.02032755917, F=0.00932013543, G=0.04992755307, H=0.008323628008, I=0.03918919173
[68] A="Trainings - recurrent"
    B:I  =B59/B$61   <- as written in B68  fmt 0.00%
        values: B=0.05100780909, C=0.06775779143, D=0.03517321627, E=0.01669016594, F=0.02998029677, G=0.1705599553, H=0.1990962244, I=0.08012516377
[69] A="Other recurrent program costs including social mobilization"
    B:I  =B60/B$61   <- as written in B69  fmt 0.00%
        values: B=0.0772417226, C=0.06873111046, D=0.172403403, E=0.03484627025, F=0.02006328164, G=0.04796086104, H=0.07151316514, I=0.06051382032
[70] A="Total"
    B:I  =B61/B$61   <- as written in B70  fmt 0%
        values: B=1, C=1, D=1, E=1, F=1, G=1, H=1, I=1
[71] A="Average recurrent cost for four cycles (3-59 months)" | B="Burkina Faso" | C="Chad" | D="Guinea" | E="Mali" | F="Niger" | G="Nigeria" | H="The Gambia" | I="Total"
[72] A="Medicines and supplies"
    B:I  =B54/B$52   <- as written in B72  fmt "$"#,##0.00
        values: B=1.469800847, C=1.338932143, D=1.517246861, E=1.294256787, F=1.300324002, G=1.230616648, H=1.45166304, I=1.33941986
[73] A="SMC distributor remuneration"
    B:I  =B55/B$52   <- as written in B73  fmt "$"#,##0.00
        values: B=0.8875289705, C=0.6387015082, D=0.5863336695, E=1.546319046, F=0.5173956107, G=1.262027488, H=1.319163817, I=1.048085451
[74] A="Management"
    B:I  =B56/B$52   <- as written in B74  fmt "$"#,##0.00
        values: B=0.5183596328, C=0.4370614349, D=0.8413775629, E=0.532459678, F=1.202545489, G=0.6792589404, H=0.8337996063, I=0.6754202395
[75] A="Supervision"
    B:I  =B57/B$52   <- as written in B75  fmt "$"#,##0.00
        values: B=0.2378838181, C=1.464692449, D=1.009449382, E=0.3870853311, F=0.2565034187, G=0.2031361314, H=1.142640659, I=0.4412248649
[76] A="Meetings"
    B:I  =B58/B$52   <- as written in B76  fmt "$"#,##0.00
        values: B=0.3095661145, C=0.1259939552, D=0.1090256008, E=0.08235223992, F=0.03246733002, G=0.2303423509, H=0.05480002072, I=0.1674341806
[77] A="Trainings - recurrent"
    B:I  =B59/B$52   <- as written in B77  fmt "$"#,##0.00
        values: B=0.2002945183, C=0.3142933591, D=0.1803629715, E=0.06761621196, F=0.1044384169, G=0.7868837678, H=1.310783857, I=0.3423314068
[78] A="Other recurrent program costs including social mobilization"
    B:I  =B60/B$52   <- as written in B78  fmt "$"#,##0.00
        values: B=0.3033083345, C=0.3188080828, D=0.884058763, E=0.1411713223, F=0.06989181554, G=0.2212689548, H=0.4708190861, I=0.2585427632
[79] A="Total"
    B:I  =B61/B$52   <- as written in B79  fmt "$"#,##0.00
        values: B=3.926742236, C=4.638482932, D=5.127849843, E=4.051260617, F=3.48356848, G=4.613531742, H=6.583670086, I=4.272458124
```
