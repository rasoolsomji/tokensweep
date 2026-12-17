# Supplements delivered in HKI-su

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Year" | C="Supplementation round" | D="Geographic locations of HKI-supported areas" | E="Size of targeted populations in HKI-supported areas" | F="Administrative coverage" | G="Estimated number of children receiving VAS in HKI-supported areas, according to administrative data" | H="Coverage estimate based on coverage surveys" [note] | I="Estimated number of children receiving VAS in HKI-supported areas, using coverage estimate" | K="Sources"
[2] A="Burkina Faso" | D="Est" [note] | K="HKI VAS annual report Burkina Faso 2018" | L="HKI post-event coverage survey report, Burkina Faso round 1 2018"
    B:C  entered values: B=2018, C=1
    E  entered values: E=313707  fmt #,##0
    F,H  entered values: F=0.9847, H=0.7  fmt 0%
    G  =E2*F2   <- as written in G2  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=308907.2829
    I  =E2*H2   <- as written in I2  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=219594.9
[3] D="Centre-Sud" [note]
    E  entered values: E=139204  fmt #,##0
    F,H  entered values: F=1.0096, H=0.7  fmt 0%
    G  =E3*F3   <- as written in G3  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=140540.3584
    I  =E3*H3   <- as written in I3  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=97442.8
[4] D="Plateau Central" [note]
    E  entered values: E=159170  fmt #,##0
    F,H  entered values: F=0.9846, H=0.7  fmt 0%
    G  =E4*F4   <- as written in G4  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=156718.782
    I  =E4*H4   <- as written in I4  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=111419
[5] D="Centre-Ouest" [note]
    C  entered values: C=2
    E  entered values: E=296279  fmt #,##0
    F  entered values: F=1.0199  fmt 0%
    G  =E5*F5   <- as written in G5  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=302174.9521
    H  =median($H$2:$H$4,$H$8:$H$10)   <- as written in H5  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7385
    I  =E5*H5   <- as written in I5  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=218802.0415
[6] D="Centre-Sud" [note]
    E  entered values: E=141621  fmt #,##0
    F  entered values: F=1.0536  fmt 0%
    G  =E6*F6   <- as written in G6  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=149211.8856
    H  =median($H$2:$H$4,$H$8:$H$10)   <- as written in H6  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7385
    I  =E6*H6   <- as written in I6  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=104587.1085
[7] D="Plateau Central" [note]
    E  entered values: E=160771  fmt #,##0
    F  entered values: F=0.9805  fmt 0%
    G  =E7*F7   <- as written in G7  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=157635.9655
    H  =median($H$2:$H$4,$H$8:$H$10)   <- as written in H7  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7385
    I  =E7*H7   <- as written in I7  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=118729.3835
[8] D="Centre-Ouest" [note] | F="No data available" [note] | G="-" | K="HKI VAS 2019 Annual Report" | L="HKI campaign supervision report Burkina Faso July 2019" | M="HKI post-event coverage survey report, Burkina Faso round 1 2019"
    B:C  entered values: B=2019, C=1
    E  entered values: E=573155  fmt #,##0
    H  entered values: H=0.777  fmt 0%
    I  =E5/sum($E$5:$E$7)*$E$8*H8   <- as written in I8  fmt #,##0
        values: I=220397.0378
[9] D="Centre-Sud" [note] | G="-"
    H  entered values: H=0.883  fmt 0%
    I  =E6/sum($E$5:$E$7)*$E$8*H9   <- as written in I9  fmt #,##0
        values: I=119721.5207
[10] D="Plateau Central" [note] | G="-"
    H  entered values: H=0.816  fmt 0%
    I  =E7/sum($E$5:$E$7)*$E$8*H10   <- as written in I10  fmt #,##0
        values: I=125597.7143
[11] D="Centre-Ouest" [note] | L="HKI campaign supervision report Burkina Faso December 2019" | M="HKI VAS annual report Burkina Faso 2019"
    C  entered values: C=2
    E  entered values: E=573155  fmt #,##0
    F  entered values: F=0.9832  fmt 0%
    G  =E5/sum($E$5:$E$7)*$E$11*F11   <- as written in G11  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=278885.9299
    H  =median($H$2:$H$4,$H$8:$H$10)   <- as written in H11  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7385
    I  =E5/sum($E$5:$E$7)*$E$11*H11   <- as written in I11  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=209476.4639
