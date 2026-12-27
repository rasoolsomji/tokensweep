# Geographic Assesment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="1. If not lining up (e.g. if added rows to "data summary") then copy column E ↓ across other columns"
[2] A="2. Only edit yellow box (or copy column E across). No need to edit rest of sheet" | E="WEIGHT:"
    C  =SUM(G2:Q2)   <- as written in C2  fmt 0%
        values: C=0.9998
    G:Q  entered values: G=0.15, H=0.25, I=0.15, J=0.25, K=0.0666, L=0.0666, M=0.0666, N=0, O=0, P=0, Q=0  fmt 0%
    D,F  EMPTY (no value, no formula)
[3] E="CAP:" [note]
[4] E="INVERTED:" [note]
    G:Q  entered values: G=1, H=1, I=-1, J=-1, K=1, L=-1, M=1, N=1, O=1, P=1, Q=1  fmt #,##0
[5] A="3. Only sort column A ↓ to C ↓ . Rest is automatic. (Using Column B is optional)" | N:O="Cost-effect." | P:Q="Meets bar"
    G:M  ='Data summary'!B1   <- as written in G5  fmt #,##0.00
        values: G=Scale/ importance, H=Scale/ importance, I=Scale/ importance, J=Neglectedness, K=Tractability, L=Tractability, M=Tractability
[7] A="Country" | B="Region" | C="Discarded?" | D="Rationale for discarding" | E="Weighted average" | N="10% effect" | O="40% effect" | P="10% effect" | Q="40% effect"
    G:M  ='Data summary'!B2   <- as written in G7  fmt #,##0
        values: G=Primary school population (log), H=Learning deprivation, I=GDP/capita, J=TaRL Africa or Pratham present, K=Elite consult, L=FSI, M=Gov edu spend
