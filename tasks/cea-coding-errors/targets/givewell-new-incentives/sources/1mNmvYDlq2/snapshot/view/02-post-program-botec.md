# Post-Program BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] E="Post-Program Effects - Existing States" | N="Post-Program Effects - Prospective States"
[2] C="unit" | D="type" | E="Bauchi" | F="Gombe" | G="Jigawa" | H="Kaduna - cohort 17" | I="Kano" | J="Katsina" | K="Kebbi" | L="Sokoto" | M="Zamfara" | N="Niger" | O="Niger - cohorts 32 & 36" | P="Taraba" | Q="Yobe"
[3] B="Original cost-effectiveness estimate, prior to post-program effects:" [note]
    E:G  ='Exit Date'!J14   <- as written in E3  (pattern 1 of 6 in this row)  fmt #,##0.0
        values: E=22.8, F=11.3, G=20.7
    H:M  ='Exit Date'!N14   <- as written in H3  (pattern 2 of 6 in this row)  fmt #,##0.0
        values: H=10.3, I=14.1, J=19.1, K=34.1, L=45.4, M=35.2
    N  ='Exit Date'!BZ25   <- as written in N3  (pattern 3 of 6 in this row)  fmt #,##0.0
        values: N=8.8
    O  ='Exit Date'!CH25   <- as written in O3  (pattern 4 of 6 in this row)  fmt #,##0.0
        values: O=10.3
    P  ='Exit Date'!CP25   <- as written in P3  (pattern 5 of 6 in this row)  fmt #,##0.0
        values: P=8.5
    Q  ='Exit Date'!CX25   <- as written in Q3  (pattern 6 of 6 in this row)  fmt #,##0.0
        values: Q=12.5
[4] B="Post-program adjustment (pulled from below):"
    E:Q  =E52   <- as written in E4  fmt 0%
        values: E=0.05519176066, F=0.1399609407, G=0.07335800986, H=0.1236685163, I=0.08381382087, J=0.05695775338, K=0.03666189628, L=0.02763450697, M=0.04383588812, N=0.1472351019, O=0.1052878077, P=0.2971396511, Q=0.1077546999
[5] A="Program implementation period"
[7] B="Hypothetical implementation duration, given current estimates of cost-effectiveness" [note] | C="years" | D="feed"
    E  =MAX(COUNTIFS('Exit Date'!$F22:F49,">=8"),10)   <- as written in E7  (pattern 1 of 12 in this row)
        values: E=16
    F  =COUNTIFS('Exit Date'!N23:N49,">=8")   <- as written in F7  (pattern 2 of 12 in this row)
        values: F=7
    G  =COUNTIFS('Exit Date'!V23:V49,">=8")   <- as written in G7  (pattern 3 of 12 in this row)
        values: G=16
    H  =COUNTIFS('Exit Date'!AD23:AD49,">=8")   <- as written in H7  (pattern 4 of 12 in this row)
        values: H=5
    I  =COUNTIFS('Exit Date'!AL23:AL49,">=8")   <- as written in I7  (pattern 5 of 12 in this row)
        values: I=9
    J  =COUNTIFS('Exit Date'!AT23:AT49,">=8")   <- as written in J7  (pattern 6 of 12 in this row)
        values: J=13
    K  entered values: K=10
    L  =COUNTIFS('Exit Date'!BJ23:BJ49,">=8")   <- as written in L7  (pattern 7 of 12 in this row)
        values: L=24
    M  =COUNTIFS('Exit Date'!BR23:BR49,">=8")   <- as written in M7  (pattern 8 of 12 in this row)
        values: M=23
    N  =COUNTIFS('Exit Date'!BZ24:BZ49,">=8")   <- as written in N7  (pattern 9 of 12 in this row)
        values: N=3
    O  =COUNTIFS('Exit Date'!CH24:CH49,">=8")   <- as written in O7  (pattern 10 of 12 in this row)
        values: O=5
    P  =COUNTIFS('Exit Date'!CP24:CP49,">=8")   <- as written in P7  (pattern 11 of 12 in this row)
        values: P=2
    Q  =COUNTIFS('Exit Date'!CX24:CX49,">=8")   <- as written in Q7  (pattern 12 of 12 in this row)
        values: Q=8
