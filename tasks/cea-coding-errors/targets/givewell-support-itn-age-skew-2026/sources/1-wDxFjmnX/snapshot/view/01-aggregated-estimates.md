# Aggregated estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Net use derived from..." | C="Weight" [note] | D="Overall" [note] | E="Chad" | F="DRC" | G="Guinea" | H="Nigeria" | I="South Sudan" | J="Togo" | K="Uganda" | L="Zambia"
[3] B="DHS/MIS national survey data (average)"
    C  entered values: C=0.1  fmt 0%
    D  ='GW summary of DHSMISMICS data'!G4   <- as written in D3  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.708751938
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$G$8:$G$77,'GW summary of DHSMISMICS data'!$B$8:$B$77=E$2,'GW summary of DHSMISMICS data'!$D$8:$D$77="Average"),"-")   <- Google-only formula recovered from the export wrapper, as in E3; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.486, F=0.8175, G=0.703, H=0.639, I=-, J=0.5675, K=0.7568333333, L=0.6286666667
[4] B="DHS/MIS national survey data (most recent)"
    C  entered values: C=0.3  fmt 0%
    D  ='GW summary of DHSMISMICS data'!G5   <- as written in D4  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.6853428571
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$G$8:$G$77,'GW summary of DHSMISMICS data'!$B$8:$B$77=E$2,'GW summary of DHSMISMICS data'!$D$8:$D$77="Latest survey"),"-")   <- Google-only formula recovered from the export wrapper, as in E4; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.486, F=0.828, G=0.72, H=0.751, I=-, J=0.523, K=0.743, L=0.642
[5] B="MICS national survey data"
    C  entered values: C=0.4  fmt 0%
    D  ='GW summary of DHSMISMICS data'!P4   <- as written in D5  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.7342142857
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$P$6:$P$19,'GW summary of DHSMISMICS data'!$K$6:$K$19=E$2),"-")   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.835, F=0.83, G=-, H=-, I=-, J=0.722, K=-, L=-
[6] B="AMF's post-distribution monitoring"
    C  entered values: C=0.2  fmt 0%
    D  ='AMF PDMs'!C8   <- as written in D6  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.8773040115
    E:L  =IFERROR(FILTER('AMF PDMs'!$D8:$J8,'AMF PDMs'!$D3:$J3=E2),"-")   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=-, F=0.8730528191, G=0.8969874008, H=-, I=-, J=0.7549383514, K=0.8649847076, L=0.8897382983
[7] B="Weighted overall net use rate estimate" | E:L="-"
    C  =SUM(C3:C6)   <- as written in C7  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1
    D  =SUMPRODUCT(D3:D6,C3:C6)   <- as written in D7  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.7456245675
[8] B="Country-specific adjustments derived from..."
[9] B="DHS/MIS national survey data (average)" | D="-"
    C  entered values: C=0.1  fmt 0%
    E:L  =IFERROR((E3/$D3)-1,"-")   <- as written in E9  fmt 0%
        values: E=-0.3142875893, F=0.1534359995, G=-0.008115586958, H=-0.09841516368, I=-, J=-0.199296722, K=0.06783952575, L=-0.1129947828
[10] B="DHS/MIS national survey data (most recent)" | D="-"
    C  entered values: C=0.3  fmt 0%
    E:L  =IFERROR((E4/$D4)-1,"-")   <- as written in E10  fmt 0%
        values: E=-0.2908658857, F=0.208154417, G=0.05056905824, H=0.09580189269, I=-, J=-0.2368783091, K=0.08412890316, L=-0.06324258974
[11] B="MICS national survey data" | D="-"
    C  entered values: C=0.4  fmt 0%
    E:L  =IFERROR((E5/$D5)-1,"-")   <- as written in E11  fmt 0%
        values: E=0.1372701625, F=0.1304601615, G=-, H=-, I=-, J=-0.01663585952, K=-, L=-
[12] B="AMF's post-distribution monitoring" | D="-"
    C  entered values: C=0.2  fmt 0%
    E:L  =IFERROR((E6/$D6)-1,"-")   <- as written in E12  fmt 0%
        values: E=-, F=-0.004845746012, G=0.02243622395, H=-, I=-, J=-0.1394791983, K=-0.01404222912, L=0.01417329296
