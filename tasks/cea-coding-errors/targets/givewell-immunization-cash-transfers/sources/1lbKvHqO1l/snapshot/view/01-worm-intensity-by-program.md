# Worm intensity by program

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Program" | D="Eggs per gram" | J="Prevalence rate"
[2] B="Program Weight" [note] | D="Ascaris" | E="Whipworm" | F="Hookworm" | G="Schistosomiasis mansoni" | H="Schistosomiasis haematobium (eggs/10mL)" [note] | J="Ascaris" | K="Whipworm" | L="Hookworm" | M="Schistosomiasis mansoni" | N="Schistosomiasis haematobium" | O="Any infection" | P="Any STH" [note] | R="Sources"
[3] A="Miguel and Kremer 2004"
[4] A="Group 1 schools — 1998 pre-treatment"
    D:G  entered values: D=2337, E=161, F=426, G=91  fmt 0
    J:M,O:P  entered values: J=0.42, K=0.55, L=0.77, M=0.22, O=0.92, P=0.8949  fmt 0%
    R  =HYPERLINK("http://onlinelibrary.wiley.com/doi/10.1111/j.1468-0262.2004.00481.x/full","Miguel and Kremer 2004, Pg 168, Table 2.")   <- as written in R4
        values: R=Miguel and Kremer 2004, Pg 168, Table 2.
    H:I,N,Q  EMPTY (no value, no formula)