[8] B="Number of children New Incentives enrolled with hypothetical grant (assuming a hypothetical $1 million grant each year)" [note] | C="#" | D="calc"
    E:Q  =E7*1000000/'Main CEA'!$H$16   <- as written in E8  fmt #,##0
        values: E=878513.1611, F=384349.508, G=878513.1611, H=274535.3629, I=494163.6531, J=713791.9434, K=549070.7257, L=1317769.742, M=1262862.669, N=164721.2177, O=274535.3629, P=109814.1451, Q=439256.5806
[9] B="Number of children counterfactually vaccinated by New Incentives" [note] | C="#" | D="feed"
    E  =SUMIFS('Exit Date'!J22:J54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&E13)   <- as written in E9  (pattern 1 of 13 in this row)  fmt #,##0
        values: E=113881.1019
    F  =SUMIFS('Exit Date'!R22:$R54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&F13)   <- as written in F9  (pattern 2 of 13 in this row)  fmt #,##0
        values: F=42958.92028
    G  =SUMIFS('Exit Date'!$Z22:$Z54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&G13)   <- as written in G9  (pattern 3 of 13 in this row)  fmt #,##0
        values: G=89485.86383
    H  =SUMIFS('Exit Date'!$AH22:$AH54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&H13)   <- as written in H9  (pattern 4 of 13 in this row)  fmt #,##0
        values: H=42963.91061
    I  =SUMIFS('Exit Date'!$AP22:$AP54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&I13)   <- as written in I9  (pattern 5 of 13 in this row)  fmt #,##0
        values: I=68987.81345
    J  =SUMIFS('Exit Date'!$AX22:$AX54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&J13)   <- as written in J9  (pattern 6 of 13 in this row)  fmt #,##0
        values: J=104546.3534
    K  =SUMIFS('Exit Date'!$BF22:$BF54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&K13)   <- as written in K9  (pattern 7 of 13 in this row)  fmt #,##0
        values: K=133238.8522
    L  =SUMIFS('Exit Date'!$BN22:$BN54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&L13)   <- as written in L9  (pattern 8 of 13 in this row)  fmt #,##0
        values: L=230549.1673
    M  =SUMIFS('Exit Date'!$BV22:$BV54,'Exit Date'!$B22:$B54,">=2024",'Exit Date'!$B22:$B54,"<"&M13)   <- as written in M9  (pattern 9 of 13 in this row)  fmt #,##0
        values: M=152546.529
    N  =SUMIFS('Exit Date'!$CD22:$CD54,'Exit Date'!$B22:$B54,">=2025",'Exit Date'!$B22:$B54,"<"&N13)   <- as written in N9  (pattern 10 of 13 in this row)  fmt #,##0
        values: N=26073.68814
    O  =SUMIFS('Exit Date'!$CL22:$CL54,'Exit Date'!$B22:$B54,">=2025",'Exit Date'!$B22:$B54,"<"&O13)   <- as written in O9  (pattern 11 of 13 in this row)  fmt #,##0
        values: O=48297.63675
    P  =SUMIFS('Exit Date'!$CT22:$CT54,'Exit Date'!$B22:$B54,">=2025",'Exit Date'!$B22:$B54,"<"&P13)   <- as written in P9  (pattern 12 of 13 in this row)  fmt #,##0
        values: P=10597.14213
    Q  =SUMIFS('Exit Date'!$DB22:$DB54,'Exit Date'!$B22:$B54,">=2025",'Exit Date'!$B22:$B54,"<"&Q13)   <- as written in Q9  (pattern 13 of 13 in this row)  fmt #,##0
        values: Q=54761.45772
[11] A="Post-program effects"
[13] B="Hypothetical exit year" [note] | C="#" | D="calc"
    E:M  =2024+E7   <- as written in E13  (pattern 1 of 2 in this row)
        values: E=2040, F=2031, G=2040, H=2029, I=2033, J=2037, K=2034, L=2048, M=2047
    N:Q  =2025+N7   <- as written in N13  (pattern 2 of 2 in this row)
        values: N=2028, O=2030, P=2027, Q=2033