[13] B="Weighted country-specific adjustments" | D="-" | I="-"
    C  =SUM(C9:C12)   <- as written in C13  (pattern 1 of 6 in this row)  fmt 0%
        values: C=1
    E  =SUMPRODUCT({E9,E10,E11},{$C9,$C10,$C11})/SUM($C9,$C10,$C11)   <- as written in E13  (pattern 2 of 6 in this row)  fmt 0%
        values: E=-0.07972557456
    F,J  =SUMPRODUCT({F9,F10,F11,F12},{$C9,$C10,$C11,$C12})/SUM($C9,$C10,$C11,$C12)   <- as written in F13  (pattern 3 of 6 in this row)  fmt 0%
        values: F=0.1290048404, J=-0.1255433484
    G  =SUMPRODUCT({G9,G10,G12},{$C9,$C10,$C12})/SUM($C9,$C10,$C12)   <- as written in G13  (pattern 4 of 6 in this row)  fmt 0%
        values: G=0.03141067261
    H  =IFERROR(SUMPRODUCT({H9,H10},{$C9,$C10})/SUM($C9,$C10),"-")   <- as written in H13  (pattern 5 of 6 in this row)  fmt 0%
        values: H=0.0472476286
    K:L  =(SUMPRODUCT({K9,K10,K11,K12},{$C9,$C10,$C11,$C12})/SUM($C9,$C10,$C11,$C12))   <- as written in K13  (pattern 6 of 6 in this row)  fmt 0%
        values: K=0.0292141777, L=-0.02743759661
[14] B="Final net use estimates"
[15] B="Weight placed on country-specific adjustments vs. the overall estimate" | D:L="-"
    C  entered values: C=0.5  fmt 0%
[16] B="Final country-specific adjustments" | C:D="-"
    E:L  =IFERROR(E13*$C15,"-")   <- as written in E16  fmt 0%
        values: E=-0.03986278728, F=0.06450242022, G=0.01570533631, H=0.0236238143, I=-, J=-0.0627716742, K=0.01460708885, L=-0.01371879831
[17] B="Self-report bias adjustment" | D:L="-"
    C  entered values: C=-0.05  fmt 0%
[18] B="Final net use rate estimates" | C="-"
    D  =D7*(1+C17)   <- as written in D18  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.7083433392
    E:L  =IFERROR($D18*(1+E16),"-")   <- as written in E18  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.6801067993, F=0.7540331989, G=0.7194681095, H=0.7250771107, I=-, J=0.6638794419, K=0.7186901732, L=0.6986257198
[20] B="Number of people per net derived from..." | C="Weight" [note] | D="Overall" [note] | E="Chad" | F="DRC" | G="Guinea" | H="Nigeria" | I="South Sudan" | J="Togo" | K="Uganda" | L="Zambia"
[21] B="DHS/MIS national survey data (average)"
    C  entered values: C=0.1  fmt 0%
    D  ='GW summary of DHSMISMICS data'!H4   <- as written in D21  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: D=2.074380826
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$H$8:$H$77,'GW summary of DHSMISMICS data'!$B$8:$B$77=E$2,'GW summary of DHSMISMICS data'!$D$8:$D$77="Average"),"-")   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=1.987037037, F=2.674540565, G=2.048297234, H=1.912384366, I=-, J=1.856799726, K=1.890669877, L=2.112681247
[22] B="DHS/MIS national survey data (most recent)"
    C  entered values: C=0.3  fmt 0%
    D  ='GW summary of DHSMISMICS data'!H5   <- as written in D22  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: D=2.003511375
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$H$8:$H$77,'GW summary of DHSMISMICS data'!$B$8:$B$77=E$2,'GW summary of DHSMISMICS data'!$D$8:$D$77="Latest survey"),"-")   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=1.987037037, F=2.471757711, G=1.979259259, H=1.976031957, I=-, J=1.813146964, K=1.73840695, L=2.125710097
[23] B="MICS national survey data"
    C  entered values: C=0.4  fmt 0%
    D  ='GW summary of DHSMISMICS data'!Q4   <- as written in D23  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: D=1.573244122
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$Q$6:$Q$19,'GW summary of DHSMISMICS data'!$K$6:$K$19=E$2),"-")   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=1.596459255, F=1.595941661, G=-, H=-, I=-, J=1.409972299, K=-, L=-
[24] B="AMF's post-distribution monitoring"
    C  entered values: C=0.2  fmt 0%
    D  ='AMF PDMs'!C12   <- as written in D24  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: D=2.060057122
    E:L  =IFERROR(FILTER('AMF PDMs'!$D12:$J12,'AMF PDMs'!$D11:$J11=E20),"-")   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=-, F=2.288447361, G=2.11802921, H=-, I=-, J=1.831519587, K=1.877710467, L=2.172669278