[12] D="Centre-Sud" [note]
    F  entered values: F=1.006  fmt 0%
    G  =E6/sum($E$5:$E$7)*$E$11*F12   <- as written in G12  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=136398.4709
    H  =median($H$2:$H$4,$H$8:$H$10)   <- as written in H12  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7385
    I  =E6/sum($E$5:$E$7)*$E$11*H12   <- as written in I12  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=100129.4938
[13] D="Plateau Central" [note]
    F  entered values: F=0.9994  fmt 0%
    G  =E7/sum($E$5:$E$7)*$E$11*F13   <- as written in G13  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=153826.4163
    H  =median($H$2:$H$4,$H$8:$H$10)   <- as written in H13  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.7385
    I  =E7/sum($E$5:$E$7)*$E$11*H13   <- as written in I13  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=113669.0099
[15] A="Guinea" | D="Faranah and Kankan regions" [note] | K="HKI annual report Guinea 2018" | L="HKI post-event coverage survey report, Guinea round 1 2018"
    B:C  entered values: B=2018, C=1
    E,G  entered values: E=623826, G=573249  fmt #,##0
    F  =G15/E15   <- as written in F15  (pattern 1 of 2 in this row)  fmt 0%
        values: F=0.9189245078
    H  entered values: H=0.702  fmt 0%
    I  =E15*H15   <- as written in I15  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=437925.852
[16] D="Fourteen districts in six regions" [note]
    C  entered values: C=2
    E  =201956+94252+124104+68533+42363+327099   <- as written in E16  (pattern 1 of 5 in this row)  fmt #,##0
        values: E=858307
    F  =G16/E16   <- as written in F16  (pattern 2 of 5 in this row)  fmt 0%
        values: F=1.113393424
    G  =201956*1.03+94252*1.48+124104*1.08+68533*1.16+42363*1.13+327099*1.06   <- as written in G16  (pattern 3 of 5 in this row)  fmt #,##0
        values: G=955633.37
    H  =median(H15,H17:H24)   <- as written in H16  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.843
    I  =E16*H16   <- as written in I16  (pattern 5 of 5 in this row)  fmt #,##0
        values: I=723552.801
[17] D="Conakry" [note] | K="HKI annual report Guinea 2019" | L="HKI post-event coverage survey report, Guinea round 1 2019"
    B:C  entered values: B=2019, C=1
    E  entered values: E=366859  fmt #,##0
    F,H  entered values: F=1.46, H=0.843  fmt 0%
    G  =F17*E17   <- as written in G17  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=535614.14
    I  =E17*H17   <- as written in I17  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=309262.137
[18] D="Kindia" [note]
    E  entered values: E=379219  fmt #,##0
    F,H  entered values: F=1.25, H=0.863  fmt 0%
    G  =F18*E18   <- as written in G18  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=474023.75
    I  =E18*H18   <- as written in I18  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=327265.997
[19] D="Labé" [note]
    E  entered values: E=219615  fmt #,##0
    F,H  entered values: F=1.08, H=0.863  fmt 0%
    G  =F19*E19   <- as written in G19  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=237184.2
    I  =E19*H19   <- as written in I19  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=189527.745
[20] D="Mamou" [note]
    E  entered values: E=161425  fmt #,##0
    F,H  entered values: F=1.14, H=0.863  fmt 0%
    G  =F20*E20   <- as written in G20  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=184024.5
    I  =E20*H20   <- as written in I20  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=139309.775
[21] D="Yomou district, Nzérékoré" [note]
    E  entered values: E=25218  fmt #,##0
    F,H  entered values: F=1.28, H=0.863  fmt 0%
    G  =F21*E21   <- as written in G21  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=32279.04
    I  =E21*H21   <- as written in I21  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=21763.134
[22] D="Conakry" [note] | L="HKI post-event coverage survey report, Guinea round 2 2019"
    C  entered values: C=2
    E  entered values: E=484346  fmt #,##0
    F,H  entered values: F=0.91, H=0.815  fmt 0%
    G  =F22*E22   <- as written in G22  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=440754.86
    I  =E22*H22   <- as written in I22  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=394741.99
[23] D="Kindia" [note]
    E  entered values: E=444566  fmt #,##0
    F,H  entered values: F=0.94, H=0.804  fmt 0%
    G  =F23*E23   <- as written in G23  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=417892.04
    I  =E23*H23   <- as written in I23  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=357431.064
