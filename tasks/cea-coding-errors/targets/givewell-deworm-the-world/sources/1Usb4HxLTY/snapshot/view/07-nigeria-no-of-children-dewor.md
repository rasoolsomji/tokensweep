# Nigeria - No. of children dewor

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Nigeria"
[2] B="Cross River" | K="Rivers" | P="Oyo" | R="Ogun"
[3] E="Round 2, 2017"
    B:C,G,I,K:L,N,S  entered values: B=42522, C=42887, G=43221, I=43374, K=42887, L=43252, N=43405, S=43252  fmt mmmm yyyy
    P:Q  entered values: P=2017, Q=2018
    R  entered values: R=43070  fmt mmm yyyy
    D,F,H,J,M,O  EMPTY (no value, no formula)
[4] A="Treatment rounds per year"
    B,E:J,L:O  entered values: B=1, E=1, F=2, G=1, H=2, I=1, J=2, L=1, M=2, N=1, O=2  fmt #,##0
    C:D,K,P:S  entered values: C=1, D=2, K=1, P=1, Q=1, R=1, S=1
[5] A="Total children reported dewormed"
    B  ='Nigeria targets and treatment n'!N30   <- as written in B5  (pattern 1 of 16 in this row)  fmt #,##0
        values: B=492306.5506
    C  =sum(if('Nigeria targets and treatment n'!T12:T29>'Nigeria targets and treatment n'!U12:U29,'Nigeria targets and treatment n'!T12:T29,'Nigeria targets and treatment n'!U12:U29))-'Nigeria targets and treatment n'!T26   <- as written in C5  (pattern 2 of 16 in this row)  fmt #,##0
        values: C=592101
    D,F  ='Nigeria targets and treatment n'!T26   <- as written in D5  (pattern 3 of 16 in this row)  fmt #,##0
        values: D=70575, F=67530
    E  ='Nigeria targets and treatment n'!V20   <- as written in E5  (pattern 4 of 16 in this row)  fmt #,##0
        values: E=45925
    G  =sum(if('Nigeria targets and treatment n'!AC12:AC29>'Nigeria targets and treatment n'!AD12:AD29,'Nigeria targets and treatment n'!AC12:AC29,'Nigeria targets and treatment n'!AD12:AD29))-'Nigeria targets and treatment n'!AC26   <- as written in G5  (pattern 5 of 16 in this row)  fmt #,##0
        values: G=448113
    H,J  ='Nigeria targets and treatment n'!AC26   <- as written in H5  (pattern 6 of 16 in this row)  fmt #,##0
        values: H=72430, J=51560
    I  ='Nigeria targets and treatment n'!AE20   <- as written in I5  (pattern 7 of 16 in this row)  fmt #,##0
        values: I=60093
    K  ='Nigeria targets and treatment n'!S58   <- as written in K5  (pattern 8 of 16 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=1284401
    L  =sum('Nigeria targets and treatment n'!AC37:AC38,'Nigeria targets and treatment n'!AC40,'Nigeria targets and treatment n'!AC42:AC43,'Nigeria targets and treatment n'!AC47,'Nigeria targets and treatment n'!AC49:AC50,'Nigeria targets and treatment n'!AC56:AC57)   <- as written in L5  (pattern 9 of 16 in this row)  fmt #,##0
        values: L=776602
    M  =sumif('Nigeria targets and treatment n'!AF35:AF57,">0",'Nigeria targets and treatment n'!AC35:AC57)   <- as written in M5  (pattern 10 of 16 in this row)  fmt #,##0
        values: M=341714
    N  ='Nigeria targets and treatment n'!AF39+'Nigeria targets and treatment n'!AF48+'Nigeria targets and treatment n'!AF53+'Nigeria targets and treatment n'!AF54   <- as written in N5  (pattern 11 of 16 in this row)  fmt #,##0
        values: N=219485
    O  =sumif('Nigeria targets and treatment n'!AC35:AC57,">0",'Nigeria targets and treatment n'!AF35:AF57)   <- as written in O5  (pattern 12 of 16 in this row)  fmt #,##0
        values: O=299298
    P  ='Nigeria targets and treatment n'!V96   <- as written in P5  (pattern 13 of 16 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: P=976941
    Q  ='Nigeria targets and treatment n'!AC96   <- as written in Q5  (pattern 14 of 16 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=748629
    R  ='Nigeria targets and treatment n'!U121   <- as written in R5  (pattern 15 of 16 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: R=410030
    S  ='Nigeria targets and treatment n'!AE121   <- as written in S5  (pattern 16 of 16 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: S=166678
[6] A="Targeted population"
    B  ='Nigeria targets and treatment n'!K30   <- as written in B6  (pattern 1 of 18 in this row)  fmt #,##0
        values: B=609696.2295
    C  ='Nigeria targets and treatment n'!S30-'Nigeria targets and treatment n'!S26-'Nigeria targets and treatment n'!S20   <- as written in C6  (pattern 2 of 18 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: C=675820.9884
    D  ='Nigeria targets and treatment n'!S26   <- as written in D6  (pattern 3 of 18 in this row)  fmt #,##0
        values: D=70700.89734
    E  ='Nigeria targets and treatment n'!S20   <- as written in E6  (pattern 4 of 18 in this row)  fmt #,##0
        values: E=65905.79792
    F  ='Nigeria targets and treatment n'!S26   <- as written in F6  (pattern 5 of 18 in this row)  fmt #,##0
        values: F=70700.89734
    G  ='Nigeria targets and treatment n'!AB30-'Nigeria targets and treatment n'!AB26   <- as written in G6  (pattern 6 of 18 in this row)  fmt #,##0
        values: G=571938.0729
    H  ='Nigeria targets and treatment n'!AB26   <- as written in H6  (pattern 7 of 18 in this row)  fmt #,##0
        values: H=72468.41977
    I  ='Nigeria targets and treatment n'!AB20   <- as written in I6  (pattern 8 of 18 in this row)  fmt #,##0
        values: I=67553.44287
    J  ='Nigeria targets and treatment n'!AB26   <- as written in J6  (pattern 9 of 18 in this row)  fmt #,##0
        values: J=72468.41977
    K  ='Nigeria targets and treatment n'!R58   <- as written in K6  (pattern 10 of 18 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: K=1859961.09
    L  =sum('Nigeria targets and treatment n'!AB37:AB38,'Nigeria targets and treatment n'!AB40,'Nigeria targets and treatment n'!AB42:AB43,'Nigeria targets and treatment n'!AB47,'Nigeria targets and treatment n'!AB49:AB50,'Nigeria targets and treatment n'!AB56:AB57)   <- as written in L6  (pattern 11 of 18 in this row)  fmt #,##0
        values: L=1003039
    M  =sum('Nigeria targets and treatment n'!AB35:AB36,'Nigeria targets and treatment n'!AB41,'Nigeria targets and treatment n'!AB44,'Nigeria targets and treatment n'!AB46)   <- as written in M6  (pattern 12 of 18 in this row)  fmt #,##0
        values: M=412653
    N  ='Nigeria targets and treatment n'!AE39+'Nigeria targets and treatment n'!AE48+'Nigeria targets and treatment n'!AE53+'Nigeria targets and treatment n'!AE54   <- as written in N6  (pattern 13 of 18 in this row)  fmt #,##0
        values: N=285101
    O  =sumif('Nigeria targets and treatment n'!AC35:AC57,">0",'Nigeria targets and treatment n'!AE35:AE57)   <- as written in O6  (pattern 14 of 18 in this row)  fmt #,##0
        values: O=412653
    P  ='Nigeria targets and treatment n'!S96   <- as written in P6  (pattern 15 of 18 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: P=2029929.142
    Q  ='Nigeria targets and treatment n'!AB96   <- as written in Q6  (pattern 16 of 18 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: Q=901993.5334
    R  ='Nigeria targets and treatment n'!R121   <- as written in R6  (pattern 17 of 18 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: R=1369644.541
    S  ='Nigeria targets and treatment n'!AB121   <- as written in S6  (pattern 18 of 18 in this row)  fmt _(* #,##0_);_(* \(#,##0\);_(* "-"??_);_(@_)
        values: S=262211.683
[7] A="Coverage rate from survey" | B:H="N/A" | K:M="N/A" | P="N/A" | R:S="N/A"
    I:J,N:O,Q  entered values: I=0.77, J=0.77, N=0.88, O=0.88, Q=0.68  fmt 0%
[8] A="Adjustment factor"
    B:H,K:M,P,R:S  =median($I$8:$J$8,$N$8:$O$8,$Q$8)   <- as written in B8  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=1.082247541, C=1.082247541, D=1.082247541, E=1.082247541, F=1.082247541, G=1.082247541, H=1.082247541, K=1.082247541, L=1.082247541, M=1.082247541, P=1.082247541, R=1.082247541, S=1.082247541
    I:J,N:O,Q  =1-((I5/I6)-(I7))/(I5/I6)   <- as written in I8  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: I=0.8655941792, J=1.082247541, N=1.143079846, O=1.213287894, Q=0.8193051601
[9] A="Adjusted number of children dewormed"
    B:S  =B5*B8   <- as written in B9  fmt #,##0
        values: B=532797.5539, C=640799.8514, D=76379.62022, E=49702.21833, F=73084.17646, G=484969.1924, H=78387.18941, I=52016.15101, J=55800.68322, K=1390039.824, L=840475.605, M=369819.1363, N=250888.88, O=363134.64, P=1057291.995, Q=613355.6027, R=443753.9593, S=180386.8557
[11] A="Sources" | B:H="See "Nigeria targets and treatment numbers" sheet" | K:S="See "Nigeria targets and treatment numbers" sheet"
[12]
    I:J,N:O,Q  =HYPERLINK("https://docs.google.com/spreadsheets/d/12szMyVeL4pnm5V3d99nNuSLNcTKiTksbcbX8fg0bFMw/edit?usp=sharing","Deworm the World monitoring summary [2019]")   <- as written in I12
        values: I=Deworm the World monitoring summary [201…, J=Deworm the World monitoring summary [201…, N=Deworm the World monitoring summary [201…, O=Deworm the World monitoring summary [201…, Q=Deworm the World monitoring summary [201…
    K:M,P  EMPTY (no value, no formula)
```
