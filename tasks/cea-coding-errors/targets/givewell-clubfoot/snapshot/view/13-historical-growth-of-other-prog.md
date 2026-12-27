# Historical growth of other prog

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] E="Larger countries" | K="Smaller countries"
[3] A="Summary: Average year-on-year growth in clubfoot patients treated in grant countries vs. comparator countries with similar sized cohorts" [note] | F="Grant country" | G="Comparator countries with cohorts of similar sizes" | L="Grant countries" | N="Comparator countries with cohorts of similar sizes" | S="Source: MiracleFeet, Program enrollment trends. Note: Rows highlighted in light yellow were added by GiveWell to calculate the year on year growth in terms of absolute numbers of patients enrolled. These calculations were only added for the four countries (Uganda, Tanzania, Madagascar, and Morocco) used as comparator countries for this analysis."
[4] B="Unadjusted average growth in grant country vs. comparators" | C="Adjusted average growth in grant country vs. comparators" | F="Philippines" | G="Uganda" | H="Tanzania" | I="Uganda / Tanzania Average" | L="Chad" | M="Cote d'Ivoire" | N="Madagascar" | O="Morocco" | P="Madagascar / Morocco Average" | S="Patient enrollment - by country - showing coverage rates and year over year growth"
[5] A="Philippines" | E="Number of babies born with clubfoot per year" | K="Number of babies born with clubfoot per year" | S="Country" | U:V="FY 2012" | W="FY 2013" | X="FY 2014" | Y="FY 2015" | Z="FY 2016" | AA="FY 2017" | AB="FY 2018" | AC="FY 2019" | AD="FY 2020" | AE="FY 2021" | AF="FY 2022" | AG="FY 2023" | AI="Annual Clubfoot Births" | AJ="Notes"
    B  =F7/I7   <- as written in B5  (pattern 1 of 8 in this row)  fmt 0%
        values: B=2.012683578
    C  ='Children treated by country'!Q50/I7   <- as written in C5  (pattern 2 of 8 in this row)  fmt 0.0%
        values: C=1.039385848
    F,L:M  entered values: F=3190, L=1077, M=1473  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
    G  =AI10   <- as written in G5  (pattern 3 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: G=2555
    H  =AI14   <- as written in H5  (pattern 4 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: H=3520
    I  =average(G5:H5)   <- as written in I5  (pattern 5 of 8 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=3037.5
    N  =AI18   <- as written in N5  (pattern 6 of 8 in this row)  fmt #,##0
        values: N=1415
    O  =AI22   <- as written in O5  (pattern 7 of 8 in this row)
        values: O=904
    P  =AVERAGE(N5:O5)   <- as written in P5  (pattern 8 of 8 in this row)  fmt #,##0
        values: P=1159.5
    D,J  EMPTY (no value, no formula)
[6] A="Chad" | E="Max year on year increase in # of patients enrolled" | K="Max year on year increase in # of patients enrolled" | AD:AE="COVID"
    B  =L7/P7   <- as written in B6  (pattern 1 of 11 in this row)  fmt 0%
        values: B=1.394137619
    C  ='Children treated by country'!Q51/P7   <- as written in C6  (pattern 2 of 11 in this row)  fmt 0.0%
        values: C=0.926747397
    F  =max('Children treated by country'!L31:O31)   <- as written in F6  (pattern 3 of 11 in this row)  fmt #,##0
        values: F=534
    G  =max(AC11:AG11)   <- as written in G6  (pattern 4 of 11 in this row)  fmt #,##0
        values: G=212
    H  =max(Y15:AG15)   <- as written in H6  (pattern 5 of 11 in this row)  fmt #,##0
        values: H=472
    I  =average(G6:H6)   <- as written in I6  (pattern 6 of 11 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=342
    L  =max('Children treated by country'!L34:O34)   <- as written in L6  (pattern 7 of 11 in this row)  fmt #,##0
        values: L=209.55
    M  =max('Children treated by country'!L37:O37)   <- as written in M6  (pattern 8 of 11 in this row)  fmt #,##0
        values: M=231.75
    N  =max(AA19:AG19)   <- as written in N6  (pattern 9 of 11 in this row)  fmt #,##0
        values: N=181
    O  =max(AE23:AG23)   <- as written in O6  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: O=165
    P  =AVERAGE(N6:O6)   <- as written in P6  (pattern 11 of 11 in this row)  fmt #,##0
        values: P=173
    D,J  EMPTY (no value, no formula)
[7] A="Cote d'Ivoire" | E="Average year on year growth in # of patients enrolled" | K="Average year on year growth in # of patients enrolled" | S="Nigeria" | T="enrollments" | AJ="high year over year growth - currently meeing 93% of FY23 YTD target; on track to meet target at year end"
    B  =M7/P7   <- as written in B7  (pattern 1 of 11 in this row)  fmt 0%
        values: B=1.88673608
    C  ='Children treated by country'!Q52/P7   <- as written in C7  (pattern 2 of 11 in this row)  fmt 0.0%
        values: C=1.258716614
    F  =average('Children treated by country'!L31:O31)   <- as written in F7  (pattern 3 of 11 in this row)  fmt #,##0
        values: F=335
    G  =AVERAGE(AC11:AG11)   <- as written in G7  (pattern 4 of 11 in this row)  fmt #,##0
        values: G=127
    H  =average(Y15:AG15)   <- as written in H7  (pattern 5 of 11 in this row)  fmt #,##0
        values: H=205.8888889
    I  =average(G7:H7)   <- as written in I7  (pattern 6 of 11 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: I=166.4444444
    L  =AVERAGE('Children treated by country'!L34:O34)   <- as written in L7  (pattern 7 of 11 in this row)  fmt #,##0
        values: L=146.65
    M  =AVERAGE('Children treated by country'!L37:O37)   <- as written in M7  (pattern 8 of 11 in this row)  fmt #,##0
        values: M=198.4666667
    N  =AVERAGE(AA19:AG19)   <- as written in N7  (pattern 9 of 11 in this row)  fmt #,##0
        values: N=95.71428571
    O  =AVERAGE(AE23:AG23)   <- as written in O7  (pattern 10 of 11 in this row)  fmt #,##0.0
        values: O=114.6666667
    P  =AVERAGE(N7:O7)   <- as written in P7  (pattern 11 of 11 in this row)  fmt #,##0
        values: P=105.1904762
    AC:AG  entered values: AC=95, AD=169, AE=309, AF=472, AG=900
    AI  entered values: AI=12063  fmt #,##0
    D,J,Q:R,U:AB,AH  EMPTY (no value, no formula)
[8] T="coverage"
    AC:AG  entered values: AC=0.01, AD=0.01, AE=0.03, AF=0.04, AG=0.07  fmt 0%
[9] T="year over year growth"
    AD:AG  entered values: AD=0.78, AE=0.83, AF=0.53, AG=0.91  fmt 0%
[10] S="Uganda" | T="enrollments" | AJ="steady growth"
    AB:AF  entered values: AB=375, AC=587, AD=671, AE=758, AF=882
    AG,AI  entered values: AG=1010, AI=2555  fmt #,##0
    AH  EMPTY (no value, no formula)
[11] T="year over year growth (absolute numbers)"
    AC:AG  =AC10-AB10   <- as written in AC11  fmt #,##0
        values: AC=212, AD=84, AE=87, AF=124, AG=128
[12] T="coverage"
    AB:AG  entered values: AB=0.15, AC=0.23, AD=0.26, AE=0.3, AF=0.35, AG=0.4  fmt 0%
[13] T="year over year growth"
    AC:AG  entered values: AC=0.57, AD=0.14, AE=0.13, AF=0.16, AG=0.15  fmt 0%
[14] S="Tanzania" | T="enrollments" | AJ="steady growth and steady increase to high level of coverage"
    W:AA  entered values: W=297, X=297, Y=500, Z=652, AA=699
    AB:AG,AI  entered values: AB=1171, AC=1467, AD=1587, AE=1684, AF=1719, AG=2150, AI=3520  fmt #,##0
    AH  EMPTY (no value, no formula)
[15] T="year over year growth (absolute numbers)"
    X:AG  =X14-W14   <- as written in X15  fmt #,##0
        values: X=0, Y=203, Z=152, AA=47, AB=472, AC=296, AD=120, AE=97, AF=35, AG=431
[16] T="coverage"
    W:AG  entered values: W=0.08, X=0.08, Y=0.14, Z=0.19, AA=0.2, AB=0.33, AC=0.42, AD=0.45, AE=0.48, AF=0.49, AG=0.61  fmt 0%
[17] T="year over year growth"
    Y:AG  entered values: Y=0.68, Z=0.3, AA=0.07, AB=0.68, AC=0.25, AD=0.08, AE=0.06, AF=0.02, AG=0.25  fmt 0%
[18] S="Madagascar" | T="enrollments" | AJ="steady growth and increas in coverage until stalled by COVID FY19/20"
    Z:AG  entered values: Z=20, AA=83, AB=175, AC=356, AD=358, AE=475, AF=579, AG=690
    AI  entered values: AI=1415  fmt #,##0
    AH  EMPTY (no value, no formula)
[19] T="year over year growth (absolute numbers)"
    AA:AG  =AA18-Z18   <- as written in AA19  fmt #,##0
        values: AA=63, AB=92, AC=181, AD=2, AE=117, AF=104, AG=111
[20] T="coverage"
    Z:AG  entered values: Z=0.01, AA=0.06, AB=0.12, AC=0.25, AD=0.25, AE=0.34, AF=0.41, AG=0.49  fmt 0%
[21] T="year over year growth"
    AA:AG  entered values: AA=3.15, AB=1.11, AC=1.03, AD=0.01, AE=0.33, AF=0.22, AG=0.19  fmt 0%
[22] S="Morocco" | T="enrollments" | AJ="newer program - currently meeting 102% of YTD target; on track to meet annual goal - example of rapid growth and increase in coverage"
    AD:AG,AI  entered values: AD=56, AE=171, AF=336, AG=400, AI=904
    AH  EMPTY (no value, no formula)
[23] T="year over year growth (absolute numbers)"
    AE:AG  =AE22-AD22   <- as written in AE23  fmt #,##0.0
        values: AE=115, AF=165, AG=64
[24] T="coverage"
    AD:AG  entered values: AD=0.06, AE=0.19, AF=0.37, AG=0.44  fmt 0%
[25] T="year over year growth"
    AE:AG  entered values: AE=2.05, AF=0.96, AG=0.19  fmt 0%
[26] S="India (first partner)" | T="enrollments"
    V  entered values: V=260
    W:AA  entered values: W=1162, X=1520, Y=2478, Z=3270, AA=4327  fmt #,##0
[27] T="coverage" | AJ="partnership ended in 2017 (misuse of funds) - sustained year over year growth"
    V:AA  entered values: V=0.01, W=0.04, X=0.05, Y=0.08, Z=0.11, AA=0.14  fmt 0%
    AI  entered values: AI=30000  fmt #,##0
    AB:AH  EMPTY (no value, no formula)
[28] T="year over year growth"
    W:AA  entered values: W=3.47, X=0.31, Y=0.63, Z=0.32, AA=0.32  fmt 0%
[29] S="India (second partner)" | T="enrollments" | AJ="partnership terminated in 2022 (did not want to adhere to non-neogiable MF clinic/treatment quality standards) - very rapid early growth - totally stalled by Covid"
    AC  entered values: AC=943
    AD:AF,AI  entered values: AD=1448, AE=1577, AF=1822, AI=30000  fmt #,##0
    AG:AH  EMPTY (no value, no formula)
[30] T="coverage"
    AC:AF  entered values: AC=0.03, AD=0.05, AE=0.05, AF=0.06  fmt 0%
[31] T="year over year growth"
    AD:AF  entered values: AD=0.54, AE=0.09, AF=0.16  fmt 0%
[32] S="Liberia (quickly exceeds 100% so only look at growth in early years. 2014-2015 was Ebloa outbreak which impacted enrollments - highlighted in yellow)" | T="enrollments" | AJ="included as rapidly achieved high coverage rates"
    V:AG,AI  entered values: V=11, W=168, X=187, Y=178, Z=301, AA=324, AB=385, AC=437, AD=285, AE=341, AF=323, AG=375, AI=212
    AH  EMPTY (no value, no formula)
[33] T="coverage"
    V:AG  entered values: V=0.05, W=0.79, X=0.88, Y=0.84, Z=1.42, AA=1.53, AB=1.82, AC=2.06, AD=1.34, AE=1.61, AF=1.52, AG=1.77  fmt 0%
[34] T="year over year growth"
    W:AG  entered values: W=14.27, X=0.11, Y=-0.05, Z=0.69, AA=0.08, AB=0.19, AC=0.14, AD=-0.35, AE=0.2, AF=-0.05, AG=0.16  fmt 0%
```