[24] D="Labé" [note]
    E  entered values: E=227264  fmt #,##0
    F,H  entered values: F=0.96, H=0.804  fmt 0%
    G  =F24*E24   <- as written in G24  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=218173.44
    I  =E24*H24   <- as written in I24  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=182720.256
[26] A="Mali" | D="Kayes" [note] | K="HKI VAS annual report Mali 2018"
    B:C  entered values: B=2018, C=1
    E  =63058+451568   <- as written in E26  (pattern 1 of 5 in this row)  fmt #,##0
        values: E=514626
    F  =G26/E26   <- as written in F26  (pattern 2 of 5 in this row)  fmt 0%
        values: F=1.046027601
    G  =61284+477029   <- as written in G26  (pattern 3 of 5 in this row)  fmt #,##0
        values: G=538313
    H  entered values: H=0.794  fmt 0%
    I  =E26*H26   <- as written in I26  (pattern 4 of 5 in this row)  fmt #,##0
        values: I=408613.044
    L  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_1_2018.pdf","HKI post-event coverage survey report, Mali round 1 2018")   <- as written in L26  (pattern 5 of 5 in this row)
        values: L=HKI post-event coverage survey report, M…
    J  EMPTY (no value, no formula)
[27] D="Ségou" [note]
    E  =61418+552761   <- as written in E27  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=614179
    F  =G27/E27   <- as written in F27  (pattern 2 of 4 in this row)  fmt 0%
        values: F=1.233633843
    G  =71965+685707   <- as written in G27  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=757672
    H  entered values: H=0.862  fmt 0%
    I  =E27*H27   <- as written in I27  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=529422.298
[28] D="Kayes" [note]
    C  entered values: C=2
    E  =63058+451568   <- as written in E28  (pattern 1 of 5 in this row)  fmt #,##0
        values: E=514626
    F  =(1.05*63058+1.13*451568)/E28   <- as written in F28  (pattern 2 of 5 in this row)  fmt 0%
        values: F=1.120197464
    G  =E28*F28   <- as written in G28  (pattern 3 of 5 in this row)  fmt #,##0
        values: G=576482.74
    H  entered values: H=0.8545  fmt 0%
    I  =E28*H28   <- as written in I28  (pattern 4 of 5 in this row)  fmt #,##0
        values: I=439747.917
    L  =HYPERLINK("files.givewell.org/files/DWDA%202009/Helen_Keller_International/HKI_post-event_coverage_survey_report_Mali_round_2_2018.pdf","HKI post-event coverage survey report, Mali round 2 2018")   <- as written in L28  (pattern 5 of 5 in this row)
        values: L=HKI post-event coverage survey report, M…
    J:K  EMPTY (no value, no formula)
[29] D="Ségou" [note]
    E  =61418+552761   <- as written in E29  (pattern 1 of 4 in this row)  fmt #,##0
        values: E=614179
    F  =(1.01*61418+1*552761)/E29   <- as written in F29  (pattern 2 of 4 in this row)  fmt 0%
        values: F=1.001000002
    G  =E29*F29   <- as written in G29  (pattern 3 of 4 in this row)  fmt #,##0
        values: G=614793.18
    H  entered values: H=0.883  fmt 0%
    I  =E29*H29   <- as written in I29  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=542320.057
[30] D="Kayes" [note] | K="HKI VAS annual report Mali 2019" | L="HKI post-event coverage survey report, Mali round 1 2019"
    B:C  entered values: B=2019, C=1
    E  entered values: E=2701314  fmt #,##0
    F,H  entered values: F=0.993, H=0.741  fmt 0%
    G  =E26*F30   <- as written in G30  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=511023.618
    I  =H30*E28   <- as written in I30  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=381337.866
[31] D="Ségou" [note]
    F,H  entered values: F=0.829, H=0.741  fmt 0%
    G  =F31*E27   <- as written in G31  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=509154.391
    I  =E29*H31   <- as written in I31  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=455106.639
[32] D="Sikasso" [note] | F="Not available" [note] | G="-"
    H  entered values: H=0.737  fmt 0%
    I  =(E30-sum(E28:E29))*H32   <- as written in I32  fmt #,##0
        values: I=1158939.133
[33] D="No VAS campaign conducted" [note] | E:H="N/A"
    C,I  entered values: C=2, I=0