[8]
    A  =Countries!B141   <- as written in A8  (pattern 1 of 4 in this row)
        values: A=Philippines
    B  =VLOOKUP(A8, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B8  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A8="","",SUMPRODUCT(G$2:M$2,G8:M8)/SUM(G$2:M$2))   <- as written in E8  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.8077629467
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A8="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A8,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A8,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A8,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A8,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A8,'Data summary'!…   <- as written in G8  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.512382667, H=1.573968239, I=0.4967104473, J=0.4326696671, K=0.06358051541, L=-0.4653400888, M=0.4704975678, N=-0.5062959858, O=-0.5062815321, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[9]
    A  =Countries!B33   <- as written in A9  (pattern 1 of 4 in this row)
        values: A=Cape Verde
    B  =VLOOKUP(A9, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B9  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A9="","",SUMPRODUCT(G$2:M$2,G9:M9)/SUM(G$2:M$2))   <- as written in E9  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.6484367546
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A9="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A9,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A9,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A9,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A9,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A9,'Data summary'!…   <- as written in G9  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3164160917, H=1.526920862, I=0.4838337131, J=0.4326696671, K=-0.07244274686, L=0.3021431878, M=0.3464551802, N=-0.4928791002, O=-0.4928746926, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[10]
    A  =Countries!B94   <- as written in A10  (pattern 1 of 4 in this row)
        values: A=Laos
    B  =VLOOKUP(A10, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B10  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A10="","",SUMPRODUCT(G$2:M$2,G10:M10)/SUM(G$2:M$2))   <- as written in E10  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.6342033713
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A10="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A10,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A10,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A10,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A10,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A10,'Data sum…   <- as written in G10  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8697565493, H=1.812565655, I=0.5450538146, J=0.4326696671, K=-0.7469498516, L=-0.4096010799, M=-0.937350789, N=-0.5469392195, O=-0.5469489453, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[11]
    A  =Countries!B51   <- as written in A11  (pattern 1 of 4 in this row)
        values: A=Dominican Republic
    B  =VLOOKUP(A11, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B11  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A11="","",SUMPRODUCT(G$2:M$2,G11:M11)/SUM(G$2:M$2))   <- as written in E11  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.6243160444
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A11="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A11,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A11,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A11,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A11,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A11,'Data sum…   <- as written in G11  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3447788152, H=1.100133934, I=0.2754477379, J=0.4326696671, K=0.1428105599, L=0.1735147057, M=1.905240769, N=-0.3152727875, O=-0.3152787587, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[12]
    A  =Countries!B60   <- as written in A12  (pattern 1 of 4 in this row)
        values: A=Ethiopia
    B  =VLOOKUP(A12, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B12  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A12="","",SUMPRODUCT(G$2:M$2,G12:M12)/SUM(G$2:M$2))   <- as written in E12  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.6229964833
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A12="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A12,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A12,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A12,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A12,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A12,'Data sum…   <- as written in G12  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.452228666, H=1.516839281, I=0.5794181572, J=-0.3605580559, K=-0.1369486238, L=-1.451491785, M=2.024694978, N=-0.5768212334, O=-0.5768015079, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[13] D="Unsafe (FCDO)"
    A  =Countries!B52   <- as written in A13  (pattern 1 of 4 in this row)
        values: A=DR Congo
    B  =VLOOKUP(A13, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B13  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A13="","",SUMPRODUCT(G$2:M$2,G13:M13)/SUM(G$2:M$2))   <- as written in E13  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.5935140913
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A13="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A13,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A13,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A13,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A13,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A13,'Data sum…   <- as written in G13  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3164160917, H=1.587410347, I=0.5915620897, J=0.4326696671, K=0.05516670538, L=-1.820226767, M=1.047021888, N=-0.5847651382, O=-0.5847562327, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[14]
    A  =Countries!B30   <- as written in A14  (pattern 1 of 4 in this row)
        values: A=Cambodia
    B  =VLOOKUP(A14, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B14  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A14="","",SUMPRODUCT(G$2:M$2,G14:M14)/SUM(G$2:M$2))   <- as written in E14  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.5713745966
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A14="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A14,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A14,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A14,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A14,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A14,'Data sum…   <- as written in G14  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4201989926, H=1.526920862, I=0.5549195008, J=0.4326696671, K=-0.8380994603, L=-0.6154066513, M=0.4789552933, N=-0.5540286927, O=-0.5540098808, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[15]
    A  =Countries!B80   <- as written in A15  (pattern 1 of 4 in this row)
        values: A=Indonesia
    B  =VLOOKUP(A15, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B15  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A15="","",SUMPRODUCT(G$2:M$2,G15:M15)/SUM(G$2:M$2))   <- as written in E15  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.5646643042
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A15="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A15,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A15,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A15,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A15,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A15,'Data sum…   <- as written in G15  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.788619082, H=0.1961521754, I=0.4535830223, J=0.4326696671, K=0.4933859782, L=0.02344814319, M=0.5494661044, N=-0.469578519, O=-0.4695467919, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[16]
    A  =Countries!B134   <- as written in A16  (pattern 1 of 4 in this row)
        values: A=Pakistan
    B  =VLOOKUP(A16, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B16  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A16="","",SUMPRODUCT(G$2:M$2,G16:M16)/SUM(G$2:M$2))   <- as written in E16  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.5557376745
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A16="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A16,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A16,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A16,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A16,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A16,'Data sum…   <- as written in G16  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.764053416, H=1.056447084, I=0.560619742, J=0.4326696671, K=-0.4384434835, L=-1.177084357, M=-0.8672594623, N=-0.5608872384, O=-0.5608920584, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[17]
    A  =Countries!B71   <- as written in A17  (pattern 1 of 4 in this row)
        values: A=Guatemala
    B  =VLOOKUP(A17, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B17  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A17="","",SUMPRODUCT(G$2:M$2,G17:M17)/SUM(G$2:M$2))   <- as written in E17  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.5464702827
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A17="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A17,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A17,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A17,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A17,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A17,'Data sum…   <- as written in G17  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6053046193, H=1.086691826, I=0.4306508808, J=0.4326696671, K=-0.6340645669, L=-0.4567648567, M=1.257905853, N=-0.448725769, O=-0.4487215012, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[18]
    A  =Countries!B65   <- as written in A18  (pattern 1 of 4 in this row)
        values: A=Gambia
    B  =VLOOKUP(A18, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B18  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A18="","",SUMPRODUCT(G$2:M$2,G18:M18)/SUM(G$2:M$2))   <- as written in E18  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.497937607
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A18="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A18,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A18,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A18,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A18,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A18,'Data sum…   <- as written in G18  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3164160917, H=1.098252039, I=0.5869035192, J=0.4326696671, K=-0.01074147325, L=-0.5082162496, M=0.2127963291, N=-0.5807931858, O=-0.5808235598, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[19] D="IPA present and working with gov"
    A  =Countries!B68   <- as written in A19  (pattern 1 of 4 in this row)
        values: A=Ghana
    B  =VLOOKUP(A19, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B19  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A19="","",SUMPRODUCT(G$2:M$2,G19:M19)/SUM(G$2:M$2))   <- as written in E19  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4866021267
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A19="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A19,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A19,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A19,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A19,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A19,'Data sum…   <- as written in G19  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9724048397, H=1.098252039, I=0.5395664008, J=-0.3605580559, K=1.047295139, L=0.1477890092, M=-0.06466936816, N=-0.5424130412, O=-0.5423906199, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[20] D="Unsafe (FCDO)"
    A  =Countries!B120   <- as written in A20  (pattern 1 of 4 in this row)
        values: A=Myanmar
    B  =VLOOKUP(A20, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B20  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A20="","",SUMPRODUCT(G$2:M$2,G20:M20)/SUM(G$2:M$2))   <- as written in E20  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4857341691
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A20="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A20,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A20,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A20,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A20,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A20,'Data sum…   <- as written in G20  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.007453046, H=1.537002442, I=0.5753517091, J=0.4326696671, K=-1.354847627, L=-1.53295649, M=-0.7788883504, N=-0.5729878375, O=-0.5729582139, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[21]
    A  =Countries!B126   <- as written in A21  (pattern 1 of 4 in this row)
        values: A=Nicaragua
    B  =VLOOKUP(A21, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B21  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A21="","",SUMPRODUCT(G$2:M$2,G21:M21)/SUM(G$2:M$2))   <- as written in E21  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4757573364
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A21="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A21,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A21,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A21,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A21,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A21,'Data sum…   <- as written in G21  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1573548019, H=1.16062342, I=0.5384321537, J=0.4326696671, K=-1.828825592, L=-0.533941946, M=1.956924742, N=-0.5383949034, O=-0.538368568, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[22]
    A  =Countries!B29   <- as written in A22  (pattern 1 of 4 in this row)
        values: A=Burundi
    B  =VLOOKUP(A22, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B22  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A22="","",SUMPRODUCT(G$2:M$2,G22:M22)/SUM(G$2:M$2))   <- as written in E22  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4736259246
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A22="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A22,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A22,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A22,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A22,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A22,'Data sum…   <- as written in G22  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5531667107, H=1.745355116, I=0.6051336731, J=-0.3605580559, K=-1.002168756, L=-1.215672901, M=1.520947918, N=-0.5973968705, O=-0.5974480407, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[23]
    A  =Countries!B25   <- as written in A23  (pattern 1 of 4 in this row)
        values: A=Brazil
    B  =VLOOKUP(A23, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B23  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A23="","",SUMPRODUCT(G$2:M$2,G23:M23)/SUM(G$2:M$2))   <- as written in E23  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4706274799
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A23="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A23,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A23,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A23,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A23,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A23,'Data sum…   <- as written in G23  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.598235878, H=0.06845214996, I=0.3104417297, J=0.4326696671, K=1.400675161, L=-0.2595345175, M=-0.2559866045, N=-0.3474178905, O=-0.3474551735, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[24]
    A  =Countries!B177   <- as written in A24  (pattern 1 of 4 in this row)
        values: A=Tanzania
    B  =VLOOKUP(A24, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B24  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A24="","",SUMPRODUCT(G$2:M$2,G24:M24)/SUM(G$2:M$2))   <- as written in E24  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4628868159
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A24="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A24,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A24,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A24,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A24,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A24,'Data sum…   <- as written in G24  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.335592494, H=1.098252039, I=0.5738679328, J=-0.3605580559, K=0.189787666, L=-0.4910657853, M=0.1804324536, N=-0.5720179422, O=-0.5720644246, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[25]
    A  =Countries!B76   <- as written in A25  (pattern 1 of 4 in this row)
        values: A=Honduras
    B  =VLOOKUP(A25, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B25  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A25="","",SUMPRODUCT(G$2:M$2,G25:M25)/SUM(G$2:M$2))   <- as written in E25  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4588505684
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A25="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A25,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A25,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A25,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A25,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A25,'Data sum…   <- as written in G25  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.321953898, H=1.032923395, I=0.5130032985, J=0.4326696671, K=0.09583345389, L=-0.593968571, M=0.004395677916, N=-0.5177961736, O=-0.5178114141, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[26]
    A  =Countries!B93   <- as written in A26  (pattern 1 of 4 in this row)
        values: A=Kyrgyzstan
    B  =VLOOKUP(A26, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B26  (pattern 2 of 4 in this row)
        values: B=Central Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A26="","",SUMPRODUCT(G$2:M$2,G26:M26)/SUM(G$2:M$2))   <- as written in E26  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4338817267
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A26="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A26,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A26,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A26,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A26,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A26,'Data sum…   <- as written in G26  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5130520147, H=0.6800680613, I=0.5555823387, J=0.4326696671, K=-0.9376628791, L=-0.4567648567, M=1.324087874, N=-0.5549754953, O=-0.554993049, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[27]
    A  =Countries!B139   <- as written in A27  (pattern 1 of 4 in this row)
        values: A=Paraguay
    B  =VLOOKUP(A27, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B27  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A27="","",SUMPRODUCT(G$2:M$2,G27:M27)/SUM(G$2:M$2))   <- as written in E27  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4289895105
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A27="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A27,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A27,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A27,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A27,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A27,'Data sum…   <- as written in G27  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1346486356, H=1.046365503, I=0.4067629904, J=0.4326696671, K=0.09092539804, L=0.1177756967, M=-0.5400347849, N=-0.4258639501, O=-0.4258404951, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[28] D="Unsafe (FCDO)"
    A  =Countries!B197   <- as written in A28  (pattern 1 of 4 in this row)
        values: A=Yemen
    B  =VLOOKUP(A28, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B28  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A28="","",SUMPRODUCT(G$2:M$2,G28:M28)/SUM(G$2:M$2))   <- as written in E28  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4289159028
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A28="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A28,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A28,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A28,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A28,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A28,'Data sum…   <- as written in G28  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1051733566, H=1.678144576, I=0.5904157504, J=0.4326696671, K=-1.023904432, L=-1.815939151, M=-0.2113847533, N=-0.5822942143, O=-0.5822536226, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[29]
    A  =Countries!B8   <- as written in A29  (pattern 1 of 4 in this row)
        values: A=Argentina
    B  =VLOOKUP(A29, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B29  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A29="","",SUMPRODUCT(G$2:M$2,G29:M29)/SUM(G$2:M$2))   <- as written in E29  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4245408697
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A29="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A29,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A29,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A29,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A29,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A29,'Data sum…   <- as written in G29  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9695702967, H=0.515402239, I=0.1570097849, J=0.4326696671, K=-0.3276616513, L=0.8595332769, M=-0.2548299925, N=-0.2160432561, O=-0.2160681464, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[30]
    A  =Countries!B137   <- as written in A30  (pattern 1 of 4 in this row)
        values: A=Panama
    B  =VLOOKUP(A30, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B30  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A30="","",SUMPRODUCT(G$2:M$2,G30:M30)/SUM(G$2:M$2))   <- as written in E30  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.409021431
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A30="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A30,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A30,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A30,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A30,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A30,'Data sum…   <- as written in G30  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.08955019978, H=1.063168138, I=0.03296123633, J=0.4326696671, K=0.309684459, L=0.7094667145, M=-0.3664706927, N=-0.1045745691, O=-0.1045232417, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[31] D="Unsafe (FCDO)"
    A  =Countries!B107   <- as written in A31  (pattern 1 of 4 in this row)
        values: A=Mali
    B  =VLOOKUP(A31, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B31  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A31="","",SUMPRODUCT(G$2:M$2,G31:M31)/SUM(G$2:M$2))   <- as written in E31  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4058803569
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A31="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A31,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A31,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A31,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A31,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A31,'Data sum…   <- as written in G31  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6466632867, H=1.301765554, I=0.5859861344, J=-0.3605580559, K=0.2003049285, L=-1.417190857, M=1.00066811, N=-0.5813705045, O=-0.5813598333, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[32]
    A  =Countries!B179   <- as written in A32  (pattern 1 of 4 in this row)
        values: A=Timor-Leste
    B  =VLOOKUP(A32, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B32  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A32="","",SUMPRODUCT(G$2:M$2,G32:M32)/SUM(G$2:M$2))   <- as written in E32  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.4038093176
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A32="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A32,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A32,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A32,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A32,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A32,'Data sum…   <- as written in G32  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8697565493, H=0.4030112809, I=0.5338481872, J=0.4326696671, K=1.494629373, L=-0.4524772406, M=-1.278374231, N=-0.5373788225, O=-0.5373853998, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[33]
    A  =Countries!B97   <- as written in A33  (pattern 1 of 4 in this row)
        values: A=Lesotho
    B  =VLOOKUP(A33, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B33  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A33="","",SUMPRODUCT(G$2:M$2,G33:M33)/SUM(G$2:M$2))   <- as written in E33  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3983361621
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A33="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A33,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A33,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A33,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A33,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A33,'Data sum…   <- as written in G33  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.293329451, H=1.782320912, I=0.5805773629, J=-0.3605580559, K=0.6721794415, L=-0.4439020085, M=-0.2323525985, N=-0.5682769172, O=-0.5683105096, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[34] D="Unsafe (FCDO)"
    A  =Countries!B2   <- as written in A34  (pattern 1 of 4 in this row)
        values: A=Afghanistan
    B  =VLOOKUP(A34, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B34  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A34="","",SUMPRODUCT(G$2:M$2,G34:M34)/SUM(G$2:M$2))   <- as written in E34  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3975641551
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A34="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A34,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A34,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A34,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A34,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A34,'Data sum…   <- as written in G34  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8058535483, H=1.459710322, I=0.6020022388, J=0.4326696671, K=-1.48315823, L=-1.700173517, M=-1.122805236, N=-0.5953878015, O=-0.5953923254, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[35]
    A  =Countries!B15   <- as written in A35  (pattern 1 of 4 in this row)
        values: A=Bangladesh
    B  =VLOOKUP(A35, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B35  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A35="","",SUMPRODUCT(G$2:M$2,G35:M35)/SUM(G$2:M$2))   <- as written in E35  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.394934774
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A35="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A35,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A35,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A35,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A35,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A35,'Data sum…   <- as written in G35  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.533802192, H=0.4179469564, I=0.5238559965, J=0.4326696671, K=-0.5983058742, L=-0.9284026245, M=-0.3718965638, N=-0.5294580105, O=-0.529430675, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[36]
    A  =Countries!B104   <- as written in A36  (pattern 1 of 4 in this row)
        values: A=Malawi
    B  =VLOOKUP(A36, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B36  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A36="","",SUMPRODUCT(G$2:M$2,G36:M36)/SUM(G$2:M$2))   <- as written in E36  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3933960362
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A36="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A36,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A36,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A36,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A36,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A36,'Data sum…   <- as written in G36  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.804983258, H=1.098252039, I=0.5922701807, J=-0.3605580559, K=0.1876842135, L=-0.6968713567, M=0.4987644004, N=-0.5870975056, O=-0.5870800849, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[37]
    A  =Countries!B119   <- as written in A37  (pattern 1 of 4 in this row)
        values: A=Mozambique
    B  =VLOOKUP(A37, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B37  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A37="","",SUMPRODUCT(G$2:M$2,G37:M37)/SUM(G$2:M$2))   <- as written in E37  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3899516788
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A37="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A37,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A37,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A37,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A37,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A37,'Data sum…   <- as written in G37  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9221304365, H=1.098252039, I=0.5951190492, J=-0.3605580559, K=-0.2428224001, L=-1.211385285, M=1.121816841, N=-0.5897300787, O=-0.5897614528, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[38]
    A  =Countries!B105   <- as written in A38  (pattern 1 of 4 in this row)
        values: A=Malaysia
    B  =VLOOKUP(A38, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B38  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A38="","",SUMPRODUCT(G$2:M$2,G38:M38)/SUM(G$2:M$2))   <- as written in E38  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3893380912
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A38="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A38,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A38,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A38,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A38,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A38,'Data sum…   <- as written in G38  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.7718907681, H=-0.06260840246, I=0.2124721108, J=0.4326696671, K=0.3433396992, L=0.4779354467, M=1.417320584, N=-0.2630139023, O=-0.2629920846, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[39]
    A  =Countries!B123   <- as written in A39  (pattern 1 of 4 in this row)
        values: A=Nepal
    B  =VLOOKUP(A39, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B39  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A39="","",SUMPRODUCT(G$2:M$2,G39:M39)/SUM(G$2:M$2))   <- as written in E39  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.377438449
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A39="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A39,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A39,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A39,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A39,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A39,'Data sum…   <- as written in G39  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8404574553, H=0.456256964, I=0.5686879248, J=0.4326696671, K=-0.03247714918, L=-0.5896809549, M=-0.2222939009, N=-0.5670530017, O=-0.5670592045, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[40]
    A  =Countries!B38   <- as written in A40  (pattern 1 of 4 in this row)
        values: A=Colombia
    B  =VLOOKUP(A40, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B40  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A40="","",SUMPRODUCT(G$2:M$2,G40:M40)/SUM(G$2:M$2))   <- as written in E40  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3752289544
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A40="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A40,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A40,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A40,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A40,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A40,'Data sum…   <- as written in G40  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9345252913, H=0.2230363913, I=0.3910346374, J=0.4326696671, K=0.2059141352, L=-0.4867781692, M=0.4669511913, N=-0.4156338634, O=-0.4156512971, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[41]
    A  =Countries!B112   <- as written in A41  (pattern 1 of 4 in this row)
        values: A=Mexico
    B  =VLOOKUP(A41, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B41  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A41="","",SUMPRODUCT(G$2:M$2,G41:M41)/SUM(G$2:M$2))   <- as written in E41  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3714172946
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A41="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A41,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A41,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A41,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A41,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A41,'Data sum…   <- as written in G41  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.418639497, H=0.1222205817, I=0.2297561011, J=0.4326696671, K=-0.5926966675, L=-0.2037955085, M=0.5766890095, N=-0.2784860424, O=-0.2784546395, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[42] D="Unsafe (FCDO)"
    A  =Countries!B35   <- as written in A42  (pattern 1 of 4 in this row)
        values: A=Chad
    B  =VLOOKUP(A42, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B42  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A42="","",SUMPRODUCT(G$2:M$2,G42:M42)/SUM(G$2:M$2))   <- as written in E42  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3662115874
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A42="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A42,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A42,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A42,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A42,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A42,'Data sum…   <- as written in G42  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3878293112, H=1.641178779, I=0.5903952408, J=-0.3605580559, K=-0.5527310699, L=-1.648722124, M=0.6886826465, N=-0.5841647268, O=-0.5841305802, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[43]
    A  =Countries!B54   <- as written in A43  (pattern 1 of 4 in this row)
        values: A=Egypt
    B  =VLOOKUP(A43, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B43  (pattern 2 of 4 in this row)
        values: B=North Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A43="","",SUMPRODUCT(G$2:M$2,G43:M43)/SUM(G$2:M$2))   <- as written in E43  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3447690807
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A43="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A43,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A43,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A43,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A43,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A43,'Data sum…   <- as written in G43  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5929393276, H=0.8648970454, I=0.4700637661, J=0.4326696671, K=-0.9783296276, L=-0.7954865263, M=-0.3154032952, N=-0.4823257151, O=-0.4823279789, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[44]
    A  =Countries!B156   <- as written in A44  (pattern 1 of 4 in this row)
        values: A=Senegal
    B  =VLOOKUP(A44, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B44  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A44="","",SUMPRODUCT(G$2:M$2,G44:M44)/SUM(G$2:M$2))   <- as written in E44  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3411739631
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A44="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A44,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A44,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A44,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A44,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A44,'Data sum…   <- as written in G44  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5291155402, H=0.515402239, I=0.5604282939, J=-0.3605580559, K=0.6672713856, L=-0.4267515442, M=1.846013303, N=-0.5591783751, O=-0.5591938587, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[45] D="Unsafe (FCDO)"
    A  =Countries!B28   <- as written in A45  (pattern 1 of 4 in this row)
        values: A=Burkina Faso
    B  =VLOOKUP(A45, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B45  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A45="","",SUMPRODUCT(G$2:M$2,G45:M45)/SUM(G$2:M$2))   <- as written in E45  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3359150187
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A45="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A45,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A45,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A45,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A45,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A45,'Data sum…   <- as written in G45  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.7093511698, H=0.7909654518, I=0.5860256042, J=-0.3605580559, K=-0.007936869907, L=-1.284274758, M=1.80181329, N=-0.5815552464, O=-0.5815385912, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[46]
    A  =Countries!B180   <- as written in A46  (pattern 1 of 4 in this row)
        values: A=Togo
    B  =VLOOKUP(A46, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B46  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A46="","",SUMPRODUCT(G$2:M$2,G46:M46)/SUM(G$2:M$2))   <- as written in E46  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3339539874
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A46="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A46,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A46,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A46,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A46,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A46,'Data sum…   <- as written in G46  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3588179259, H=1.244636595, I=0.5829069627, J=-0.3605580559, K=0.08531619135, L=-0.7225970531, M=0.2109869966, N=-0.5776294795, O=-0.5776059183, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[47]
    A  =Countries!B19   <- as written in A47  (pattern 1 of 4 in this row)
        values: A=Belize
    B  =VLOOKUP(A47, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B47  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A47="","",SUMPRODUCT(G$2:M$2,G47:M47)/SUM(G$2:M$2))   <- as written in E47  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3314534786
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A47="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A47,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A47,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A47,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A47,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A47,'Data sum…   <- as written in G47  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.189898494, H=1.04972603, I=0.3800878418, J=0.4326696671, K=0, L=0.3107184199, M=0.9244146351, N=-0.3399127479, O=-0.3399473434, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[48]
    A  =Countries!B199   <- as written in A48  (pattern 1 of 4 in this row)
        values: A=Zimbabwe
    B  =VLOOKUP(A48, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B48  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A48="","",SUMPRODUCT(G$2:M$2,G48:M48)/SUM(G$2:M$2))   <- as written in E48  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3170039328
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A48="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A48,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A48,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A48,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A48,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A48,'Data sum…   <- as written in G48  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6867877128, H=1.098252039, I=0.5576897955, J=-0.3605580559, K=0.07129317462, L=-1.348588999, M=0.4641638413, N=-0.5573078627, O=-0.5573169012, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[49]
    A  =Countries!B53   <- as written in A49  (pattern 1 of 4 in this row)
        values: A=Ecuador
    B  =VLOOKUP(A49, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B49  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A49="","",SUMPRODUCT(G$2:M$2,G49:M49)/SUM(G$2:M$2))   <- as written in E49  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3111270151
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A49="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A49,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A49,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A49,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A49,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A49,'Data sum…   <- as written in G49  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5556721157, H=0.7237549121, I=0.3970727918, J=0.4326696671, K=-0.9152260523, L=-0.1609193478, M=-0.73996708, N=-0.4199060215, O=-0.4199414857, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[50]
    A  =Countries!B193   <- as written in A50  (pattern 1 of 4 in this row)
        values: A=Uzbekistan
    B  =VLOOKUP(A50, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B50  (pattern 2 of 4 in this row)
        values: B=Central Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A50="","",SUMPRODUCT(G$2:M$2,G50:M50)/SUM(G$2:M$2))   <- as written in E50  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3065552371
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A50="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A50,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A50,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A50,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A50,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A50,'Data sum…   <- as written in G50  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9010457319, H=-0.3600150406, I=0.5376340244, J=0.4326696671, K=-0.6663175054, L=-0.02371563358, M=1.779046743, N=-0.5406579925, O=-0.5406924202, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[51]
    A  =Countries!B55   <- as written in A51  (pattern 1 of 4 in this row)
        values: A=El Salvador
    B  =VLOOKUP(A51, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B51  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A51="","",SUMPRODUCT(G$2:M$2,G51:M51)/SUM(G$2:M$2))   <- as written in E51  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.3034858144
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A51="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A51,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A51,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A51,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A51,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A51,'Data sum…   <- as written in G51  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.05253889034, H=0.6229391025, I=0.4448648246, J=0.4326696671, K=-1.397617828, L=-0.1909326603, M=1.06170916, N=-0.4576395691, O=-0.4576593942, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[52]
    A  =Countries!B21   <- as written in A52  (pattern 1 of 4 in this row)
        values: A=Bhutan
    B  =VLOOKUP(A52, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B52  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A52="","",SUMPRODUCT(G$2:M$2,G52:M52)/SUM(G$2:M$2))   <- as written in E52  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2965151622
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A52="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A52,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A52,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A52,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A52,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A52,'Data sum…   <- as written in G52  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.9972270167, H=0.456256964, I=0.4898534845, J=0.4326696671, K=0.9561455303, L=-0.01085278537, M=1.311917934, N=-0.4563232826, O=-0.4563187103, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[53]
    A  =Countries!B22   <- as written in A53  (pattern 1 of 4 in this row)
        values: A=Bolivia
    B  =VLOOKUP(A53, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B53  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A53="","",SUMPRODUCT(G$2:M$2,G53:M53)/SUM(G$2:M$2))   <- as written in E53  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2911388356
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A53="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A53,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A53,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A53,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A53,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A53,'Data sum…   <- as written in G53  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4472490119, H=0.4801167056, I=0.4933301927, J=0.4326696671, K=-0.3809491149, L=-0.2209459728, M=-0.5723221199, N=-0.5016312511, O=-0.5016338278, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[54]
    A  =Countries!B148   <- as written in A54  (pattern 1 of 4 in this row)
        values: A=Rwanda
    B  =VLOOKUP(A54, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B54  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A54="","",SUMPRODUCT(G$2:M$2,G54:M54)/SUM(G$2:M$2))   <- as written in E54  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.263236269
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A54="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A54,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A54,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A54,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A54,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A54,'Data sum…   <- as written in G54  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5780969724, H=1.098252039, I=0.5814569753, J=-0.3605580559, K=-0.4671906678, L=-0.7526103656, M=-0.2092224841, N=-0.5772830883, O=-0.5772484026, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[55]
    A  =Countries!B140   <- as written in A55  (pattern 1 of 4 in this row)
        values: A=Peru
    B  =VLOOKUP(A55, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B55  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A55="","",SUMPRODUCT(G$2:M$2,G55:M55)/SUM(G$2:M$2))   <- as written in E55  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2614016578
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A55="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A55,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A55,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A55,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A55,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A55,'Data sum…   <- as written in G55  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8603314695, H=0.001241610259, I=0.3715582844, J=0.4326696671, K=-0.7904212034, L=-0.3324239907, M=0.6436874621, N=-0.398914715, O=-0.3989374372, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[56]
    A  =Countries!B42   <- as written in A56  (pattern 1 of 4 in this row)
        values: A=Costa Rica
    B  =VLOOKUP(A56, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B56  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A56="","",SUMPRODUCT(G$2:M$2,G56:M56)/SUM(G$2:M$2))   <- as written in E56  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2541933711
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A56="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A56,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A56,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A56,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A56,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A56,'Data sum…   <- as written in G56  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.1157020393, H=-0.3448926692, I=0.1665550765, J=0.4326696671, K=0.9035592175, L=1.065338848, M=1.403028771, N=-0.2181908815, O=-0.2182132407, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[57]
    A  =Countries!B36   <- as written in A57  (pattern 1 of 4 in this row)
        values: A=Chile
    B  =VLOOKUP(A57, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B57  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A57="","",SUMPRODUCT(G$2:M$2,G57:M57)/SUM(G$2:M$2))   <- as written in E57  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2533852645
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A57="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A57,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A57,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A57,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A57,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A57,'Data sum…   <- as written in G57  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4609299052, H=-0.6843058947, I=0.09809565898, J=0.4326696671, K=1.248525429, L=0.9924493751, M=1.248361678, N=-0.1645002461, O=-0.1644965038, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[58]
    A  =Countries!B26   <- as written in A58  (pattern 1 of 4 in this row)
        values: A=Brunei Darussalam
    B  =VLOOKUP(A58, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B58  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A58="","",SUMPRODUCT(G$2:M$2,G58:M58)/SUM(G$2:M$2))   <- as written in E58  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2456556757
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A58="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A58,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A58,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A58,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A58,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A58,'Data sum…   <- as written in G58  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8697565493, H=0.4030112809, I=-0.6294359354, J=0.4326696671, K=0, L=0.4436345181, M=-0.4340517035, N=0.4550088621, O=0.4549888601, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[59]
    A  =Countries!B49   <- as written in A59  (pattern 1 of 4 in this row)
        values: A=Djibouti
    B  =VLOOKUP(A59, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B59  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A59="","",SUMPRODUCT(G$2:M$2,G59:M59)/SUM(G$2:M$2))   <- as written in E59  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2448721212
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A59="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A59,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A59,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A59,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A59,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A59,'Data sum…   <- as written in G59  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7801873176, H=1.098252039, I=0.504104743, J=0.4326696671, K=-0.8128580302, L=-0.7440351334, M=0.1080208867, N=-0.4850044736, O=-0.4850093468, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[60] D="Unsafe (FCDO)"
    A  =Countries!B99   <- as written in A60  (pattern 1 of 4 in this row)
        values: A=Libya
    B  =VLOOKUP(A60, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B60  (pattern 2 of 4 in this row)
        values: B=North Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A60="","",SUMPRODUCT(G$2:M$2,G60:M60)/SUM(G$2:M$2))   <- as written in E60  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2438416744
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A60="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A60,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A60,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A60,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A60,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A60,'Data sum…   <- as written in G60  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1078815188, H=0.7598805772, I=0.3390231193, J=0.4326696671, K=0.6967197208, L=-1.382889928, M=-1.136357582, N=-0.3678549711, O=-0.3678335695, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[61]
    A  =Countries!B88   <- as written in A61  (pattern 1 of 4 in this row)
        values: A=Jordan
    B  =VLOOKUP(A61, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B61  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A61="","",SUMPRODUCT(G$2:M$2,G61:M61)/SUM(G$2:M$2))   <- as written in E61  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2436317607
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A61="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A61,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A61,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A61,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A61,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A61,'Data sum…   <- as written in G61  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4201645484, H=0.2163153373, I=0.4695419909, J=0.4326696671, K=0.4877767715, L=-0.4310391603, M=-0.8393081468, N=-0.4812172632, O=-0.4811660528, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[62] D="Unsafe (FCDO)"
    A  =Countries!B136   <- as written in A62  (pattern 1 of 4 in this row)
        values: A=Palestine
    B  =VLOOKUP(A62, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B62  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A62="","",SUMPRODUCT(G$2:M$2,G62:M62)/SUM(G$2:M$2))   <- as written in E62  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2091043925
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A62="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A62,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A62,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A62,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A62,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A62,'Data sum…   <- as written in G62  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1051733566, H=-0.2303547078, I=-0.2538109875, J=0.4326696671, K=3.219754914, L=-1.438628937, M=0.9332805766, N=0.1378992683, O=0.1378724164, P=-0.5409549005, Q=-1.070679622
    F  EMPTY (no value, no formula)