[14] B="Counterfactual coverage for post-program children (year of program exit)" [note] | C="%" | D="feed"
    E  =FILTER('Exit Date'!G:G,'Exit Date'!$B:$B=E13)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 1 of 13 in this row)  fmt 0%
        values: E=0.7918472476
    F  =FILTER('Exit Date'!O:O,'Exit Date'!$B:$B=F13)   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 2 of 13 in this row)  fmt 0%
        values: F=0.7574879218
    G  =FILTER('Exit Date'!W:W,'Exit Date'!$B:$B=G13)   <- Google-only formula recovered from the export wrapper, as in G14; the stored result is all the export keeps  (pattern 3 of 13 in this row)  fmt 0%
        values: G=0.827022791
    H  =FILTER('Exit Date'!AE:AE,'Exit Date'!$B:$B=H13)   <- Google-only formula recovered from the export wrapper, as in H14; the stored result is all the export keeps  (pattern 4 of 13 in this row)  fmt 0%
        values: H=0.6693888238
    I  =FILTER('Exit Date'!AM:AM,'Exit Date'!$B:$B=I13)   <- Google-only formula recovered from the export wrapper, as in I14; the stored result is all the export keeps  (pattern 5 of 13 in this row)  fmt 0%
        values: I=0.7284563313
    J  =FILTER('Exit Date'!AU:AU,'Exit Date'!$B:$B=J13)   <- Google-only formula recovered from the export wrapper, as in J14; the stored result is all the export keeps  (pattern 6 of 13 in this row)  fmt 0%
        values: J=0.750200315
    K  =FILTER('Exit Date'!BC:BC,'Exit Date'!$B:$B=K13)   <- Google-only formula recovered from the export wrapper, as in K14; the stored result is all the export keeps  (pattern 7 of 13 in this row)  fmt 0%
        values: K=0.6154054099
    L  =FILTER('Exit Date'!BK:BK,'Exit Date'!$B:$B=L13)   <- Google-only formula recovered from the export wrapper, as in L14; the stored result is all the export keeps  (pattern 8 of 13 in this row)  fmt 0%
        values: L=0.8026584481
    M  =FILTER('Exit Date'!BS:BS,'Exit Date'!$B:$B=M13)   <- Google-only formula recovered from the export wrapper, as in M14; the stored result is all the export keeps  (pattern 9 of 13 in this row)  fmt 0%
        values: M=0.8424568047
    N  =FILTER('Exit Date'!CA:CA,'Exit Date'!$B:$B=N13)   <- Google-only formula recovered from the export wrapper, as in N14; the stored result is all the export keeps  (pattern 10 of 13 in this row)  fmt 0%
        values: N=0.648025
    O  =FILTER('Exit Date'!CI:CI,'Exit Date'!$B:$B=O13)   <- Google-only formula recovered from the export wrapper, as in O14; the stored result is all the export keeps  (pattern 11 of 13 in this row)  fmt 0%
        values: O=0.6406479876
    P  =FILTER('Exit Date'!CQ:CQ,'Exit Date'!$B:$B=P13)   <- Google-only formula recovered from the export wrapper, as in P14; the stored result is all the export keeps  (pattern 12 of 13 in this row)  fmt 0%
        values: P=0.753
    Q  =FILTER('Exit Date'!CY:CY,'Exit Date'!$B:$B=Q13)   <- Google-only formula recovered from the export wrapper, as in Q14; the stored result is all the export keeps  (pattern 13 of 13 in this row)  fmt 0%
        values: Q=0.7434071339
[16] A="Post-program impact on caregivers who enrolled in the program - 1st subsequent child"
[18] B="Children impacted - 1st subsequent child"
[19] B="Program enrollment period where children are likely to have at least 1 younger sibling requiring vaccination after program withdrawal" [note] | C="years" | D="calc"
    E:M  entered values: E=5, F=5, G=5, H=5, I=5, J=5, K=5, L=5, M=5  fmt #,##0
    N:Q  =MIN(N7, 5)   <- as written in N19  fmt #,##0
        values: N=3, O=5, P=2, Q=5