[35] A="Côte d'Ivoire" | D="No specific geographic regions supported by HKI" [note] | E:I="-" | K="HKI VAS annual report Côte d'Ivoire 2018" | L="HKI room for more funding report July 2019"
    B:C  entered values: B=2018, C=1
[36] D="Seventeen health districts in eight regions" [note] | L="HKI post-event coverage survey report, Côte d'Ivoire round 2 2018"
    C  entered values: C=2
    E  entered values: E=1426247  fmt #,##0
    F,H  entered values: F=0.9776, H=0.9245  fmt 0%
    G  =F36*E36   <- as written in G36  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1394299.067
    I  =E36*H36   <- as written in I36  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1318565.352
[37] D="12 regions (46 districts)" [note] | K="HKI VAS annual report Côte d'Ivoire 2019"
    B:C  entered values: B=2019, C=1
    E  entered values: E=2808461  fmt #,##0
    F  entered values: F=0.95  fmt 0%
    G  =F37*E37   <- as written in G37  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=2668037.95
    H  =median(H36,H38)   <- as written in H37  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.89475
    I  =E37*H37   <- as written in I37  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=2512870.48
[38] D="16 regions (46 districts)" [note] | L="HKI post-event coverage survey report, Côte d'Ivoire round 2 2019"
    C  entered values: C=2
    E  entered values: E=2746655  fmt #,##0
    F,H  entered values: F=0.98, H=0.865  fmt 0%
    G  =F38*E38   <- as written in G38  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=2691721.9
    I  =E38*H38   <- as written in I38  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=2375856.575
[40] A="Niger" | D="Zinder and Maradi regions" [note] | K="HKI VAS annual report Niger 2019" | L="Niger population targets October 2019" | M="HKI post-event coverage survey report, Niger round 1 2019" | N="HKI VAS 2019 Annual Report" | O="HKI's reponses to GiveWell's questions, October 10, 2020"
    B:C  entered values: B=2019, C=1
    E  entered values: E=2080867  fmt #,##0
    F,H  entered values: F=1.044, H=0.936  fmt 0%
    G  =E40*F40   <- as written in G40  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=2172425.148
    I  =E40*H40   <- as written in I40  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1947691.512
[41] D="Dosso" [note] | M="HKI post-event coverage survey report, Niger round 2 2019"
    C  entered values: C=2
    E  entered values: E=569236  fmt #,##0
    F,H  entered values: F=0.97, H=0.877  fmt 0%
    G  =E41*F41   <- as written in G41  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=552158.92
    I  =E41*H41   <- as written in I41  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=499219.972
[42] D="Zinder" [note]
    E  entered values: E=1224337  fmt #,##0
    F,H  entered values: F=1.06, H=0.877  fmt 0%
    G  =E42*F42   <- as written in G42  (pattern 1 of 2 in this row)  fmt #,##0
        values: G=1297797.22
    I  =E42*H42   <- as written in I42  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1073743.549
[43] D="Bermo and Dakaro districts, Maradi region" [note]
    E  entered values: E=288228  fmt #,##0
    F  entered values: F=1.05  fmt 0%
    G  =E43*F43   <- as written in G43  (pattern 1 of 3 in this row)  fmt #,##0
        values: G=302639.4
    H  =median(H40:H42)   <- as written in H43  (pattern 2 of 3 in this row)  fmt 0%
        values: H=0.877
    I  =E43*H43   <- as written in I43  (pattern 3 of 3 in this row)  fmt #,##0
        values: I=252775.956
[45] A="Kenya" | D="Eight counties" [note] | F="Only county-level information available" [note] | K="HKI VAS annual report Kenya 2019"
    B:C  entered values: B=2019, C=1
    E  entered values: E=1544848  fmt #,##0
    H  =average(0.61,0.74,0.81)   <- as written in H45  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.72
    I  =E45*H45   <- as written in I45  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1112290.56
    G  EMPTY (no value, no formula)
[46] D="Eight counties" [note] | F="Only county-level information available" [note]
    C  entered values: C=2
    E  entered values: E=1544848  fmt #,##0
    H  =average(0.61,0.74,0.81)   <- as written in H46  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.72
    I  =E46*H46   <- as written in I46  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1112290.56
    G  EMPTY (no value, no formula)
[48] A="Calculations or figures using additional assumptions are highlighted yellow. Additional assumptions are explained in cell notes."
```
