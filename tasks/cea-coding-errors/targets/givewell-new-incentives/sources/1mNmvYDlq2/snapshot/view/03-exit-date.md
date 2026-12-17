# Exit Date

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Exit Date Projections"
[2] B="Inputs"
[4] J="Value"
[5] F="Cost per child enrolled (2024-26):"
    J  ='Main CEA'!$H$16   <- as written in J5  fmt "$"#,##0.00
        values: J=18.21258998
[6] F="Grant amount each year:"
    J  entered values: J=1000000  fmt "$"#,##0
[7] F="Reduction in the proportion of unvaccinated children as a result of New Incentives' program:"
    J  ='Main CEA'!$H$30   <- as written in J7  fmt 0%
        values: J=0.2933967648
[8] F="Discount rate for deaths averted in the future:"
    J  =Inputs!H237   <- as written in J8  fmt 0.0%
        values: J=0.005
[9] F="Value generated per dollar donated to GiveDirectly's unconditional cash transfer program (UoV):"
    J  =Inputs!H274   <- as written in J9  fmt 0.000
        values: J=0.0033545
[11] B="State level summary"
[12] V="For these locations, the midpoint grant year is 2026"
[13] J="Bauchi" | K="Gombe" | L="Jigawa" | N="Kaduna - cohort 17" | O="Kano" | P="Katsina" | Q="Kebbi" | R="Sokoto" | S="Zamfara" | V="Niger" | W="Niger - Cohorts 32 & 36" | X="Taraba" | Y="Yobe"
[14] F="Cost-effectiveness estimate (2024-26 or 2025-27)" [note]
    J  =FILTER($F$22:$F$49,B22:B49=2025)   <- Google-only formula recovered from the export wrapper, as in J14; the stored result is all the export keeps  (pattern 1 of 13 in this row)  fmt #,##0.0
        values: J=22.8
    K  =FILTER($N$22:$N$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in K14; the stored result is all the export keeps  (pattern 2 of 13 in this row)  fmt #,##0.0
        values: K=11.3
    L  =FILTER($V$22:$V$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in L14; the stored result is all the export keeps  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: L=20.7
    N  =FILTER($AD$22:$AD$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in N14; the stored result is all the export keeps  (pattern 4 of 13 in this row)  fmt #,##0.0
        values: N=10.3
    O  =FILTER($AL$22:$AL$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in O14; the stored result is all the export keeps  (pattern 5 of 13 in this row)  fmt #,##0.0
        values: O=14.1
    P  =FILTER($AT$22:$AT$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in P14; the stored result is all the export keeps  (pattern 6 of 13 in this row)  fmt #,##0.0
        values: P=19.1
    Q  =FILTER($BB$22:$BB$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in Q14; the stored result is all the export keeps  (pattern 7 of 13 in this row)  fmt #,##0.0
        values: Q=34.1
    R  =FILTER($BJ$22:$BJ$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in R14; the stored result is all the export keeps  (pattern 8 of 13 in this row)  fmt #,##0.0
        values: R=45.4
    S  =FILTER($BR$22:$BR$49,$B22:$B49=2025)   <- Google-only formula recovered from the export wrapper, as in S14; the stored result is all the export keeps  (pattern 9 of 13 in this row)  fmt #,##0.0
        values: S=35.2
    V  =FILTER($BZ$22:$BZ$49,$B22:$B49=2026)   <- Google-only formula recovered from the export wrapper, as in V14; the stored result is all the export keeps  (pattern 10 of 13 in this row)  fmt #,##0.0
        values: V=8.8
    W  =FILTER($CH$22:$CH$49,$B22:$B49=2026)   <- Google-only formula recovered from the export wrapper, as in W14; the stored result is all the export keeps  (pattern 11 of 13 in this row)  fmt #,##0.0
        values: W=10.3
    X  =FILTER($CP$22:$CP$49,$B22:$B49=2026)   <- Google-only formula recovered from the export wrapper, as in X14; the stored result is all the export keeps  (pattern 12 of 13 in this row)  fmt #,##0.0
        values: X=8.5
    Y  =FILTER($CX$22:$CX$49,$B22:$B49=2026)   <- Google-only formula recovered from the export wrapper, as in Y14; the stored result is all the export keeps  (pattern 13 of 13 in this row)  fmt #,##0.0
        values: Y=12.5
    M,T:U  EMPTY (no value, no formula)
[15] F="Exit year (based on the first year the program's cost-efffectiveness falls below 8x)"
    J  =INDEX($B$22:$B$49, MATCH(TRUE, F22:F49<8, 0))   <- as written in J15  (pattern 1 of 13 in this row)
        values: J=2040
    K  =INDEX($B$22:$B$49, MATCH(TRUE, N22:N49<8, 0))   <- as written in K15  (pattern 2 of 13 in this row)
        values: K=2031
    L  =INDEX($B$22:$B$49, MATCH(TRUE, V22:V49<8, 0))   <- as written in L15  (pattern 3 of 13 in this row)
        values: L=2040
    N  =INDEX($B$22:$B$49, MATCH(TRUE, AD22:AD49<8, 0))   <- as written in N15  (pattern 4 of 13 in this row)
        values: N=2029
    O  =INDEX($B$22:$B$49, MATCH(TRUE, AL22:AL49<8, 0))   <- as written in O15  (pattern 5 of 13 in this row)
        values: O=2033
    P  =INDEX($B$22:$B$49, MATCH(TRUE, AT22:AT49<8, 0))   <- as written in P15  (pattern 6 of 13 in this row)
        values: P=2037
    Q  =INDEX($B$22:$B$49, MATCH(TRUE, BB22:BB49<8, 0))   <- as written in Q15  (pattern 7 of 13 in this row)
        values: Q=2045
    R  =INDEX($B$22:$B$49, MATCH(TRUE, BJ22:BJ49<8, 0))   <- as written in R15  (pattern 8 of 13 in this row)
        values: R=2048
    S  =INDEX($B$22:$B$49, MATCH(TRUE, BR22:BR49<8, 0))   <- as written in S15  (pattern 9 of 13 in this row)
        values: S=2047
    V  =INDEX($B$24:$B$49, MATCH(TRUE, BZ24:BZ49<8, 0))   <- as written in V15  (pattern 10 of 13 in this row)
        values: V=2028
    W  =INDEX($B$24:$B$49, MATCH(TRUE, CH24:CH49<8, 0))   <- as written in W15  (pattern 11 of 13 in this row)
        values: W=2030
    X  =INDEX($B$24:$B$49, MATCH(TRUE, CP24:CP49<8, 0))   <- as written in X15  (pattern 12 of 13 in this row)
        values: X=2027
    Y  =INDEX($B$24:$B$49, MATCH(TRUE, CX24:CX49<8, 0))   <- as written in Y15  (pattern 13 of 13 in this row)
        values: Y=2033
    M,T:U  EMPTY (no value, no formula)
[16] F="Number of children enrolled over the implementation period"
    J  =(J15-$B$23)*J6/J5   <- as written in J16  (pattern 1 of 3 in this row)  fmt #,##0
        values: J=878513.1611
    K:L,N:S  =(K15-$B$23)*$J$6/$J5   <- as written in K16  (pattern 2 of 3 in this row)  fmt #,##0
        values: K=384349.508, L=878513.1611, N=274535.3629, O=494163.6531, P=713791.9434, Q=1153048.524, R=1317769.742, S=1262862.669
    V:Y  =(V15-$B$24)*$J$6/$J5   <- as written in V16  (pattern 3 of 3 in this row)  fmt #,##0
        values: V=164721.2177, W=274535.3629, X=109814.1451, Y=439256.5806
    M,T:U  EMPTY (no value, no formula)
[17] F="Number of children counterfactually vaccinated over the implementation period"
    J  =SUMIFS(J$23:J49,$B23:$B49,">=2024",$B23:$B49,"<"&J15)   <- as written in J17  (pattern 1 of 13 in this row)  fmt #,##0
        values: J=113881.1019
    K  =SUMIFS(R$23:R49,$B23:$B49,">=2024",$B23:$B49,"<"&K15)   <- as written in K17  (pattern 2 of 13 in this row)  fmt #,##0
        values: K=42958.92028
    L  =SUMIFS(Z$23:Z49,$B23:$B49,">=2024",$B23:$B49,"<"&L15)   <- as written in L17  (pattern 3 of 13 in this row)  fmt #,##0
        values: L=89485.86383
    N  =SUMIFS(AH$23:AH49,$B23:$B49,">=2024",$B23:$B49,"<"&N15)   <- as written in N17  (pattern 4 of 13 in this row)  fmt #,##0
        values: N=42963.91061
    O  =SUMIFS(AP$23:AP49,$B23:$B49,">=2024",$B23:$B49,"<"&O15)   <- as written in O17  (pattern 5 of 13 in this row)  fmt #,##0
        values: O=68987.81345
    P  =SUMIFS(AX$23:AX49,$B23:$B49,">=2024",$B23:$B49,"<"&P15)   <- as written in P17  (pattern 6 of 13 in this row)  fmt #,##0
        values: P=104546.3534
    Q  =SUMIFS(BF$23:BF49,$B23:$B49,">=2024",$B23:$B49,"<"&Q15)   <- as written in Q17  (pattern 7 of 13 in this row)  fmt #,##0
        values: Q=201754.4872
    R  =SUMIFS(BN$23:BN49,$B23:$B49,">=2024",$B23:$B49,"<"&R15)   <- as written in R17  (pattern 8 of 13 in this row)  fmt #,##0
        values: R=230549.1673
    S  =SUMIFS(BV$23:BV49,$B23:$B49,">=2024",$B23:$B49,"<"&S15)   <- as written in S17  (pattern 9 of 13 in this row)  fmt #,##0
        values: S=152546.529
    V  =SUMIFS(CD$23:CD49,$B23:$B49,">=2025",$B23:$B49,"<"&V15)   <- as written in V17  (pattern 10 of 13 in this row)  fmt #,##0
        values: V=26073.68814
    W  =SUMIFS(CL$24:CL49,$B24:$B49,">=2025",$B24:$B49,"<"&W15)   <- as written in W17  (pattern 11 of 13 in this row)  fmt #,##0
        values: W=48297.63675
    X  =SUMIFS(CT$24:CT49,$B24:$B49,">=2025",$B24:$B49,"<"&X15)   <- as written in X17  (pattern 12 of 13 in this row)  fmt #,##0
        values: X=10597.14213
    Y  =SUMIFS(DB$24:DB49,$B24:$B49,">=2025",$B24:$B49,"<"&Y15)   <- as written in Y17  (pattern 13 of 13 in this row)  fmt #,##0
        values: Y=54761.45772
    M,T:U  EMPTY (no value, no formula)
[18] F="Estimated cost-effectiveness over the full implementation period"
    J  =SUMIFS(L$23:L49,$B23:$B49,">=2024",$B23:$B49,"<"&J$15)/((J15-$B$23)*$J$6)/$J$9   <- as written in J18  (pattern 1 of 13 in this row)  fmt #,##0.0
        values: J=14.9484929
    K  =SUMIFS(T$23:T49,$B23:$B49,">=2024",$B23:$B49,"<"&K$15)/((K15-$B$23)*$J$6)/$J$9   <- as written in K18  (pattern 2 of 13 in this row)  fmt #,##0.0
        values: K=9.960475951
    L  =SUMIFS(AB$23:AB49,$B23:$B49,">=2024",$B23:$B49,"<"&L$15)/((L15-$B$23)*$J$6)/$J$9   <- as written in L18  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: L=13.82803236
    N  =SUMIFS(AJ$23:AJ49,$B23:$B49,">=2024",$B23:$B49,"<"&N$15)/((N15-$B$23)*$J$6)/$J$9   <- as written in N18  (pattern 4 of 13 in this row)  fmt #,##0.0
        values: N=9.586350168
    O  =SUMIFS(AR$23:AR49,$B23:$B49,">=2024",$B23:$B49,"<"&O$15)/((O15-$B$23)*$J$6)/$J$9   <- as written in O18  (pattern 5 of 13 in this row)  fmt #,##0.0
        values: O=11.52606296
    P  =SUMIFS(AZ$23:AZ49,$B23:$B49,">=2024",$B23:$B49,"<"&P$15)/((P15-$B$23)*$J$6)/$J$9   <- as written in P18  (pattern 6 of 13 in this row)  fmt #,##0.0
        values: P=13.59386237
    Q  =SUMIFS(BH$23:BH49,$B23:$B49,">=2024",$B23:$B49,"<"&Q$15)/((Q15-$B$23)*$J$6)/$J$9   <- as written in Q18  (pattern 7 of 13 in this row)  fmt #,##0.0
        values: Q=18.37031182
    R  =SUMIFS(BP$23:BP49,$B23:$B49,">=2024",$B23:$B49,"<"&R$15)/((R15-$B$23)*$J$6)/$J$9   <- as written in R18  (pattern 8 of 13 in this row)  fmt #,##0.0
        values: R=22.21676433
    S  =SUMIFS(BX$23:BX49,$B23:$B49,">=2024",$B23:$B49,"<"&S$15)/((S15-$B$23)*$J$6)/$J$9   <- as written in S18  (pattern 9 of 13 in this row)  fmt #,##0.0
        values: S=18.84844712
    V  =SUMIFS(CF$24:CF49,$B24:$B49,">=2025",$B24:$B49,"<"&V$15)/((V15-$B$24)*$J$6)/$J$9   <- as written in V18  (pattern 10 of 13 in this row)  fmt #,##0.0
        values: V=8.850570744
    W  =SUMIFS(CN$24:CN49,$B24:$B49,">=2025",$B24:$B49,"<"&W$15)/((W15-$B$24)*$J$6)/$J$9   <- as written in W18  (pattern 11 of 13 in this row)  fmt #,##0.0
        values: W=9.592737908
    X  =SUMIFS(CV$24:CV49,$B24:$B49,">=2024",$B24:$B49,"<"&X$15)/((X15-$B$24)*$J$6)/$J$9   <- as written in X18  (pattern 12 of 13 in this row)  fmt #,##0.0
        values: X=8.734863015
    Y  =SUMIFS(DD$24:DD49,$B24:$B49,">=2025",$B24:$B49,"<"&Y$15)/((Y15-$B$24)*$J$6)/$J$9   <- as written in Y18  (pattern 13 of 13 in this row)  fmt #,##0.0
        values: Y=10.56000494
    M,T:U  EMPTY (no value, no formula)
[20] B="Detailed calculations for each state"
[21] F="Bauchi" | N="Gombe" | V="Jigawa" | AD="Kaduna - cohort 17" | AL="Kano" | AT="Katsina" | BB="Kebbi" | BJ="Sokoto" | BR="Zamfara" | BZ="Niger" | CH="Niger - cohorts 32 & 36" | CP="Taraba" | CX="Yobe"
[22] B="Grant Year" | C="Cost per child during the grant year" [note] | D="Number of children New Incentives enrolls with grant" | F="Estimated cost-effectiveness (xcash)" | G="Counterfactual baseline vaccination coverage (%)" [note] | H="Increase in vaccination rates as a result of New Incentives' program (ppt)" | I="Children in target population (#)" | J="Children counterfactually vaccinated by New Incentives (#)" | K="Total value per child counterfactually vaccinated (UoV)" [note] | L="Total value of hypothetical donation (UoV)" | N="Estimated cost-effectiveness (xcash)" | O="Counterfactual baseline vaccination coverage (%)" [note] | P="Increase in vaccination rates as a result of New Incentives' program (ppt)" | Q="Children in target population (#)" | R="Children counterfactually vaccinated by New Incentives (#)" | S="Total value per child counterfactually vaccinated (UoV)" [note] | T="Total value of hypothetical donation (UoV)" | V="Estimated cost-effectiveness (xcash)" | W="Counterfactual baseline vaccination coverage (%)" [note] | X="Increase in vaccination rates as a result of New Incentives' program (ppt)" | Y="Children in target population (#)" | Z="Children counterfactually vaccinated by New Incentives (#)" | AA="Total value per child counterfactually vaccinated (UoV)" [note] | AB="Total value of hypothetical donation (UoV)" | AD="Estimated cost-effectiveness (xcash)" | AE="Counterfactual baseline vaccination coverage (%)" [note] | AF="Increase in vaccination rates as a result of New Incentives' program (ppt)" | AG="Children in target population (#)" | AH="Children counterfactually vaccinated by New Incentives (#)" | AI="Total value per child counterfactually vaccinated (UoV)" [note] | AJ="Total value of hypothetical donation (UoV)" | AL="Estimated cost-effectiveness (xcash)" | AM="Counterfactual baseline vaccination coverage (%)" [note] | AN="Increase in vaccination rates as a result of New Incentives' program (ppt)" | AO="Children in target population (#)" | AP="Children counterfactually vaccinated by New Incentives (#)" | AQ="Total value per child counterfactually vaccinated (UoV)" [note] | AR="Total value of hypothetical donation (UoV)" | AT="Estimated cost-effectiveness (xcash)" | AU="Counterfactual baseline vaccination coverage (%)" [note] | AV="Increase in vaccination rates as a result of New Incentives' program (ppt)" | AW="Children in target population (#)" | AX="Children counterfactually vaccinated by New Incentives (#)" | AY="Total value per child counterfactually vaccinated (UoV)" [note] | AZ="Total value of hypothetical donation (UoV)" | BB="Estimated cost-effectiveness (xcash)" | BC="Counterfactual baseline vaccination coverage (%)" [note] | BD="Increase in vaccination rates as a result of New Incentives' program (ppt)" | BE="Children in target population (#)" | BF="Children counterfactually vaccinated by New Incentives (#)" | BG="Total value per child counterfactually vaccinated (UoV)" [note] | BH="Total value of hypothetical donation (UoV)" | BJ="Estimated cost-effectiveness (xcash)" | BK="Counterfactual baseline vaccination coverage (%)" [note] | BL="Increase in vaccination rates as a result of New Incentives' program (ppt)" | BM="Children in target population (#)" | BN="Children counterfactually vaccinated by New Incentives (#)" | BO="Total value per child counterfactually vaccinated (UoV)" [note] | BP="Total value of hypothetical donation (UoV)" | BR="Estimated cost-effectiveness (xcash)" | BS="Counterfactual baseline vaccination coverage (%)" [note] | BT="Increase in vaccination rates as a result of New Incentives' program (ppt)" | BU="Children in target population (#)" | BV="Children counterfactually vaccinated by New Incentives (#)" | BW="Total value per child counterfactually vaccinated (UoV)" [note] | BX="Total value of hypothetical donation (UoV)" | BZ="Estimated cost-effectiveness (xcash)" | CA="Counterfactual baseline vaccination coverage (%)" [note] | CB="Increase in vaccination rates as a result of New Incentives' program (ppt)" | CC="Children in target population (#)" | CD="Children counterfactually vaccinated by New Incentives (#)" | CE="Total value per child counterfactually vaccinated (UoV)" [note] | CF="Total value of hypothetical donation (UoV)" | CH="Estimated cost-effectiveness (xcash)" | CI="Counterfactual baseline vaccination coverage (%)" [note] | CJ="Increase in vaccination rates as a result of New Incentives' program (ppt)" | CK="Children in target population (#)" | CL="Children counterfactually vaccinated by New Incentives (#)" | CM="Total value per child counterfactually vaccinated (UoV)" [note] | CN="Total value of hypothetical donation (UoV)" | CP="Estimated cost-effectiveness (xcash)" | CQ="Counterfactual baseline vaccination coverage (%)" [note] | CR="Increase in vaccination rates as a result of New Incentives' program (ppt)" | CS="Children in target population (#)" | CT="Children counterfactually vaccinated by New Incentives (#)" | CU="Total value per child counterfactually vaccinated (UoV)" [note] | CV="Total value of hypothetical donation (UoV)" | CX="Estimated cost-effectiveness" | CY="Counterfactual baseline vaccination coverage (%)" [note] | CZ="Increase in vaccination rates as a result of New Incentives' program (ppt)" | DA="Children in target population" | DB="Number of children counterfactually vaccinated by New Incentives (#)" | DC="Total value per child counterfactually vaccinated (UoV)" [note] | DD="Total value of hypothetical donation (UoV)"
[23]
    B  entered values: B=2024
    C  =$J$5   <- as written in C23  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C23   <- as written in D23  (pattern 2 of 10 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR  =ROUND(L23/$J$6/$J$9,1)   <- as written in F23  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: F=24.6, N=12.1, V=22.2, AD=11, AL=15.2, AT=20.6, BB=37.4, BJ=49.9, BR=38.1
    G,O,W,AE,AM,AU,BC,BK,BS  =1-(1-G24)/(1-0.05)   <- as written in G23  (pattern 4 of 10 in this row)  fmt 0%
        values: G=0.5270617137, O=0.652729305, W=0.6069831226, AE=0.5727328496, AM=0.5691488726, AU=0.5133855316, BC=0.357656819, BK=0.3241473637, BS=0.4874258172
    H,P,X,AF,AN,AV,BD,BL,BT  =(1-G23)*$J$7   <- as written in H23  (pattern 5 of 10 in this row)  fmt 0%
        values: H=0.1387585632, P=0.1018880984, X=0.1153098804, AF=0.1253587997, AN=0.1264103269, AV=0.1427711108, BD=0.1884614112, BL=0.198292977, BT=0.150387607
    I  =D23/(G23+H23)   <- as written in I23  (pattern 6 of 10 in this row)  fmt #,##0
        values: I=82465.30554
    J,R,Z,AH,AP,AX,BF,BN,BV  =I23*H23   <- as written in J23  (pattern 7 of 10 in this row)  fmt #,##0
        values: J=11442.76731, R=7413.527954, Z=8765.595047, AH=9859.858254, AP=9978.763847, AX=11947.06147, BF=18948.02958, BN=20840.05776, BV=12946.33028
    K,S,AA,AI,AQ,AY,BG,BO,BW  =K24   <- as written in K23  (pattern 8 of 10 in this row)  fmt 0.0
        values: K=7.225147611, S=5.492245868, AA=8.508551922, AI=3.758949372, AQ=5.108594294, AY=5.785200956, BG=6.620241068, BO=8.035853643, BW=9.876125211
    L,T,AB,AJ,AR,AZ,BH,BP,BX  =J23*K23   <- as written in L23  (pattern 9 of 10 in this row)  fmt #,##0
        values: L=82675.68288, T=40716.91827, AB=74582.52058, AJ=37062.70799, AR=50977.45605, AZ=69116.15142, BH=125440.5236, BP=167467.6541, BX=127859.5789
    Q,Y,AG,AO,AW,BE,BM,BU  =$D23/(O23+P23)   <- as written in Q23  (pattern 10 of 10 in this row)  fmt #,##0
        values: Q=72761.47134, Y=76017.72736, AG=78653.10039, AO=78939.46714, AW=83679.82434, BE=100540.633, BM=105097.3064, BU=86086.41726
    E,M,U,AC,AK,AS,BA,BI,BQ  EMPTY (no value, no formula)
[24]
    B  entered values: B=2025
    C  =C23   <- as written in C24  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C24   <- as written in D24  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L24/$J$6/$J$9,1)   <- as written in F24  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=22.8, N=11.3, V=20.7, AD=10.3, AL=14.1, AT=19.1, BB=34.1, BJ=45.4, BR=35.2, BZ=9.5, CH=11.1, CP=9, CX=13.4
    G,O,W,AE,AM,AU,BC,BK,BS  =INDEX('Main CEA'!$24:$24,,MATCH(F21,'Main CEA'!$3:$3,0))   <- as written in G24  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.5507086281, O=0.6700928397, W=0.6266339665, AE=0.5940962071, AM=0.590691429, AU=0.537716255, BC=0.3897739781, BK=0.3579399955, BS=0.5130545264
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G24)*$J$7   <- as written in H24  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.131820635, P=0.09679369351, X=0.1095443863, AF=0.1190908597, AN=0.1200898106, AV=0.1356325552, BD=0.1790383407, BL=0.1883783282, BT=0.1428682266, CB=0.1204470929, CJ=0.136256546, CR=0.08029806196, CZ=0.1134778388
    I  =D24/(G24+H24)   <- as written in I24  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=80446.47394
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I24*H24   <- as written in J24  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=10604.50528, R=6930.175618, Z=8170.250521, AH=9168.604955, AP=9276.806388, AX=11059.92383, BF=17282.45124, BN=18932.73955, BV=11959.4511, CD=9315.683504, CL=11135.65883, CT=5465.975457, DB=8573.952505
    K,S,AA,AI,AQ,AY,BG,BO,BW  =INDEX('Main CEA'!$238:$238,,MATCH(F$21,'Main CEA'!$3:$3,0))/INDEX('Main CEA'!$36:$36,,MATCH(F$21,'Main CEA'!$3:$3,0))   <- as written in K24  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=7.225147611, S=5.492245868, AA=8.508551922, AI=3.758949372, AQ=5.108594294, AY=5.785200956, BG=6.620241068, BO=8.035853643, BW=9.876125211
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J24*K24   <- as written in L24  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=76619.11597, T=38062.2284, AB=69517.00078, AJ=34464.32184, AR=47391.44018, AZ=63983.88191, BH=114413.9935, BP=152140.7241, BX=118113.0365, CF=31822.37485, CN=37259.91443, CV=30226.84428, DD=44850.34555
    Q,Y,AG,AO,AW,BE,BM,BU  =$D24/(O24+P24)   <- as written in Q24  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=71597.38787, Y=74583.92706, AG=76988.31783, AO=77248.90517, AW=81543.28297, BE=96529.33096, BM=100503.8092, BU=83709.66295
    CA,CI,CQ,CY  =1-(1-CA25)/(1-0.05)   <- as written in CA24  (pattern 11 of 13 in this row)  fmt 0%
        values: CA=0.5894736842, CI=0.5355894737, CQ=0.7263157895, CY=0.6132273684
    CC,CK,CS,DA  =$D23/(CA24+CB24)   <- as written in CC24  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=77342.53502, CK=81725.67964, CS=68071.07574, DA=75556.1843
    CE,CM,CU,DC  =CE25   <- as written in CE24  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.416, CM=3.346, CU=5.53, DC=5.231
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[25]
    B  entered values: B=2026
    C,K,S,AA,AI,AQ,AY,BG,BO,BW  =C24   <- as written in C25  (pattern 1 of 10 in this row)  fmt "$"#,##0.00
        values: C=18.21258998, K=7.225147611, S=5.492245868, AA=8.508551922, AI=3.758949372, AQ=5.108594294, AY=5.785200956, BG=6.620241068, BO=8.035853643, BW=9.876125211
    D  =$J$6/C25   <- as written in D25  (pattern 2 of 10 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L25/$J$6/$J$9,1)   <- as written in F25  (pattern 3 of 10 in this row)  fmt #,##0.0
        values: F=21.2, N=10.6, V=19.3, AD=9.6, AL=13.2, AT=17.7, BB=31.2, BJ=41.4, BR=32.6, BZ=8.8, CH=10.3, CP=8.5, CX=12.5
    G,O,W,AE,AM,AU,BC,BK,BS  =1-(1-G24)*(0.95)   <- as written in G25  (pattern 4 of 10 in this row)  fmt 0%
        values: G=0.5731731966, O=0.6865881978, W=0.6453022681, AE=0.6143913967, AM=0.6111568575, AU=0.5608304423, BC=0.4202852792, BK=0.3900429957, BS=0.5374018
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G25)*$J$7   <- as written in H25  (pattern 5 of 10 in this row)  fmt 0%
        values: H=0.1252296032, P=0.09195400884, X=0.104067167, AF=0.1131363167, AN=0.11408532, AV=0.1288509275, BD=0.1700864236, BL=0.1789594117, BT=0.1357248153, CB=0.1144247383, CJ=0.1294437187, CR=0.07628315886, CZ=0.1078039469
    I  =D25/(G25+H25)   <- as written in I25  (pattern 6 of 10 in this row)  fmt #,##0
        values: I=78618.05906
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I25*H25   <- as written in J25  (pattern 7 of 10 in this row)  fmt #,##0
        values: J=9845.308344, R=6485.101763, Z=7625.108823, AH=8538.484289, AP=8637.240277, AX=10258.10981, BF=15818.75886, BN=17269.06122, BV=11071.10031, CD=8672.712398, CL=10326.67963, CT=5131.166672, DB=7994.920864
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J25*K25   <- as written in L25  (pattern 8 of 10 in this row)  fmt #,##0
        values: L=71133.80607, T=35617.77336, AB=64878.63434, AJ=32095.73015, AR=44124.1564, AZ=59345.22668, BH=104723.9971, BP=138771.6485, BX=109339.5729, CF=29625.98555, CN=34553.07003, CV=28375.35169, DD=41821.43104
    Q,Y,AG,AO,AW,BE,BM,BU  =$D25/(O25+P25)   <- as written in Q25  (pattern 9 of 10 in this row)  fmt #,##0
        values: Q=70525.49252, Y=73271.03294, AG=75470.76428, AO=75708.60365, AW=79612.23107, BE=93004.24175, BM=96497.08305, BU=81570.1999
    CA,CI,CQ,CY  entered values: CA=0.61, CI=0.55881, CQ=0.74, CY=0.632566  fmt 0%
    CC,CK,CS,DA  =$D24/(CA25+CB25)   <- as written in CC25  (pattern 10 of 10 in this row)  fmt #,##0
        values: CC=75794.03307, CK=79777.37146, CS=67264.7377, DA=74161.6712
    CE,CM,CU,DC  entered values: CE=3.416, CM=3.346, CU=5.53, DC=5.231  fmt 0.0
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[26]
    B  entered values: B=2027
    C,CE,CM,CU,DC  =C25   <- as written in C26  (pattern 1 of 11 in this row)  fmt "$"#,##0.00
        values: C=18.21258998, CE=3.416, CM=3.346, CU=5.53, DC=5.231
    D  =$J$6/C26   <- as written in D26  (pattern 2 of 11 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L26/$J$6/$J$9,1)   <- as written in F26  (pattern 3 of 11 in this row)  fmt #,##0.0
        values: F=19.5, N=9.8, V=17.9, AD=8.8, AL=12.1, AT=16.3, BB=28.4, BJ=37.5, BR=29.9, BZ=8.2, CH=9.6, CP=7.9, CX=11.6
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G25)*(0.95)   <- as written in G26  (pattern 4 of 11 in this row)  fmt 0%
        values: G=0.5945145368, O=0.7022587879, W=0.6630371547, AE=0.6336718269, AM=0.6305990146, AU=0.5827889202, BC=0.4492710152, BK=0.4205408459, BS=0.56053171, CA=0.6295, CI=0.5808695, CQ=0.753, CY=0.6509377
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G26)*$J$7   <- as written in H26  (pattern 5 of 11 in this row)  fmt 0%
        values: H=0.1189681231, P=0.0873563084, X=0.09886380867, AF=0.1074795009, AN=0.108381054, AV=0.1224083811, BD=0.1615821024, BL=0.1700114412, BT=0.1289385745, CB=0.1087035014, CJ=0.1229715327, CR=0.07246900092, CZ=0.1024137495
    I  =D26/(G26+H26)   <- as written in I26  (pattern 6 of 11 in this row)  fmt #,##0
        values: I=76956.42187
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I26*H26   <- as written in J26  (pattern 7 of 11 in this row)  fmt #,##0
        values: J=9155.361069, R=6074.452208, Z=7124.708562, AH=7962.455888, AP=8052.837487, AX=9530.78784, BF=14523.95014, BN=15806.95011, BV=10268.2303, CD=8085.292236, CL=9593.085027, CT=4820.363561, DB=7464.297284
    K,S,AA,AI,AQ,AY,BG,BO,BW  =K$23*(1/((1+$J$8)^($B26-$B$24)))   <- as written in K26  (pattern 8 of 11 in this row)  fmt 0.0
        values: K=7.153434431, S=5.437732599, AA=8.424100317, AI=3.721639931, AQ=5.057888957, AY=5.727779962, BG=6.554531886, BO=7.956093802, BW=9.778099761
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J26*K26   <- as written in L26  (pattern 9 of 11 in this row)  fmt #,##0
        values: L=65492.2751, T=33031.24679, AB=60019.25965, AJ=29633.39378, AR=40730.3578, AZ=54590.25561, BH=95197.69432, BP=125761.5778, BX=100403.7803, CF=27619.35828, CN=32098.4625, CV=26656.61049, DD=39045.73909
    Q,Y,AG,AO,AW,BE,BM,BU  =$D26/(O26+P26)   <- as written in Q26  (pattern 10 of 11 in this row)  fmt #,##0
        values: Q=69536.50308, Y=72065.89204, AG=74083.48405, AO=74301.15493, AW=77860.58239, BE=89885.88416, BM=92975.80209, BU=79636.6048
    CC,CK,CS,DA  =$D25/(CA26+CB26)   <- as written in CC26  (pattern 11 of 11 in this row)  fmt #,##0
        values: CC=74379.31745, CK=78010.61606, CS=66516.21382, DA=72883.74185
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[27]
    B  entered values: B=2028
    C  =C26   <- as written in C27  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C27   <- as written in D27  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L27/$J$6/$J$9,1)   <- as written in F27  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=18.1, N=9.2, V=16.7, AD=8.2, AL=11.3, AT=15.1, BB=26, BJ=34.3, BR=27.7, BZ=7.6, CH=8.8, CP=7.4, CX=10.8
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G26)*(0.95)   <- as written in G27  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.61478881, O=0.7171458485, W=0.679885297, AE=0.6519882356, AM=0.6490690639, AU=0.6036494741, BC=0.4768074644, BK=0.4495138036, BS=0.5825051245, CA=0.648025, CI=0.601826025, CQ=0.76535, CY=0.668390815
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G27)*$J$7   <- as written in H27  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.1130197169, P=0.08298849298, X=0.09392061824, AF=0.1021055258, AN=0.1029620013, AV=0.116287962, BD=0.1535029973, BL=0.1615108691, BT=0.1224916458, CB=0.1032683263, CJ=0.1168229561, CR=0.06884555087, CZ=0.09729306207
    I  =D27/(G27+H27)   <- as written in I27  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=75441.64508
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I27*H27   <- as written in J27  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=8526.393371, R=5694.862688, Z=6664.340631, AH=7434.507223, AP=7517.43158, AX=8868.870056, BF=13371.82345, BN=14513.47123, BV=9539.983682, CD=7547.200658, CL=8925.646174, CT=4531.440684, DB=6976.870455
    K  =$K$23*(1/((1+$J$8)^(B27-$B$24)))   <- as written in K27  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=7.117845205
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J27*K27   <- as written in L27  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=60689.54817, T=30813.07511, AB=55861.76519, AJ=27530.90443, AR=37833.16834, AZ=50546.20516, BH=87209.99321, BP=114896.0582, BX=92818.81807, CF=25525.34586, CN=29568.78503, CV=24810.14528, DD=36133.76832
    Q,Y,AG,AO,AW,BE,BM,BU  =$D27/(O27+P27)   <- as written in Q27  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=68622.31719, Y=70957.16315, AG=72811.99684, AO=73011.70804, AW=76266.45013, BE=87111.15538, BM=89860.64724, BU=77882.72923
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B27-$B$24)))   <- as written in S27  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.410679203, AA=8.38218937, AI=3.70312431, AQ=5.032725331, AY=5.699283544, BG=6.521922275, BO=7.916511246, BW=9.729452498
    CC,CK,CS,DA  =$D26/(CA27+CB27)   <- as written in CC27  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=73083.40251, CK=76403.18711, CS=65820.3853, DA=71709.84556
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B26-$B$24)))   <- as written in CE27  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.382094503, CM=3.312789287, CU=5.475112002, DC=5.179079726
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[28]
    B  entered values: B=2029
    C  =C27   <- as written in C28  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C28   <- as written in D28  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L28/$J$6/$J$9,1)   <- as written in F28  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=16.8, N=8.6, V=15.5, AD=7.6, AL=10.5, AT=14, BB=23.9, BJ=31.4, BR=25.6, BZ=7.1, CH=8.2, CP=6.9, CX=10
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G27)*(0.95)   <- as written in G28  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.6340493695, O=0.7312885561, W=0.6958910321, AE=0.6693888238, AM=0.6666156107, AU=0.6234670004, BC=0.5029670912, BK=0.4770381135, BS=0.6033798683, CA=0.66562375, CI=0.6217347238, CQ=0.7770825, CY=0.6849712743
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G28)*$J$7   <- as written in H28  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.1073687311, P=0.07883906833, X=0.08922458733, AF=0.09700024952, AN=0.09781390126, AV=0.1104735639, BD=0.1458278475, BL=0.1534353256, BT=0.1163670635, CB=0.09810490999, CJ=0.1109818083, CR=0.06540327333, CZ=0.09242840897
    I  =D28/(G28+H28)   <- as written in I28  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=74056.82776
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I28*H28   <- as written in J28  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=7951.387625, R=5343.383333, Z=6239.922847, AH=6949.472436, AP=7025.729503, AX=8264.67467, BF=12341.31114, BN=13362.4734, BV=8877.251876, CD=7053.098429, CL=8316.567098, CT=4262.507912, DB=6528.139216
    K  =$K$23*(1/((1+$J$8)^(B28-$B$24)))   <- as written in K28  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=7.08243304
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J28*K28   <- as written in L28  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=56315.17042, T=28767.4956, AB=52043.99498, AJ=25606.72668, AR=35182.65357, AZ=46868.38243, BH=80088.62886, BP=105257.8815, BX=85941.09497, CF=23735.56759, CN=27413.96457, CV=23221.60023, DD=33641.54573
    Q,Y,AG,AO,AW,BE,BM,BU  =$D28/(O28+P28)   <- as written in Q28  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=67775.83052, Y=69935.01493, AG=71643.86143, AO=71827.51544, AW=74811.33383, BE=84629.31706, BM=87088.63715, BU=76286.63652
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B28-$B$24)))   <- as written in S28  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.383760401, AA=8.340486935, AI=3.684700806, AQ=5.007686896, AY=5.670928899, BG=6.4894749, BO=7.877125618, BW=9.681047262
    CC,CK,CS,DA  =$D27/(CA28+CB28)   <- as written in CC28  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=71893.4295, CK=74936.30916, CS=65172.70001, DA=70629.14194
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B27-$B$24)))   <- as written in CE28  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.365268162, CM=3.296307749, CU=5.447872639, DC=5.15331316
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[29]
    B  entered values: B=2030
    C  =C28   <- as written in C29  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C29   <- as written in D29  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L29/$J$6/$J$9,1)   <- as written in F29  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=15.6, N=8, V=14.5, AD=7.1, AL=9.8, AT=13, BB=22, BJ=28.8, BR=23.8, BZ=6.6, CH=7.6, CP=6.5, CX=9.3
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G28)*(0.95)   <- as written in G29  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.652346901, O=0.7447241283, W=0.7110964805, AE=0.6859193826, AM=0.6832848302, AU=0.6422936504, BC=0.5278187367, BK=0.5031862078, BS=0.6232108749, CA=0.6823425625, CI=0.6406479876, CQ=0.788228375, CY=0.7007227105
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G29)*$J$7   <- as written in H29  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.1020002945, P=0.07489711491, X=0.08476335796, AF=0.09215023705, AN=0.0929232062, AV=0.1049498857, BD=0.1385364551, BL=0.1457635594, BT=0.1105487103, CB=0.09319966449, CJ=0.1054327179, CR=0.06213310966, CZ=0.08780698852
    I  =D29/(G29+H29)   <- as written in I29  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=72787.53457
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I29*H29   <- as written in J29  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=7424.349964, R=5017.416713, Z=5847.898866, AH=6502.888206, AP=6573.162074, AX=7711.663886, BF=11415.28015, BN=12332.92735, BV=8272.336312, CD=6598.377965, CL=7759.216731, CT=4011.878739, DB=6114.195441
    K  =$K$23*(1/((1+$J$8)^(B29-$B$24)))   <- as written in K29  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=7.047197054
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J29*K29   <- as written in L29  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=52320.8572, T=26878.17852, AB=48531.66576, AJ=23841.98747, AR=32752.57471, AZ=43514.72398, BH=73710.6209, BP=96664.6945, BX=79686.44657, CF=22094.8371, CN=25449.51864, CV=21747.46708, DD=31351.6058
    Q,Y,AG,AO,AW,BE,BM,BU  =$D29/(O29+P29)   <- as written in Q29  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=66990.78755, Y=68990.88246, AG=70568.32857, AO=70737.57292, AW=73479.48816, BE=82399.10674, BM=84609.12593, BU=74829.78577
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B29-$B$24)))   <- as written in S29  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.356975523, AA=8.298991975, AI=3.666368961, AQ=4.982773031, AY=5.642715323, BG=6.457188955, BO=7.837935938, BW=9.632882848
    CC,CK,CS,DA  =$D28/(CA29+CB29)   <- as written in CC29  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=70798.3017, CK=73594.01224, CS=64569.09627, DA=69632.21885
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B28-$B$24)))   <- as written in CE29  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.348525534, CM=3.279908208, CU=5.420768795, DC=5.127674786
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[30]
    B  entered values: B=2031
    C  =C29   <- as written in C30  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C30   <- as written in D30  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L30/$J$6/$J$9,1)   <- as written in F30  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=14.5, N=7.5, V=13.5, AD=6.6, AL=9.1, AT=12.1, BB=20.3, BJ=26.5, BR=22.1, BZ=6.1, CH=7.1, CP=6.1, CX=8.7
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G29)*(0.95)   <- as written in G30  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.669729556, O=0.7574879218, W=0.7255416565, AE=0.7016234135, AM=0.6991205887, AU=0.6601789679, BC=0.5514277998, BK=0.5280268974, BS=0.6420503311, CA=0.6982254344, CI=0.6586155882, CQ=0.7988169563, CY=0.715686575
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G30)*$J$7   <- as written in H30  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.09690027981, P=0.07115225917, X=0.08052519006, AF=0.08754272519, AN=0.08827704589, AV=0.09970239144, BD=0.1316096323, BL=0.1384753814, BT=0.1050212748, CB=0.08853968126, CJ=0.100161082, CR=0.05902645418, CZ=0.08341663909
    I  =D30/(G30+H30)   <- as written in I30  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=71621.36146
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I30*H30   <- as written in J30  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=6940.129965, R=4714.666688, Z=5485.156068, AH=6090.878118, AP=6155.764194, AX=7204.238366, BF=10579.6539, BN=11407.72966, BV=7718.68548, CD=6179.042014, CL=7247.918938, CT=3778.043596, DB=5731.629376
    K  =$K$23*(1/((1+$J$8)^(B30-$B$24)))   <- as written in K30  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=7.012136373
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J30*K30   <- as written in L30  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=48665.13776, T=25130.70054, AB=45294.79223, AJ=22220.30495, AR=30520.17494, AZ=40449.22012, BH=67974.94957, BP=88968.21323, BX=73983.27659, CF=20587.74125, CN=23654.23763, CV=20378.01078, DD=29243.71287
    Q,Y,AG,AO,AW,BE,BM,BU  =$D30/(O30+P30)   <- as written in Q30  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=66261.65835, Y=68117.26943, AG=69576.06248, AO=69732.33111, AW=72257.42795, BE=80386.62303, BM=82380.92249, BU=73496.39865
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B30-$B$24)))   <- as written in S30  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.330323904, AA=8.257703458, AI=3.648128319, AQ=4.957983116, AY=5.614642112, BG=6.425063637, BO=7.798941232, BW=9.584958057
    CC,CK,CS,DA  =$D29/(CA30+CB30)   <- as written in CC30  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=69788.39234, CK=72362.62622, CS=64005.9385, DA=68710.86438
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B29-$B$24)))   <- as written in CE30  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.331866203, CM=3.263590256, CU=5.393799796, DC=5.102163966
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[31]
    B  entered values: B=2032
    C  =C30   <- as written in C31  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C31   <- as written in D31  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L31/$J$6/$J$9,1)   <- as written in F31  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=13.5, N=7, V=12.6, AD=6.2, AL=8.5, AT=11.2, BB=18.7, BJ=24.5, BR=20.5, BZ=5.7, CH=6.6, CP=5.7, CX=8.1
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G30)*(0.95)   <- as written in G31  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.6862430782, O=0.7696135257, W=0.7392645737, AE=0.7165422428, AM=0.7141645592, AU=0.6771700195, BC=0.5738564098, BK=0.5516255525, BS=0.6599478146, CA=0.7133141627, CI=0.6756848088, CQ=0.8088761084, CY=0.7299022463
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G31)*$J$7   <- as written in H31  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.09205526581, P=0.06759464621, X=0.07649893056, AF=0.08316558893, AN=0.0838631936, AV=0.09471727187, BD=0.1250291507, BL=0.1315516123, BT=0.09977021107, CB=0.0841126972, CJ=0.09515302789, CR=0.05607513147, CZ=0.07924580714
    I  =D31/(G31+H31)   <- as written in I31  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=70547.59013
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I31*H31   <- as written in J31  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=6494.277162, R=4433.095936, Z=5148.958381, AH=5710.059156, AP=5770.078096, AX=6737.574486, BF=9822.759317, BN=10572.82693, BV=7210.688749, CD=5791.605728, CL=6777.786402, CT=3559.647262, DB=5377.452575
    K  =$K$23*(1/((1+$J$8)^(B31-$B$24)))   <- as written in K31  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.977250122
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J31*K31   <- as written in L31  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=45312.19612, T=23512.27586, AB=42307.03624, AJ=20727.39156, AR=28465.62167, AZ=37640.86512, BH=62797.86438, BP=82046.62275, BX=68770.29773, CF=19200.85113, CN=22009.86832, CV=19104.50217, DD=27300.14404
    Q,Y,AG,AO,AW,BE,BM,BU  =$D31/(O31+P31)   <- as written in Q31  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=65583.53634, Y=67307.58643, AG=68658.91566, AO=68803.46251, AW=71133.53618, BE=78563.75302, BM=80370.18126, BU=72272.96275
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B31-$B$24)))   <- as written in S31  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.303804879, AA=8.216620356, AI=3.629978427, AQ=4.933316533, AY=5.586708569, BG=6.393098146, BO=7.76014053, BW=9.537271699
    CC,CK,CS,DA  =$D30/(CA31+CB31)   <- as written in CC31  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=68855.30866, CK=71230.38071, CS=63479.96284, DA=67857.88131
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B30-$B$24)))   <- as written in CE31  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.315289754, CM=3.247353489, CU=5.366964971, DC=5.076780066
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[32]
    B  entered values: B=2033
    C  =C31   <- as written in C32  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C32   <- as written in D32  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L32/$J$6/$J$9,1)   <- as written in F32  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=12.6, N=6.6, V=11.8, AD=5.8, AL=7.9, AT=10.5, BB=17.3, BJ=22.6, BR=19.1, BZ=5.3, CH=6.1, CP=5.3, CX=7.6
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G31)*(0.95)   <- as written in G32  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7019309242, O=0.7811328495, W=0.752301345, AE=0.7307151307, AM=0.7284563313, AU=0.6933115185, BC=0.5951635893, BK=0.5740442749, BS=0.6769504239, CA=0.7276484545, CI=0.6919005683, CQ=0.818432303, CY=0.7434071339
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G32)*$J$7   <- as written in H32  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.08745250252, P=0.0642149139, X=0.07267398403, AF=0.07900730949, AN=0.07967003392, AV=0.08998140828, BD=0.1187776932, BL=0.1249740317, BT=0.09478170052, CB=0.07990706234, CJ=0.0903953765, CR=0.05327137489, CZ=0.07528351678
    I  =D32/(G32+H32)   <- as written in I32  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=69556.91076
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I32*H32   <- as written in J32  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=6082.925914, R=4170.890479, Z=4836.890965, AH=5357.465547, AP=5413.074641, AX=6307.494355, BF=9134.834445, BN=9816.564407, BV=6743.513124, CD=5433.017024, CL=6344.588043, CT=3355.469664, DB=5049.034719
    K  =$K$23*(1/((1+$J$8)^(B32-$B$24)))   <- as written in K32  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.942537435
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J32*K32   <- as written in L32  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=42230.94087, T=22011.53161, AB=39545.17091, AJ=19350.73071, AR=26571.55285, AZ=35062.81867, BH=58109.34642, BP=75798.92469, BX=63994.74315, CF=17922.41361, CN=20500.61703, CV=17919.09269, DD=25505.31225
    Q,Y,AG,AO,AW,BE,BM,BU  =$D32/(O32+P32)   <- as written in Q32  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=64952.05281, Y=66556.01766, AG=67809.74547, AO=67943.67185, AW=70097.75104, BE=76906.98649, BM=78548.83349, BU=71147.83853
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B32-$B$24)))   <- as written in S32  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.27741779, AA=8.175741648, AI=3.611918833, AQ=4.90877267, AY=5.558913999, BG=6.361291688, BO=7.721532865, BW=9.489822586
    CC,CK,CS,DA  =$D31/(CA32+CB32)   <- as written in CC32  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=67991.70017, CK=70187.08576, CS=62988.23093, DA=67066.93489
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B31-$B$24)))   <- as written in CE32  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.298795775, CM=3.231197501, CU=5.340263653, DC=5.051522454
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[33]
    B  entered values: B=2034
    C  =C32   <- as written in C33  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C33   <- as written in D33  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L33/$J$6/$J$9,1)   <- as written in F33  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=11.7, N=6.1, V=11, AD=5.4, AL=7.4, AT=9.7, BB=16.1, BJ=20.9, BR=17.8, BZ=5, CH=5.7, CP=5, CX=7.1
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G32)*(0.95)   <- as written in G33  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.716834378, O=0.792076207, W=0.7646862778, AE=0.7441793741, AM=0.7420335147, AU=0.7086459426, BC=0.6154054099, BK=0.5953420612, BS=0.6931029027, CA=0.7412660318, CI=0.7073055399, CQ=0.8275106879, CY=0.7562367772
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G33)*$J$7   <- as written in H33  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.0830798774, P=0.0610041682, X=0.06904028483, AF=0.07505694401, AN=0.07568653222, AV=0.08548233786, BD=0.1128388085, BL=0.1187253301, BT=0.0900426155, CB=0.07591170922, CJ=0.08587560767, CR=0.05060780615, CZ=0.07151934094
    I  =D33/(G33+H33)   <- as written in I33  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=68641.19773
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I33*H33   <- as written in J33  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=5702.702291, R=3926.429898, Z=4546.814387, AH=5030.486296, AP=5082.088831, AX=5910.361139, BF=8507.652366, BN=9129.194802, BV=6312.972888, CD=5100.591362, CL=5944.642327, CT=3164.409478, DB=4744.051487
    K  =$K$23*(1/((1+$J$8)^(B33-$B$24)))   <- as written in K33  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.907997448
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J33*K33   <- as written in L33  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=39394.25287, T=20618.3194, AB=36988.63656, AJ=18079.31164, AR=24822.70523, AZ=32691.73063, BH=53850.40625, BP=70140.67433, BX=59610.93801, CF=16742.09874, CN=19112.74968, CV=16814.70738, DD=23845.45533
    Q,Y,AG,AO,AW,BE,BM,BU  =$D33/(O33+P33)   <- as written in Q33  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=64363.30523, Y=65857.41061, AG=67022.26373, AO=67146.54089, AW=69141.31372, BE=75396.5101, BM=76893.40424, BU=70110.94528
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B33-$B$24)))   <- as written in S33  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.25116198, AA=8.135066316, AI=3.593949088, AQ=4.884350915, AY=5.531257711, BG=6.329643471, BO=7.683117279, BW=9.442609538
    CC,CK,CS,DA  =$D32/(CA33+CB33)   <- as written in CC33  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=67191.10154, CK=69223.87495, CS=62528.09039, DA=66332.42735
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B32-$B$24)))   <- as written in CE33  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.282383856, CM=3.215121892, CU=5.313695177, DC=5.026390501
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[34]
    B  entered values: B=2035
    C  =C33   <- as written in C34  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C34   <- as written in D34  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L34/$J$6/$J$9,1)   <- as written in F34  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=11, N=5.8, V=10.3, AD=5, AL=6.9, AT=9.1, BB=14.9, BJ=19.4, BR=16.6, BZ=4.7, CH=5.3, CP=4.7, CX=6.7
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G33)*(0.95)   <- as written in G34  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7309926591, O=0.8024723966, W=0.7764519639, AE=0.7569704054, AM=0.754931839, AU=0.7232136455, BC=0.6346351394, BK=0.6155749581, BS=0.7084477575, CA=0.7542027302, CI=0.7219402629, CQ=0.8361351535, CY=0.7684249384
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G34)*$J$7   <- as written in H34  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.07892588353, P=0.05795395979, X=0.06558827059, AF=0.07130409681, AN=0.07190220561, AV=0.08120822097, BD=0.1071968681, BL=0.1127890636, BT=0.08554048472, CB=0.07211612376, CJ=0.08158182729, CR=0.04807741584, CZ=0.06794337389
    I  =D34/(G34+H34)   <- as written in I34  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=67793.32696
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I34*H34   <- as written in J34  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=5350.648227, R=3698.262207, Z=4276.826434, AH=4726.813644, AP=4774.76665, AX=5542.994128, BF=7934.230602, BN=8502.503029, BV=5915.424628, CD=4791.957998, CL=5574.730759, CT=2985.470069, DB=4460.441299
    K  =$K$23*(1/((1+$J$8)^(B34-$B$24)))   <- as written in K34  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.873629301
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J34*K34   <- as written in L34  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=36778.37244, T=19323.55612, AB=34619.17081, AJ=16903.41053, AR=23205.60782, AZ=30507.19305, BH=49970.99595, BP=65000.72432, BX=55579.14927, CF=15650.79161, CN=17834.26757, CV=15784.95314, DD=22308.37789
    Q,Y,AG,AO,AW,BE,BM,BU  =$D34/(O34+P34)   <- as written in Q34  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=63813.79668, Y=65207.18408, AG=66290.91252, AO=66406.40033, AW=68256.56395, BE=74015.50758, BM=75384.10868, BU=69153.50839
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B34-$B$24)))   <- as written in S34  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.225036796, AA=8.09459335, AI=3.576068744, AQ=4.860050662, AY=5.503739016, BG=6.298152707, BO=7.644892815, BW=9.395631381
    CC,CK,CS,DA  =$D33/(CA34+CB34)   <- as written in CC34  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=66447.80318, CK=68332.99699, CS=62097.14098, DA=65649.39365
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B33-$B$24)))   <- as written in CE34  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.266053588, CM=3.199126261, CU=5.287258883, DC=5.001383583
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[35]
    B  entered values: B=2036
    C  =C34   <- as written in C35  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C35   <- as written in D35  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L35/$J$6/$J$9,1)   <- as written in F35  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=10.2, N=5.4, V=9.7, AD=4.7, AL=6.5, AT=8.5, BB=13.8, BJ=18, BR=15.5, BZ=4.4, CH=5, CP=4.4, CX=6.2
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G34)*(0.95)   <- as written in G35  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7444430262, O=0.8123487768, W=0.7876293657, AE=0.7691218851, AM=0.767185247, AU=0.7370529632, BC=0.6529033824, BK=0.6347962102, BS=0.7230253697, CA=0.7664925937, CI=0.7358432498, CQ=0.8443283958, CY=0.7800036915
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G35)*$J$7   <- as written in H35  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.07497958935, P=0.0550562618, X=0.06230885706, AF=0.06773889197, AN=0.06830709533, AV=0.07714780992, BD=0.1018370247, BL=0.1071496104, BT=0.08126346048, CB=0.06851031758, CJ=0.07750273593, CR=0.04567354505, CZ=0.0645462052
    I  =D35/(G35+H35)   <- as written in I35  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=67007.02608
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I35*H35   <- as written in J35  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=5024.159299, R=3485.082548, Z=4025.230122, AH=4444.400262, AP=4489.020964, AX=5202.599332, BF=7408.60414, BN=7929.516243, BV=5547.68207, CD=4505.015406, CL=5232.027232, CT=2817.747398, DB=4196.369199
    K  =$K$23*(1/((1+$J$8)^(B35-$B$24)))   <- as written in K35  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.83943214
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J35*K35   <- as written in L35  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=34362.39659, T=18119.08911, AB=32420.49849, AJ=15814.40882, AR=21708.32767, AZ=28491.29246, BH=46428.37833, BP=60318.70821, BX=51864.65249, CF=14640.41963, CN=16654.6425, CV=14824.03976, DD=20883.23584
    Q,Y,AG,AO,AW,BE,BM,BU  =$D35/(O35+P35)   <- as written in Q35  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=63300.38463, Y=64601.25113, AG=65610.76116, AO=65718.2236, AW=67436.77282, BE=72749.61305, BM=74004.15373, BU=68267.85417
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B35-$B$24)))   <- as written in S35  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.199041588, AA=8.054321741, AI=3.558277357, AQ=4.835871305, AY=5.47635723, BG=6.266818614, BO=7.606858522, BW=9.348886947
    CC,CK,CS,DA  =$D34/(CA35+CB35)   <- as written in CC35  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=65756.74387, CK=67507.64562, CS=61693.20543, DA=65013.41459
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B34-$B$24)))   <- as written in CE35  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.249804565, CM=3.18321021, CU=5.260954112, DC=4.976501078
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[36]
    B  entered values: B=2037
    C  =C35   <- as written in C36  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C36   <- as written in D36  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L36/$J$6/$J$9,1)   <- as written in F36  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=9.6, N=5.1, V=9.1, AD=4.4, AL=6.1, AT=7.9, BB=12.9, BJ=16.7, BR=14.4, BZ=4.1, CH=4.6, CP=4.2, CX=5.8
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G35)*(0.95)   <- as written in G36  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7572208749, O=0.821731338, W=0.7982478974, AE=0.7806657909, AM=0.7788259847, AU=0.750200315, BC=0.6702582133, BK=0.6530563997, BS=0.7368741012, CA=0.778167964, CI=0.7490510873, CQ=0.852111976, CY=0.7910035069
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G36)*$J$7   <- as written in H36  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.07123060988, P=0.05230344871, X=0.05919341421, AF=0.06435194737, AN=0.06489174056, AV=0.07329041943, BD=0.09674517345, BL=0.1017921299, BT=0.07720028746, CB=0.0650848017, CJ=0.07362759913, CR=0.0433898678, CZ=0.06131889494
    I  =D36/(G36+H36)   <- as written in I36  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=66276.75076
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I36*H36   <- as written in J36  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=4720.933378, R=3285.715052, Z=3790.506762, AH=4181.423519, AP=4222.994731, AX=4886.712394, BF=6925.64642, BN=7404.277342, BV=5206.946497, CD=4237.894111, CL=4914.039947, CT=2660.419559, DB=3950.196554
    K  =$K$23*(1/((1+$J$8)^(B36-$B$24)))   <- as written in K36  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.805405115
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J36*K36   <- as written in L36  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=32127.86415, T=16997.58129, AB=30378.07067, AJ=14804.64142, AR=20320.25775, AZ=26628.24154, BH=43185.8407, BP=56043.07482, BX=48436.96929, CF=13703.80859, CN=15564.59913, CV=13926.71166, DD=19560.35563
    Q,Y,AG,AO,AW,BE,BM,BU  =$D36/(O36+P36)   <- as written in Q36  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=62820.23714, Y=64035.95421, AG=64977.4201, AO=65077.53829, AW=66676.00529, BE=71586.47996, BM=72739.19259, BU=67447.24234
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B36-$B$24)))   <- as written in S36  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.17317571, AA=8.014250488, AI=3.540574485, AQ=4.811812244, AY=5.449111671, BG=6.235640412, BO=7.569013455, BW=9.302375071
    CC,CK,CS,DA  =$D35/(CA36+CB36)   <- as written in CC36  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=65113.42127, CK=66741.81971, CS=61314.30432, DA=64420.54374
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B35-$B$24)))   <- as written in CE36  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.233636384, CM=3.167373343, CU=5.234780211, DC=4.951742366
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[37]
    B  entered values: B=2038
    C  =C36   <- as written in C37  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C37   <- as written in D37  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L37/$J$6/$J$9,1)   <- as written in F37  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=9, N=4.8, V=8.5, AD=4.1, AL=5.7, AT=7.4, BB=12, BJ=15.5, BR=13.5, BZ=3.8, CH=4.3, CP=3.9, CX=5.5
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G36)*(0.95)   <- as written in G37  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7693598311, O=0.8306447711, W=0.8083355025, AE=0.7916325013, AM=0.7898846854, AU=0.7626902993, BC=0.6867453026, BK=0.6704035797, BS=0.7500303961, CA=0.7892595658, CI=0.7615985329, CQ=0.8595063772, CY=0.8014533315
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G37)*$J$7   <- as written in H37  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.06766907939, P=0.04968827628, X=0.0562337435, AF=0.06113435, AN=0.06164715353, AV=0.06962589845, BD=0.09190791478, BL=0.09670252342, BT=0.07334027309, CB=0.06183056161, CJ=0.06994621917, CR=0.04122037441, CZ=0.05825295019
    I  =D37/(G37+H37)   <- as written in I37  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=65597.58197
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I37*H37   <- as written in J37  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=4438.927982, R=3099.097324, Z=3571.29316, AH=3936.255481, AP=3975.030149, AX=4593.15134, BF=6480.926854, BN=6921.666311, BV=4890.74951, CD=3988.925525, CL=4618.56337, CT=2512.737725, DB=3720.455499
    K  =$K$23*(1/((1+$J$8)^(B37-$B$24)))   <- as written in K37  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.771547378
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J37*K37   <- as written in L37  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=30058.41114, T=15952.41294, AB=28478.84374, AJ=13867.26937, AR=19031.93905, AZ=24904.07421, BH=40211.67104, BP=52129.53775, BX=45269.24012, CF=12834.5619, CN=14555.93482, CV=13088.18878, DD=18331.08171
    Q,Y,AG,AO,AW,BE,BM,BU  =$D37/(O37+P37)   <- as written in Q37  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=62370.79562, Y=63508.01029, AG=64386.96871, AO=64480.35183, AW=65969.00639, BE=70515.43787, BM=71576.89444, BU=66685.7281
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B37-$B$24)))   <- as written in S37  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.147438517, AA=7.974378595, AI=3.522959686, AQ=4.78787288, AY=5.422001663, BG=6.204617325, BO=7.531356672, BW=9.256094598
    CC,CK,CS,DA  =$D36/(CA37+CB37)   <- as written in CC37  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=64513.81681, CK=66030.20755, CS=60958.63421, DA=63867.24598
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B36-$B$24)))   <- as written in CE37  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.21754864, CM=3.151615267, CU=5.208736528, DC=4.927106832
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[38]
    B  entered values: B=2039
    C  =C37   <- as written in C38  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C38   <- as written in D38  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L38/$J$6/$J$9,1)   <- as written in F38  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=8.4, N=4.5, V=8, AD=3.9, AL=5.3, AT=6.9, BB=11.2, BJ=14.5, BR=12.6, BZ=3.6, CH=4.1, CP=3.7, CX=5.1
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G37)*(0.95)   <- as written in G38  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7808918396, O=0.8391125325, W=0.8179187274, AE=0.8020508763, AM=0.8003904512, AU=0.7745557843, BC=0.7024080375, BK=0.6868834007, BS=0.7625288763, CA=0.7997965875, CI=0.7735186063, CQ=0.8665310583, CY=0.811380665
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G38)*$J$7   <- as written in H38  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.06428562542, P=0.04720386246, X=0.05342205632, AF=0.0580776325, AN=0.05856479586, AV=0.06614460353, BD=0.08731251904, BL=0.09186739725, BT=0.06967325943, CB=0.05873903353, CJ=0.06644890821, CR=0.03915935569, CZ=0.05534030268
    I  =D38/(G38+H38)   <- as written in I38  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=64965.14028
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I38*H38   <- as written in J38  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=4176.324673, R=2924.267131, Z=3366.362252, AH=3707.43761, AP=3743.642649, AX=4319.977246, BF=6070.596466, BN=6477.258015, BV=4596.905665, CD=3756.615681, CL=4343.638251, CT=2374.018264, DB=3505.827283
    K  =$K$23*(1/((1+$J$8)^(B38-$B$24)))   <- as written in K38  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.737858087
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J38*K38   <- as written in L38  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=28139.48297, T=14977.59728, AB=26711.09163, AJ=12996.17238, AR=17834.91056, AZ=23306.39185, BH=37478.33632, BP=48539.84116, BX=42337.70517, CF=12026.95888, CN=13621.36978, CV=12304.11508, DD=17187.64732
    Q,Y,AG,AO,AW,BE,BM,BU  =$D38/(O38+P38)   <- as written in Q38  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=61949.74264, Y=63014.46414, AG=63835.8943, AO=63923.08885, AW=65311.10651, BE=69527.21708, BM=70506.602, BU=65978.04814
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B38-$B$24)))   <- as written in S38  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.121829371, AA=7.93470507, AI=3.505432524, AQ=4.764052616, AY=5.39502653, BG=6.173748582, BO=7.493887235, BW=9.210044376
    CC,CK,CS,DA  =$D37/(CA38+CB38)   <- as written in CC38  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=63954.3325, CK=65368.09058, CS=60624.54865, DA=63350.34529
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B37-$B$24)))   <- as written in CE38  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.201540936, CM=3.135935589, CU=5.182822416, DC=4.902593862
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[39]
    B  entered values: B=2040
    C  =C38   <- as written in C39  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C39   <- as written in D39  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L39/$J$6/$J$9,1)   <- as written in F39  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=7.9, N=4.2, V=7.5, AD=3.6, AL=5, AT=6.5, BB=10.4, BJ=13.5, BR=11.8, BZ=3.4, CH=3.8, CP=3.4, CX=4.8
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G38)*(0.95)   <- as written in G39  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.7918472476, O=0.8471569059, W=0.827022791, AE=0.8119483325, AM=0.8103709286, AU=0.7858279951, BC=0.7172876356, BK=0.7025392307, BS=0.7744024325, CA=0.8098067581, CI=0.784842676, CQ=0.8732045054, CY=0.8208116317
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G39)*$J$7   <- as written in H39  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.06107134415, P=0.04484366934, X=0.0507509535, AF=0.05517375088, AN=0.05563655606, AV=0.06283737336, BD=0.08294689309, BL=0.08727402738, BT=0.06618959646, CB=0.05580208185, CJ=0.0631264628, CR=0.0372013879, CZ=0.05257328755
    I  =D39/(G39+H39)   <- as written in I39  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=64375.5138
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I39*H39   <- as written in J39  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=3931.499158, R=2760.350918, Z=3174.606559, AH=3493.659315, AP=3527.498867, AX=4065.461308, BF=5691.295383, BN=6067.208047, BV=4323.473042, CD=3539.622999, CL=4087.518184, CT=2243.635855, DB=3305.123836
    K  =$K$23*(1/((1+$J$8)^(B39-$B$24)))   <- as written in K39  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.704336405
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J39*K39   <- as written in L39  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=26358.09293, T=14067.70787, AB=25064.24554, AJ=12185.8577, AR=16721.5823, AZ=21824.15086, BH=34961.81771, BP=45240.76909, BX=39621.27221, CF=11275.86858, CN=12754.42163, CV=11570.51364, DD=16123.06451
    Q,Y,AG,AO,AW,BE,BM,BU  =$D39/(O39+P39)   <- as written in Q39  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=61554.9744, Y=62552.64858, AG=63321.04052, AO=63402.53813, AW=64698.14206, BE=68613.72585, BM=69519.05657, BU=65319.52562
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B39-$B$24)))   <- as written in S39  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.096347632, AA=7.895228925, AI=3.487992561, AQ=4.740350862, AY=5.368185602, BG=6.143033415, BO=7.456604214, BW=9.16422326
    CC,CK,CS,DA  =$D38/(CA39+CB39)   <- as written in CC39  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=63431.73733, CK=64751.26282, CS=60310.54167, DA=62866.98036
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B38-$B$24)))   <- as written in CE39  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.185612871, CM=3.120333919, CU=5.15703723, DC=4.878202848
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[40]
    B  entered values: B=2041
    C  =C39   <- as written in C40  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C40   <- as written in D40  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L40/$J$6/$J$9,1)   <- as written in F40  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=7.4, N=3.9, V=7, AD=3.4, AL=4.7, AT=6.1, BB=9.7, BJ=12.6, BR=11.1, BZ=3.2, CH=3.6, CP=3.2, CX=4.5
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G39)*(0.95)   <- as written in G40  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8022548852, O=0.8547990606, W=0.8356716515, AE=0.8213509158, AM=0.8198523822, AU=0.7965365953, BC=0.7314232538, BK=0.7174122691, BS=0.7856823109, CA=0.8193164202, CI=0.7956005422, CQ=0.8795442802, CY=0.8297710501
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G40)*$J$7   <- as written in H40  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.05801777694, P=0.04260148587, X=0.04821340583, AF=0.05241506333, AN=0.05285472826, AV=0.05969550469, BD=0.07879954843, BL=0.08291032602, BT=0.06288011664, CB=0.05301197776, CJ=0.05997013966, CR=0.03534131851, CZ=0.04994462317
    I  =D40/(G40+H40)   <- as written in I40  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=63825.19751
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I40*H40   <- as written in J40  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=3702.996072, R=2606.55388, Z=2995.024015, AH=3293.739691, AP=3325.397909, AX=3828.057145, BF=5340.07746, BN=5688.160393, BV=4068.720244, CD=3336.739371, CL=3848.641475, CT=2121.017472, DB=3117.272014
    K  =$K$23*(1/((1+$J$8)^(B40-$B$24)))   <- as written in K40  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.670981498
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J40*K40   <- as written in L40  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=24702.61828, T=13217.81562, AB=23528.75645, AJ=11431.38263, AR=15685.12721, AZ=20447.48383, BH=32641.06894, BP=42203.34404, BX=37101.15493, CF=10576.67651, CN=11949.30004, CV=10883.74733, DD=15131.03007
    Q,Y,AG,AO,AW,BE,BM,BU  =$D40/(O40+P40)   <- as written in Q40  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=61184.57671, Y=62120.15026, AG=62839.56332, AO=62915.80751, AW=64126.38882, BE=67767.86881, BM=68606.17569, BU=64705.99073
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B40-$B$24)))   <- as written in S40  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.070992669, AA=7.85594918, AI=3.470639364, AQ=4.716767027, AY=5.341478211, BG=6.11247106, BO=7.419506681, BW=9.11863011
    CC,CK,CS,DA  =$D39/(CA40+CB40)   <- as written in CC40  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=62943.12176, CK=64175.96318, CS=60015.23322, DA=62414.5667
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B39-$B$24)))   <- as written in CE40  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.169764051, CM=3.10480987, CU=5.131380328, DC=4.853933182
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[41]
    B  entered values: B=2042
    C  =C40   <- as written in C41  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C41   <- as written in D41  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L41/$J$6/$J$9,1)   <- as written in F41  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=6.9, N=3.7, V=6.6, AD=3.2, AL=4.4, AT=5.7, BB=9.1, BJ=11.7, BR=10.4, BZ=3, CH=3.3, CP=3.1, CX=4.2
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G40)*(0.95)   <- as written in G41  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8121421409, O=0.8620591076, W=0.8438880689, AE=0.83028337, AM=0.8288597631, AU=0.8067097656, BC=0.7448520911, BK=0.7315416557, BS=0.7963981953, CA=0.8283505992, CI=0.8058205151, CQ=0.8855670662, CY=0.8382824976
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G41)*$J$7   <- as written in H41  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.05511688809, P=0.04047141158, X=0.04580273554, AF=0.04979431017, AN=0.05021199185, AV=0.05671072945, BD=0.07485957101, BL=0.07876480971, BT=0.05973611081, CB=0.05036137887, CJ=0.05697163268, CR=0.03357425258, CZ=0.04744739201
    I  =D41/(G41+H41)   <- as written in I41  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=63311.04172
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I41*H41   <- as written in J41  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=3489.507602, R=2462.151346, Z=2826.705763, AH=3106.611909, AP=3136.255334, AX=3606.377374, BF=5014.348445, BN=5337.172178, BV=3831.098634, CD=3146.874008, CL=3625.60737, CT=2005.637094, DB=2941.300081
    K  =$K$23*(1/((1+$J$8)^(B41-$B$24)))   <- as written in K41  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.637792535
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J41*K41   <- as written in L41  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=23162.62751, T=12423.43425, AB=22095.97693, AJ=10728.28814, AR=14719.3888, AZ=19167.54842, BH=30497.57189, BP=39402.17376, BX=34760.56852, CF=9925.221994, CN=11200.81746, CV=10240.48431, DD=14205.84484
    Q,Y,AG,AO,AW,BE,BM,BU  =$D41/(O41+P41)   <- as written in Q41  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=60836.8043, Y=61714.78034, AG=62388.8934, AO=62460.28525, AW=63592.50549, BE=66983.39807, BM=67760.87186, BU=64133.71381
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B41-$B$24)))   <- as written in S41  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.04576385, AA=7.816864855, AI=3.453372502, AQ=4.693300524, AY=5.314903693, BG=6.082060756, BO=7.382593712, BW=9.073263791
    CC,CK,CS,DA  =$D40/(CA41+CB41)   <- as written in CC41  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=62485.85878, CK=63638.81813, CS=59737.35643, DA=61990.76402
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B40-$B$24)))   <- as written in CE41  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.153994081, CM=3.089363054, CU=5.105851073, DC=4.829784261
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[42]
    B  entered values: B=2043
    C  =C41   <- as written in C42  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C42   <- as written in D42  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L42/$J$6/$J$9,1)   <- as written in F42  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=6.5, N=3.5, V=6.2, AD=3, AL=4.1, AT=5.4, BB=8.5, BJ=11, BR=9.7, BZ=2.8, CH=3.1, CP=2.9, CX=4
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G41)*(0.95)   <- as written in G42  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8215350339, O=0.8689561522, W=0.8516936655, AE=0.8387692015, AM=0.8374167749, AU=0.8163742773, BC=0.7576094866, BK=0.7449645729, BS=0.8065782856, CA=0.8369330693, CI=0.8155294893, CQ=0.8912887128, CY=0.8463683727
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G42)*$J$7   <- as written in H42  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.05236104369, P=0.038447841, X=0.04351259876, AF=0.04730459466, AN=0.04770139226, AV=0.05387519298, BD=0.07111659246, BL=0.07482656923, BT=0.05674930527, CB=0.04784330993, CJ=0.05412305105, CR=0.03189553995, CZ=0.04507502241
    I  =D42/(G42+H42)   <- as written in I42  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=62830.20828
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I42*H42   <- as written in J42  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=3289.855281, R=2326.481272, Z=2668.825625, AH=2931.309811, AP=2959.089423, AX=3399.173722, BF=4711.814919, BN=5011.651939, BV=3609.218859, CD=2969.039581, CL=3417.15588, CT=1897.011048, DB=2776.326057
    K  =$K$23*(1/((1+$J$8)^(B42-$B$24)))   <- as written in K42  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.604768692
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J42*K42   <- as written in L42  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=21728.73316, T=11680.47273, AB=20758.05894, AJ=10072.54198, AR=13818.80193, AZ=17976.39897, BH=28514.96976, BP=36814.91551, BX=32584.47243, CF=9317.744541, CN=10504.31356, CV=9637.667557, DD=13342.34417
    Q,Y,AG,AO,AW,BE,BM,BU  =$D42/(O42+P42)   <- as written in Q42  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=60510.06275, Y=61334.5491, AG=61966.70391, AO=62033.60704, AW=63093.48577, BE=66254.79028, BM=66976.90393, BU=63599.34879
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B42-$B$24)))   <- as written in S42  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=5.020660547, AA=7.77797498, AI=3.436191544, AQ=4.669950771, AY=5.288461386, BG=6.051801748, BO=7.34586439, BW=9.028123175
    CC,CK,CS,DA  =$D41/(CA42+CB42)   <- as written in CC42  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=62057.57055, CK=63136.79317, CS=59475.74648, DA=61593.44819
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B41-$B$24)))   <- as written in CE42  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.138302568, CM=3.073993089, CU=5.080448829, DC=4.805755484
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[43]
    B  entered values: B=2044
    C  =C42   <- as written in C43  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C43   <- as written in D43  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L43/$J$6/$J$9,1)   <- as written in F43  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=6.1, N=3.3, V=5.8, AD=2.8, AL=3.9, AT=5, BB=8, BJ=10.3, BR=9.1, BZ=2.6, CH=2.9, CP=2.7, CX=3.7
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G42)*(0.95)   <- as written in G43  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8304582822, O=0.8755083446, W=0.8591089822, AE=0.8468307415, AM=0.8455459362, AU=0.8255555634, BC=0.7697290123, BK=0.7577163443, BS=0.8162493713, CA=0.8450864158, CI=0.8247530148, CQ=0.8967242772, CY=0.8540499541
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G43)*$J$7   <- as written in H43  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.04974299151, P=0.03652544895, X=0.04133696882, AF=0.04493936493, AN=0.04531632264, AV=0.05118143333, BD=0.06756076284, BL=0.07108524077, BT=0.05391184, CB=0.04545114443, CJ=0.05141689849, CR=0.03030076296, CZ=0.04282127129
    I  =D43/(G43+H43)   <- as written in I43  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=62380.13306
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I43*H43   <- as written in J43  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=3102.974429, R=2198.937682, Z=2520.630966, AH=2766.956364, AP=2793.009347, AX=3205.32005, BF=4430.441907, BN=4709.30865, BV=3401.830917, CD=2802.340291, CL=3222.15056, CT=1794.693906, DB=2621.547647
    K  =$K$23*(1/((1+$J$8)^(B43-$B$24)))   <- as written in K43  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.571909146
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J43*K43   <- as written in L43  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=20392.46603, T=10985.1937, AB=19507.86526, AJ=9460.489613, AR=12978.32453, AZ=16866.87693, BH=26678.76227, BP=34421.83355, BX=30559.35178, CF=8750.837544, CN=9855.5906, CV=9072.488114, DD=12535.83779
    Q,Y,AG,AO,AW,BE,BM,BU  =$D43/(O43+P43)   <- as written in Q43  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=60202.89266, Y=60977.64392, AG=61570.88265, AO=61633.62745, AW=62626.61753, BE=65577.1445, BM=66248.7543, BU=63099.88524
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B43-$B$24)))   <- as written in S43  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.995682136, AA=7.739278587, AI=3.419096064, AQ=4.646717185, AY=5.262150633, BG=6.021693281, BO=7.309317801, BW=8.983207139
    CC,CK,CS,DA  =$D42/(CA43+CB43)   <- as written in CC43  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=61656.09967, CK=62667.15135, CS=59229.33059, DA=61220.687
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B42-$B$24)))   <- as written in CE43  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.122689122, CM=3.058699591, CU=5.055172964, DC=4.781846252
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[44]
    B  entered values: B=2045
    C  =C43   <- as written in C44  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C44   <- as written in D44  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L44/$J$6/$J$9,1)   <- as written in F44  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=5.7, N=3.1, V=5.5, AD=2.6, AL=3.6, AT=4.7, BB=7.4, BJ=9.6, BR=8.5, BZ=2.5, CH=2.8, CP=2.5, CX=3.5
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G43)*(0.95)   <- as written in G44  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8389353681, O=0.8817329273, W=0.8661535331, AE=0.8544892044, AM=0.8532686394, AU=0.8342777853, BC=0.7812425616, BK=0.769830527, BS=0.8254369027, CA=0.852832095, CI=0.8335153641, CQ=0.9018880633, CY=0.8613474564
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G44)*$J$7   <- as written in H44  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.04725584193, P=0.0346991765, X=0.03927012038, AF=0.04269239668, AN=0.04305050651, AV=0.04862236166, BD=0.0641827247, BL=0.06753097873, BT=0.051216248, CB=0.04317858721, CJ=0.04884605357, CR=0.02878572481, CZ=0.04068020773
    I  =D44/(G44+H44)   <- as written in I44  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=61958.49378
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I44*H44   <- as written in J44  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=2927.900788, R=2078.964928, Z=2381.434748, AH=2612.753672, AP=2637.204947, AX=3023.797821, BF=4168.417458, BN=4428.109394, BV=3207.807151, CD=2645.961559, CL=3039.563782, CT=1698.274843, DB=2476.233498
    K  =$K$23*(1/((1+$J$8)^(B44-$B$24)))   <- as written in K44  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.539213081
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J44*K44   <- as written in L44  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=19146.16713, T=10334.17707, AB=18338.89249, AJ=8888.811737, AR=12193.37865, AZ=15832.51703, BH=24976.05114, BP=32205.43166, BX=28673.03095, CF=8221.408336, CN=9250.858207, CV=8542.361263, DD=11782.05758
    Q,Y,AG,AO,AW,BE,BM,BU  =$D44/(O44+P44)   <- as written in Q44  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=59913.95581, Y=60642.41017, AG=61199.508, AO=61258.39532, AW=62189.44777, BE=64946.0969, BM=65571.52698, BU=62632.60735
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B44-$B$24)))   <- as written in S44  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.970827996, AA=7.700774714, AI=3.402085635, AQ=4.623599189, AY=5.235970779, BG=5.991734608, BO=7.272953036, BW=8.938514566
    CC,CK,CS,DA  =$D43/(CA44+CB44)   <- as written in CC44  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=61279.48434, CK=62227.41778, CS=58997.11937, DA=60870.71911
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B43-$B$24)))   <- as written in CE44  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.107153355, CM=3.04348218, CU=5.03002285, DC=4.758055972
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[45]
    B  entered values: B=2046
    C  =C44   <- as written in C45  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C45   <- as written in D45  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L45/$J$6/$J$9,1)   <- as written in F45  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=5.4, N=2.9, V=5.1, AD=2.5, AL=3.4, AT=4.4, BB=7, BJ=9, BR=8, BZ=2.3, CH=2.6, CP=2.4, CX=3.3
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G44)*(0.95)   <- as written in G45  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8469885997, O=0.887646281, W=0.8728458564, AE=0.8617647442, AM=0.8606052074, AU=0.842563896, BC=0.7921804336, BK=0.7813390007, BS=0.8341650576, CA=0.8601904903, CI=0.8418395959, CQ=0.9067936602, CY=0.8682800836
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G45)*$J$7   <- as written in H45  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.04489304983, P=0.03296421768, X=0.03730661436, AF=0.04055777685, AN=0.04089798119, AV=0.04619124358, BD=0.06097358846, BL=0.06415442979, BT=0.0486554356, CB=0.04101965785, CJ=0.04640375089, CR=0.02734643857, CZ=0.03864619734
    I  =D45/(G45+H45)   <- as written in I45  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=61563.18229
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I45*H45   <- as written in J45  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=2763.75901, R=1966.05263, Z=2250.608605, AH=2467.974305, AP=2490.937857, AX=2853.683597, BF=3924.122913, BN=4166.244001, BV=3026.127683, CD=2499.161084, CL=2868.464061, CT=1607.374407, DB=2339.715594
    K  =$K$23*(1/((1+$J$8)^(B45-$B$24)))   <- as written in K45  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.506679682
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J45*K45   <- as written in L45  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=17982.8946, T=9724.288016, AB=17245.20381, AJ=8354.487494, AR=11459.79926, AZ=14867.46659, BH=23395.32643, BP=30150.14622, BX=26914.51381, CF=7726.643529, CN=8686.685825, CV=8044.905467, DD=11077.11219
    Q,Y,AG,AO,AW,BE,BM,BU  =$D45/(O45+P45)   <- as written in Q45  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=59642.02304, Y=60327.33452, AG=60850.82805, AO=60906.13241, AW=61779.75252, BE=64357.74919, BM=64940.86245, BU=62195.0589
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B45-$B$24)))   <- as written in S45  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.946097509, AA=7.662462402, AI=3.385159836, AQ=4.600596208, AY=5.209921173, BG=5.961924983, BO=7.23676919, BW=8.894044345
    CC,CK,CS,DA  =$D44/(CA45+CB45)   <- as written in CC45  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=60925.93685, CK=61815.3491, CS=58778.19895, DA=60541.93568
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B44-$B$24)))   <- as written in CE45  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.091694881, CM=3.028340478, CU=5.004997861, DC=4.734384052
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[46]
    B  entered values: B=2047
    C  =C45   <- as written in C46  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C46   <- as written in D46  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L46/$J$6/$J$9,1)   <- as written in F46  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=5, N=2.7, V=4.8, AD=2.3, AL=3.2, AT=4.2, BB=6.5, BJ=8.4, BR=7.5, BZ=2.2, CH=2.4, CP=2.3, CX=3.1
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G45)*(0.95)   <- as written in G46  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8546391697, O=0.8932639669, W=0.8792035636, AE=0.868676507, AM=0.867574947, AU=0.8504357012, BC=0.8025714119, BK=0.7922720507, BS=0.8424568047, CA=0.8671809657, CI=0.8497476161, CQ=0.9114539772, CY=0.8748660794
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G46)*$J$7   <- as written in H46  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.04264839734, P=0.03131600679, X=0.03544128364, AF=0.038529888, AN=0.03885308213, AV=0.0438816814, BD=0.05792490904, BL=0.0609467083, BT=0.04622266382, CB=0.03896867496, CJ=0.04408356335, CR=0.02597911664, CZ=0.03671388747
    I  =D46/(G46+H46)   <- as written in I46  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=61192.28059
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I46*H46   <- as written in J46  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=2609.752697, R=1859.731236, Z=2127.576774, AH=2331.953752, AP=2353.533796, AX=2694.138247, BF=3696.107824, BN=3922.09536, BV=2855.867888, CD=2361.261063, CL=2708.005122, CT=1521.641653, DB=2211.382607
    K  =$K$23*(1/((1+$J$8)^(B46-$B$24)))   <- as written in K46  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.474308142
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J46*K46   <- as written in L46  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=16896.34313, T=9152.648791, AB=16221.37018, AJ=7854.76237, AR=10773.78971, AZ=13966.41582, BH=21926.28615, BP=28242.08842, BX=25273.84641, CF=7263.978847, CN=8159.961715, CV=7577.923601, DD=10417.44731
    Q,Y,AG,AO,AW,BE,BM,BU  =$D46/(O46+P46)   <- as written in Q46  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=59385.9635, Y=60031.03034, AG=60523.24242, AO=60575.2148, AW=61395.51085, BE=63808.60817, BM=64352.86612, BU=61785.01306
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B46-$B$24)))   <- as written in S46  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.921490059, AA=7.624340698, AI=3.368318245, AQ=4.577707669, AY=5.184001167, BG=5.932263665, BO=7.200765363, BW=8.849795368
    CC,CK,CS,DA  =$D45/(CA46+CB46)   <- as written in CC46  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=60593.8248, CK=61428.9072, CS=58571.72414, DA=60232.86444
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B45-$B$24)))   <- as written in CE46  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.076313314, CM=3.013274107, CU=4.980097374, DC=4.710829903
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[47]
    B  entered values: B=2048
    C  =C46   <- as written in C47  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C47   <- as written in D47  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L47/$J$6/$J$9,1)   <- as written in F47  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=4.7, N=2.6, V=4.5, AD=2.2, AL=3, AT=3.9, BB=6.1, BJ=7.9, BR=7.1, BZ=2, CH=2.3, CP=2.1, CX=2.9
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G46)*(0.95)   <- as written in G47  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8619072112, O=0.8986007686, W=0.8852433854, AE=0.8752426816, AM=0.8741961997, AU=0.8579139161, BC=0.8124428413, BK=0.8026584481, BS=0.8503339645, CA=0.8738219175, CI=0.8572602353, CQ=0.9158812783, CY=0.8811227754
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G47)*$J$7   <- as written in H47  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.04051597747, P=0.02975020645, X=0.03366921946, AF=0.0366033936, AN=0.03691042802, AV=0.04168759733, BD=0.05502866359, BL=0.05789937289, BT=0.04391153063, CB=0.03702024121, CJ=0.04187938518, CR=0.02468016081, CZ=0.0348781931
    I  =D47/(G47+H47)   <- as written in I47  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=60844.03998
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I47*H47   <- as written in J47  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=2465.155753, R=1759.568082, Z=2011.810771, AH=2204.083829, AP=2224.375818, AX=2544.3976, BF=3483.068675, BN=3694.21437, BV=2696.187582, CD=2231.641401, CL=2557.416433, CT=1440.751581, DB=2090.674077
    K  =$K$23*(1/((1+$J$8)^(B47-$B$24)))   <- as written in K47  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.442097653
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J47*K47   <- as written in L47  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=15880.77409, T=8616.613755, AB=15262.41865, AJ=7387.120174, AR=10131.88283, AZ=13124.53744, BH=20559.68333, BP=26468.82675, BX=23741.99838, CF=6831.07279, CN=7667.857432, CV=7139.386234, DD=9799.810906
    Q,Y,AG,AO,AW,BE,BM,BU  =$D47/(O47+P47)   <- as written in Q47  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=59144.73518, Y=59752.22484, AG=60215.2864, AO=60264.15669, AW=61034.88239, BE=63295.53451, BM=63804.04806, BU=61400.44638
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B47-$B$24)))   <- as written in S47  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.897005033, AA=7.586408655, AI=3.351560443, AQ=4.554933004, AY=5.158210116, BG=5.902749915, BO=7.16494066, BW=8.805766535
    CC,CK,CS,DA  =$D46/(CA47+CB47)   <- as written in CC47  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=60281.65478, CK=61066.23634, CS=58376.91222, DA=59942.15558
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B46-$B$24)))   <- as written in CE47  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.061008273, CM=2.998282694, CU=4.95532077, DC=4.687392938
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[48]
    B  entered values: B=2049
    C  =C47   <- as written in C48  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C48   <- as written in D48  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L48/$J$6/$J$9,1)   <- as written in F48  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=4.5, N=2.4, V=4.3, AD=2.1, AL=2.8, AT=3.7, BB=5.7, BJ=7.4, BR=6.7, BZ=1.9, CH=2.1, CP=2, CX=2.7
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G47)*(0.95)   <- as written in G48  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8688118507, O=0.9036707302, W=0.8909812161, AE=0.8814805475, AM=0.8804863897, AU=0.8650182203, BC=0.8218206992, BK=0.8125255257, BS=0.8578172662, CA=0.8801308216, CI=0.8643972235, CQ=0.9200872144, CY=0.8870666367
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G48)*$J$7   <- as written in H48  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.0384901786, P=0.02826269613, X=0.03198575849, AF=0.03477322392, AN=0.03506490662, AV=0.03960321747, BD=0.05227723041, BL=0.05500440424, BT=0.0417159541, CB=0.03516922915, CJ=0.03978541592, CR=0.02344615277, CZ=0.03313428344
    I  =D48/(G48+H48)   <- as written in I48  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=60516.86296
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I48*H48   <- as written in J48  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=2329.304864, R=1665.16391, Z=1902.824706, AH=2083.806898, AP=2102.898418, AX=2403.76432, BF=3283.830777, BN=3481.298698, BV=2546.321656, CD=2109.73376, CL=2415.994981, CT=1364.402846, DB=1977.075295
    K  =$K$23*(1/((1+$J$8)^(B48-$B$24)))   <- as written in K48  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.410047416
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J48*K48   <- as written in L48  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=14930.95462, T=8113.74731, AB=14363.78689, AJ=6949.258478, AR=9530.906873, AZ=12337.43426, BH=19287.19586, BP=24819.20258, BX=22310.76022, CF=6425.783574, CN=7207.796956, CV=6727.416678, DD=9221.222663
    Q,Y,AG,AO,AW,BE,BM,BU  =$D48/(O48+P48)   <- as written in Q48  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=58917.37652, Y=59489.74782, AG=59925.61699, AO=59971.59612, AW=60696.18768, BE=62815.69914, BM=63291.27178, BU=61039.51619
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B48-$B$24)))   <- as written in S48  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.872641824, AA=7.548665328, AI=3.334886013, AQ=4.532271646, AY=5.13254738, BG=5.873383, BO=7.129294189, BW=8.761956751
    CC,CK,CS,DA  =$D47/(CA48+CB48)   <- as written in CC48  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=59988.05804, CK=60725.64344, CS=58193.03745, DA=59668.56952
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B47-$B$24)))   <- as written in CE48  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.045779376, CM=2.983365864, CU=4.930667433, DC=4.664072575
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
[49]
    B  entered values: B=2050
    C  =C48   <- as written in C49  (pattern 1 of 13 in this row)  fmt "$"#,##0.00
        values: C=18.21258998
    D  =$J$6/C49   <- as written in D49  (pattern 2 of 13 in this row)  fmt #,##0
        values: D=54907.07257
    F,N,V,AD,AL,AT,BB,BJ,BR,BZ,CH,CP,CX  =ROUND(L49/$J$6/$J$9,1)   <- as written in F49  (pattern 3 of 13 in this row)  fmt #,##0.0
        values: F=4.2, N=2.3, V=4, AD=1.9, AL=2.7, AT=3.5, BB=5.4, BJ=6.9, BR=6.3, BZ=1.8, CH=2, CP=1.9, CX=2.6
    G,O,W,AE,AM,AU,BC,BK,BS,CA,CI,CQ,CY  =1-(1-G48)*(0.95)   <- as written in G49  (pattern 4 of 13 in this row)  fmt 0%
        values: G=0.8753712581, O=0.9084871936, W=0.8964321553, AE=0.8874065202, AM=0.8864620702, AU=0.8717673093, BC=0.8307296643, BK=0.8218992494, BS=0.8649264029, CA=0.8861242805, CI=0.8711773624, CQ=0.9240828537, CY=0.8927133048
    H,P,X,AF,AN,AV,BD,BL,BT,CB,CJ,CR,CZ  =(1-G49)*$J$7   <- as written in H49  (pattern 5 of 13 in this row)  fmt 0%
        values: H=0.03656566967, P=0.02684956133, X=0.03038647056, AF=0.03303456273, AN=0.03331166129, AV=0.03762305659, BD=0.04966336889, BL=0.05225418403, BT=0.03963015639, CB=0.03341076769, CJ=0.03779614512, CR=0.02227384513, CZ=0.03147756927
    I  =D49/(G49+H49)   <- as written in I49  (pattern 6 of 13 in this row)  fmt #,##0
        values: I=60209.28739
    J,R,Z,AH,AP,AX,BF,BN,BV,CD,CL,CT,DB  =I49*H49   <- as written in J49  (pattern 7 of 13 in this row)  fmt #,##0
        values: J=2201.592914, R=1576.149771, Z=1800.171142, AH=1970.610794, AP=1988.582345, AX=2271.600818, BF=3097.332779, BN=3282.17469, BV=2405.571935, CD=1995.01634, CL=2283.098095, CT=1292.315712, DB=1870.112797
    K  =$K$23*(1/((1+$J$8)^(B49-$B$24)))   <- as written in K49  (pattern 8 of 13 in this row)  fmt 0.0
        values: K=6.378156633
    L,T,AB,AJ,AR,AZ,BH,BP,BX,CF,CN,CV,DD  =J49*K49   <- as written in L49  (pattern 9 of 13 in this row)  fmt #,##0
        values: L=14042.10445, T=7641.804274, AB=13521.28307, AJ=6539.067038, AR=8967.9556, AZ=11601.09336, BH=18101.31511, BP=23283.17308, BX=20972.65399, CF=6046.148879, CN=6777.429772, CV=6340.277605, DD=8678.947073
    Q,Y,AG,AO,AW,BE,BM,BU  =$D49/(O49+P49)   <- as written in Q49  (pattern 10 of 13 in this row)  fmt #,##0
        values: Q=58702.99898, Y=59242.52171, AG=59653.00071, AO=59696.28256, AW=60377.8912, BE=62366.54597, BM=62811.7107, BU=60700.54106
    S,AA,AI,AQ,AY,BG,BO,BW  =S$23*(1/((1+$J$8)^($B49-$B$24)))   <- as written in S49  (pattern 11 of 13 in this row)  fmt 0.0
        values: S=4.848399825, AA=7.51110978, AI=3.31829454, AQ=4.509723031, AY=5.107012318, BG=5.844162189, BO=7.093825064, BW=8.718364927
    CC,CK,CS,DA  =$D48/(CA49+CB49)   <- as written in CC49  (pattern 12 of 13 in this row)  fmt #,##0
        values: CC=59711.7779, CK=60405.58071, CS=58019.42612, DA=59410.96597
    CE,CM,CU,DC  =CE$24*(1/((1+$J$8)^($B48-$B$24)))   <- as written in CE49  (pattern 13 of 13 in this row)  fmt 0.0
        values: CE=3.030626245, CM=2.968523248, CU=4.906136749, DC=4.640868234
    E,M,U,AC,AK,AS,BA,BI,BQ,BY,CG,CO,CW  EMPTY (no value, no formula)
```