[5] A="SCI" | R="Source Key"
[6] A="Ethiopia" | R="Ethiopia, Impact Survey – Baseline 2015/16, p. 6"
    B  =vlookup(A6,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B6  fmt 0%
        values: B=0.1788456084
    D:H  entered values: D=184.9, E=8.2, F=10.3, G=9, H=0.024  fmt 0
    J:N  entered values: J=0.1, K=0.039, L=0.048, M=0.039, N=0.003  fmt 0%
    C,I  EMPTY (no value, no formula)
[7] A="Malawi"
    B  =vlookup(A7,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B7  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1310934148
    D:H  entered values: D=0.085, E=0, F=0.341, G=1.89, H=4.27  fmt 0
    J:N,P  entered values: J=0.0009, K=0, L=0.0018, M=0.019, N=0.099, P=0.003  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/SCI/SCI_Malawi_impact_study_second_follow_up.pdf","Malawi 2nd Follow-Up Survey report, p. 11")   <- as written in R7  (pattern 2 of 2 in this row)
        values: R=Malawi 2nd Follow-Up Survey report, p. 1…
    C,I,O,Q  EMPTY (no value, no formula)
[8] A="Mozambique" | R="SCI 2016 report to DFID, p. 10 & Fiona Fleming, emails to GiveWell, November 2 2016 and November 7 2016"
    B  =vlookup(A8,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B8  fmt 0%
        values: B=0.1281786566
    D:H  entered values: D=2.18, E=7.23, F=9.04, G=0.53, H=28.59  fmt 0
    J:N  entered values: J=0.0595, K=0.0414, L=0.1063, M=0.0282, N=0.2562  fmt 0%
    C,I  EMPTY (no value, no formula)
[9] A="DRC" | R="Democratic Republic of Congo Baseline Impact Survey 2015, p. 4 & SCI 2016 report to DFID, p. 9"
    B  =vlookup(A9,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B9  fmt 0%
        values: B=0.1080240188
    D:H  entered values: D=1259.3, E=96, F=2.2, G=58.6, H=5.1  fmt 0
    M:N,P  entered values: M=0.318, N=0.027, P=0.249  fmt 0%
    C,I:L,O  EMPTY (no value, no formula)
[10] A="Madagascar" | R="Madagascar Baseline Impact Survey 2015, p. 6"
    B  =vlookup(A10,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B10  fmt 0%
        values: B=0.03872459751
    D:H  entered values: D=116.4, E=1, F=2.3, G=14.3, H=62.3  fmt 0
    J:N  entered values: J=0.03, K=0.009, L=0.009, M=0.051, N=0.308  fmt 0%
    C,I  EMPTY (no value, no formula)
[11] A="Tanzania" | R="SCI 2016 report to DFID, p. 10 & Fiona Fleming, email to GiveWell, November 2, 2016"
    B  =vlookup(A11,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B11  fmt 0%
        values: B=0.0597774343
    D:H  entered values: D=0, E=0, F=45.62, G=29.47, H=1.85  fmt 0
    J:N  entered values: J=0, K=0.0012, L=0.1016, M=0.0235, N=0.1017  fmt 0%
    C,I  EMPTY (no value, no formula)
[12] A="Cote d'Ivoire" | R="Fiona Fleming, email to GiveWell, November 7, 2016"
    B  =vlookup(A12,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B12  fmt 0%
        values: B=0.04801835968
    D:H  entered values: D=107.5, E=15.49, F=44, G=33.94, H=5.96  fmt 0
    J:N  entered values: J=0.024, K=0.008, L=0.128, M=0.157, N=0.097  fmt 0%
    C,I  EMPTY (no value, no formula)
[13] A="Zambia" | R="Zambia ICOSA Baseline Report, p. 11"
    B  =vlookup(A13,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B13  fmt 0%
        values: B=0.02189915507
    D:H  entered values: D=82.9, E=13.8, F=27.5, G=6.4, H=14.1  fmt 0
    J:N  entered values: J=0.03, K=0.003, L=0.112, M=0.022, N=0.099  fmt 0%
    C,I  EMPTY (no value, no formula)
[14] A="Uganda" | R="Unpublished studies shared with GiveWell"
    B  =vlookup(A14,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B14  fmt 0%
        values: B=0.04083022324
    D:G  entered values: D=9.9, E=1.1, F=24.4, G=3  fmt 0
    J:N  entered values: J=0.011, K=0.033, L=0.152, M=0.063, N=0  fmt 0%
    C,H:I  EMPTY (no value, no formula)
[15] A="Liberia"
    B  =vlookup(A15,'Treatments by location'!$A$3:$G$20,7,0)   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.009782004355
    D:H  entered values: D=4.32, E=0.15, F=5.05, G=16.32, H=42.36  fmt 0
    J:N  entered values: J=0.128, K=0.0065, L=0.152, M=0.262, N=0.202  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/SCI/ICOSA%203rd%20Annual%20Report%202013_final.pdf","SCI report to DFID (October 2013), Annex 1, p. 26 ")   <- as written in R15  (pattern 2 of 2 in this row)
        values: R=SCI report to DFID (October 2013), Annex…
    C,I,O:Q  EMPTY (no value, no formula)
[16] A="Weighted average — SCI"
    D:H,J:N  =SUM(IF(ISNUMBER(D6:D15),(D6:D15*$B$6:$B$15),0))/SUM(IF(ISNUMBER(D6:D15),$B$6:$B$15))   <- as written in D16  fmt #,##0
        values: D=236.9726774, E=18.15887488, F=12.88597312, G=16.49685085, H=11.4753266, J=0.04611060242, K=0.0221603382, L=0.06872100552, M=0.08359882986, N=0.09942726865
    I  EMPTY (no value, no formula)
[17] A="Deworm the World"
[18] A="Bihar"
    B  =index('Treatments by location'!K$26:K$34,match(A18,'Treatments by location'!A$26:A$34,0))   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2510780519
    D:G  entered values: D=1476.59, E=6.4297, F=133.004, G=0  fmt 0
    J:M,O:P  entered values: J=0.5211, K=0.0517688, L=0.42192, M=0, O=0.6816, P=0.675  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/DtWI/Bihar%202011%20prevalence%20survey%20report.pdf","DtWl Bihar 2011 Prevalence Survey Report, p. 4")   <- as written in R18  (pattern 2 of 2 in this row)
        values: R=DtWl Bihar 2011 Prevalence Survey Report…
    C,H:I,N,Q  EMPTY (no value, no formula)
[19] A="Rajasthan"
    B  =index('Treatments by location'!K$26:K$34,match(A19,'Treatments by location'!A$26:A$34,0))   <- as written in B19  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1011990537
    D:G  =(D66*J19^2+D67*J19+D68)*J19   <- as written in D19  (pattern 2 of 3 in this row)  fmt 0
        values: D=310.5563433, E=0.1134501304, F=0.900421, G=0
    J:M,O:P  entered values: J=0.202, K=0.002, L=0.01, M=0, O=0.211, P=0.211  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/DtWI/DtWI%20Rajasthan%202013%20prevalence%20survey%20report.pdf","DtWI Rajasthan 2013 Prevalence Survey Report, p. 6")   <- as written in R19  (pattern 3 of 3 in this row)
        values: R=DtWI Rajasthan 2013 Prevalence Survey Re…
    C,H:I,N,Q  EMPTY (no value, no formula)
[20] A="Madhya Pradesh"
    B  =index('Treatments by location'!K$26:K$34,match(A20,'Treatments by location'!A$26:A$34,0))   <- as written in B20  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.07785650593
    D:G  =(D66*J20^2+D67*J20+D68)*J20   <- as written in D20  (pattern 2 of 3 in this row)  fmt 0
        values: D=0.16695928, E=0.001704556089, F=6.424368, G=0
    J:M,O:P  entered values: J=0.002, K=3e-05, L=0.12, M=0, O=0.122, P=0.122  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/DtWI/DtWI_Madhya_Pradesh_2015_program_report.pdf","DtWI Madhya Pradesh 2015 Program Report, p. 37")   <- as written in R20  (pattern 3 of 3 in this row)
        values: R=DtWI Madhya Pradesh 2015 Program Report,…
    C,H:I,N,Q  EMPTY (no value, no formula)
[21] A="Kenya"
    B  =index('Treatments by location'!K$26:K$34,match(A21,'Treatments by location'!A$26:A$34,0))   <- as written in B21  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.1023612646
    D:G  entered values: D=1653, E=33, F=64, G=12  fmt 0
    J:L  entered values: J=0.18, K=0.066, L=0.156  fmt 0%
    M  =0.021   <- as written in M21  (pattern 2 of 3 in this row)  fmt 0%
        values: M=0.021
    R  =HYPERLINK("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3723516/","Mwandawiro et al. 2013")   <- as written in R21  (pattern 3 of 3 in this row)
        values: R=Mwandawiro et al. 2013
    C,H:I,N:Q  EMPTY (no value, no formula)
[22] A="Uttar Pradesh"
    B  =index('Treatments by location'!K$26:K$34,match(A22,'Treatments by location'!A$26:A$34,0))   <- as written in B22  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.07786535449
    D:G  =(D66*J22^2+D67*J22+D68)*J22   <- as written in D22  (pattern 2 of 3 in this row)  fmt 0
        values: D=6888.631158, E=2.575779697, F=17.22131845, G=0
    J:M,O:P  entered values: J=0.696, K=0.046, L=0.227, M=0, O=0.756, P=0.756  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_2015_Uttar_Pradesh_prevalence_survey_report.pdf","DtWI Uttar Pradesh Prevalence Survey Report, p. 20")   <- as written in R22  (pattern 3 of 3 in this row)
        values: R=DtWI Uttar Pradesh Prevalence Survey Rep…
    C,H:I,N,Q  EMPTY (no value, no formula)
[23] A="Delhi"
    B  =index('Treatments by location'!K$26:K$34,match(A23,'Treatments by location'!A$26:A$34,0))   <- as written in B23  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0
    D:F  =(D66*J23^2+D67*J23+D68)*J23   <- as written in D23  (pattern 2 of 3 in this row)  fmt 0
        values: D=90.33124695, E=3.15289109, F=1.173735054
    G  entered values: G=0  fmt 0
    J:M,O:P  entered values: J=0.1162, K=0.0561066, L=0.01333, M=0, O=0.1584, P=0.1584  fmt 0%
    R  =HYPERLINK("http://www.givewell.org/files/DWDA%202009/DtWI/Delhi%202012%20prevalence%20survey%20report.docx","DtWI Delhi 2012 Prevalence Survey Report, p. 3")   <- as written in R23  (pattern 3 of 3 in this row)
        values: R=DtWI Delhi 2012 Prevalence Survey Report…
    C,H:I,N,Q  EMPTY (no value, no formula)
[24] A="Chhattisgarh"
    B  =index('Treatments by location'!K$26:K$34,match(A24,'Treatments by location'!A$26:A$34,0))   <- as written in B24  (pattern 1 of 3 in this row)  fmt 0%
        values: B=0.03361996178
    D:G  =(D66*J24^2+D67*J24+D68)*J24   <- as written in D24  (pattern 2 of 3 in this row)  fmt 0
        values: D=7102.449418, E=0.02839788141, F=5.771301375, G=0
    J:M,O:P  entered values: J=0.704, K=0.0005, L=0.105, M=0, O=0.746, P=0.746  fmt 0%
    R  =HYPERLINK("http://files.givewell.org/files/DWDA%202009/DtWI/Deworm_the_World_Chhattisgarh_prevalence_survey_report_August_2016.pdf","DtWI Chhattisgarh Prevalence Survey Report, p. 17")   <- as written in R24  (pattern 3 of 3 in this row)
        values: R=DtWI Chhattisgarh Prevalence Survey Repo…
    C,H:I,N,Q  EMPTY (no value, no formula)
[25] A="Pakistan" | R="GiveWell's unpublished analysis of baseline prevalence in areas Deworm the World plans to work in Pakistan"
    B  =index('Treatments by location'!K$26:K$34,match(A25,'Treatments by location'!A$26:A$34,0))   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1309966144
    D:F  entered values: D=578, E=68, F=2  fmt 0
    G  =(G$66*M25^2+G$67*M25+G$68)*M25   <- as written in G25  (pattern 2 of 2 in this row)  fmt 0
        values: G=0
    J:M  entered values: J=0.178, K=0.087, L=0.055, M=0  fmt 0%
    C,H:I  EMPTY (no value, no formula)
[26] A="Nigeria" | R="GiveWell's unpublished analysis of baseline prevalence in areas Deworm the World may work in Nigeria"
    B  =index('Treatments by location'!K$26:K$34,match(A26,'Treatments by location'!A$26:A$34,0))   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2250231933
    D:G  =(D$66*J26^2+D$67*J26+D$68)*J26   <- as written in D26  (pattern 2 of 2 in this row)  fmt 0
        values: D=635.3688512, E=2.894181075, F=4.439285006, G=1.490350676
    J:N  entered values: J=0.2733, K=0.0516, L=0.0713, M=0.0349, N=0.0349  fmt 0%
    C,H:I  EMPTY (no value, no formula)
[27] A="Weighted average — Deworm the World"
    D:G,J:M,O:P  =SUM(IF(ISNUMBER(D18:D26),(D18:D26*$B$18:$B$26),0))/SUM(IF(ISNUMBER(D18:D26),$B$18:$B$26))   <- as written in D27  fmt 0
        values: D=1565.242074, E=14.76443842, F=43.33271706, G=1.563698643, J=0.3325386982, K=0.04656510523, L=0.1767124791, M=0.010002896, O=0.5279228237, P=0.5248632645
    H:I,N  EMPTY (no value, no formula)
[28] A="Sightsavers"
[29] A="Guinea"
    B  entered values: B=0.034  fmt 0%
    D:G  =(D$66*J29^2+D$67*J29+D$68)*J29   <- as written in D29  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=#REF!, E=0, F=0, G=0
    J  =importrange("1qzsp4exWJqDmQWlCrUNfNwGxmCH6q9We5I3wk15jkQI","Summary!B2:F4")   <- Google-only formula recovered from the export wrapper, as in J29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: J=#REF!
    R  =HYPERLINK("https://docs.google.com/spreadsheets/d/1qzsp4exWJqDmQWlCrUNfNwGxmCH6q9We5I3wk15jkQI/edit#gid=1693738105","Sightsavers prevalence workbook (All countries)")   <- as written in R29  (pattern 3 of 3 in this row)
        values: R=Sightsavers prevalence workbook (All cou…
    C,H:I,K:Q  EMPTY (no value, no formula)
[30] A="DRC"
    B  entered values: B=0.061  fmt 0%
    D:G  =(D$66*J30^2+D$67*J30+D$68)*J30   <- as written in D30  fmt #,##0
        values: D=0, E=0, F=0, G=0
    C  EMPTY (no value, no formula)
[31] A="Nigeria"
    B  entered values: B=0.904  fmt 0%
    D:G  =(D$66*J31^2+D$67*J31+D$68)*J31   <- as written in D31  fmt #,##0
        values: D=0, E=0, F=0, G=0
    C  EMPTY (no value, no formula)
[32] A="Weighted average — Sightsavers"
    D:G,J:N  =sumproduct($B29:$B31,D29:D31)/sum($B$29:$B$31)   <- as written in D32  fmt #,##0
        values: D=#REF!, E=0, F=0, G=0, J=#REF!, K=0, L=0, M=0, N=0
    H:I  EMPTY (no value, no formula)
[33] A="The END Fund"
[34] A="Zimbabwe"
    B,J:N  entered values: B=0.07128402601, J=0.02564275936, K=0.001465951747, L=0.02936647915, M=0.07221512018, N=0.1950613213  fmt 0%
    D:G  =(D$66*J34^2+D$67*J34+D$68)*J34   <- as written in D34  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=5.060733065, E=0.0831925997, F=2.327076553, G=3.719786256
    R  =HYPERLINK("https://docs.google.com/spreadsheets/d/1gIF1vh3JOYiCEFaiwTJ-1lsoH2uFswACPecUPc7sn_Q/edit#gid=375291886","Unpublished END Fund prevalence workbook (All countries)")   <- as written in R34  (pattern 2 of 2 in this row)
        values: R=Unpublished END Fund prevalence workbook…
    C,H:I,O:Q  EMPTY (no value, no formula)
[35] A="DRC"
    B,J:N  entered values: B=0.1591020642, J=0.2055509654, K=0.06985442791, L=0.204867696, M=0.06752865498, N=0.030068831  fmt 0%
    D:G  =(D$66*J35^2+D$67*J35+D$68)*J35   <- as written in D35  fmt #,##0
        values: D=323.3884134, E=3.959775676, F=13.63751948, G=3.402090709
    C,H:I  EMPTY (no value, no formula)
[36] A="Nigeria"
    B,J:N  entered values: B=0.1621943583, J=0.2716947585, K=0.08836319259, L=0.3435312282, M=0.007615484133, N=0.02354601738  fmt 0%
    D:G  =(D$66*J36^2+D$67*J36+D$68)*J36   <- as written in D36  fmt #,##0
        values: D=626.397735, E=5.102845281, F=56.70625744, G=0.2782630671
    C,H:I  EMPTY (no value, no formula)
[37] A="Ethiopia"
    B,J:N  entered values: B=0.2812478744, J=0.1, K=0.039, L=0.048, M=0.039, N=0.003  fmt 0%
    D:G  =(D$66*J37^2+D$67*J37+D$68)*J37   <- as written in D37  fmt #,##0
        values: D=65.686, E=2.181560835, F=3.389551872, G=1.702343132
    C,H:I  EMPTY (no value, no formula)
[38] A="Weighted average of anonymized locations"
    B,J:N  entered values: B=0.3261716771, J=0.3149710667, K=0.03495601843, L=0.09096143218, M=0.05768738709, N=0.158892219  fmt 0%
    D:G  entered values: D=902.2054056, E=1.956686253, F=4.991836017, G=2.876059631  fmt #,##0
    C,H:I  EMPTY (no value, no formula)
[39] A="Weighted average — The END Fund"
    D:G,J:N  =(sumproduct($B34:$B38,D34:D38)/sum($B$34:$B$38))   <- as written in D39  fmt #,##0
        values: D=466.1585903, E=2.715366488, F=14.11457571, G=2.268443275, J=0.2094582875, K=0.04792082419, L=0.1335760022, M=0.04691158036, N=0.07517768574
    H:I  EMPTY (no value, no formula)
[40] A="HKI (preschool-aged children)"
[41] A="Burkina Faso" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/4081782c90d87bdabc3ceed57a450d7b"
    B,J:N,P  entered values: B=0.08814672581, J=0.0109, K=0.0112, L=0.0361, M=0, N=0, P=0.058  fmt 0%
    D:G  =(D$66*J41^2+D$67*J41+D$68)*J41   <- as written in D41  fmt #,##0
        values: D=1.357283773, E=0.6312044018, F=2.740911493, G=0
    C,H:I,O  EMPTY (no value, no formula)
[42] A="Guinea" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/c7305a2bb7a07f6fa5ec0f05925aacac"
    B,J:N,P  entered values: B=0.117093152, J=0.0631, K=0.073, L=0.1416, M=0, N=0, P=0.2529  fmt 0%
    D:G  =(D$66*J42^2+D$67*J42+D$68)*J42   <- as written in D42  fmt #,##0
        values: D=25.84597423, E=4.148898622, F=7.568353614, G=0
    C,H:I,O  EMPTY (no value, no formula)
[43] A="Mali" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/80524757b3c1694e1a8dd778ca955f40"
    B,J:N,P  entered values: B=0.09522577002, J=0.0027, K=0.0068, L=0.0398, M=0, N=0, P=0.0514  fmt 0%
    D:G  =(D$66*J43^2+D$67*J43+D$68)*J43   <- as written in D43  fmt #,##0
        values: D=0.2338950705, E=0.3843301038, F=2.953119549, G=0
    C,H:I,O  EMPTY (no value, no formula)
[44] A="Cameroon" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/80524757b3c1694e1a8dd778ca955f40"
    B,J:N,P  entered values: B=0.125377301, J=0.1614, K=0.0985, L=0.0611, M=0, N=0, P=0.2892  fmt 0%
    D:G  =(D$66*J44^2+D$67*J44+D$68)*J44   <- as written in D44  fmt #,##0
        values: D=185.9714946, E=5.764745539, F=4.007314138, G=0
    C,H:I,O  EMPTY (no value, no formula)
[45] A="DRC" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/0976359d231a4199915907410911377a"
    B,J:N,P  entered values: B=0.268665645, J=0.1809, K=0.1363, L=0.1242, M=0, N=0, P=0.4567  fmt 0%
    D:G  =(D$66*J45^2+D$67*J45+D$68)*J45   <- as written in D45  fmt #,##0
        values: D=240.8703231, E=8.53761396, F=6.624496292, G=0
    C,H:I,O  EMPTY (no value, no formula)
[46] A="Kenya" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/431f48f2f112645290280d4d288140e5"
    B,J:N,P  entered values: B=0.05641978545, J=0.0375, K=0.0283, L=0.0326, M=0, N=0, P=0.1218  fmt 0%
    D:G  =(D$66*J46^2+D$67*J46+D$68)*J46   <- as written in D46  fmt #,##0
        values: D=9.762035156, E=1.584129699, F=2.530461394, G=0
    C,H:I,O  EMPTY (no value, no formula)
[47] A="Mozambique" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/eee8fe20204a8a03c7f55e7c98c0e4c0"
    B,J:N,P  entered values: B=0.1343328225, J=0.0829, K=0.2098, L=0.1168, M=0, N=0, P=0.3573  fmt 0%
    D:G  =(D$66*J47^2+D$67*J47+D$68)*J47   <- as written in D47  fmt #,##0
        values: D=44.56438911, E=15.9715767, F=6.277656589, G=0
    C,H:I,O  EMPTY (no value, no formula)
[48] A="Niger" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/54e197d201e08d0af1c6efabc682b8c5"
    B,J:N,P  entered values: B=0.0447776075, J=0.0103, K=0.0021, L=0.0106, M=0, N=0, P=0.0229  fmt 0%
    D:G  =(D$66*J48^2+D$67*J48+D$68)*J48   <- as written in D48  fmt #,##0
        values: D=1.253358713, E=0.1191129648, F=0.9506023689, G=0
    C,H:I,O  EMPTY (no value, no formula)
[49] A="Côte d'Ivoire" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/3cc101d3ddd76e661c41ed1559e5f173"
    B,J:N,P  entered values: B=0.06393719946, J=0.0748, K=0.0811, L=0.118, M=0, N=0, P=0.249  fmt 0%
    D:G  =(D$66*J49^2+D$67*J49+D$68)*J49   <- as written in D49  fmt #,##0
        values: D=36.19576536, E=4.645147675, F=6.332125912, G=0
    C,H:I,O  EMPTY (no value, no formula)
[50] A="Nigeria" | R="http://ghdx.healthdata.org/gbd-results-tool?params=gbd-api-2016-permalink/50139d287d5b433b8b081bab5b485a2a"
    B,J:N,P  entered values: B=0.006023991241, J=0.1988, K=0.0372, L=0.0547, M=0, N=0, P=0.2716  fmt 0%
    D:G  =(D$66*J50^2+D$67*J50+D$68)*J50   <- as written in D50  fmt #,##0
        values: D=299.2705043, E=2.08071652, F=3.716126889, G=0
    C,H:I,O  EMPTY (no value, no formula)
[51] A="Weighted average — HKI"
    D:G,J:N,P  =sumproduct($B41:$B50,D41:D50)/sum($B41:$B50)   <- as written in D51  fmt #,##0
        values: D=101.9088976, E=6.144324928, F=5.147092067, G=0, J=0.09713721262, K=0.09443450864, L=0.09045940214, M=0, N=0, P=0.2720296216
    H:I,O  EMPTY (no value, no formula)
[52] A="Worm burden compared to Miguel and Kremer 2004"
[53] A="SCI"
    D:G,J:M,O:P  =if(isblank(D16),,D16/D4)   <- as written in D53  fmt 0%
        values: D=0.1014003754, E=0.1127880427, F=0.0302487632, G=0.1812840753, J=0.1097871486, K=0.040291524, L=0.08924805912, M=0.3799946812, O=, P=
    H:I,N  EMPTY (no value, no formula)
[54] A="Deworm the World"
    D:H,J:P  =if(isblank(D27),,D27/D4)   <- as written in D54  fmt 0%
        values: D=0.669765543, E=0.09170458645, F=0.1017199931, G=0.01718350158, H=, J=0.7917588053, K=0.08466382769, L=0.2294967261, M=0.0454677091, N=, O=0.5738291562, P=0.586504933
    I  EMPTY (no value, no formula)
[55] A="Sightsavers"
    D:G  =D32/D4   <- as written in D55  (pattern 1 of 2 in this row)  fmt 0%
        values: D=#REF!, E=0, F=0, G=0
    J:M  =if(isblank(J32),,J32/J4)   <- as written in J55  (pattern 2 of 2 in this row)  fmt 0%
        values: J=#REF!, K=0, L=0, M=0
    H:I  EMPTY (no value, no formula)
[56] A="END Fund"
    D:G,J:M  =if(isblank(D39),,D39/D4)   <- as written in D56  (pattern 1 of 2 in this row)  fmt 0%
        values: D=0.199468802, E=0.01686563036, F=0.03313280682, G=0.02492794807, J=0.4987102084, K=0.08712877126, L=0.1734753275, M=0.2132344562
    H,O:P  =if(isblank(H32),,H32/H4)   <- as written in H56  (pattern 2 of 2 in this row)  fmt 0%
        values: H=, O=, P=
    I,N  EMPTY (no value, no formula)
[57] A="HKI (preschool-aged children)"
    D:G,J:M  =if(isblank(D51),,D51/D4)   <- as written in D57  fmt 0.0%
        values: D=0.04360671699, E=0.03816350887, F=0.01208237574, G=0, J=0.2312790777, K=0.1716991066, L=0.117479743, M=0
    H:I  EMPTY (no value, no formula)
[58] A="Intensity normalized to moderate intensity threshold"
[59] A="Moderate Intensity threshold (EPG)" [note]
    D  entered values: D=5000  fmt 0
    E:G  entered values: E=400, F=750, G=250  fmt #,##0
    R  =HYPERLINK("http://eml.berkeley.edu/~emiguel/pdfs/miguel_worms.pdf","Miguel and Kremer 2004, Pg 168, Table 2.")   <- as written in R59
        values: R=Miguel and Kremer 2004, Pg 168, Table 2.
    H:Q  EMPTY (no value, no formula)
[60] A="Miguel and Kremer"
    D:G  =D4/D59   <- as written in D60  fmt 0%
        values: D=0.4674, E=0.4025, F=0.568, G=0.364
[61] A="SCI"
    D:G  =D16/D59   <- as written in D61  fmt 0%
        values: D=0.04739453548, E=0.0453971872, F=0.0171812975, G=0.06598740339
[62] A="Deworm the World"
    D:G  =D27/D59   <- as written in D62  fmt 0%
        values: D=0.3130484148, E=0.03691109604, F=0.05777695608, G=0.006254794574
[63] A="Sightsavers"
    D:G  =D32/D59   <- as written in D63  fmt 0%
        values: D=#REF!, E=0, F=0, G=0
[64] A="END Fund"
    D:G  =D39/D59   <- as written in D64  fmt 0%
        values: D=0.09323171807, E=0.006788416219, F=0.01881943428, G=0.009073773099
[65] A="Quadratic polynomial parameters (Lo et al. 2016)"
[66] A="P1" [note]
    D:G  entered values: D=13910, E=671.3, F=2491, G=155.9  fmt 0
[67] A="P2" [note]
    D:G  entered values: D=4432, E=-48.81, F=-655.7, G=219.3  fmt 0
[68] A="P3" [note]
    D:G  entered values: D=74.56, E=56.82, F=96.35, G=34.86  fmt 0
[69] A="Values marked in yellow are intensity estimates calculated based on the model presented in Lo et al. 2016. The model allows estimation of worm intensity in terms of eggs per gram when only prevalence information is available."
[70]
    A  =HYPERLINK("http://www.thelancet.com/journals/laninf/article/PIIS1473-3099(16)30073-1/abstract","Lo et al. 2016")   <- as written in A70
        values: A=Lo et al. 2016
[71]
    A  =HYPERLINK("http://www.thelancet.com/cms/attachment/2062568861/2064859071/mmc1.pdf#page=11","Lo et al. 2016—Supplementary Appendix")   <- as written in A71
        values: A=Lo et al. 2016—Supplementary Appendix
```