[25] B="Weighted overall net use rate estimate" | E:L="-"
    C  =SUM(C21:C24)   <- as written in C25  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1
    D  =SUMPRODUCT(D21:D24,C21:C24)   <- as written in D25  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: D=1.849800568
[26] B="Country-specific adjustments derived from..."
[27] B="DHS/MIS national survey data (average)" | D="-"
    C  entered values: C=0.1  fmt 0%
    E:L  =IFERROR((E21/$D21)-1,"-")   <- as written in E27  fmt 0%
        values: E=-0.04210595658, F=0.2893199416, G=-0.01257415778, H=-0.07809388599, I=-, J=-0.1048896601, K=-0.08856182392, L=0.01846354355
[28] B="DHS/MIS national survey data (most recent)" | D="-"
    C  entered values: C=0.3  fmt 0%
    E:L  =IFERROR((E22/$D22)-1,"-")   <- as written in E28  fmt 0%
        values: E=-0.008222732459, F=0.2337128412, G=-0.01210480564, H=-0.01371562847, I=-, J=-0.09501538829, K=-0.1323199003, L=0.06099227765
[29] B="MICS national survey data" | D="-"
    C  entered values: C=0.4  fmt 0%
    E:L  =IFERROR((E23/$D23)-1,"-")   <- as written in E29  fmt 0%
        values: E=0.0147562183, F=0.0144272204, G=-, H=-, I=-, J=-0.1037803481, K=-, L=-
[30] B="AMF's post-distribution monitoring" | D="-"
    C  entered values: C=0.2  fmt 0%
    E:L  =IFERROR((E24/$D24)-1,"-")   <- as written in E30  fmt 0%
        values: E=-, F=0.110865974, G=0.02814101022, H=-, I=-, J=-0.1109374745, K=-0.08851533927, L=0.05466457963
[31] B="Weighted country-specific adjustments" | D="-" | I="-"
    C  =SUM(C27:C30)   <- as written in C31  (pattern 1 of 6 in this row)  fmt 0%
        values: C=1
    E  =SUMPRODUCT({E27,E28,E29},{$C27,$C28,$C29})/SUM($C27,$C28,$C29)   <- as written in E31  (pattern 2 of 6 in this row)  fmt 0%
        values: E=-0.0009686600933
    F,J  =SUMPRODUCT({F27,F28,F29,F30},{$C27,$C28,$C29,$C30})/SUM($C27,$C28,$C29,$C30)   <- as written in F31  (pattern 3 of 6 in this row)  fmt 0%
        values: F=0.1269899295, J=-0.1026932166
    G  =SUMPRODUCT({G27,G28,G30},{$C27,$C28,$C30})/SUM($C27,$C28,$C30)   <- as written in G31  (pattern 4 of 6 in this row)  fmt 0%
        values: G=0.001232240957
    H  =IFERROR(SUMPRODUCT({H27,H28},{$C27,$C28})/SUM($C27,$C28),"-")   <- as written in H31  (pattern 5 of 6 in this row)  fmt 0%
        values: H=-0.02981019285
    K:L  =(SUMPRODUCT({K27,K28,K29,K30},{$C27,$C28,$C29,$C30})/SUM($C27,$C28,$C29,$C30))   <- as written in K31  (pattern 6 of 6 in this row)  fmt 0%
        values: K=-0.06625522033, L=0.03107695358