[63]
    A  =Countries!B192   <- as written in A63  (pattern 1 of 4 in this row)
        values: A=Uruguay
    B  =VLOOKUP(A63, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B63  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A63="","",SUMPRODUCT(G$2:M$2,G63:M63)/SUM(G$2:M$2))   <- as written in E63  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2038275144
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A63="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A63,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A63,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A63,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A63,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A63,'Data sum…   <- as written in G63  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.333391208, H=-0.005479443711, I=-0.07216692233, J=0.4326696671, K=0.3503512075, L=1.309732964, M=0.7096292304, N=-0.01056399845, O=-0.0105859863, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[64]
    A  =Countries!B150   <- as written in A64  (pattern 1 of 4 in this row)
        values: A=Saint Lucia
    B  =VLOOKUP(A64, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B64  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A64="","",SUMPRODUCT(G$2:M$2,G64:M64)/SUM(G$2:M$2))   <- as written in E64  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.2036748163
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A64="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A64,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A64,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A64,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A64,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A64,'Data sum…   <- as written in G64  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.82671044, H=-0.1074154289, I=0.1777460571, J=0.4326696671, K=2.352543513, L=0.2197256789, M=0.7260067717, N=-0.203665544, O=-0.2036444751, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[65]
    A  =Countries!B37   <- as written in A65  (pattern 1 of 4 in this row)
        values: A=China
    B  =VLOOKUP(A65, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B65  (pattern 2 of 4 in this row)
        values: B=East Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A65="","",SUMPRODUCT(G$2:M$2,G65:M65)/SUM(G$2:M$2))   <- as written in E65  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1971735343
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A65="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A65,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A65,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A65,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A65,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A65,'Data sum…   <- as written in G65  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=2.415439082, H=-0.852332244, I=0.1900720528, J=0.4326696671, K=-0.766582075, L=-0.0065651693, M=-0.5598396398, N=-0.2448630036, O=-0.2448481619, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[66]
    A  =Countries!B118   <- as written in A66  (pattern 1 of 4 in this row)
        values: A=Morocco
    B  =VLOOKUP(A66, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B66  (pattern 2 of 4 in this row)
        values: B=North Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A66="","",SUMPRODUCT(G$2:M$2,G66:M66)/SUM(G$2:M$2))   <- as written in E66  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1971583063
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A66="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A66,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A66,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A66,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A66,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A66,'Data sum…   <- as written in G66  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8543118002, H=0.6800680613, I=0.4986217202, J=-1.153785779, K=-0.3213512938, L=-0.1952202764, M=2.207386525, N=-0.5072889739, O=-0.5072647004, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[67]
    A  =Countries!B98   <- as written in A67  (pattern 1 of 4 in this row)
        values: A=Liberia
    B  =VLOOKUP(A67, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B67  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A67="","",SUMPRODUCT(G$2:M$2,G67:M67)/SUM(G$2:M$2))   <- as written in E67  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1944115318
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A67="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A67,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A67,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A67,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A67,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A67,'Data sum…   <- as written in G67  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.07678087219, H=1.098252039, I=0.5885524409, J=-0.3605580559, K=-0.004431115725, L=-0.9712787852, M=-0.3734018604, N=-0.5804237019, O=-0.580466044, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[68]
    A  =Countries!B155   <- as written in A68  (pattern 1 of 4 in this row)
        values: A=Saudi Arabia
    B  =VLOOKUP(A68, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B68  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A68="","",SUMPRODUCT(G$2:M$2,G68:M68)/SUM(G$2:M$2))   <- as written in E68  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1936310475
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A68="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A68,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A68,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A68,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A68,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A68,'Data sum…   <- as written in G68  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8859157326, H=-0.2306347517, I=-0.4050793514, J=0.4326696671, K=-0.2070637075, L=0.04488622355, M=1.22761495, N=0.2635930871, O=0.263628571, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[69] D="Unsafe (FCDO)"
    A  =Countries!B82   <- as written in A69  (pattern 1 of 4 in this row)
        values: A=Iraq
    B  =VLOOKUP(A69, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B69  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A69="","",SUMPRODUCT(G$2:M$2,G69:M69)/SUM(G$2:M$2))   <- as written in E69  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1795985689
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A69="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A69,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A69,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A69,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A69,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A69,'Data sum…   <- as written in G69  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.114136221, H=-0.2303547078, I=0.3982348725, J=0.4326696671, K=-0.5204781314, L=-1.044168258, M=0.09510052396, N=-0.4220074614, O=-0.4219972011, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[70]
    A  =Countries!B73   <- as written in A70  (pattern 1 of 4 in this row)
        values: A=Guinea-Bissau
    B  =VLOOKUP(A70, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B70  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A70="","",SUMPRODUCT(G$2:M$2,G70:M70)/SUM(G$2:M$2))   <- as written in E70  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1762060227
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A70="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A70,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A70,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A70,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A70,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A70,'Data sum…   <- as written in G70  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.4005712108, H=1.098252039, I=0.5865587376, J=-0.3605580559, K=-0.2883972045, L=-0.8301447562, M=0.5757365055, N=-0.5708633048, O=-0.5709024985, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[71]
    A  =Countries!B110   <- as written in A71  (pattern 1 of 4 in this row)
        values: A=Mauritania
    B  =VLOOKUP(A71, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B71  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A71="","",SUMPRODUCT(G$2:M$2,G71:M71)/SUM(G$2:M$2))   <- as written in E71  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1671089645
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A71="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A71,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A71,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A71,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A71,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A71,'Data sum…   <- as written in G71  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.1670167654, H=1.657981414, I=0.5449551115, J=-0.3605580559, K=-0.4419492377, L=-0.9755664012, M=-1.79526287, N=-0.5402192303, O=-0.5402455255, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[72]
    A  =Countries!B196   <- as written in A72  (pattern 1 of 4 in this row)
        values: A=Vietnam
    B  =VLOOKUP(A72, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B72  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A72="","",SUMPRODUCT(G$2:M$2,G72:M72)/SUM(G$2:M$2))   <- as written in E72  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1658272705
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A72="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A72,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A72,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A72,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A72,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A72,'Data sum…   <- as written in G72  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8697565493, H=-0.855692771, I=0.4739587285, J=0.4326696671, K=0.2879487831, L=0.3450193485, M=0.4179716485, N=-0.4862745747, O=-0.4862606518, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[73]
    A  =Countries!B40   <- as written in A73  (pattern 1 of 4 in this row)
        values: A=Congo
    B  =VLOOKUP(A73, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B73  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A73="","",SUMPRODUCT(G$2:M$2,G73:M73)/SUM(G$2:M$2))   <- as written in E73  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.159074125
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A73="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A73,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A73,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A73,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A73,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A73,'Data sum…   <- as written in G73  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3164160917, H=0.7674417629, I=0.5251499623, J=-0.3605580559, K=-0.5919955167, L=-1.112770115, M=0.6700280253, N=-0.5281186312, O=-0.5280899911, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[74]
    A  =Countries!B171   <- as written in A74  (pattern 1 of 4 in this row)
        values: A=Suriname
    B  =VLOOKUP(A74, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B74  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A74="","",SUMPRODUCT(G$2:M$2,G74:M74)/SUM(G$2:M$2))   <- as written in E74  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1544557873
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A74="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A74,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A74,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A74,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A74,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A74,'Data sum…   <- as written in G74  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.020357693, H=0.4801167056, I=0.4177469671, J=0.4326696671, K=-0.08155770774, L=0.2335413306, M=0.09756460367, N=-0.392541117, O=-0.3925021542, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[75]
    A  =Countries!B86   <- as written in A75  (pattern 1 of 4 in this row)
        values: A=Jamaica
    B  =VLOOKUP(A75, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B75  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A75="","",SUMPRODUCT(G$2:M$2,G75:M75)/SUM(G$2:M$2))   <- as written in E75  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1438160269
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A75="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A75,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A75,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A75,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A75,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A75,'Data sum…   <- as written in G75  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.4252580234, H=-0.1074154289, I=0.4114427925, J=0.4326696671, K=-0.07945425523, L=0.2121032503, M=0.836509995, N=-0.4208066386, O=-0.420835275, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[76]
    A  =Countries!B185   <- as written in A76  (pattern 1 of 4 in this row)
        values: A=Turkmenistan
    B  =VLOOKUP(A76, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B76  (pattern 2 of 4 in this row)
        values: B=Central Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A76="","",SUMPRODUCT(G$2:M$2,G76:M76)/SUM(G$2:M$2))   <- as written in E76  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.134820516
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A76="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A76,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A76,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A76,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A76,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A76,'Data sum…   <- as written in G76  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.108272344, H=-0.3600150406, I=0.3195754462, J=0.4326696671, K=-2.386240507, L=0.08776238425, M=3.086056603, N=-0.3512512864, O=-0.3512090886, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[77]
    A  =Countries!B81   <- as written in A77  (pattern 1 of 4 in this row)
        values: A=Iran
    B  =VLOOKUP(A77, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B77  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A77="","",SUMPRODUCT(G$2:M$2,G77:M77)/SUM(G$2:M$2))   <- as written in E77  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1288518862
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A77="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A77,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A77,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A77,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A77,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A77,'Data sum…   <- as written in G77  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1051733566, H=-0.2844031835, I=0.4575803553, J=0.4326696671, K=-1.042134354, L=-0.7997741423, M=1.952215376, N=-0.4689781076, O=-0.4690105183, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[78]
    A  =Countries!B183   <- as written in A78  (pattern 1 of 4 in this row)
        values: A=Tunisia
    B  =VLOOKUP(A78, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B78  (pattern 2 of 4 in this row)
        values: B=North Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A78="","",SUMPRODUCT(G$2:M$2,G78:M78)/SUM(G$2:M$2))   <- as written in E78  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1279122018
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A78="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A78,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A78,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A78,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A78,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A78,'Data sum…   <- as written in G78  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3681969266, H=0.7237549121, I=0.493069562, J=-1.153785779, K=-0.2309028359, L=-0.1266184193, M=1.952181358, N=-0.5010308397, O=-0.5010081753, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[79] D="Unsafe (FCDO)"
    A  =Countries!B75   <- as written in A79  (pattern 1 of 4 in this row)
        values: A=Haiti
    B  =VLOOKUP(A79, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B79  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A79="","",SUMPRODUCT(G$2:M$2,G79:M79)/SUM(G$2:M$2))   <- as written in E79  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1267129936
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A79="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A79,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A79,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A79,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A79,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A79,'Data sum…   <- as written in G79  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4067635426, H=-0.1074154289, I=0.5552993365, J=0.4326696671, K=0.2739257664, L=-1.683023053, M=-0.07641833518, N=-0.5543058057, O=-0.5542780175, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[80]
    A  =Countries!B195   <- as written in A80  (pattern 1 of 4 in this row)
        values: A=Venezuela
    B  =VLOOKUP(A80, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B80  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A80="","",SUMPRODUCT(G$2:M$2,G80:M80)/SUM(G$2:M$2))   <- as written in E80  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1244360237
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A80="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A80,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A80,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A80,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A80,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A80,'Data sum…   <- as written in G80  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.2574713209, H=0.4801167056, I=0.300630946, J=0.4326696671, K=-2.185010217, L=-1.061318723, M=0.4310016618, N=-0.3362179085, O=-0.3361934283, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[81]
    A  =Countries!B20   <- as written in A81  (pattern 1 of 4 in this row)
        values: A=Benin
    B  =VLOOKUP(A81, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B81  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A81="","",SUMPRODUCT(G$2:M$2,G81:M81)/SUM(G$2:M$2))   <- as written in E81  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1219867892
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A81="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A81,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A81,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A81,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A81,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A81,'Data sum…   <- as written in G81  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4892887431, H=0.3675390516, I=0.5701322726, J=-0.3605580559, K=-1.014789471, L=-0.353862071, M=0.7876303801, N=-0.5673070219, O=-0.5673273413, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[82]
    A  =Countries!B176   <- as written in A82  (pattern 1 of 4 in this row)
        values: A=Tajikistan
    B  =VLOOKUP(A82, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B82  (pattern 2 of 4 in this row)
        values: B=Central Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A82="","",SUMPRODUCT(G$2:M$2,G82:M82)/SUM(G$2:M$2))   <- as written in E82  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1183334746
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A82="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A82,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A82,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A82,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A82,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A82,'Data sum…   <- as written in G82  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4056096811, H=-0.3600150406, I=0.5777806045, J=0.4326696671, K=-1.463526006, L=-0.3667249192, M=1.119103906, N=-0.5734958779, O=-0.5734944875, P=1.839246662, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[83]
    A  =Countries!B116   <- as written in A83  (pattern 1 of 4 in this row)
        values: A=Mongolia
    B  =VLOOKUP(A83, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B83  (pattern 2 of 4 in this row)
        values: B=East Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A83="","",SUMPRODUCT(G$2:M$2,G83:M83)/SUM(G$2:M$2))   <- as written in E83  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.1145793777
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A83="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A83,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A83,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A83,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A83,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A83,'Data sum…   <- as written in G83  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.1234293088, H=-0.1835873739, I=0.4449631807, J=0.4326696671, K=0.2234429061, L=0.5808382324, M=-0.7433831251, N=-0.455561222, O=-0.4556036788, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[84]
    A  =Countries!B154   <- as written in A84  (pattern 1 of 4 in this row)
        values: A=Sao Tome and Principe
    B  =VLOOKUP(A84, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B84  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A84="","",SUMPRODUCT(G$2:M$2,G84:M84)/SUM(G$2:M$2))   <- as written in E84  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.100738179
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A84="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A84,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A84,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A84,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A84,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A84,'Data sum…   <- as written in G84  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.304941585, H=1.098252039, I=0.5339351813, J=-0.3605580559, K=-0.1039945345, L=-0.1823574282, M=0.7660140667, N=-0.4523051447, O=-0.4522966584, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[85]
    A  =Countries!B138   <- as written in A85  (pattern 1 of 4 in this row)
        values: A=Papua New Guinea
    B  =VLOOKUP(A85, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B85  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A85="","",SUMPRODUCT(G$2:M$2,G85:M85)/SUM(G$2:M$2))   <- as written in E85  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.09893835299
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A85="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A85,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A85,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A85,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A85,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A85,'Data sum…   <- as written in G85  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.242697807, H=-0.1205637203, I=0.5095329873, J=0.4326696671, K=0.1484197666, L=-0.6239818835, M=-0.9049565099, N=-0.5143553543, O=-0.5143256358, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[86]
    A  =Countries!B4   <- as written in A86  (pattern 1 of 4 in this row)
        values: A=Algeria
    B  =VLOOKUP(A86, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B86  (pattern 2 of 4 in this row)
        values: B=North Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A86="","",SUMPRODUCT(G$2:M$2,G86:M86)/SUM(G$2:M$2))   <- as written in E86  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.09869419221
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A86="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A86,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A86,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A86,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A86,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A86,'Data sum…   <- as written in G86  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.041367065, H=0.7708022899, I=0.4457077951, J=-1.153785779, K=-0.1621900539, L=-0.1866450443, M=-0.08120849492, N=-0.4624428604, O=-0.4623964775, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[87] D="Unsafe (FCDO)"
    A  =Countries!B34   <- as written in A87  (pattern 1 of 4 in this row)
        values: A=Central African Republic
    B  =VLOOKUP(A87, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B87  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A87="","",SUMPRODUCT(G$2:M$2,G87:M87)/SUM(G$2:M$2))   <- as written in E87  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.09586309024
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A87="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A87,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A87,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A87,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A87,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A87,'Data sum…   <- as written in G87  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1546483509, H=1.098252039, I=0.5995107643, J=-0.3605580559, K=-0.7455475499, L=-1.700173517, M=-0.5828591957, N=-0.5904690465, O=-0.5904764842, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[88]
    A  =Countries!B74   <- as written in A88  (pattern 1 of 4 in this row)
        values: A=Guyana
    B  =VLOOKUP(A88, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B88  (pattern 2 of 4 in this row)
        values: B=Latin America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A88="","",SUMPRODUCT(G$2:M$2,G88:M88)/SUM(G$2:M$2))   <- as written in E88  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.07900156447
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A88="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A88,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A88,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A88,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A88,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A88,'Data sum…   <- as written in G88  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.8760995801, H=0.4801167056, I=0.004790445093, J=0.4326696671, K=-1.061766577, L=0.2163908664, M=0.5673808341, N=-0.05268516792, O=-0.05268346234, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[89]
    A  =Countries!B59   <- as written in A89  (pattern 1 of 4 in this row)
        values: A=Eswatini
    B  =VLOOKUP(A89, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B89  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A89="","",SUMPRODUCT(G$2:M$2,G89:M89)/SUM(G$2:M$2))   <- as written in E89  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.07686528161
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A89="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A89,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A89,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A89,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A89,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A89,'Data sum…   <- as written in G89  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.5865993753, H=1.098252039, I=0.4803878133, J=-0.3605580559, K=-1.470537515, L=-0.5725304906, M=0.667064207, N=-0.4742432538, O=-0.4741944963, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[90]
    A  =Countries!B178   <- as written in A90  (pattern 1 of 4 in this row)
        values: A=Thailand
    B  =VLOOKUP(A90, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B90  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A90="","",SUMPRODUCT(G$2:M$2,G90:M90)/SUM(G$2:M$2))   <- as written in E90  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.06630557809
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A90="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A90,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A90,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A90,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A90,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A90,'Data sum…   <- as written in G90  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9590520657, H=-0.7279927455, I=0.3824692825, J=0.4326696671, K=-1.079996499, L=-0.08374225857, M=0.2462445283, N=-0.4083596483, O=-0.4084116038, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[91]
    A  =Countries!B106   <- as written in A91  (pattern 1 of 4 in this row)
        values: A=Maldives
    B  =VLOOKUP(A91, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B91  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A91="","",SUMPRODUCT(G$2:M$2,G91:M91)/SUM(G$2:M$2))   <- as written in E91  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.06607139213
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A91="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A91,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A91,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A91,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A91,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A91,'Data sum…   <- as written in G91  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.143074769, H=0.456256964, I=0.2195786947, J=0.4326696671, K=0.2676154088, L=0.1692270896, M=-0.7018435318, N=-0.2093925451, O=-0.2093647266, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[92]
    A  =Countries!B166   <- as written in A92  (pattern 1 of 4 in this row)
        values: A=South Korea
    B  =VLOOKUP(A92, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B92  (pattern 2 of 4 in this row)
        values: B=East Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A92="","",SUMPRODUCT(G$2:M$2,G92:M92)/SUM(G$2:M$2))   <- as written in E92  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.06530792197
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A92="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A92,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A92,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A92,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A92,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A92,'Data sum…   <- as written in G92  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.124511167, H=-0.9691105567, I=-0.470225369, J=0.4326696671, K=0.1820750068, L=1.476949991, M=-0.1385713487, N=0.318877122, O=0.3188647497, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[93]
    A  =Countries!B149   <- as written in A93  (pattern 1 of 4 in this row)
        values: A=Saint Kitts and Nevis
    B  =VLOOKUP(A93, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B93  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A93="","",SUMPRODUCT(G$2:M$2,G93:M93)/SUM(G$2:M$2))   <- as written in E93  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.06262884756
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A93="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A93,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A93,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A93,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A93,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A93,'Data sum…   <- as written in G93  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.82671044, H=-0.1074154289, I=-0.0753247322, J=0.4326696671, K=1.955285472, L=0.2197256789, M=-0.4241397085, N=0.01222854227, O=0.01220564085, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[94]
    A  =Countries!B163   <- as written in A94  (pattern 1 of 4 in this row)
        values: A=Solomon Islands
    B  =VLOOKUP(A94, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B94  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A94="","",SUMPRODUCT(G$2:M$2,G94:M94)/SUM(G$2:M$2))   <- as written in E94  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.05998540315
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A94="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A94,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A94,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A94,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A94,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A94,'Data sum…   <- as written in G94  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.8176700045, H=-0.1205637203, I=0.5414319233, J=0.4326696671, K=-0.2575465677, L=-0.5725304906, M=1.181167622, N=-0.5145170036, O=-0.5145043937, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[95]
    A  =Countries!B39   <- as written in A95  (pattern 1 of 4 in this row)
        values: A=Comoros
    B  =VLOOKUP(A95, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B95  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A95="","",SUMPRODUCT(G$2:M$2,G95:M95)/SUM(G$2:M$2))   <- as written in E95  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.05837527757
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A95="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A95,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A95,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A95,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A95,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A95,'Data sum…   <- as written in G95  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7610302506, H=1.301765554, I=0.5641123372, J=-0.3605580559, K=-0.8254787453, L=-0.7483227495, M=-0.6394205003, N=-0.5373095443, O=-0.5372960208, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[96]
    A  =Countries!B175   <- as written in A96  (pattern 1 of 4 in this row)
        values: A=Taiwan
    B  =VLOOKUP(A96, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B96  (pattern 2 of 4 in this row)
        values: B=East Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A96="","",SUMPRODUCT(G$2:M$2,G96:M96)/SUM(G$2:M$2))   <- as written in E96  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.05837377725
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A96="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A96,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A96,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A96,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A96,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A96,'Data sum…   <- as written in G96  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.124511167, H=-0.9691105567, I=-0.08992808931, J=0.4326696671, K=0.717053095, L=0.5250992234, M=-0.682319538, N=-0.00557596522, O=-0.005580766221, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[97]
    A  =Countries!B61   <- as written in A97  (pattern 1 of 4 in this row)
        values: A=Fiji
    B  =VLOOKUP(A97, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B97  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A97="","",SUMPRODUCT(G$2:M$2,G97:M97)/SUM(G$2:M$2))   <- as written in E97  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.05457459114
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A97="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A97,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A97,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A97,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A97,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A97,'Data sum…   <- as written in G97  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7751183049, H=-0.1205637203, I=0.4345675429, J=0.4326696671, K=0.2984660456, L=-0.09231749071, M=0.2085632141, N=-0.4259794138, O=-0.426019253, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[98]
    A  =Countries!B144   <- as written in A98  (pattern 1 of 4 in this row)
        values: A=Puerto Rico
    B  =VLOOKUP(A98, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B98  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A98="","",SUMPRODUCT(G$2:M$2,G98:M98)/SUM(G$2:M$2))   <- as written in E98  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.04649001296
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A98="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A98,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A98,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A98,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A98,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A98,'Data sum…   <- as written in G98  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.4959874733, H=-0.1074154289, I=-0.5663781228, J=0.4326696671, K=0, L=0.2197256789, M=1.649973943, N=0.415497173, O=0.4154833731, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[99] D="TaRL Africa"
    A  =Countries!B159   <- as written in A99  (pattern 1 of 4 in this row)
        values: A=Sierra Leone
    B  =VLOOKUP(A99, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B99  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A99="","",SUMPRODUCT(G$2:M$2,G99:M99)/SUM(G$2:M$2))   <- as written in E99  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.04553935578
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A99="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A99,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A99,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A99,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A99,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A99,'Data sum…   <- as written in G99  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3451159594, H=1.098252039, I=0.5978798516, J=-2.740241225, K=1.271663407, L=-0.7869112941, M=4.238643874, N=-0.5903304901, O=-0.5902977263, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[100]
    A  =Countries!B181   <- as written in A100  (pattern 1 of 4 in this row)
        values: A=Tonga
    B  =VLOOKUP(A100, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B100  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A100="","",SUMPRODUCT(G$2:M$2,G100:M100)/SUM(G$2:M$2))   <- as written in E100  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.04286912275
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A100="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A100,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A100,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A100,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A100,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A100,'Da…   <- as written in G100  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.712799138, H=-0.1205637203, I=0.4571379071, J=0.4326696671, K=3.368104408, L=-0.277542505, M=-0.7905131517, N=-0.2660621448, O=-0.2660309683, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[101]
    A  =Countries!B151   <- as written in A101  (pattern 1 of 4 in this row)
        values: A=Saint Vincent and the Grenadines
    B  =VLOOKUP(A101, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B101  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A101="","",SUMPRODUCT(G$2:M$2,G101:M101)/SUM(G$2:M$2))   <- as written in E101  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.04203869014
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A101="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A101,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A101,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A101,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A101,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A101,'Da…   <- as written in G101  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.82671044, H=-0.1074154289, I=0.3026665897, J=0.4326696671, K=0, L=0.2197256789, M=0.3707142671, N=-0.3102385687, O=-0.3102735386, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[102]
    A  =Countries!B89   <- as written in A102  (pattern 1 of 4 in this row)
        values: A=Kazakhstan
    B  =VLOOKUP(A102, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B102  (pattern 2 of 4 in this row)
        values: B=Central Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A102="","",SUMPRODUCT(G$2:M$2,G102:M102)/SUM(G$2:M$2))   <- as written in E102  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.02948354032
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A102="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A102,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A102,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A102,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A102,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A102,'Da…   <- as written in G102  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6372803018, H=-1.400098143, I=0.2294971636, J=0.4326696671, K=-0.4089951484, L=0.2764174914, M=2.254471691, N=-0.2772159414, O=-0.2772033345, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[103]
    A  =Countries!B96   <- as written in A103  (pattern 1 of 4 in this row)
        values: A=Lebanon
    B  =VLOOKUP(A103, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B103  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A103="","",SUMPRODUCT(G$2:M$2,G103:M103)/SUM(G$2:M$2))   <- as written in E103  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.01841061538
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A103="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A103,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A103,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A103,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A103,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A103,'Da…   <- as written in G103  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.00441262141, H=-0.2303547078, I=0.4858405991, J=0.4326696671, K=0.4148570845, L=-1.219960517, M=-0.7622539732, N=-0.4919784831, O=-0.4919809033, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[104]
    A  =Countries!B188   <- as written in A104  (pattern 1 of 4 in this row)
        values: A=Ukraine
    B  =VLOOKUP(A104, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B104  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A104="","",SUMPRODUCT(G$2:M$2,G104:M104)/SUM(G$2:M$2))   <- as written in E104  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.01473259398
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A104="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A104,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A104,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A104,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A104,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A104,'Da…   <- as written in G104  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.7011068475, H=-0.848971717, I=0.4606751019, J=0.4326696671, K=0.240971677, L=-1.237110982, M=0.1633745523, N=-0.474589645, O=-0.4746413909, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[105]
    A  =Countries!B131   <- as written in A105  (pattern 1 of 4 in this row)
        values: A=North Macedonia
    B  =VLOOKUP(A105, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B105  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A105="","",SUMPRODUCT(G$2:M$2,G105:M105)/SUM(G$2:M$2))   <- as written in E105  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=0.000345675865
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A105="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A105,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A105,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A105,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A105,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A105,'Da…   <- as written in G105  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7494409479, H=-0.1802268469, I=0.3633098907, J=0.4326696671, K=-0.02546564082, L=0.982305503, M=-1.029594213, N=-0.3666541482, O=-0.3666716435, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[106]
    A  =Countries!B92   <- as written in A106  (pattern 1 of 4 in this row)
        values: A=Kuwait
    B  =VLOOKUP(A106, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B106  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A106="","",SUMPRODUCT(G$2:M$2,G106:M106)/SUM(G$2:M$2))   <- as written in E106  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.001955265264
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A106="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A106,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A106,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A106,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A106,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A106,'Da…   <- as written in G106  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2444343394, H=0.1961521754, I=-0.819216966, J=0.4326696671, K=-0.6109265893, L=0.6408648573, M=-0.02412203736, N=0.6249021975, O=0.6248982061, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[107] D="TaRL Africa"
    A  =Countries!B6   <- as written in A107  (pattern 1 of 4 in this row)
        values: A=Angola
    B  =VLOOKUP(A107, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B107  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A107="","",SUMPRODUCT(G$2:M$2,G107:M107)/SUM(G$2:M$2))   <- as written in E107  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.01140014348
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A107="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A107,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A107,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A107,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A107,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A107,'Da…   <- as written in G107  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9881001133, H=1.098252039, I=0.5156379394, J=-1.153785779, K=-0.9790307784, L=-0.9155397762, M=-1.454905968, N=-0.5220221462, O=-0.5220122238, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[108]
    A  =Countries!B45   <- as written in A108  (pattern 1 of 4 in this row)
        values: A=Cuba
    B  =VLOOKUP(A108, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B108  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A108="","",SUMPRODUCT(G$2:M$2,G108:M108)/SUM(G$2:M$2))   <- as written in E108  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.01146886258
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A108="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A108,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A108,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A108,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A108,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A108,'Da…   <- as written in G108  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1170204398, H=-0.620455882, I=0.08216064717, J=0.4326696671, K=-0.8121568794, L=0.2206784824, M=0.6756048513, N=-0.1488202713, O=-0.148855191, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[109]
    A  =Countries!B152   <- as written in A109  (pattern 1 of 4 in this row)
        values: A=Samoa
    B  =VLOOKUP(A109, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B109  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A109="","",SUMPRODUCT(G$2:M$2,G109:M109)/SUM(G$2:M$2))   <- as written in E109  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.01169333505
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A109="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A109,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A109,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A109,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A109,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A109,'Da…   <- as written in G109  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.351039278, H=-0.1205637203, I=0.4884633606, J=0.4326696671, K=0, L=0.01487291105, M=0.5807562867, N=-0.4045493451, O=-0.4045683098, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[110]
    A  =Countries!B133   <- as written in A110  (pattern 1 of 4 in this row)
        values: A=Oman
    B  =VLOOKUP(A110, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B110  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A110="","",SUMPRODUCT(G$2:M$2,G110:M110)/SUM(G$2:M$2))   <- as written in E110  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.01524320517
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A110="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A110,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A110,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A110,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A110,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A110,'Da…   <- as written in G110  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.09683342412, H=-0.08949261834, I=-0.2246768056, J=0.4326696671, K=-1.004272209, L=0.7223295627, M=-0.5109685294, N=0.1153145623, O=0.1153489261, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[111]
    A  =Countries!B91   <- as written in A111  (pattern 1 of 4 in this row)
        values: A=Kiribati
    B  =VLOOKUP(A111, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B111  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A111="","",SUMPRODUCT(G$2:M$2,G111:M111)/SUM(G$2:M$2))   <- as written in E111  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.02172390885
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A111="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A111,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A111,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A111,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A111,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A111,'Da…   <- as written in G111  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.59775125, H=-0.1205637203, I=0.5448208358, J=0.4326696671, K=0, L=-0.277542505, M=1.151318953, N=-0.3861906117, O=-0.3861562502, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[112] D="Unsafe (FCDO)"
    A  =Countries!B167   <- as written in A112  (pattern 1 of 4 in this row)
        values: A=South Sudan
    B  =VLOOKUP(A112, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B112  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A112="","",SUMPRODUCT(G$2:M$2,G112:M112)/SUM(G$2:M$2))   <- as written in E112  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.02394661229
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A112="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A112,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A112,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A112,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A112,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A112,'Da…   <- as written in G112  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.05939158321, H=1.098252039, I=0.5276215768, J=-0.3605580559, K=-1.780446185, L=-1.918841937, M=-0.4838923269, N=-0.5269639939, O=-0.5270174439, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[113]
    A  =Countries!B113   <- as written in A113  (pattern 1 of 4 in this row)
        values: A=Micronesia (Federated States of)
    B  =VLOOKUP(A113, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B113  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A113="","",SUMPRODUCT(G$2:M$2,G113:M113)/SUM(G$2:M$2))   <- as written in E113  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.02489159002
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A113="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A113,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A113,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A113,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A113,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A113,'Da…   <- as written in G113  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.607732314, H=-0.1205637203, I=0.4877622764, J=0.4326696671, K=0, L=-0.1137555711, M=1.090968893, N=-0.3340010048, O=-0.3339589551, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[114]
    A  =Countries!B158   <- as written in A114  (pattern 1 of 4 in this row)
        values: A=Seychelles
    B  =VLOOKUP(A114, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B114  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A114="","",SUMPRODUCT(G$2:M$2,G114:M114)/SUM(G$2:M$2))   <- as written in E114  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.03232239042
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A114="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A114,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A114,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A114,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A114,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A114,'Da…   <- as written in G114  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.932913474, H=1.098252039, I=0.03933387052, J=-0.3605580559, K=1.045191686, L=0.5679753841, M=-0.6026938162, N=0.2155370818, O=0.2155427066, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[115]
    A  =Countries!B67   <- as written in A115  (pattern 1 of 4 in this row)
        values: A=Germany
    B  =VLOOKUP(A115, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B115  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A115="","",SUMPRODUCT(G$2:M$2,G115:M115)/SUM(G$2:M$2))   <- as written in E115  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.03334530291
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A115="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A115,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A115,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A115,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A115,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A115,'Da…   <- as written in G115  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9743602281, H=-1.279119171, I=-1.016453996, J=0.4326696671, K=2.031710913, L=1.725631723, M=-0.9857539392, N=0.7850273012, O=0.7850652486, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[116] D="TaRL Africa"
    A  =Countries!B165   <- as written in A116  (pattern 1 of 4 in this row)
        values: A=South Africa
    B  =VLOOKUP(A116, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B116  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A116="","",SUMPRODUCT(G$2:M$2,G116:M116)/SUM(G$2:M$2))   <- as written in E116  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.04656555682
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A116="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A116,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A116,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A116,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A116,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A116,'Da…   <- as written in G116  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.138120683, H=1.153902366, I=0.3873739556, J=-2.740241225, K=0.717053095, L=-0.229521205, M=1.332352122, N=-0.4127703628, O=-0.4127911713, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[117]
    A  =Countries!B63   <- as written in A117  (pattern 1 of 4 in this row)
        values: A=France
    B  =VLOOKUP(A117, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B117  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A117="","",SUMPRODUCT(G$2:M$2,G117:M117)/SUM(G$2:M$2))   <- as written in E117  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.05399194309
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A117="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A117,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A117,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A117,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A117,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A117,'Da…   <- as written in G117  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9922705041, H=-1.252234955, I=-0.7543796991, J=0.4326696671, K=1.168594234, L=1.541264232, M=-0.9797299891, N=0.5614202376, O=0.5614391658, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[118]
    A  =Countries!B16   <- as written in A118  (pattern 1 of 4 in this row)
        values: A=Barbados
    B  =VLOOKUP(A118, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B118  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A118="","",SUMPRODUCT(G$2:M$2,G118:M118)/SUM(G$2:M$2))   <- as written in E118  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.05525126438
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A118="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A118,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A118,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A118,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A118,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A118,'Da…   <- as written in G118  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.59460669, H=-0.1074154289, I=-0.08017159919, J=0.4326696671, K=1.045191686, L=0.8380951966, M=-0.1616206704, N=0.1458893585, O=0.1459165201, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[119] D="TaRL Africa"
    A  =Countries!B164   <- as written in A119  (pattern 1 of 4 in this row)
        values: A=Somalia
    B  =VLOOKUP(A119, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B119  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A119="","",SUMPRODUCT(G$2:M$2,G119:M119)/SUM(G$2:M$2))   <- as written in E119  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.06797372293
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A119="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A119,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A119,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A119,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A119,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A119,'Da…   <- as written in G119  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6767080583, H=1.098252039, I=0.5939878446, J=-1.153785779, K=0.3195005707, L=-2.017457106, M=-1.975933535, N=-0.5882752356, O=-0.588242011, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[120]
    A  =Countries!B13   <- as written in A120  (pattern 1 of 4 in this row)
        values: A=Bahamas
    B  =VLOOKUP(A120, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B120  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A120="","",SUMPRODUCT(G$2:M$2,G120:M120)/SUM(G$2:M$2))   <- as written in E120  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.09398587309
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A120="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A120,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A120,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A120,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A120,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A120,'Da…   <- as written in G120  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.82671044, H=-0.1074154289, I=-0.458398402, J=0.4326696671, K=0, L=0.6966038663, M=-0.4340559557, N=0.3390139969, O=0.338975009, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[121]
    A  =Countries!B189   <- as written in A121  (pattern 1 of 4 in this row)
        values: A=United Arab Emirates
    B  =VLOOKUP(A121, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B121  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A121="","",SUMPRODUCT(G$2:M$2,G121:M121)/SUM(G$2:M$2))   <- as written in E121  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.09899825508
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A121="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A121,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A121,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A121,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A121,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A121,'Da…   <- as written in G121  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.07017677374, H=-0.3751374121, I=-1.183434542, J=0.4326696671, K=-0.4160066567, L=1.266856804, M=0.2704738494, N=0.9328670638, O=0.9328979989, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[122]
    A  =Countries!B56   <- as written in A122  (pattern 1 of 4 in this row)
        values: A=Equatorial Guinea
    B  =VLOOKUP(A122, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B122  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A122="","",SUMPRODUCT(G$2:M$2,G122:M122)/SUM(G$2:M$2))   <- as written in E122  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1040268701
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A122="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A122,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A122,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A122,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A122,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A122,'Da…   <- as written in G122  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.5073310792, H=1.098252039, I=0.3443479172, J=-0.3605580559, K=-1.378686755, L=-0.8340750709, M=-1.750933162, N=-0.3610657036, O=-0.3610407709, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[123]
    A  =Countries!B114   <- as written in A123  (pattern 1 of 4 in this row)
        values: A=Moldova
    B  =VLOOKUP(A123, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B123  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A123="","",SUMPRODUCT(G$2:M$2,G123:M123)/SUM(G$2:M$2))   <- as written in E123  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.104232157
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A123="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A123,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A123,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A123,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A123,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A123,'Da…   <- as written in G123  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.54828217, H=-1.171582308, I=0.4225504104, J=0.4326696671, K=0.9049615192, L=-0.01942801751, M=0.6066078412, N=-0.4263488977, O=-0.4263767687, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[124]
    A  =Countries!B87   <- as written in A124  (pattern 1 of 4 in this row)
        values: A=Japan
    B  =VLOOKUP(A124, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B124  (pattern 2 of 4 in this row)
        values: B=East Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A124="","",SUMPRODUCT(G$2:M$2,G124:M124)/SUM(G$2:M$2))   <- as written in E124  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.110677441
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A124="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A124,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A124,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A124,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A124,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A124,'Da…   <- as written in G124  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.081523728, H=-1.40345867, I=-0.5245222217, J=0.4326696671, K=0.5557884026, L=1.459799527, M=-1.287484039, N=0.365224264, O=0.3652524144, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[125]
    A  =Countries!B41   <- as written in A125  (pattern 1 of 4 in this row)
        values: A=Cook Islands
    B  =VLOOKUP(A125, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B125  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A125="","",SUMPRODUCT(G$2:M$2,G125:M125)/SUM(G$2:M$2))   <- as written in E125  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1211624741
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A125="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A125,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A125,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A125,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A125,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A125,'Da…   <- as written in G125  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.607732314, H=-0.1205637203, I=0.4324595903, J=0.4326696671, K=0, L=-0.277542505, M=-0.0659082419, N=-0.2868225239, O=-0.286856259, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[126]
    A  =Countries!B129   <- as written in A126  (pattern 1 of 4 in this row)
        values: A=Niue
    B  =VLOOKUP(A126, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B126  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A126="","",SUMPRODUCT(G$2:M$2,G126:M126)/SUM(G$2:M$2))   <- as written in E126  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1211624741
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A126="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A126,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A126,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A126,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A126,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A126,'Da…   <- as written in G126  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.607732314, H=-0.1205637203, I=0.4324595903, J=0.4326696671, K=0, L=-0.277542505, M=-0.0659082419, N=-0.2868225239, O=-0.286856259, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[127]
    A  =Countries!B142   <- as written in A127  (pattern 1 of 4 in this row)
        values: A=Poland
    B  =VLOOKUP(A127, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B127  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A127="","",SUMPRODUCT(G$2:M$2,G127:M127)/SUM(G$2:M$2))   <- as written in E127  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1230694658
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A127="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A127,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A127,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A127,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A127,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A127,'Da…   <- as written in G127  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.622482816, H=-1.396737616, I=-0.01304615836, J=0.4326696671, K=-0.07594850105, L=0.9667236787, M=-0.4920268813, N=-0.07028184069, O=-0.07029111155, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[128]
    A  =Countries!B174   <- as written in A128  (pattern 1 of 4 in this row)
        values: A=Syria
    B  =VLOOKUP(A128, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B128  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A128="","",SUMPRODUCT(G$2:M$2,G128:M128)/SUM(G$2:M$2))   <- as written in E128  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1334717512
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A128="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A128,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A128,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A128,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A128,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A128,'Da…   <- as written in G128  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1051733566, H=-0.2303547078, I=-0.2538109875, J=0.4326696671, K=-1.76011281, L=-1.880253392, M=1.21201557, N=0.1378992683, O=0.1378724164, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[129] D="TaRL Africa"
    A  =Countries!B90   <- as written in A129  (pattern 1 of 4 in this row)
        values: A=Kenya
    B  =VLOOKUP(A129, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B129  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A129="","",SUMPRODUCT(G$2:M$2,G129:M129)/SUM(G$2:M$2))   <- as written in E129  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.135466595
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A129="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A129,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A129,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A129,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A129,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A129,'Da…   <- as written in G129  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.207797479, H=1.098252039, I=0.5435523989, J=-2.740241225, K=0.1960980235, L=-0.9541283209, M=0.9435455083, N=-0.5460616952, O=-0.546055156, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[130]
    A  =Countries!B27   <- as written in A130  (pattern 1 of 4 in this row)
        values: A=Bulgaria
    B  =VLOOKUP(A130, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B130  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A130="","",SUMPRODUCT(G$2:M$2,G130:M130)/SUM(G$2:M$2))   <- as written in E130  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.13738952
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A130="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A130,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A130,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A130,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A130,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A130,'Da…   <- as written in G130  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2319596998, H=-1.289200752, I=0.1461729377, J=0.4326696671, K=1.330560077, L=0.6365772413, M=-0.6212102393, N=-0.1989084382, O=-0.1989073918, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[131]
    A  =Countries!B143   <- as written in A131  (pattern 1 of 4 in this row)
        values: A=Portugal
    B  =VLOOKUP(A131, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B131  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A131="","",SUMPRODUCT(G$2:M$2,G131:M131)/SUM(G$2:M$2))   <- as written in E131  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1390433676
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A131="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A131,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A131,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A131,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A131,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A131,'Da…   <- as written in G131  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.01376489607, H=-1.363132346, I=-0.2065555549, J=0.4326696671, K=1.059915854, L=1.644167018, M=-0.8024585727, N=0.0988032486, O=0.09881382403, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[132]
    A  =Countries!B66   <- as written in A132  (pattern 1 of 4 in this row)
        values: A=Georgia
    B  =VLOOKUP(A132, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B132  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A132="","",SUMPRODUCT(G$2:M$2,G132:M132)/SUM(G$2:M$2))   <- as written in E132  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.141575521
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A132="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A132,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A132,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A132,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A132,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A132,'Da…   <- as written in G132  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2531571604, H=-1.010277012, I=0.3885998649, J=0.4326696671, K=0.1701554426, L=-0.2166583568, M=-0.2156859042, N=-0.4053114058, O=-0.4052833412, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[133]
    A  =Countries!B168   <- as written in A133  (pattern 1 of 4 in this row)
        values: A=Spain
    B  =VLOOKUP(A133, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B133  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A133="","",SUMPRODUCT(G$2:M$2,G133:M133)/SUM(G$2:M$2))   <- as written in E133  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1430798123
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A133="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A133,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A133,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A133,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A133,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A133,'Da…   <- as written in G133  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.7374022217, H=-1.349690238, I=-0.3792010576, J=0.4326696671, K=0.5347538775, L=0.8681085091, M=-0.9152682164, N=0.2418166272, O=0.241820112, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[134]
    A  =Countries!B70   <- as written in A134  (pattern 1 of 4 in this row)
        values: A=Grenada
    B  =VLOOKUP(A134, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B134  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A134="","",SUMPRODUCT(G$2:M$2,G134:M134)/SUM(G$2:M$2))   <- as written in E134  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.152221079
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A134="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A134,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A134,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A134,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A134,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A134,'Da…   <- as written in G134  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.738009183, H=-0.1074154289, I=0.2871207071, J=0.4326696671, K=0, L=0.5293868395, M=-0.7676889867, N=-0.1095164169, O=-0.1095284618, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[135] D="TaRL Africa"
    A  =Countries!B103   <- as written in A135  (pattern 1 of 4 in this row)
        values: A=Madagascar
    B  =VLOOKUP(A135, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B135  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A135="","",SUMPRODUCT(G$2:M$2,G135:M135)/SUM(G$2:M$2))   <- as written in E135  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1540341237
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A135="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A135,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A135,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A135,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A135,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A135,'Da…   <- as written in G135  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.821323526, H=1.68486563, I=0.5965086515, J=-2.740241225, K=-0.9558928008, L=-0.6668580442, M=0.07869311774, N=-0.5907230668, O=-0.590744621, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[136]
    A  =Countries!B190   <- as written in A136  (pattern 1 of 4 in this row)
        values: A=United Kingdom
    B  =VLOOKUP(A136, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B136  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A136="","",SUMPRODUCT(G$2:M$2,G136:M136)/SUM(G$2:M$2))   <- as written in E136  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1557287942
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A136="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A136,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A136,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A136,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A136,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A136,'Da…   <- as written in G136  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.9897709698, H=-1.356411292, I=-0.9109168976, J=0.4326696671, K=0.425374347, L=1.005312223, M=-0.478589771, N=0.6949655902, O=0.6949712872, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[137]
    A  =Countries!B194   <- as written in A137  (pattern 1 of 4 in this row)
        values: A=Vanuatu
    B  =VLOOKUP(A137, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B137  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A137="","",SUMPRODUCT(G$2:M$2,G137:M137)/SUM(G$2:M$2))   <- as written in E137  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1567166929
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A137="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A137,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A137,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A137,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A137,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A137,'Da…   <- as written in G137  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.174391945, H=-0.1205637203, I=0.5091107665, J=0.4326696671, K=0.05306325287, L=-0.277542505, M=-1.801341461, N=-0.4521665882, O=-0.4522072795, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[138]
    A  =Countries!B85   <- as written in A138  (pattern 1 of 4 in this row)
        values: A=Italy
    B  =VLOOKUP(A138, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B138  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A138="","",SUMPRODUCT(G$2:M$2,G138:M138)/SUM(G$2:M$2))   <- as written in E138  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1568409837
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A138="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A138,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A138,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A138,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A138,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A138,'Da…   <- as written in G138  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.7703433539, H=-1.393377089, I=-0.5597108293, J=0.4326696671, K=1.070433117, L=0.9924493751, M=-1.285519712, N=0.3957297821, O=0.3957306295, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[139]
    A  =Countries!B117   <- as written in A139  (pattern 1 of 4 in this row)
        values: A=Montenegro
    B  =VLOOKUP(A139, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B139  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A139="","",SUMPRODUCT(G$2:M$2,G139:M139)/SUM(G$2:M$2))   <- as written in E139  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1646830512
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A139="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A139,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A139,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A139,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A139,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A139,'Da…   <- as written in G139  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.206329728, H=-0.6338979899, I=0.2760436155, J=0.4326696671, K=0.6567541231, L=0.315006036, M=-0.5933835394, N=-0.248742585, O=-0.2487808348, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[140]
    A  =Countries!B12   <- as written in A140  (pattern 1 of 4 in this row)
        values: A=Azerbaijan
    B  =VLOOKUP(A140, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B140  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A140="","",SUMPRODUCT(G$2:M$2,G140:M140)/SUM(G$2:M$2))   <- as written in E140  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1675779831
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A140="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A140,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A140,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A140,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A140,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A140,'Da…   <- as written in G140  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.2261370797, H=-0.8187269741, I=0.3537732138, J=0.4326696671, K=-1.903147581, L=-0.3667249192, M=-0.1027503939, N=-0.381341135, O=-0.381329788, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[141]
    A  =Countries!B125   <- as written in A141  (pattern 1 of 4 in this row)
        values: A=New Zealand
    B  =VLOOKUP(A141, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B141  (pattern 2 of 4 in this row)
        values: B=Australia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A141="","",SUMPRODUCT(G$2:M$2,G141:M141)/SUM(G$2:M$2))   <- as written in E141  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1725367434
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A141="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A141,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A141,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A141,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A141,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A141,'Da…   <- as written in G141  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2157578027, H=-1.127895457, I=-0.9996728654, J=0.4326696671, K=0.5130182016, L=2.072928625, M=0.1710923862, N=0.7783304048, O=0.7783618289, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[142]
    A  =Countries!B111   <- as written in A142  (pattern 1 of 4 in this row)
        values: A=Mauritius
    B  =VLOOKUP(A142, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B142  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A142="","",SUMPRODUCT(G$2:M$2,G142:M142)/SUM(G$2:M$2))   <- as written in E142  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1762065338
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A142="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A142,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A142,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A142,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A142,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A142,'Da…   <- as written in G142  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.992282455, H=-0.1869479009, I=0.2711460117, J=-0.3605580559, K=0.2865464814, L=1.133940705, M=-0.38631807, N=-0.2701957464, O=-0.270231778, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[143]
    A  =Countries!B182   <- as written in A143  (pattern 1 of 4 in this row)
        values: A=Trinidad and Tobago
    B  =VLOOKUP(A143, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B143  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A143="","",SUMPRODUCT(G$2:M$2,G143:M143)/SUM(G$2:M$2))   <- as written in E143  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1765131699
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A143="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A143,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A143,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A143,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A143,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A143,'Da…   <- as written in G143  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7259448903, H=-0.8019243392, I=-0.04306148303, J=0.4326696671, K=1.04799629, L=0.4607849824, M=-1.040511652, N=-0.02130212553, O=-0.0213114579, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[144]
    A  =Countries!B9   <- as written in A144  (pattern 1 of 4 in this row)
        values: A=Armenia
    B  =VLOOKUP(A144, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B144  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A144="","",SUMPRODUCT(G$2:M$2,G144:M144)/SUM(G$2:M$2))   <- as written in E144  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1803891595
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A144="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A144,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A144,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A144,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A144,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A144,'Da…   <- as written in G144  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.4381668105, H=-0.7952032852, I=0.3789556329, J=0.4326696671, K=-0.2372131934, L=-0.1652069639, M=-0.8113636348, N=-0.392725859, O=-0.3926809121, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[145]
    A  =Countries!B169   <- as written in A145  (pattern 1 of 4 in this row)
        values: A=Sri Lanka
    B  =VLOOKUP(A145, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B145  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A145="","",SUMPRODUCT(G$2:M$2,G145:M145)/SUM(G$2:M$2))   <- as written in E145  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1803956964
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A145="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A145,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A145,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A145,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A145,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A145,'Da…   <- as written in G145  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5694950124, H=-0.9934743773, I=0.5019436475, J=0.4326696671, K=-0.2589488694, L=-1.027017794, M=-1.730163047, N=-0.5094135066, O=-0.5094097947, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[146]
    A  =Countries!B47   <- as written in A146  (pattern 1 of 4 in this row)
        values: A=Czechia
    B  =VLOOKUP(A146, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B146  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A146="","",SUMPRODUCT(G$2:M$2,G146:M146)/SUM(G$2:M$2))   <- as written in E146  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1840451234
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A146="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A146,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A146,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A146,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A146,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A146,'Da…   <- as written in G146  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.08598778018, H=-1.363132346, I=-0.2972857524, J=0.4326696671, K=0.6216965813, L=1.138228322, M=-0.5541883994, N=0.1751940538, O=0.1752328092, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[147]
    A  =Countries!B10   <- as written in A147  (pattern 1 of 4 in this row)
        values: A=Australia
    B  =VLOOKUP(A147, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B147  (pattern 2 of 4 in this row)
        values: B=Australia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A147="","",SUMPRODUCT(G$2:M$2,G147:M147)/SUM(G$2:M$2))   <- as written in E147  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1842595399
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A147="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A147,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A147,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A147,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A147,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A147,'Da…   <- as written in G147  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.5208245091, H=-1.279119171, I=-1.56389994, J=0.4326696671, K=0.9210879884, L=1.91428683, M=-0.0748492549, N=1.253117271, O=1.253142705, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[148]
    A  =Countries!B32   <- as written in A148  (pattern 1 of 4 in this row)
        values: A=Canada
    B  =VLOOKUP(A148, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B148  (pattern 2 of 4 in this row)
        values: B=North America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A148="","",SUMPRODUCT(G$2:M$2,G148:M148)/SUM(G$2:M$2))   <- as written in E148  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1880138685
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A148="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A148,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A148,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A148,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A148,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A148,'Da…   <- as written in G148  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6850698274, H=-1.319445495, I=-1.243715425, J=0.4326696671, K=0.3237074758, L=1.957162991, M=-0.5163880221, N=0.9794451333, O=0.9794644214, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[149] D="TaRL Africa"
    A  =Countries!B121   <- as written in A149  (pattern 1 of 4 in this row)
        values: A=Namibia
    B  =VLOOKUP(A149, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B149  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A149="","",SUMPRODUCT(G$2:M$2,G149:M149)/SUM(G$2:M$2))   <- as written in E149  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1907989942
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A149="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A149,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A149,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A149,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A149,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A149,'Da…   <- as written in G149  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2914885704, H=1.098252039, I=0.4499767599, J=-2.740241225, K=0.34404085, L=0.2121032503, M=2.386246795, N=-0.4569006013, O=-0.4569443628, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[150]
    A  =Countries!B18   <- as written in A150  (pattern 1 of 4 in this row)
        values: A=Belgium
    B  =VLOOKUP(A150, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B150  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A150="","",SUMPRODUCT(G$2:M$2,G150:M150)/SUM(G$2:M$2))   <- as written in E150  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1916645057
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A150="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A150,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A150,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A150,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A150,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A150,'Da…   <- as written in G150  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1522741672, H=-1.292561279, I=-1.057416171, J=0.4326696671, K=1.393663652, L=1.455511911, M=-0.4600159426, N=0.8230610546, O=0.8230512939, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[151]
    A  =Countries!B146   <- as written in A151  (pattern 1 of 4 in this row)
        values: A=Romania
    B  =VLOOKUP(A151, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B151  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A151="","",SUMPRODUCT(G$2:M$2,G151:M151)/SUM(G$2:M$2))   <- as written in E151  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1942896804
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A151="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A151,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A151,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A151,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A151,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A151,'Da…   <- as written in G151  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3501986183, H=-0.9901138504, I=0.08868806803, J=0.4326696671, K=-1.245468096, L=0.5679753841, M=-1.135161636, N=-0.1559790227, O=-0.1560055054, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[152]
    A  =Countries!B84   <- as written in A152  (pattern 1 of 4 in this row)
        values: A=Israel
    B  =VLOOKUP(A152, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B152  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A152="","",SUMPRODUCT(G$2:M$2,G152:M152)/SUM(G$2:M$2))   <- as written in E152  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1943601069
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A152="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A152,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A152,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A152,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A152,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A152,'Da…   <- as written in G152  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.2780433809, H=-1.161500727, I=-1.224358542, J=0.4326696671, K=0.3517535092, L=0.5465373038, M=1.051165706, N=0.9645964974, O=0.964627519, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[153]
    A  =Countries!B124   <- as written in A153  (pattern 1 of 4 in this row)
        values: A=Netherlands
    B  =VLOOKUP(A153, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B153  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A153="","",SUMPRODUCT(G$2:M$2,G153:M153)/SUM(G$2:M$2))   <- as written in E153  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.1992674581
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A153="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A153,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A153,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A153,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A153,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A153,'Da…   <- as written in G153  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.2997525449, H=-1.420261304, I=-1.294432759, J=0.4326696671, K=1.561238702, L=1.918574446, M=-0.5237720544, N=1.024245061, O=1.024243265, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[154]
    A  =Countries!B108   <- as written in A154  (pattern 1 of 4 in this row)
        values: A=Malta
    B  =VLOOKUP(A154, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B154  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A154="","",SUMPRODUCT(G$2:M$2,G154:M154)/SUM(G$2:M$2))   <- as written in E154  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2086048304
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A154="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A154,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A154,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A154,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A154,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A154,'Da…   <- as written in G154  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.372301133, H=-0.5633269232, I=-0.5427972555, J=0.4326696671, K=0.4246731962, L=1.421210982, M=-0.1737225742, N=0.4796488226, O=0.4796574448, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[155] D="TaRL Africa"
    A  =Countries!B127   <- as written in A155  (pattern 1 of 4 in this row)
        values: A=Niger
    B  =VLOOKUP(A155, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B155  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A155="","",SUMPRODUCT(G$2:M$2,G155:M155)/SUM(G$2:M$2))   <- as written in E155  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2293793265
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A155="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A155,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A155,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A155,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A155,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A155,'Da…   <- as written in G155  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.747239799, H=1.412662944, I=0.5940950629, J=-2.740241225, K=0.082511588, L=-1.327150919, M=-0.2364283802, N=-0.5885292558, O=-0.5885101477, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[156]
    A  =Countries!B3   <- as written in A156  (pattern 1 of 4 in this row)
        values: A=Albania
    B  =VLOOKUP(A156, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B156  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A156="","",SUMPRODUCT(G$2:M$2,G156:M156)/SUM(G$2:M$2))   <- as written in E156  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2321961793
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A156="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A156,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A156,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A156,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A156,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A156,'Da…   <- as written in G156  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.5597588246, H=-0.9833927964, I=0.3859138668, J=0.4326696671, K=-0.6088231368, L=0.3578821967, M=-0.7759691807, N=-0.3946656497, O=-0.3946472486, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[157]
    A  =Countries!B172   <- as written in A157  (pattern 1 of 4 in this row)
        values: A=Sweden
    B  =VLOOKUP(A157, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B157  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A157="","",SUMPRODUCT(G$2:M$2,G157:M157)/SUM(G$2:M$2))   <- as written in E157  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2323188825
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A157="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A157,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A157,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A157,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A157,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A157,'Da…   <- as written in G157  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1238850902, H=-1.400098143, I=-1.270155046, J=0.4326696671, K=0.8509729048, L=1.87141067, M=0.003219930765, N=1.004800969, O=1.004848038, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[158] D="TaRL Africa"
    A  =Countries!B57   <- as written in A158  (pattern 1 of 4 in this row)
        values: A=Eritrea
    B  =VLOOKUP(A158, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B158  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A158="","",SUMPRODUCT(G$2:M$2,G158:M158)/SUM(G$2:M$2))   <- as written in E158  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2325840563
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A158="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A158,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A158,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A158,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A158,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A158,'Da…   <- as written in G158  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.08847397404, H=1.098252039, I=0.5276215768, J=-1.153785779, K=-1.309973973, L=-1.194234821, M=-1.767957046, N=-0.5265945099, O=-0.5265705492, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[159]
    A  =Countries!B101   <- as written in A159  (pattern 1 of 4 in this row)
        values: A=Lithuania
    B  =VLOOKUP(A159, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B159  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A159="","",SUMPRODUCT(G$2:M$2,G159:M159)/SUM(G$2:M$2))   <- as written in E159  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2372893775
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A159="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A159,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A159,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A159,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A159,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A159,'Da…   <- as written in G159  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.5237318822, H=-1.373213927, I=-0.2254113376, J=0.4326696671, K=0.6616621789, L=1.15109117, M=-0.1571132853, N=0.1255677417, O=0.1255381241, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[160]
    A  =Countries!B58   <- as written in A160  (pattern 1 of 4 in this row)
        values: A=Estonia
    B  =VLOOKUP(A160, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B160  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A160="","",SUMPRODUCT(G$2:M$2,G160:M160)/SUM(G$2:M$2))   <- as written in E160  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2411548794
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A160="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A160,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A160,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A160,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A160,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A160,'Da…   <- as written in G160  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.8531664496, H=-1.211908631, I=-0.3269851853, J=0.4326696671, K=0.609777017, L=1.189679714, M=0.1633936874, N=0.22872304, O=0.2286814093, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[161] D="TaRL Africa"
    A  =Countries!B187   <- as written in A161  (pattern 1 of 4 in this row)
        values: A=Uganda
    B  =VLOOKUP(A161, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B161  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A161="","",SUMPRODUCT(G$2:M$2,G161:M161)/SUM(G$2:M$2))   <- as written in E161  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2438329885
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A161="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A161,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A161,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A161,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A161,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A161,'Da…   <- as written in G161  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.198356198, H=1.26143923, I=0.5815311679, J=-2.740241225, K=0.09653460473, L=-1.15135866, M=-1.063296484, N=-0.5784608184, O=-0.5784997076, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[162]
    A  =Countries!B7   <- as written in A162  (pattern 1 of 4 in this row)
        values: A=Antigua and Barbuda
    B  =VLOOKUP(A162, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B162  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A162="","",SUMPRODUCT(G$2:M$2,G162:M162)/SUM(G$2:M$2))   <- as written in E162  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2442825513
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A162="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A162,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A162,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A162,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A162,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A162,'Da…   <- as written in G162  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.052022072, H=-0.1074154289, I=-0.05277453192, J=0.4326696671, K=0, L=0.5293868395, M=-0.6769508597, N=0.3910419545, O=0.3910829252, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[163]
    A  =Countries!B109   <- as written in A163  (pattern 1 of 4 in this row)
        values: A=Marshall Islands
    B  =VLOOKUP(A163, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B163  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A163="","",SUMPRODUCT(G$2:M$2,G163:M163)/SUM(G$2:M$2))   <- as written in E163  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2448563175
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A163="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A163,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A163,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A163,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A163,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A163,'Da…   <- as written in G163  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.214287391, H=-0.1205637203, I=0.4054876045, J=0.4326696671, K=0, L=-0.277542505, M=-0.4959389514, N=0.1792121916, O=0.179254861, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[164]
    A  =Countries!B62   <- as written in A164  (pattern 1 of 4 in this row)
        values: A=Finland
    B  =VLOOKUP(A164, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B164  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A164="","",SUMPRODUCT(G$2:M$2,G164:M164)/SUM(G$2:M$2))   <- as written in E164  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2568134552
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A164="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A164,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A164,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A164,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A164,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A164,'Da…   <- as written in G164  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2272934829, H=-1.406819197, I=-1.083939704, J=0.4326696671, K=1.304617496, L=2.141530482, M=-0.6914893028, N=0.8504259591, O=0.8504012465, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[165]
    A  =Countries!B23   <- as written in A165  (pattern 1 of 4 in this row)
        values: A=Bosnia
    B  =VLOOKUP(A165, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B165  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A165="","",SUMPRODUCT(G$2:M$2,G165:M165)/SUM(G$2:M$2))   <- as written in E165  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2616049549
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A165="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A165,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A165,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A165,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A165,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A165,'Da…   <- as written in G165  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.3847107194, H=-1.211908631, I=0.3598971652, J=0.4326696671, K=-0.06332778599, L=-0.28954783, M=-0.5933835394, N=-0.3779003158, O=-0.3779333886, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[166]
    A  =Countries!B161   <- as written in A166  (pattern 1 of 4 in this row)
        values: A=Slovakia
    B  =VLOOKUP(A166, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B166  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A166="","",SUMPRODUCT(G$2:M$2,G166:M166)/SUM(G$2:M$2))   <- as written in E166  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.264966055
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A166="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A166,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A166,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A166,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A166,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A166,'Da…   <- as written in G166  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.3847107194, H=-1.242153374, I=-0.09827539888, J=0.4326696671, K=-0.2140752158, L=1.241131107, M=-0.8783204153, N=0.01294441741, O=0.01292067229, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[167]
    A  =Countries!B69   <- as written in A167  (pattern 1 of 4 in this row)
        values: A=Greece
    B  =VLOOKUP(A167, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B167  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A167="","",SUMPRODUCT(G$2:M$2,G167:M167)/SUM(G$2:M$2))   <- as written in E167  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.265141618
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A167="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A167,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A167,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A167,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A167,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A167,'Da…   <- as written in G167  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.01830007414, H=-1.279119171, I=-0.08448224664, J=0.4326696671, K=0.2914545373, L=0.4093335895, M=-1.354675331, N=-0.005691428952, O=-0.005670145151, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[168]
    A  =Countries!B162   <- as written in A168  (pattern 1 of 4 in this row)
        values: A=Slovenia
    B  =VLOOKUP(A168, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B168  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A168="","",SUMPRODUCT(G$2:M$2,G168:M168)/SUM(G$2:M$2))   <- as written in E168  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2675298678
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A168="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A168,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A168,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A168,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A168,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A168,'Da…   <- as written in G168  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.6875766692, H=-1.339608657, I=-0.3378670839, J=0.4326696671, K=0.4835698665, L=1.635591786, M=-0.4213396018, N=0.2282380923, O=0.2282345147, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[169]
    A  =Countries!B50   <- as written in A169  (pattern 1 of 4 in this row)
        values: A=Dominica
    B  =VLOOKUP(A169, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B169  (pattern 2 of 4 in this row)
        values: B=Caribbean
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A169="","",SUMPRODUCT(G$2:M$2,G169:M169)/SUM(G$2:M$2))   <- as written in E169  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2696314043
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A169="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A169,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A169,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A169,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A169,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A169,'Da…   <- as written in G169  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.103838866, H=-0.1074154289, I=0.3344740636, J=0.4326696671, K=0, L=0.2197256789, M=-1.503304016, N=0.1112271462, O=0.1112374953, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[170]
    A  =Countries!B44   <- as written in A170  (pattern 1 of 4 in this row)
        values: A=Croatia
    B  =VLOOKUP(A170, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B170  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A170="","",SUMPRODUCT(G$2:M$2,G170:M170)/SUM(G$2:M$2))   <- as written in E170  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2801901553
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A170="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A170,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A170,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A170,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A170,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A170,'Da…   <- as written in G170  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.4485784112, H=-1.379934981, I=-0.01106113677, J=0.4326696671, K=0.185580761, L=0.7866438037, M=-0.5874176078, N=-0.05970536283, O=-0.05974439781, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[171]
    A  =Countries!B64   <- as written in A171  (pattern 1 of 4 in this row)
        values: A=Gabon
    B  =VLOOKUP(A171, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B171  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A171="","",SUMPRODUCT(G$2:M$2,G171:M171)/SUM(G$2:M$2))   <- as written in E171  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.281071816
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A171="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A171,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A171,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A171,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A171,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A171,'Da…   <- as written in G171  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2758743646, H=-0.6675032598, I=0.3186452106, J=-0.3605580559, K=-0.2694661319, L=-0.2552469014, M=0.06801784387, N=-0.3452009868, O=-0.3452207003, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[172]
    A  =Countries!B95   <- as written in A172  (pattern 1 of 4 in this row)
        values: A=Latvia
    B  =VLOOKUP(A172, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B172  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A172="","",SUMPRODUCT(G$2:M$2,G172:M172)/SUM(G$2:M$2))   <- as written in E172  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2829280402
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A172="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A172,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A172,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A172,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A172,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A172,'Da…   <- as written in G172  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7275852193, H=-1.437063939, I=-0.1059364899, J=0.4326696671, K=0.597156302, L=0.9795865269, M=-0.1765120502, N=0.03243469539, O=0.03240527903, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[173]
    A  =Countries!B77   <- as written in A173  (pattern 1 of 4 in this row)
        values: A=Hungary
    B  =VLOOKUP(A173, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B173  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A173="","",SUMPRODUCT(G$2:M$2,G173:M173)/SUM(G$2:M$2))   <- as written in E173  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2865840126
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A173="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A173,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A173,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A173,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A173,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A173,'Da…   <- as written in G173  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.02714941591, H=-1.366492873, I=-0.0004416124051, J=0.4326696671, K=-0.8451109687, L=0.7737809555, M=-0.663388308, N=-0.07686327342, O=-0.07690515237, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[174]
    A  =Countries!B48   <- as written in A174  (pattern 1 of 4 in this row)
        values: A=Denmark
    B  =VLOOKUP(A174, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B174  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A174="","",SUMPRODUCT(G$2:M$2,G174:M174)/SUM(G$2:M$2))   <- as written in E174  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2987530508
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A174="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A174,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A174,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A174,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A174,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A174,'Da…   <- as written in G174  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.1946900949, H=-1.376574454, I=-1.654664517, J=0.4326696671, K=1.489721317, L=2.072928625, M=-0.3391351029, N=1.336736106, O=1.336712005, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[175]
    A  =Countries!B173   <- as written in A175  (pattern 1 of 4 in this row)
        values: A=Switzerland
    B  =VLOOKUP(A175, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B175  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A175="","",SUMPRODUCT(G$2:M$2,G175:M175)/SUM(G$2:M$2))   <- as written in E175  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.2999860849
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A175="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A175,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A175,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A175,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A175,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A175,'Da…   <- as written in G175  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.03909551655, H=-1.211908631, I=-2.506964943, J=0.4326696671, K=1.869043919, L=2.060065777, M=0.2269371868, N=2.061571231, O=2.061575127, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[176]
    A  =Countries!B157   <- as written in A176  (pattern 1 of 4 in this row)
        values: A=Serbia
    B  =VLOOKUP(A176, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B176  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A176="","",SUMPRODUCT(G$2:M$2,G176:M176)/SUM(G$2:M$2))   <- as written in E176  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3000012774
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A176="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A176,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A176,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A176,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A176,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A176,'Da…   <- as written in G176  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.1797661492, H=-1.188384942, I=0.294640885, J=0.4326696671, K=-0.4132020534, L=-0.1523441157, M=-1.360034441, N=-0.3264496767, O=-0.326451125, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[177]
    A  =Countries!B135   <- as written in A177  (pattern 1 of 4 in this row)
        values: A=Palau
    B  =VLOOKUP(A177, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B177  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A177="","",SUMPRODUCT(G$2:M$2,G177:M177)/SUM(G$2:M$2))   <- as written in E177  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.300742513
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A177="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A177,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A177,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A177,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A177,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A177,'Da…   <- as written in G177  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.760073207, H=-0.1205637203, I=0.1646605325, J=0.4326696671, K=0, L=-0.277542505, M=0.4367474588, N=1.743699576, O=1.743743652, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[178]
    A  =Countries!B14   <- as written in A178  (pattern 1 of 4 in this row)
        values: A=Bahrain
    B  =VLOOKUP(A178, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B178  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A178="","",SUMPRODUCT(G$2:M$2,G178:M178)/SUM(G$2:M$2))   <- as written in E178  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3040603627
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A178="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A178,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A178,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A178,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A178,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A178,'Da…   <- as written in G178  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.7546281218, H=-0.4356268978, I=-0.3950083845, J=0.4326696671, K=-1.075789594, L=0.002010062841, M=-0.8904061605, N=0.2805431629, O=0.2805211887, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[179]
    A  =Countries!B186   <- as written in A179  (pattern 1 of 4 in this row)
        values: A=Tuvalu
    B  =VLOOKUP(A179, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B179  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A179="","",SUMPRODUCT(G$2:M$2,G179:M179)/SUM(G$2:M$2))   <- as written in E179  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3080015055
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A179="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A179,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A179,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A179,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A179,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A179,'Da…   <- as written in G179  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.859689873, H=-0.1205637203, I=0.4390727251, J=0.4326696671, K=0, L=-0.277542505, M=-0.0659082419, N=1.979730537, O=1.979704027, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[180]
    A  =Countries!B17   <- as written in A180  (pattern 1 of 4 in this row)
        values: A=Belarus
    B  =VLOOKUP(A180, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B180  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A180="","",SUMPRODUCT(G$2:M$2,G180:M180)/SUM(G$2:M$2))   <- as written in E180  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3137787107
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A180="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A180,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A180,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A180,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A180,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A180,'Da…   <- as written in G180  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.07747665548, H=-1.211908631, I=0.3462756757, J=0.4326696671, K=-2.418493446, L=-0.1909326603, M=-0.1303496232, N=-0.3737436214, O=-0.3737325789, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[181]
    A  =Countries!B191   <- as written in A181  (pattern 1 of 4 in this row)
        values: A=United States of America
    B  =VLOOKUP(A181, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B181  (pattern 2 of 4 in this row)
        values: B=North America
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A181="","",SUMPRODUCT(G$2:M$2,G181:M181)/SUM(G$2:M$2))   <- as written in E181  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3174972783
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A181="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A181,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A181,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A181,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A181,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A181,'Da…   <- as written in G181  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.6850698274, H=-1.332887603, I=-1.971112421, J=0.4326696671, K=0.8390533406, L=0.8466704287, M=-0.1763079422, N=1.599993415, O=1.600022332, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[182]
    A  =Countries!B130   <- as written in A182  (pattern 1 of 4 in this row)
        values: A=North Korea
    B  =VLOOKUP(A182, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B182  (pattern 2 of 4 in this row)
        values: B=East Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A182="","",SUMPRODUCT(G$2:M$2,G182:M182)/SUM(G$2:M$2))   <- as written in E182  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3202322218
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A182="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A182,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A182,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A182,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A182,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A182,'Da…   <- as written in G182  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.124511167, H=-1.437063939, I=-0.08992808931, J=0.4326696671, K=-1.799377257, L=-0.8855264638, M=-0.682319538, N=-0.00557596522, O=-0.005580766221, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[183]
    A  =Countries!B184   <- as written in A183  (pattern 1 of 4 in this row)
        values: A=Turkey
    B  =VLOOKUP(A183, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B183  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A183="","",SUMPRODUCT(G$2:M$2,G183:M183)/SUM(G$2:M$2))   <- as written in E183  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.332423966
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A183="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A183,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A183,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A183,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A183,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A183,'Da…   <- as written in G183  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.1051733566, H=-1.131255984, I=0.2565993573, J=0.4326696671, K=-1.342226912, L=-0.8469379191, M=-0.9936701406, N=-0.2974913727, O=-0.2974923516, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[184]
    A  =Countries!B46   <- as written in A184  (pattern 1 of 4 in this row)
        values: A=Cyprus
    B  =VLOOKUP(A184, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B184  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A184="","",SUMPRODUCT(G$2:M$2,G184:M184)/SUM(G$2:M$2))   <- as written in E184  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.336378974
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A184="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A184,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A184,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A184,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A184,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A184,'Da…   <- as written in G184  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.9512274635, H=-1.198466523, I=-0.4586325635, J=0.4326696671, K=0.7240646034, L=0.435059286, M=-0.1588758429, N=0.3486436721, O=0.3486279334, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[185]
    A  =Countries!B11   <- as written in A185  (pattern 1 of 4 in this row)
        values: A=Austria
    B  =VLOOKUP(A185, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B185  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A185="","",SUMPRODUCT(G$2:M$2,G185:M185)/SUM(G$2:M$2))   <- as written in E185  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.3367386008
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A185="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A185,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A185,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A185,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A185,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A185,'Da…   <- as written in G185  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.04303451226, H=-1.383295508, I=-1.129113914, J=0.4326696671, K=0.3748914868, L=1.764220268, M=-0.9858464257, N=0.8861966233, O=0.8861528185, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[186]
    A  =Countries!B122   <- as written in A186  (pattern 1 of 4 in this row)
        values: A=Nauru
    B  =VLOOKUP(A186, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B186  (pattern 2 of 4 in this row)
        values: B=Oceania
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A186="","",SUMPRODUCT(G$2:M$2,G186:M186)/SUM(G$2:M$2))   <- as written in E186  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4011834347
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A186="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A186,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A186,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A186,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A186,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A186,'Da…   <- as written in G186  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.66493287, H=-0.1205637203, I=0.207466622, J=0.4326696671, K=0, L=-0.277542505, M=-1.381763014, N=1.343109704, O=1.343147288, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[187]
    A  =Countries!B132   <- as written in A187  (pattern 1 of 4 in this row)
        values: A=Norway
    B  =VLOOKUP(A187, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B187  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A187="","",SUMPRODUCT(G$2:M$2,G187:M187)/SUM(G$2:M$2))   <- as written in E187  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.432390322
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A187="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A187,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A187,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A187,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A187,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A187,'Da…   <- as written in G187  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.2012088737, H=-1.26903759, I=-3.02693298, J=0.4326696671, K=2.392803594, L=2.210132339, M=-0.683875649, N=2.507492164, O=2.507486609, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[188] D="TaRL Africa"
    A  =Countries!B31   <- as written in A188  (pattern 1 of 4 in this row)
        values: A=Cameroon
    B  =VLOOKUP(A188, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B188  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A188="","",SUMPRODUCT(G$2:M$2,G188:M188)/SUM(G$2:M$2))   <- as written in E188  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4385048758
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A188="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A188,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A188,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A188,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A188,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A188,'Da…   <- as written in G188  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.8851245243, H=0.8816996804, I=0.561482255, J=-2.740241225, K=-1.423560409, L=-1.288562374, M=-0.1523337562, N=-0.5609796094, O=-0.5609814373, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[189] D="TaRL Africa"
    A  =Countries!B170   <- as written in A189  (pattern 1 of 4 in this row)
        values: A=Sudan
    B  =VLOOKUP(A189, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B189  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A189="","",SUMPRODUCT(G$2:M$2,G189:M189)/SUM(G$2:M$2))   <- as written in E189  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.442932464
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A189="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A189,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A189,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A189,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A189,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A189,'Da…   <- as written in G189  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.066151985, H=1.098252039, I=0.5769168992, J=-2.740241225, K=-1.680181615, L=-1.931704785, M=-0.5744035963, N=-0.574396495, O=-0.5743882768, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[190] D="TaRL Africa"
    A  =Countries!B72   <- as written in A190  (pattern 1 of 4 in this row)
        values: A=Guinea
    B  =VLOOKUP(A190, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B190  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A190="","",SUMPRODUCT(G$2:M$2,G190:M190)/SUM(G$2:M$2))   <- as written in E190  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4519503971
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A190="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A190,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A190,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A190,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A190,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A190,'Da…   <- as written in G190  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.4308823031, H=1.150541839, I=0.5630992255, J=-2.740241225, K=-1.351341873, L=-1.378602312, M=-0.3260977041, N=-0.5610719804, O=-0.5610708162, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[191]
    A  =Countries!B145   <- as written in A191  (pattern 1 of 4 in this row)
        values: A=Qatar
    B  =VLOOKUP(A191, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B191  (pattern 2 of 4 in this row)
        values: B=West Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A191="","",SUMPRODUCT(G$2:M$2,G191:M191)/SUM(G$2:M$2))   <- as written in E191  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4599908081
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A191="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A191,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A191,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A191,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A191,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A191,'Da…   <- as written in G191  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.5970047597, H=-0.3280900343, I=-2.313565373, J=0.4326696671, K=-0.9054099406, L=1.048188384, M=-0.8853940333, N=1.909667145, O=1.909720325, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[192] D="TaRL Africa"
    A  =Countries!B198   <- as written in A192  (pattern 1 of 4 in this row)
        values: A=Zambia
    B  =VLOOKUP(A192, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B192  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A192="","",SUMPRODUCT(G$2:M$2,G192:M192)/SUM(G$2:M$2))   <- as written in E192  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4655986457
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A192="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A192,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A192,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A192,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A192,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A192,'Da…   <- as written in G192  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.7423928857, H=1.836089344, I=0.5650489998, J=-4.326696671, K=0.7871681787, L=-0.7268846691, M=-0.6454182991, N=-0.5637276462, O=-0.5637521841, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[193]
    A  =Countries!B78   <- as written in A193  (pattern 1 of 4 in this row)
        values: A=Iceland
    B  =VLOOKUP(A193, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B193  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A193="","",SUMPRODUCT(G$2:M$2,G193:M193)/SUM(G$2:M$2))   <- as written in E193  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4732053322
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A193="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A193,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A193,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A193,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A193,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A193,'Da…   <- as written in G193  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.390357102, H=-1.23543232, I=-1.900452312, J=0.4326696671, K=0.7654325027, L=2.102941937, M=0.4529676668, N=1.641791286, O=1.641762293, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[194]
    A  =Countries!B83   <- as written in A194  (pattern 1 of 4 in this row)
        values: A=Ireland
    B  =VLOOKUP(A194, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B194  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A194="","",SUMPRODUCT(G$2:M$2,G194:M194)/SUM(G$2:M$2))   <- as written in E194  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.4912240548
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A194="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A194,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A194,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A194,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A194,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A194,'Da…   <- as written in G194  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.1418930123, H=-1.386656035, I=-2.865802756, J=0.4326696671, K=1.334065831, L=1.957162991, M=-0.3103707572, N=2.369097335, O=2.369128025, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[195]
    A  =Countries!B147   <- as written in A195  (pattern 1 of 4 in this row)
        values: A=Russia
    B  =VLOOKUP(A195, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B195  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A195="","",SUMPRODUCT(G$2:M$2,G195:M195)/SUM(G$2:M$2))   <- as written in E195  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.5061194835
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A195="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A195,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A195,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A195,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A195,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A195,'Da…   <- as written in G195  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.3847107194, H=-1.433703412, I=0.09695563108, J=0.4326696671, K=-1.481054777, L=-0.7440351334, M=-0.9670506298, N=-0.1536004698, O=-0.1535922743, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[196]
    A  =Countries!B160   <- as written in A196  (pattern 1 of 4 in this row)
        values: A=Singapore
    B  =VLOOKUP(A196, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B196  (pattern 2 of 4 in this row)
        values: B=Southeast Asia
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A196="","",SUMPRODUCT(G$2:M$2,G196:M196)/SUM(G$2:M$2))   <- as written in E196  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.5126943254
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A196="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A196,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A196,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A196,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A196,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A196,'Da…   <- as written in G196  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.3713007756, H=-1.373213927, I=-2.34529786, J=0.4326696671, K=0.3300178333, L=1.665605098, M=-0.04315936105, N=1.929549999, O=1.929562447, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[197] D="TaRL Africa"
    A  =Countries!B128   <- as written in A197  (pattern 1 of 4 in this row)
        values: A=Nigeria
    B  =VLOOKUP(A197, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B197  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A197="","",SUMPRODUCT(G$2:M$2,G197:M197)/SUM(G$2:M$2))   <- as written in E197  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.535458038
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A197="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A197,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A197,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A197,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A197,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A197,'Da…   <- as written in G197  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=1.804146262, H=1.098252039, I=0.5414330075, J=-4.326696671, K=-0.07735080272, L=-1.387177544, M=0.2621758136, N=-0.5445144812, O=-0.5445357142, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[198] D="Pratham"
    A  =Countries!B79   <- as written in A198  (pattern 1 of 4 in this row)
        values: A=India
    B  =VLOOKUP(A198, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B198  (pattern 2 of 4 in this row)
        values: B=South Asia
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A198="","",SUMPRODUCT(G$2:M$2,G198:M198)/SUM(G$2:M$2))   <- as written in E198  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.5557737489
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A198="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A198,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A198,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A198,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A198,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A198,'Da…   <- as written in G198  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=2.549391074, H=0.3406548358, I=0.5346173793, J=-4.326696671, K=-0.2287993834, L=-0.3452868389, M=0.2474585457, N=-0.5388105728, O=-0.5388154627, P=1.839246662, Q=0.9292691059
    F  EMPTY (no value, no formula)