[20] B="% of children enrolled in the last five years who are siblings of previously enrolled children" [note] | C="%" | D="input"
    E:Q  entered values: E=0.2, F=0.2, G=0.2, H=0.2, I=0.2, J=0.2, K=0.2, L=0.2, M=0.2, N=0.1, O=0.2, P=0.1, Q=0.2  fmt 0%
[21] B="Post-program children who could be impacted" | C="#" | D="calc"
    E:Q  =(E19/E7)*E8*(1-E20)   <- as written in E21  fmt #,##0
        values: E=219628.2903, F=219628.2903, G=219628.2903, H=219628.2903, I=219628.2903, J=219628.2903, K=219628.2903, L=219628.2903, M=219628.2903, N=148249.0959, O=219628.2903, P=98832.73063, Q=219628.2903
[22] B="% of children enrolled who will have at least 1 sibling who needs to be vaccinated post-program"
    E:Q  =E21/E8   <- as written in E22  fmt 0%
        values: E=0.25, F=0.5714285714, G=0.25, H=0.8, I=0.4444444444, J=0.3076923077, K=0.4, L=0.1666666667, M=0.1739130435, N=0.9, O=0.8, P=0.9, Q=0.5
[24] B="Change in coverage - 1st subsequent child"
[25] B="Reduction of coverage rates in post-program children caused by withdrawal of incentives" [note] | C="%" | D="feed"
    E:Q  =-'Post-Program Effects Evidence'!$G$10   <- as written in E25  fmt 0%
        values: E=0.02820735332, F=0.02820735332, G=0.02820735332, H=0.02820735332, I=0.02820735332, J=0.02820735332, K=0.02820735332, L=0.02820735332, M=0.02820735332, N=0.02820735332, O=0.02820735332, P=0.02820735332, Q=0.02820735332
[26] B="Corresponding decrease in the number of children who are vaccinated" | C="#" | D="calc"
    E  =E21*E25*E$14   <- as written in E26  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=4905.598842
    F:Q  =F21*F14*F25   <- as written in F26  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=4692.738257, G=5123.516004, H=4146.952646, I=4512.883698, J=4647.590565, K=3812.518229, L=4972.575665, M=5219.131769, N=2709.855622, O=3968.89935, P=2099.220743, Q=4605.505906
[28] A="Post-program impact on caregivers who enrolled in the program - 2nd subsequent child"
[30] B="Children impacted - 2nd subsequent child"
[31] B="Program enrollment period where children are likely to have at least 2 younger siblings requiring vaccination after program withdrawal" [note] | C="years" | D="calc"
    E:M  entered values: E=2.5, F=2.5, G=2.5, H=2.5, I=2.5, J=2.5, K=2.5, L=2.5, M=2.5  fmt #,##0.0
    N:Q  =MIN(N7, 2.5)   <- as written in N31  fmt #,##0.0
        values: N=2.5, O=2.5, P=2, Q=2.5
[32] B="% of children enrolled in the last 2.5 years who are siblings of previously enrolled children" [note] | C="%" | D="calc"
    E:Q  entered values: E=0.1, F=0.1, G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1, P=0.1, Q=0.1  fmt 0%
[33] B="Post-program children who could be impacted" | C="#" | D="calc"
    E:Q  =(E31/E$7)*(1-E32)*E$8   <- as written in E33  fmt #,##0
        values: E=123540.9133, F=123540.9133, G=123540.9133, H=123540.9133, I=123540.9133, J=123540.9133, K=123540.9133, L=123540.9133, M=123540.9133, N=123540.9133, O=123540.9133, P=98832.73063, Q=123540.9133
[34] B="% of children enrolled who will have at least 2 siblings who need to be vaccinated post-program"
    E:Q  =E33/E8   <- as written in E34  fmt 0%
        values: E=0.140625, F=0.3214285714, G=0.140625, H=0.45, I=0.25, J=0.1730769231, K=0.225, L=0.09375, M=0.09782608696, N=0.75, O=0.45, P=0.9, Q=0.28125