[32] B="Final people per net estimates"
[33] B="Weight placed on country-specific adjustments vs. the overall estimate" | D:L="-"
    C  entered values: C=0.5  fmt 0%
[34] B="Final country-specific adjustments" | C:D="-"
    E:L  =IFERROR(E31*$C33,"-")   <- as written in E34  fmt 0%
        values: E=-0.0004843300466, F=0.06349496474, G=0.0006161204787, H=-0.01490509643, I=-, J=-0.05134660831, K=-0.03312761016, L=0.01553847679
[35] B="Self-report bias adjustment" | D:L="-"
    C  ='AMF PDMs'!C13   <- as written in C35  fmt 0%
        values: C=-0.06
[36] B="Final people per net estimates" | C="-"
    D  =D25*(1+C35)   <- as written in D36  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=1.738812534
    E:L  =IFERROR($D36*(1+E34),"-")   <- as written in E36  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=1.737970375, F=1.849218375, G=1.739883852, H=1.712895366, I=-, J=1.649530408, K=1.68120983, L=1.765831032
[38] B="Adjustment for higher ITN use among children under 5 derived from..." | C="Weight" [note] | D="Overall" [note] | E="Chad" | F="DRC" | G="Guinea" | H="Nigeria" | I="South Sudan" | J="Togo" | K="Uganda" | L="Zambia"
[39] B="DHS/MIS national survey data (average)"
    C  entered values: C=0.15  fmt 0%
    D  ='GW summary of DHSMISMICS data'!I4   <- as written in D39  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.1694503051
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$I$8:$I$77,'GW summary of DHSMISMICS data'!$B$8:$B$77=E$2,'GW summary of DHSMISMICS data'!$D$8:$D$77="Average"),"-")   <- Google-only formula recovered from the export wrapper, as in E39; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.08516483516, F=0.1794895563, G=0.1899084072, H=0.1831571288, I=-, J=0.1591265638, K=0.1411216588, L=0.1496338251
[40] B="DHS/MIS national survey data (most recent)"
    C  entered values: C=0.35  fmt 0%
    D  ='GW summary of DHSMISMICS data'!I5   <- as written in D40  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.1346897423
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$I$8:$I$77,'GW summary of DHSMISMICS data'!$B$8:$B$77=E$2,'GW summary of DHSMISMICS data'!$D$8:$D$77="Latest survey"),"-")   <- Google-only formula recovered from the export wrapper, as in E40; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.08516483516, F=0.1003584229, G=0.1256544503, H=0.1165048544, I=-, J=0.1032998565, K=0.01824212272, L=0.1007751938
[41] B="MICS national survey data"
    C  entered values: C=0.5  fmt 0%
    D  ='GW summary of DHSMISMICS data'!R4   <- as written in D41  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.1025082546
    E:L  =IFERROR(FILTER('GW summary of DHSMISMICS data'!$R$6:$R$19,'GW summary of DHSMISMICS data'!$K$6:$K$19=E$2),"-")   <- Google-only formula recovered from the export wrapper, as in E41; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.05893186004, F=0.04911591356, G=-, H=-, I=-, J=0.1600660066, K=-, L=-
[42] B="AMF's post-distribution monitoring"
    C  entered values: C=0  fmt 0%
    D  ='AMF PDMs'!C18   <- as written in D42  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.3425145537
    E:L  =IFERROR(FILTER('AMF PDMs'!$D18:$J18,'AMF PDMs'!$D17:$J17=E38),"-")   <- Google-only formula recovered from the export wrapper, as in E42; the stored result is all the export keeps  (pattern 2 of 2 in this row)  fmt 0%
        values: E=-, F=0.3688290875, G=0.5125079019, H=-, I=-, J=0.1977593161, K=0.2753823529, L=0.2101744674
[43] B="Weighted overall net use rate estimate" | E:L="-"
    C  =SUM(C39:C42)   <- as written in C43  (pattern 1 of 2 in this row)  fmt 0%
        values: C=1
    D  =SUMPRODUCT(D39:D42,C39:C42)   <- as written in D43  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.1238130829