[199] D="TaRL Africa"
    A  =Countries!B24   <- as written in A199  (pattern 1 of 4 in this row)
        values: A=Botswana
    B  =VLOOKUP(A199, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B199  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=TRUE  fmt #,##0.000
    E  =IF(A199="","",SUMPRODUCT(G$2:M$2,G199:M199)/SUM(G$2:M$2))   <- as written in E199  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.5769960843
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A199="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A199,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A199,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A199,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A199,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A199,'Da…   <- as written in G199  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-0.3456065738, H=0.02476529916, I=0.3552617606, J=-2.740241225, K=-0.6438806786, L=0.4564973663, M=1.696993199, N=-0.3749213515, O=-0.374894505, P=-0.5409549005, Q=0.9292691059
    F  EMPTY (no value, no formula)
[200]
    A  =Countries!B153   <- as written in A200  (pattern 1 of 4 in this row)
        values: A=San Marino
    B  =VLOOKUP(A200, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B200  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A200="","",SUMPRODUCT(G$2:M$2,G200:M200)/SUM(G$2:M$2))   <- as written in E200  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.630893257
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A200="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A200,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A200,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A200,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A200,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A200,'Da…   <- as written in G200  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.689939851, H=-1.211908631, I=-0.8309172951, J=0.4326696671, K=1.589228644, L=0.982305503, M=-1.187581675, N=2.317531232, O=2.317556383, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[201]
    A  =Countries!B43   <- as written in A201  (pattern 1 of 4 in this row)
        values: A=Côte d'Ivoire
    B  =VLOOKUP(A201, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B201  (pattern 2 of 4 in this row)
        values: B=Sub-Saharan Africa
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A201="","",SUMPRODUCT(G$2:M$2,G201:M201)/SUM(G$2:M$2))   <- as written in E201  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.6555811138
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A201="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A201,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A201,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A201,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A201,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A201,'Da…   <- as written in G201  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=0.3164160917, H=1.157262893, I=0.5304148706, J=-4.326696671, K=0.4330870062, L=-0.902676928, M=0.617995367, N=-0.5326217168, O=-0.5326483165, P=-0.5409549005, Q=0.9292691059
    D,F  EMPTY (no value, no formula)
[202]
    A  =Countries!B5   <- as written in A202  (pattern 1 of 4 in this row)
        values: A=Andorra
    B  =VLOOKUP(A202, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B202  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A202="","",SUMPRODUCT(G$2:M$2,G202:M202)/SUM(G$2:M$2))   <- as written in E202  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.686294729
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A202="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A202,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A202,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A202,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A202,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A202,'Da…   <- as written in G202  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.259174447, H=-1.211908631, I=-0.8033845417, J=0.4326696671, K=0, L=0.982305503, M=-1.462243651, N=1.272145694, O=1.272180417, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[203]
    A  =Countries!B102   <- as written in A203  (pattern 1 of 4 in this row)
        values: A=Luxembourg
    B  =VLOOKUP(A203, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B203  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A203="","",SUMPRODUCT(G$2:M$2,G203:M203)/SUM(G$2:M$2))   <- as written in E203  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-0.7540058309
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A203="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A203,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A203,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A203,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A203,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A203,'Da…   <- as written in G203  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-1.218193409, H=-1.423621831, I=-3.569288697, J=0.4326696671, K=1.759664389, L=1.952875375, M=-0.5292765922, N=3.033498742, O=3.033481612, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[204]
    A  =Countries!B100   <- as written in A204  (pattern 1 of 4 in this row)
        values: A=Liechtenstein
    B  =VLOOKUP(A204, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B204  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A204="","",SUMPRODUCT(G$2:M$2,G204:M204)/SUM(G$2:M$2))   <- as written in E204  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-1.403299926
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A204="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A204,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A204,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A204,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A204,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A204,'Da…   <- as written in G204  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.574672505, H=-1.211908631, I=-5.652739014, J=0.4326696671, K=0, L=0.982305503, M=-0.5933835394, N=6.059526047, O=6.059494666, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
[205]
    A  =Countries!B115   <- as written in A205  (pattern 1 of 4 in this row)
        values: A=Monaco
    B  =VLOOKUP(A205, Countries!$B$2:$I$200, 8,FALSE)   <- as written in B205  (pattern 2 of 4 in this row)
        values: B=Europe
    C  entered values: C=FALSE  fmt #,##0.000
    E  =IF(A205="","",SUMPRODUCT(G$2:M$2,G205:M)/SUM(G$2:M$2))   <- as written in E205  (pattern 3 of 4 in this row)  fmt #,##0.000
        values: E=-1.77268827
    G:Q  =IF(COUNTA('Data summary'!B$3:B$200)=0,"",IF($A205="","", G$4*IF(INDEX('Data summary'!B:B,MATCH($A205,'Data summary'!$A:$A,0))="",0, IF(G$3="",(INDEX('Data summary'!B:B,MATCH($A205,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200), IF(((INDEX('Data summary'!B:B,MATCH($A205,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200))>=0,MIN(G$3,(INDEX('Data summary'!B:B,MATCH($A205,'Data summary'!$A:$A,0))-AVERAGE('Data summary'!B$3:B$200))/STDEV('Data summary'!B$3:B$200)),MAX(-G$3,(INDEX('Data summary'!B:B,MATCH($A205,'Da…   <- as written in G205  (pattern 4 of 4 in this row)  fmt #,##0.000
        values: G=-2.686676969, H=-1.211908631, I=-7.446196019, J=0.4326696671, K=0, L=0.982305503, M=-1.847065906, N=7.949182394, O=7.949144005, P=-0.5409549005, Q=-1.070679622
    D,F  EMPTY (no value, no formula)
```