[36] B="Change in coverage - 2nd subsequent child"
[37] B="Reduction of coverage rates in post-program children caused by withdrawal of incentives" [note] | C="%" | D="calc"
    E:Q  =E25*50%   <- as written in E37  fmt 0%
        values: E=0.01410367666, F=0.01410367666, G=0.01410367666, H=0.01410367666, I=0.01410367666, J=0.01410367666, K=0.01410367666, L=0.01410367666, M=0.01410367666, N=0.01410367666, O=0.01410367666, P=0.01410367666, Q=0.01410367666
[38] B="Corresponding decrease in the number of children who are vaccinated" | C="#" | D="calc"
    E:Q  =E33*E$14*E37   <- as written in E38  fmt #,##0
        values: E=1379.699674, F=1319.832635, G=1440.988876, H=1166.330432, I=1269.24854, J=1307.134846, K=1072.270752, L=1398.536906, M=1467.88081, N=1129.106509, O=1116.252942, P=1049.610372, Q=1295.298536
[40] A="Summary"
[42] B="Post-program population impacted"
[43] B="Total number of siblings who could be impacted post-program" | C="#" | D="calc"
    E:Q  =E33+E21   <- as written in E43  fmt #,##0
        values: E=343169.2036, F=343169.2036, G=343169.2036, H=343169.2036, I=343169.2036, J=343169.2036, K=343169.2036, L=343169.2036, M=343169.2036, N=271790.0092, O=343169.2036, P=197665.4613, Q=343169.2036
[45] B="Total children counterfactually not vaccinated as a result of program withdrawal"
[46] B="Children counterfactually not vaccinated as a result of program withdrawal (1st subsequent child)" | C="#" | D="calc"
    E:Q  =E26   <- as written in E46  fmt #,##0
        values: E=4905.598842, F=4692.738257, G=5123.516004, H=4146.952646, I=4512.883698, J=4647.590565, K=3812.518229, L=4972.575665, M=5219.131769, N=2709.855622, O=3968.89935, P=2099.220743, Q=4605.505906
[47] B="Children counterfactually not vaccinated as a result of program withdrawal (2nd subsequent child)" | C="#" | D="calc"
    E:Q  =E38   <- as written in E47  fmt #,##0
        values: E=1379.699674, F=1319.832635, G=1440.988876, H=1166.330432, I=1269.24854, J=1307.134846, K=1072.270752, L=1398.536906, M=1467.88081, N=1129.106509, O=1116.252942, P=1049.610372, Q=1295.298536
[48] B="Total children counterfactually not vaccinated as a result of program withdrawal" | C="#" | D="calc"
    E:Q  =SUM(E46:E47)   <- as written in E48  fmt #,##0
        values: E=6285.298517, F=6012.570892, G=6564.504881, H=5313.283078, I=5782.132239, J=5954.725411, K=4884.788981, L=6371.112571, M=6687.012578, N=3838.962131, O=5085.152292, P=3148.831115, Q=5900.804442
[50] A="Adjustment estimate"
[52] B="Children counterfactually not vaccinated as a % of children counterfactually vaccinated" | C="%" | D="calc"
    E:Q  =E48/E9   <- as written in E52  fmt 0%
        values: E=0.05519176066, F=0.1399609407, G=0.07335800986, H=0.1236685163, I=0.08381382087, J=0.05695775338, K=0.03666189628, L=0.02763450697, M=0.04383588812, N=0.1472351019, O=0.1052878077, P=0.2971396511, Q=0.1077546999
[53] B="Net cost-effectiveness" [note] | C="xcash" | D="calc"
    E:Q  =E3*(1-E52)   <- as written in E53  fmt #,##0.0
        values: E=21.54162786, F=9.718441371, G=19.1814892, H=9.026214282, I=12.91822513, J=18.01210691, K=32.84982934, L=44.14539338, M=33.65697674, N=7.504331103, O=9.21553558, P=5.974312965, Q=11.15306625
```