[44] B="Country-specific adjustments derived from..."
[45] B="DHS/MIS national survey data (average)" | D="-"
    C  entered values: C=0.15  fmt 0%
    E:L  =IFERROR((E39/$D39)-1,"-")   <- as written in E45  fmt 0%
        values: E=-0.4974052414, F=0.05924599092, G=0.120732165, H=0.08088993242, I=-, J=-0.06092489052, K=-0.1671796713, L=-0.1169456732
[46] B="DHS/MIS national survey data (most recent)" | D="-"
    C  entered values: C=0.35  fmt 0%
    E:L  =IFERROR((E40/$D40)-1,"-")   <- as written in E46  fmt 0%
        values: E=-0.3676962052, F=-0.254891863, G=-0.06708225776, H=-0.1350131613, I=-, J=-0.2330532765, K=-0.8645619005, L=-0.2517975601
[47] B="MICS national survey data" | D="-"
    C  entered values: C=0.5  fmt 0%
    E:L  =IFERROR((E41/$D41)-1,"-")   <- as written in E47  fmt 0%
        values: E=-0.4251013224, F=-0.5208589423, G=-, H=-, I=-, J=0.5614938247, K=-, L=-
[48] B="AMF's post-distribution monitoring" | D="-"
    C  entered values: C=0  fmt 0%
    E:L  =IFERROR((E42/$D42)-1,"-")   <- as written in E48  fmt 0%
        values: E=-, F=0.07682749107, G=0.4963098542, H=-, I=-, J=-0.4226250712, K=-0.1959980971, L=-0.3863779942
[49] B="Weighted country-specific adjustments" | D="-" | I="-"
    C  =SUM(C45:C48)   <- as written in C49  (pattern 1 of 6 in this row)  fmt 0%
        values: C=1
    E  =SUMPRODUCT({E45,E46,E47},{$C45,$C46,$C47})/SUM($C45,$C46,$C47)   <- as written in E49  (pattern 2 of 6 in this row)  fmt 0%
        values: E=-0.4158551192
    F,J  =SUMPRODUCT({F45,F46,F47,F48},{$C45,$C46,$C47,$C48})/SUM($C45,$C46,$C47,$C48)   <- as written in F49  (pattern 3 of 6 in this row)  fmt 0%
        values: F=-0.3407547245, J=0.190039532
    G  =SUMPRODUCT({G45,G46,G48},{$C45,$C46,$C48})/SUM($C45,$C46,$C48)   <- as written in G49  (pattern 4 of 6 in this row)  fmt 0%
        values: G=-0.01073793095
    H  =IFERROR(SUMPRODUCT({H45,H46},{$C45,$C46})/SUM($C45,$C46),"-")   <- as written in H49  (pattern 5 of 6 in this row)  fmt 0%
        values: H=-0.0702422332
    K:L  =(SUMPRODUCT({K45,K46,K47,K48},{$C45,$C46,$C47,$C48})/SUM($C45,$C46,$C47,$C48))   <- as written in K49  (pattern 6 of 6 in this row)  fmt 0%
        values: K=-0.3276736159, L=-0.105670997
[50] B="Final people per net estimates"
[51] B="Weight placed on country-specific adjustments vs. the overall estimate" | D:L="-"
    C  entered values: C=0  fmt 0%
[52] B="Final country-specific adjustments" | C:D="-"
    E:L  =IFERROR(E49*$C51,"-")   <- as written in E52  fmt 0%
        values: E=0, F=0, G=0, H=0, I=-, J=0, K=0, L=0
[53] B="Self-report bias adjustment" | D:L="-"
    C  entered values: C=0  fmt 0%
[54] B="Final adjustment for higher ITN use among children under age 5" | C="-"
    D  =D43*(1+C53)   <- as written in D54  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.1238130829
    E:L  =IFERROR($D54*(1+E52),"-")   <- as written in E54  (pattern 2 of 2 in this row)  fmt 0%
        values: E=0.1238130829, F=0.1238130829, G=0.1238130829, H=0.1238130829, I=-, J=0.1238130829, K=0.1238130829, L=0.1238130829
```
