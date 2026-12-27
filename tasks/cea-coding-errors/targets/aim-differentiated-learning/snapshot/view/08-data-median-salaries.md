# Data Median salaries

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="0. DUPLICATE TEMPLATE BEFORE USE" | B="CALCAULTIONS" | F="↓ NOTE: If you want more columns, you have to: add a column to the right of column F and copy column F equations to the new column. Do the same for column I. Repeat to as many columns as you want" | G="↓ 3. ADD DATA HEADINGS" | I="↓ NOTE: If you want more columns, you have to: add a column to the right of column F and copy column F equations to the new column. Do the same for column I. Repeat to as many columns as you want" | K="2. FILL OUT THESE" | M="1. COPY DATA HERE ↓ make sure data headings are in the top row and country names in the first column" | W="↓ Can do calcaultions on data here if you need to ↓"
    L  =IF(COUNTIF(L3:L1001,"ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")>1,"CHECK SPELLINGS","")   <- as written in L1
        values: L=
[2] A="CE Country list" | B="Region" | C="Country MATCH position" | G="Median salary of working people" | L="Headings:" | M="Country" | N="Median income or consumption (2017 $)" | O="Annual income (2024 $)" [note] | P="% working age" | Q="Unemployment" | R="Median salary of working people"
    D:F  =G2   <- as written in D2
        values: D=Median salary of working people, E=, F=
[3] J="← 4. COPY – Use a forumula to inport data OR copy and paste data into: "Data summary" tab" | M="Afghanistan" | N="NA"
    A  =Countries!B2   <- as written in A3  (pattern 1 of 9 in this row)
        values: A=Afghanistan
    B  =Countries!I2   <- as written in B3  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B2,$M$3:$M$1003,0),MATCH(Countries!$C2,$M$3:$M$1003,0)),MATCH(Countries!$D2,$M$3:$M$1003,0)),MATCH(Countries!$E2,$M$3:$M$1003,0)),MATCH(Countries!$F2,$M$3:$M$1003,0)),MATCH(Countries!$G2,$M$3:$M$1003,0)),MATCH(Countries!$H2,$M$3:$M$1003,0)),"X")   <- as written in C3  (pattern 3 of 9 in this row)
        values: C=1
    D:F  =IF(G$2="","",IF($C3="X","",INDEX($N$3:$CC$1003,$C3,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D3  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A3="","",IF(G$2="","", IF(D3="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B3,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D3)))   <- as written in G3  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9135.283169
    H:I  =IF(H$2="","", IF(E3="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B3,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E3))   <- as written in H3  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M3="","",IF(COUNTIF(Countries!$B$1:$H$271,M3)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M3)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L3  (pattern 7 of 9 in this row)
        values: L=
    O  =N3*365*1.28   <- as written in O3  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.8383609  fmt 0%
    Q  entered values: Q=0.141  fmt 0.0%
    R  =IFERROR(O3/(P3*(1-Q3)),"")   <- as written in R3  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    K  EMPTY (no value, no formula)
[4] K="DATA DESCRIPTION" | M="Albania"
    A  =Countries!B3   <- as written in A4  (pattern 1 of 9 in this row)
        values: A=Albania
    B  =Countries!I3   <- as written in B4  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B3,$M$3:$M$1003,0),MATCH(Countries!$C3,$M$3:$M$1003,0)),MATCH(Countries!$D3,$M$3:$M$1003,0)),MATCH(Countries!$E3,$M$3:$M$1003,0)),MATCH(Countries!$F3,$M$3:$M$1003,0)),MATCH(Countries!$G3,$M$3:$M$1003,0)),MATCH(Countries!$H3,$M$3:$M$1003,0)),"X")   <- as written in C4  (pattern 3 of 9 in this row)
        values: C=2
    D:F  =IF(G$2="","",IF($C4="X","",INDEX($N$3:$CC$1003,$C4,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D4  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=12753.17105, E=, F=
    G  =IF(A4="","",IF(G$2="","", IF(D4="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B4,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D4)))   <- as written in G4  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12753.17105
    H:I  =IF(H$2="","", IF(E4="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B4,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E4))   <- as written in H4  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M4="","",IF(COUNTIF(Countries!$B$1:$H$271,M4)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M4)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L4  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.064707  fmt [$$]#,##0.00
    O  =N4*365*1.28   <- as written in O4  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5636.63111
    P  entered values: P=0.50014008  fmt 0%
    Q  entered values: Q=0.11629  fmt 0.0%
    R  =IFERROR(O4/(P4*(1-Q4)),"")   <- as written in R4  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=12753.17105
    J  EMPTY (no value, no formula)
[5] M="Algeria"
    A  =Countries!B4   <- as written in A5  (pattern 1 of 9 in this row)
        values: A=Algeria
    B  =Countries!I4   <- as written in B5  (pattern 2 of 9 in this row)
        values: B=North Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B4,$M$3:$M$1003,0),MATCH(Countries!$C4,$M$3:$M$1003,0)),MATCH(Countries!$D4,$M$3:$M$1003,0)),MATCH(Countries!$E4,$M$3:$M$1003,0)),MATCH(Countries!$F4,$M$3:$M$1003,0)),MATCH(Countries!$G4,$M$3:$M$1003,0)),MATCH(Countries!$H4,$M$3:$M$1003,0)),"X")   <- as written in C5  (pattern 3 of 9 in this row)
        values: C=3
    D:F  =IF(G$2="","",IF($C5="X","",INDEX($N$3:$CC$1003,$C5,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D5  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7307.180842, E=, F=
    G  =IF(A5="","",IF(G$2="","", IF(D5="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B5,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D5)))   <- as written in G5  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7307.180842
    H:I  =IF(H$2="","", IF(E5="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B5,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E5))   <- as written in H5  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M5="","",IF(COUNTIF(Countries!$B$1:$H$271,M5)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M5)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L5  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=8.04364  fmt [$$]#,##0.00
    O  =N5*365*1.28   <- as written in O5  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3757.988608
    P  entered values: P=0.5876962  fmt 0%
    Q  entered values: Q=0.12491  fmt 0.0%
    R  =IFERROR(O5/(P5*(1-Q5)),"")   <- as written in R5  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7307.180842
    J:K  EMPTY (no value, no formula)
[6] K="Calculating median salary based on data on median per-capita income." | M="Andorra" | N="NA"
    A  =Countries!B5   <- as written in A6  (pattern 1 of 10 in this row)
        values: A=Andorra
    B  =Countries!I5   <- as written in B6  (pattern 2 of 10 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B5,$M$3:$M$1003,0),MATCH(Countries!$C5,$M$3:$M$1003,0)),MATCH(Countries!$D5,$M$3:$M$1003,0)),MATCH(Countries!$E5,$M$3:$M$1003,0)),MATCH(Countries!$F5,$M$3:$M$1003,0)),MATCH(Countries!$G5,$M$3:$M$1003,0)),MATCH(Countries!$H5,$M$3:$M$1003,0)),"X")   <- as written in C6  (pattern 3 of 10 in this row)
        values: C=4
    D:F  =IF(G$2="","",IF($C6="X","",INDEX($N$3:$CC$1003,$C6,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D6  (pattern 4 of 10 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A6="","",IF(G$2="","", IF(D6="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B6,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D6)))   <- as written in G6  (pattern 5 of 10 in this row)  fmt [$$]#,##0
        values: G=33330.00328
    H:I  =IF(H$2="","", IF(E6="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B6,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E6))   <- as written in H6  (pattern 6 of 10 in this row)
        values: H=, I=
    L  =IF(M6="","",IF(COUNTIF(Countries!$B$1:$H$271,M6)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M6)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L6  (pattern 7 of 10 in this row)
        values: L=
    O  =N6*365*1.28   <- as written in O6  (pattern 8 of 10 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.3824098  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O6/(P6*(1-Q6)),"")   <- as written in R6  (pattern 9 of 10 in this row)  fmt [$$]#,##0
        values: R=
    S  =IFERROR(R6,"")   <- as written in S6  (pattern 10 of 10 in this row)
        values: S=
    J  EMPTY (no value, no formula)
[7] M="Angola"
    A  =Countries!B6   <- as written in A7  (pattern 1 of 9 in this row)
        values: A=Angola
    B  =Countries!I6   <- as written in B7  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B6,$M$3:$M$1003,0),MATCH(Countries!$C6,$M$3:$M$1003,0)),MATCH(Countries!$D6,$M$3:$M$1003,0)),MATCH(Countries!$E6,$M$3:$M$1003,0)),MATCH(Countries!$F6,$M$3:$M$1003,0)),MATCH(Countries!$G6,$M$3:$M$1003,0)),MATCH(Countries!$H6,$M$3:$M$1003,0)),"X")   <- as written in C7  (pattern 3 of 9 in this row)
        values: C=5
    D:F  =IF(G$2="","",IF($C7="X","",INDEX($N$3:$CC$1003,$C7,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D7  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2074.956086, E=, F=
    G  =IF(A7="","",IF(G$2="","", IF(D7="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B7,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D7)))   <- as written in G7  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2074.956086
    H:I  =IF(H$2="","", IF(E7="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B7,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E7))   <- as written in H7  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M7="","",IF(COUNTIF(Countries!$B$1:$H$271,M7)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M7)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L7  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.4205022  fmt [$$]#,##0.00
    O  =N7*365*1.28   <- as written in O7  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1598.058628
    P  entered values: P=0.9005461  fmt 0%
    Q  entered values: Q=0.14478  fmt 0.0%
    R  =IFERROR(O7/(P7*(1-Q7)),"")   <- as written in R7  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2074.956086
    J:K  EMPTY (no value, no formula)
[8] M="Antigua and Barbuda" | N="NA"
    A  =Countries!B7   <- as written in A8  (pattern 1 of 9 in this row)
        values: A=Antigua and Barbuda
    B  =Countries!I7   <- as written in B8  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B7,$M$3:$M$1003,0),MATCH(Countries!$C7,$M$3:$M$1003,0)),MATCH(Countries!$D7,$M$3:$M$1003,0)),MATCH(Countries!$E7,$M$3:$M$1003,0)),MATCH(Countries!$F7,$M$3:$M$1003,0)),MATCH(Countries!$G7,$M$3:$M$1003,0)),MATCH(Countries!$H7,$M$3:$M$1003,0)),"X")   <- as written in C8  (pattern 3 of 9 in this row)
        values: C=6
    D:F  =IF(G$2="","",IF($C8="X","",INDEX($N$3:$CC$1003,$C8,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D8  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A8="","",IF(G$2="","", IF(D8="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B8,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D8)))   <- as written in G8  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E8="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B8,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E8))   <- as written in H8  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M8="","",IF(COUNTIF(Countries!$B$1:$H$271,M8)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M8)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L8  (pattern 7 of 9 in this row)
        values: L=
    O  =N8*365*1.28   <- as written in O8  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.41747425  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O8/(P8*(1-Q8)),"")   <- as written in R8  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[9] M="Argentina" | N="NA"
    A  =Countries!B8   <- as written in A9  (pattern 1 of 9 in this row)
        values: A=Argentina
    B  =Countries!I8   <- as written in B9  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B8,$M$3:$M$1003,0),MATCH(Countries!$C8,$M$3:$M$1003,0)),MATCH(Countries!$D8,$M$3:$M$1003,0)),MATCH(Countries!$E8,$M$3:$M$1003,0)),MATCH(Countries!$F8,$M$3:$M$1003,0)),MATCH(Countries!$G8,$M$3:$M$1003,0)),MATCH(Countries!$H8,$M$3:$M$1003,0)),"X")   <- as written in C9  (pattern 3 of 9 in this row)
        values: C=7
    D:F  =IF(G$2="","",IF($C9="X","",INDEX($N$3:$CC$1003,$C9,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D9  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A9="","",IF(G$2="","", IF(D9="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B9,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D9)))   <- as written in G9  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11787.24828
    H:I  =IF(H$2="","", IF(E9="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B9,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E9))   <- as written in H9  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M9="","",IF(COUNTIF(Countries!$B$1:$H$271,M9)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M9)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L9  (pattern 7 of 9 in this row)
        values: L=
    O  =N9*365*1.28   <- as written in O9  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.5239751  fmt 0%
    Q  entered values: Q=0.06805  fmt 0.0%
    R  =IFERROR(O9/(P9*(1-Q9)),"")   <- as written in R9  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[10] K="DATA SOURCE" | M="Armenia"
    A  =Countries!B9   <- as written in A10  (pattern 1 of 9 in this row)
        values: A=Armenia
    B  =Countries!I9   <- as written in B10  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B9,$M$3:$M$1003,0),MATCH(Countries!$C9,$M$3:$M$1003,0)),MATCH(Countries!$D9,$M$3:$M$1003,0)),MATCH(Countries!$E9,$M$3:$M$1003,0)),MATCH(Countries!$F9,$M$3:$M$1003,0)),MATCH(Countries!$G9,$M$3:$M$1003,0)),MATCH(Countries!$H9,$M$3:$M$1003,0)),"X")   <- as written in C10  (pattern 3 of 9 in this row)
        values: C=8
    D:F  =IF(G$2="","",IF($C10="X","",INDEX($N$3:$CC$1003,$C10,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D10  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7046.443696, E=, F=
    G  =IF(A10="","",IF(G$2="","", IF(D10="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B10,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D10)))   <- as written in G10  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7046.443696
    H:I  =IF(H$2="","", IF(E10="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B10,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E10))   <- as written in H10  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M10="","",IF(COUNTIF(Countries!$B$1:$H$271,M10)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M10)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L10  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.7156725  fmt [$$]#,##0.00
    O  =N10*365*1.28   <- as written in O10  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3137.562192
    P  entered values: P=0.48710114  fmt 0%
    Q  entered values: Q=0.08588  fmt 0.0%
    R  =IFERROR(O10/(P10*(1-Q10)),"")   <- as written in R10  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7046.443696
    J  EMPTY (no value, no formula)
[11] M="Aruba" | N="NA"
    A  =Countries!B10   <- as written in A11  (pattern 1 of 9 in this row)
        values: A=Australia
    B  =Countries!I10   <- as written in B11  (pattern 2 of 9 in this row)
        values: B=Australia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B10,$M$3:$M$1003,0),MATCH(Countries!$C10,$M$3:$M$1003,0)),MATCH(Countries!$D10,$M$3:$M$1003,0)),MATCH(Countries!$E10,$M$3:$M$1003,0)),MATCH(Countries!$F10,$M$3:$M$1003,0)),MATCH(Countries!$G10,$M$3:$M$1003,0)),MATCH(Countries!$H10,$M$3:$M$1003,0)),"X")   <- as written in C11  (pattern 3 of 9 in this row)
        values: C=10
    D:F  =IF(G$2="","",IF($C11="X","",INDEX($N$3:$CC$1003,$C11,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D11  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=46966.2632, E=, F=
    G  =IF(A11="","",IF(G$2="","", IF(D11="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B11,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D11)))   <- as written in G11  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=46966.2632
    H:I  =IF(H$2="","", IF(E11="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B11,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E11))   <- as written in H11  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M11="","",IF(COUNTIF(Countries!$B$1:$H$271,M11)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M11)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L11  (pattern 7 of 9 in this row)
        values: L=Not a country
    O  =N11*365*1.28   <- as written in O11  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.5050402  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O11/(P11*(1-Q11)),"")   <- as written in R11  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[12] K="OWiD" | M="Australia"
    A  =Countries!B11   <- as written in A12  (pattern 1 of 9 in this row)
        values: A=Austria
    B  =Countries!I11   <- as written in B12  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B11,$M$3:$M$1003,0),MATCH(Countries!$C11,$M$3:$M$1003,0)),MATCH(Countries!$D11,$M$3:$M$1003,0)),MATCH(Countries!$E11,$M$3:$M$1003,0)),MATCH(Countries!$F11,$M$3:$M$1003,0)),MATCH(Countries!$G11,$M$3:$M$1003,0)),MATCH(Countries!$H11,$M$3:$M$1003,0)),"X")   <- as written in C12  (pattern 3 of 9 in this row)
        values: C=11
    D:F  =IF(G$2="","",IF($C12="X","",INDEX($N$3:$CC$1003,$C12,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D12  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=54507.98555, E=, F=
    G  =IF(A12="","",IF(G$2="","", IF(D12="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B12,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D12)))   <- as written in G12  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=54507.98555
    H:I  =IF(H$2="","", IF(E12="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B12,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E12))   <- as written in H12  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M12="","",IF(COUNTIF(Countries!$B$1:$H$271,M12)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M12)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L12  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=53.050495  fmt [$$]#,##0.00
    O  =N12*365*1.28   <- as written in O12  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=24785.19126
    P  entered values: P=0.54799927  fmt 0%
    Q  entered values: Q=0.037  fmt 0.0%
    R  =IFERROR(O12/(P12*(1-Q12)),"")   <- as written in R12  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=46966.2632
    J  EMPTY (no value, no formula)
[13] M="Austria"
    A  =Countries!B12   <- as written in A13  (pattern 1 of 9 in this row)
        values: A=Azerbaijan
    B  =Countries!I12   <- as written in B13  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B12,$M$3:$M$1003,0),MATCH(Countries!$C12,$M$3:$M$1003,0)),MATCH(Countries!$D12,$M$3:$M$1003,0)),MATCH(Countries!$E12,$M$3:$M$1003,0)),MATCH(Countries!$F12,$M$3:$M$1003,0)),MATCH(Countries!$G12,$M$3:$M$1003,0)),MATCH(Countries!$H12,$M$3:$M$1003,0)),"X")   <- as written in C13  (pattern 3 of 9 in this row)
        values: C=12
    D:F  =IF(G$2="","",IF($C13="X","",INDEX($N$3:$CC$1003,$C13,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D13  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=9156.491195, E=, F=
    G  =IF(A13="","",IF(G$2="","", IF(D13="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B13,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D13)))   <- as written in G13  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9156.491195
    H:I  =IF(H$2="","", IF(E13="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B13,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E13))   <- as written in H13  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M13="","",IF(COUNTIF(Countries!$B$1:$H$271,M13)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M13)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L13  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=58.25852  fmt [$$]#,##0.00
    O  =N13*365*1.28   <- as written in O13  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=27218.38054
    P  entered values: P=0.52557274  fmt 0%
    Q  entered values: Q=0.0499  fmt 0.0%
    R  =IFERROR(O13/(P13*(1-Q13)),"")   <- as written in R13  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=54507.98555
    J:K  EMPTY (no value, no formula)
[14] K="IF DATA MISSING:" | M="Azerbaijan"
    A  =Countries!B13   <- as written in A14  (pattern 1 of 9 in this row)
        values: A=Bahamas
    B  =Countries!I13   <- as written in B14  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B13,$M$3:$M$1003,0),MATCH(Countries!$C13,$M$3:$M$1003,0)),MATCH(Countries!$D13,$M$3:$M$1003,0)),MATCH(Countries!$E13,$M$3:$M$1003,0)),MATCH(Countries!$F13,$M$3:$M$1003,0)),MATCH(Countries!$G13,$M$3:$M$1003,0)),MATCH(Countries!$H13,$M$3:$M$1003,0)),"X")   <- as written in C14  (pattern 3 of 9 in this row)
        values: C=13
    D:F  =IF(G$2="","",IF($C14="X","",INDEX($N$3:$CC$1003,$C14,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D14  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A14="","",IF(G$2="","", IF(D14="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B14,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D14)))   <- as written in G14  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E14="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B14,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E14))   <- as written in H14  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M14="","",IF(COUNTIF(Countries!$B$1:$H$271,M14)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M14)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L14  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=8.059334  fmt [$$]#,##0.00
    O  =N14*365*1.28   <- as written in O14  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3765.320845
    P  entered values: P=0.43584393  fmt 0%
    Q  entered values: Q=0.0565  fmt 0.0%
    R  =IFERROR(O14/(P14*(1-Q14)),"")   <- as written in R14  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=9156.491195
    J  EMPTY (no value, no formula)
[15] M="Bahamas" | N="NA"
    A  =Countries!B14   <- as written in A15  (pattern 1 of 9 in this row)
        values: A=Bahrain
    B  =Countries!I14   <- as written in B15  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B14,$M$3:$M$1003,0),MATCH(Countries!$C14,$M$3:$M$1003,0)),MATCH(Countries!$D14,$M$3:$M$1003,0)),MATCH(Countries!$E14,$M$3:$M$1003,0)),MATCH(Countries!$F14,$M$3:$M$1003,0)),MATCH(Countries!$G14,$M$3:$M$1003,0)),MATCH(Countries!$H14,$M$3:$M$1003,0)),"X")   <- as written in C15  (pattern 3 of 9 in this row)
        values: C=14
    D:F  =IF(G$2="","",IF($C15="X","",INDEX($N$3:$CC$1003,$C15,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D15  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A15="","",IF(G$2="","", IF(D15="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B15,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D15)))   <- as written in G15  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24646.4047
    H:I  =IF(H$2="","", IF(E15="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B15,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E15))   <- as written in H15  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M15="","",IF(COUNTIF(Countries!$B$1:$H$271,M15)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M15)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L15  (pattern 7 of 9 in this row)
        values: L=
    O  =N15*365*1.28   <- as written in O15  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.4247221  fmt 0%
    Q  entered values: Q=0.10089  fmt 0.0%
    R  =IFERROR(O15/(P15*(1-Q15)),"")   <- as written in R15  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[16] K="Use regional average" | M="Bahrain" | N="NA"
    A  =Countries!B15   <- as written in A16  (pattern 1 of 9 in this row)
        values: A=Bangladesh
    B  =Countries!I15   <- as written in B16  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B15,$M$3:$M$1003,0),MATCH(Countries!$C15,$M$3:$M$1003,0)),MATCH(Countries!$D15,$M$3:$M$1003,0)),MATCH(Countries!$E15,$M$3:$M$1003,0)),MATCH(Countries!$F15,$M$3:$M$1003,0)),MATCH(Countries!$G15,$M$3:$M$1003,0)),MATCH(Countries!$H15,$M$3:$M$1003,0)),"X")   <- as written in C16  (pattern 3 of 9 in this row)
        values: C=15
    D:F  =IF(G$2="","",IF($C16="X","",INDEX($N$3:$CC$1003,$C16,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D16  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4395.304657, E=, F=
    G  =IF(A16="","",IF(G$2="","", IF(D16="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B16,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D16)))   <- as written in G16  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4395.304657
    H:I  =IF(H$2="","", IF(E16="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B16,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E16))   <- as written in H16  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M16="","",IF(COUNTIF(Countries!$B$1:$H$271,M16)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M16)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L16  (pattern 7 of 9 in this row)
        values: L=
    O  =N16*365*1.28   <- as written in O16  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.29246946  fmt 0%
    Q  entered values: Q=0.01339  fmt 0.0%
    R  =IFERROR(O16/(P16*(1-Q16)),"")   <- as written in R16  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J  EMPTY (no value, no formula)
[17] K="• Regional average – If only a few data points missing, it's okay to use regional average (especially true for per capita or "rates" data). But be careful with using regional averages for absolute numbers. • Global average / blanks – In general if there are lots of data missing, it's better to leave missing data blank, or use the global average (these are the same when z-scored). • Fill with zeros…" | M="Bangladesh"
    A  =Countries!B16   <- as written in A17  (pattern 1 of 9 in this row)
        values: A=Barbados
    B  =Countries!I16   <- as written in B17  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B16,$M$3:$M$1003,0),MATCH(Countries!$C16,$M$3:$M$1003,0)),MATCH(Countries!$D16,$M$3:$M$1003,0)),MATCH(Countries!$E16,$M$3:$M$1003,0)),MATCH(Countries!$F16,$M$3:$M$1003,0)),MATCH(Countries!$G16,$M$3:$M$1003,0)),MATCH(Countries!$H16,$M$3:$M$1003,0)),"X")   <- as written in C17  (pattern 3 of 9 in this row)
        values: C=16
    D:F  =IF(G$2="","",IF($C17="X","",INDEX($N$3:$CC$1003,$C17,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D17  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A17="","",IF(G$2="","", IF(D17="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B17,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D17)))   <- as written in G17  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E17="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B17,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E17))   <- as written in H17  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M17="","",IF(COUNTIF(Countries!$B$1:$H$271,M17)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M17)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L17  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.7816916  fmt [$$]#,##0.00
    O  =N17*365*1.28   <- as written in O17  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2234.006316
    P  entered values: P=0.53094788  fmt 0%
    Q  entered values: Q=0.04271  fmt 0.0%
    R  =IFERROR(O17/(P17*(1-Q17)),"")   <- as written in R17  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4395.304657
    J  EMPTY (no value, no formula)
[18] M="Barbados" | N="NA"
    A  =Countries!B17   <- as written in A18  (pattern 1 of 9 in this row)
        values: A=Belarus
    B  =Countries!I17   <- as written in B18  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B17,$M$3:$M$1003,0),MATCH(Countries!$C17,$M$3:$M$1003,0)),MATCH(Countries!$D17,$M$3:$M$1003,0)),MATCH(Countries!$E17,$M$3:$M$1003,0)),MATCH(Countries!$F17,$M$3:$M$1003,0)),MATCH(Countries!$G17,$M$3:$M$1003,0)),MATCH(Countries!$H17,$M$3:$M$1003,0)),"X")   <- as written in C18  (pattern 3 of 9 in this row)
        values: C=17
    D:F  =IF(G$2="","",IF($C18="X","",INDEX($N$3:$CC$1003,$C18,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D18  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=16404.61783, E=, F=
    G  =IF(A18="","",IF(G$2="","", IF(D18="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B18,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D18)))   <- as written in G18  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=16404.61783
    H:I  =IF(H$2="","", IF(E18="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B18,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E18))   <- as written in H18  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M18="","",IF(COUNTIF(Countries!$B$1:$H$271,M18)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M18)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L18  (pattern 7 of 9 in this row)
        values: L=
    O  =N18*365*1.28   <- as written in O18  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.5055671  fmt 0%
    Q  entered values: Q=0.08501  fmt 0.0%
    R  =IFERROR(O18/(P18*(1-Q18)),"")   <- as written in R18  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[19] M="Belarus"
    A  =Countries!B18   <- as written in A19  (pattern 1 of 9 in this row)
        values: A=Belgium
    B  =Countries!I18   <- as written in B19  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B18,$M$3:$M$1003,0),MATCH(Countries!$C18,$M$3:$M$1003,0)),MATCH(Countries!$D18,$M$3:$M$1003,0)),MATCH(Countries!$E18,$M$3:$M$1003,0)),MATCH(Countries!$F18,$M$3:$M$1003,0)),MATCH(Countries!$G18,$M$3:$M$1003,0)),MATCH(Countries!$H18,$M$3:$M$1003,0)),"X")   <- as written in C19  (pattern 3 of 9 in this row)
        values: C=18
    D:F  =IF(G$2="","",IF($C19="X","",INDEX($N$3:$CC$1003,$C19,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D19  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=47062.9719, E=, F=
    G  =IF(A19="","",IF(G$2="","", IF(D19="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B19,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D19)))   <- as written in G19  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=47062.9719
    H:I  =IF(H$2="","", IF(E19="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B19,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E19))   <- as written in H19  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M19="","",IF(COUNTIF(Countries!$B$1:$H$271,M19)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M19)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L19  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=17.238052  fmt [$$]#,##0.00
    O  =N19*365*1.28   <- as written in O19  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=8053.617894
    P  entered values: P=0.5091113  fmt 0%
    Q  entered values: Q=0.0357  fmt 0.0%
    R  =IFERROR(O19/(P19*(1-Q19)),"")   <- as written in R19  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=16404.61783
    J:K  EMPTY (no value, no formula)
[20] M="Belgium"
    A  =Countries!B19   <- as written in A20  (pattern 1 of 9 in this row)
        values: A=Belize
    B  =Countries!I19   <- as written in B20  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B19,$M$3:$M$1003,0),MATCH(Countries!$C19,$M$3:$M$1003,0)),MATCH(Countries!$D19,$M$3:$M$1003,0)),MATCH(Countries!$E19,$M$3:$M$1003,0)),MATCH(Countries!$F19,$M$3:$M$1003,0)),MATCH(Countries!$G19,$M$3:$M$1003,0)),MATCH(Countries!$H19,$M$3:$M$1003,0)),"X")   <- as written in C20  (pattern 3 of 9 in this row)
        values: C=19
    D:F  =IF(G$2="","",IF($C20="X","",INDEX($N$3:$CC$1003,$C20,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D20  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=5051.34124, E=, F=
    G  =IF(A20="","",IF(G$2="","", IF(D20="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B20,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D20)))   <- as written in G20  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=5051.34124
    H:I  =IF(H$2="","", IF(E20="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B20,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E20))   <- as written in H20  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M20="","",IF(COUNTIF(Countries!$B$1:$H$271,M20)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M20)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L20  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=54.49564  fmt [$$]#,##0.00
    O  =N20*365*1.28   <- as written in O20  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=25460.36301
    P  entered values: P=0.57283463  fmt 0%
    Q  entered values: Q=0.0556  fmt 0.0%
    R  =IFERROR(O20/(P20*(1-Q20)),"")   <- as written in R20  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=47062.9719
    J:K  EMPTY (no value, no formula)
[21] M="Belize"
    A  =Countries!B20   <- as written in A21  (pattern 1 of 9 in this row)
        values: A=Benin
    B  =Countries!I20   <- as written in B21  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B20,$M$3:$M$1003,0),MATCH(Countries!$C20,$M$3:$M$1003,0)),MATCH(Countries!$D20,$M$3:$M$1003,0)),MATCH(Countries!$E20,$M$3:$M$1003,0)),MATCH(Countries!$F20,$M$3:$M$1003,0)),MATCH(Countries!$G20,$M$3:$M$1003,0)),MATCH(Countries!$H20,$M$3:$M$1003,0)),"X")   <- as written in C21  (pattern 3 of 9 in this row)
        values: C=20
    D:F  =IF(G$2="","",IF($C21="X","",INDEX($N$3:$CC$1003,$C21,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D21  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2326.285988, E=, F=
    G  =IF(A21="","",IF(G$2="","", IF(D21="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B21,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D21)))   <- as written in G21  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2326.285988
    H:I  =IF(H$2="","", IF(E21="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B21,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E21))   <- as written in H21  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M21="","",IF(COUNTIF(Countries!$B$1:$H$271,M21)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M21)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L21  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.6116567  fmt [$$]#,##0.00
    O  =N21*365*1.28   <- as written in O21  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2154.56601
    P  entered values: P=0.4670347  fmt 0%
    Q  entered values: Q=0.08672  fmt 0.0%
    R  =IFERROR(O21/(P21*(1-Q21)),"")   <- as written in R21  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=5051.34124
    J:K  EMPTY (no value, no formula)
[22] M="Benin"
    A  =Countries!B21   <- as written in A22  (pattern 1 of 9 in this row)
        values: A=Bhutan
    B  =Countries!I21   <- as written in B22  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B21,$M$3:$M$1003,0),MATCH(Countries!$C21,$M$3:$M$1003,0)),MATCH(Countries!$D21,$M$3:$M$1003,0)),MATCH(Countries!$E21,$M$3:$M$1003,0)),MATCH(Countries!$F21,$M$3:$M$1003,0)),MATCH(Countries!$G21,$M$3:$M$1003,0)),MATCH(Countries!$H21,$M$3:$M$1003,0)),"X")   <- as written in C22  (pattern 3 of 9 in this row)
        values: C=22
    D:F  =IF(G$2="","",IF($C22="X","",INDEX($N$3:$CC$1003,$C22,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D22  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=17858.16438, E=, F=
    G  =IF(A22="","",IF(G$2="","", IF(D22="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B22,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D22)))   <- as written in G22  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=17858.16438
    H:I  =IF(H$2="","", IF(E22="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B22,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E22))   <- as written in H22  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M22="","",IF(COUNTIF(Countries!$B$1:$H$271,M22)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M22)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L22  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.0014644  fmt [$$]#,##0.00
    O  =N22*365*1.28   <- as written in O22  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1869.484168
    P  entered values: P=0.81567406  fmt 0%
    Q  entered values: Q=0.01476  fmt 0.0%
    R  =IFERROR(O22/(P22*(1-Q22)),"")   <- as written in R22  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2326.285988
    J:K  EMPTY (no value, no formula)
[23] M="Bermuda" | N="NA"
    A  =Countries!B22   <- as written in A23  (pattern 1 of 9 in this row)
        values: A=Bolivia
    B  =Countries!I22   <- as written in B23  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B22,$M$3:$M$1003,0),MATCH(Countries!$C22,$M$3:$M$1003,0)),MATCH(Countries!$D22,$M$3:$M$1003,0)),MATCH(Countries!$E22,$M$3:$M$1003,0)),MATCH(Countries!$F22,$M$3:$M$1003,0)),MATCH(Countries!$G22,$M$3:$M$1003,0)),MATCH(Countries!$H22,$M$3:$M$1003,0)),"X")   <- as written in C23  (pattern 3 of 9 in this row)
        values: C=23
    D:F  =IF(G$2="","",IF($C23="X","",INDEX($N$3:$CC$1003,$C23,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D23  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=13015.2324, E=, F=
    G  =IF(A23="","",IF(G$2="","", IF(D23="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B23,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D23)))   <- as written in G23  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=13015.2324
    H:I  =IF(H$2="","", IF(E23="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B23,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E23))   <- as written in H23  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M23="","",IF(COUNTIF(Countries!$B$1:$H$271,M23)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M23)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L23  (pattern 7 of 9 in this row)
        values: L=Not a country
    O  =N23*365*1.28   <- as written in O23  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.5333539  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O23/(P23*(1-Q23)),"")   <- as written in R23  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[24] M="Bhutan"
    A  =Countries!B23   <- as written in A24  (pattern 1 of 9 in this row)
        values: A=Bosnia
    B  =Countries!I23   <- as written in B24  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B23,$M$3:$M$1003,0),MATCH(Countries!$C23,$M$3:$M$1003,0)),MATCH(Countries!$D23,$M$3:$M$1003,0)),MATCH(Countries!$E23,$M$3:$M$1003,0)),MATCH(Countries!$F23,$M$3:$M$1003,0)),MATCH(Countries!$G23,$M$3:$M$1003,0)),MATCH(Countries!$H23,$M$3:$M$1003,0)),"X")   <- as written in C24  (pattern 3 of 9 in this row)
        values: C=24
    D:F  =IF(G$2="","",IF($C24="X","",INDEX($N$3:$CC$1003,$C24,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D24  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=17603.56596, E=, F=
    G  =IF(A24="","",IF(G$2="","", IF(D24="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B24,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D24)))   <- as written in G24  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=17603.56596
    H:I  =IF(H$2="","", IF(E24="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B24,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E24))   <- as written in H24  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M24="","",IF(COUNTIF(Countries!$B$1:$H$271,M24)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M24)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L24  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=13.86247  fmt [$$]#,##0.00
    O  =N24*365*1.28   <- as written in O24  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6476.545984
    P  entered values: P=0.3856096  fmt 0%
    Q  entered values: Q=0.0595  fmt 0.0%
    R  =IFERROR(O24/(P24*(1-Q24)),"")   <- as written in R24  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=17858.16438
    J:K  EMPTY (no value, no formula)
[25] M="Bolivia"
    A  =Countries!B24   <- as written in A25  (pattern 1 of 9 in this row)
        values: A=Botswana
    B  =Countries!I24   <- as written in B25  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B24,$M$3:$M$1003,0),MATCH(Countries!$C24,$M$3:$M$1003,0)),MATCH(Countries!$D24,$M$3:$M$1003,0)),MATCH(Countries!$E24,$M$3:$M$1003,0)),MATCH(Countries!$F24,$M$3:$M$1003,0)),MATCH(Countries!$G24,$M$3:$M$1003,0)),MATCH(Countries!$H24,$M$3:$M$1003,0)),"X")   <- as written in C25  (pattern 3 of 9 in this row)
        values: C=25
    D:F  =IF(G$2="","",IF($C25="X","",INDEX($N$3:$CC$1003,$C25,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D25  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=5209.601843, E=, F=
    G  =IF(A25="","",IF(G$2="","", IF(D25="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B25,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D25)))   <- as written in G25  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=5209.601843
    H:I  =IF(H$2="","", IF(E25="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B25,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E25))   <- as written in H25  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M25="","",IF(COUNTIF(Countries!$B$1:$H$271,M25)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M25)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L25  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=14.911999  fmt [$$]#,##0.00
    O  =N25*365*1.28   <- as written in O25  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6966.885933
    P  entered values: P=0.55500072  fmt 0%
    Q  entered values: Q=0.03552  fmt 0.0%
    R  =IFERROR(O25/(P25*(1-Q25)),"")   <- as written in R25  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=13015.2324
    J:K  EMPTY (no value, no formula)
[26] M="Bosnia and Herzegovina"
    A  =Countries!B25   <- as written in A26  (pattern 1 of 9 in this row)
        values: A=Brazil
    B  =Countries!I25   <- as written in B26  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B25,$M$3:$M$1003,0),MATCH(Countries!$C25,$M$3:$M$1003,0)),MATCH(Countries!$D25,$M$3:$M$1003,0)),MATCH(Countries!$E25,$M$3:$M$1003,0)),MATCH(Countries!$F25,$M$3:$M$1003,0)),MATCH(Countries!$G25,$M$3:$M$1003,0)),MATCH(Countries!$H25,$M$3:$M$1003,0)),"X")   <- as written in C26  (pattern 3 of 9 in this row)
        values: C=26
    D:F  =IF(G$2="","",IF($C26="X","",INDEX($N$3:$CC$1003,$C26,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D26  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=15188.62109, E=, F=
    G  =IF(A26="","",IF(G$2="","", IF(D26="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B26,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D26)))   <- as written in G26  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=15188.62109
    H:I  =IF(H$2="","", IF(E26="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B26,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E26))   <- as written in H26  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M26="","",IF(COUNTIF(Countries!$B$1:$H$271,M26)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M26)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L26  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=17.60119  fmt [$$]#,##0.00
    O  =N26*365*1.28   <- as written in O26  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=8223.275968
    P  entered values: P=0.5348488  fmt 0%
    Q  entered values: Q=0.1266  fmt 0.0%
    R  =IFERROR(O26/(P26*(1-Q26)),"")   <- as written in R26  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=17603.56596
    J:K  EMPTY (no value, no formula)
[27] M="Botswana"
    A  =Countries!B26   <- as written in A27  (pattern 1 of 9 in this row)
        values: A=Brunei Darussalam
    B  =Countries!I26   <- as written in B27  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B26,$M$3:$M$1003,0),MATCH(Countries!$C26,$M$3:$M$1003,0)),MATCH(Countries!$D26,$M$3:$M$1003,0)),MATCH(Countries!$E26,$M$3:$M$1003,0)),MATCH(Countries!$F26,$M$3:$M$1003,0)),MATCH(Countries!$G26,$M$3:$M$1003,0)),MATCH(Countries!$H26,$M$3:$M$1003,0)),"X")   <- as written in C27  (pattern 3 of 9 in this row)
        values: C=27
    D:F  =IF(G$2="","",IF($C27="X","",INDEX($N$3:$CC$1003,$C27,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D27  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A27="","",IF(G$2="","", IF(D27="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B27,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D27)))   <- as written in G27  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9788.635641
    H:I  =IF(H$2="","", IF(E27="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B27,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E27))   <- as written in H27  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M27="","",IF(COUNTIF(Countries!$B$1:$H$271,M27)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M27)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L27  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.842955  fmt [$$]#,##0.00
    O  =N27*365*1.28   <- as written in O27  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2262.628576
    P  entered values: P=0.5686291  fmt 0%
    Q  entered values: Q=0.2362  fmt 0.0%
    R  =IFERROR(O27/(P27*(1-Q27)),"")   <- as written in R27  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=5209.601843
    J:K  EMPTY (no value, no formula)
[28] M="Brazil"
    A  =Countries!B27   <- as written in A28  (pattern 1 of 9 in this row)
        values: A=Bulgaria
    B  =Countries!I27   <- as written in B28  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B27,$M$3:$M$1003,0),MATCH(Countries!$C27,$M$3:$M$1003,0)),MATCH(Countries!$D27,$M$3:$M$1003,0)),MATCH(Countries!$E27,$M$3:$M$1003,0)),MATCH(Countries!$F27,$M$3:$M$1003,0)),MATCH(Countries!$G27,$M$3:$M$1003,0)),MATCH(Countries!$H27,$M$3:$M$1003,0)),"X")   <- as written in C28  (pattern 3 of 9 in this row)
        values: C=28
    D:F  =IF(G$2="","",IF($C28="X","",INDEX($N$3:$CC$1003,$C28,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D28  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=19984.06902, E=, F=
    G  =IF(A28="","",IF(G$2="","", IF(D28="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B28,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D28)))   <- as written in G28  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=19984.06902
    H:I  =IF(H$2="","", IF(E28="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B28,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E28))   <- as written in H28  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M28="","",IF(COUNTIF(Countries!$B$1:$H$271,M28)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M28)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L28  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.991237  fmt [$$]#,##0.00
    O  =N28*365*1.28   <- as written in O28  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6069.505926
    P  entered values: P=0.4402432  fmt 0%
    Q  entered values: Q=0.0923  fmt 0.0%
    R  =IFERROR(O28/(P28*(1-Q28)),"")   <- as written in R28  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=15188.62109
    J:K  EMPTY (no value, no formula)
[29] M="Brunei" | N="NA"
    A  =Countries!B28   <- as written in A29  (pattern 1 of 9 in this row)
        values: A=Burkina Faso
    B  =Countries!I28   <- as written in B29  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B28,$M$3:$M$1003,0),MATCH(Countries!$C28,$M$3:$M$1003,0)),MATCH(Countries!$D28,$M$3:$M$1003,0)),MATCH(Countries!$E28,$M$3:$M$1003,0)),MATCH(Countries!$F28,$M$3:$M$1003,0)),MATCH(Countries!$G28,$M$3:$M$1003,0)),MATCH(Countries!$H28,$M$3:$M$1003,0)),"X")   <- as written in C29  (pattern 3 of 9 in this row)
        values: C=29
    D:F  =IF(G$2="","",IF($C29="X","",INDEX($N$3:$CC$1003,$C29,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D29  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1875.398427, E=, F=
    G  =IF(A29="","",IF(G$2="","", IF(D29="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B29,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D29)))   <- as written in G29  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1875.398427
    H:I  =IF(H$2="","", IF(E29="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B29,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E29))   <- as written in H29  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M29="","",IF(COUNTIF(Countries!$B$1:$H$271,M29)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M29)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L29  (pattern 7 of 9 in this row)
        values: L=
    O  =N29*365*1.28   <- as written in O29  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.3799826  fmt 0%
    Q  entered values: Q=0.04452  fmt 0.0%
    R  =IFERROR(O29/(P29*(1-Q29)),"")   <- as written in R29  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[30] M="Bulgaria"
    A  =Countries!B29   <- as written in A30  (pattern 1 of 9 in this row)
        values: A=Burundi
    B  =Countries!I29   <- as written in B30  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B29,$M$3:$M$1003,0),MATCH(Countries!$C29,$M$3:$M$1003,0)),MATCH(Countries!$D29,$M$3:$M$1003,0)),MATCH(Countries!$E29,$M$3:$M$1003,0)),MATCH(Countries!$F29,$M$3:$M$1003,0)),MATCH(Countries!$G29,$M$3:$M$1003,0)),MATCH(Countries!$H29,$M$3:$M$1003,0)),"X")   <- as written in C30  (pattern 3 of 9 in this row)
        values: C=30
    D:F  =IF(G$2="","",IF($C30="X","",INDEX($N$3:$CC$1003,$C30,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D30  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=921.8683842, E=, F=
    G  =IF(A30="","",IF(G$2="","", IF(D30="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B30,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D30)))   <- as written in G30  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=921.8683842
    H:I  =IF(H$2="","", IF(E30="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B30,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E30))   <- as written in H30  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M30="","",IF(COUNTIF(Countries!$B$1:$H$271,M30)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M30)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L30  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=23.402508  fmt [$$]#,##0.00
    O  =N30*365*1.28   <- as written in O30  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=10933.65174
    P  entered values: P=0.5715224  fmt 0%
    Q  entered values: Q=0.0427  fmt 0.0%
    R  =IFERROR(O30/(P30*(1-Q30)),"")   <- as written in R30  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=19984.06902
    J:K  EMPTY (no value, no formula)
[31] M="Burkina Faso"
    A  =Countries!B30   <- as written in A31  (pattern 1 of 9 in this row)
        values: A=Cambodia
    B  =Countries!I30   <- as written in B31  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B30,$M$3:$M$1003,0),MATCH(Countries!$C30,$M$3:$M$1003,0)),MATCH(Countries!$D30,$M$3:$M$1003,0)),MATCH(Countries!$E30,$M$3:$M$1003,0)),MATCH(Countries!$F30,$M$3:$M$1003,0)),MATCH(Countries!$G30,$M$3:$M$1003,0)),MATCH(Countries!$H30,$M$3:$M$1003,0)),"X")   <- as written in C31  (pattern 3 of 9 in this row)
        values: C=31
    D:F  =IF(G$2="","",IF($C31="X","",INDEX($N$3:$CC$1003,$C31,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D31  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A31="","",IF(G$2="","", IF(D31="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B31,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D31)))   <- as written in G31  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9788.635641
    H:I  =IF(H$2="","", IF(E31="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B31,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E31))   <- as written in H31  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M31="","",IF(COUNTIF(Countries!$B$1:$H$271,M31)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M31)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L31  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.1207023  fmt [$$]#,##0.00
    O  =N31*365*1.28   <- as written in O31  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1457.992115
    P  entered values: P=0.8189083  fmt 0%
    Q  entered values: Q=0.05065  fmt 0.0%
    R  =IFERROR(O31/(P31*(1-Q31)),"")   <- as written in R31  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1875.398427
    J:K  EMPTY (no value, no formula)
[32] M="Burundi"
    A  =Countries!B31   <- as written in A32  (pattern 1 of 9 in this row)
        values: A=Cameroon
    B  =Countries!I31   <- as written in B32  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B31,$M$3:$M$1003,0),MATCH(Countries!$C31,$M$3:$M$1003,0)),MATCH(Countries!$D31,$M$3:$M$1003,0)),MATCH(Countries!$E31,$M$3:$M$1003,0)),MATCH(Countries!$F31,$M$3:$M$1003,0)),MATCH(Countries!$G31,$M$3:$M$1003,0)),MATCH(Countries!$H31,$M$3:$M$1003,0)),"X")   <- as written in C32  (pattern 3 of 9 in this row)
        values: C=32
    D:F  =IF(G$2="","",IF($C32="X","",INDEX($N$3:$CC$1003,$C32,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D32  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2363.543365, E=, F=
    G  =IF(A32="","",IF(G$2="","", IF(D32="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B32,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D32)))   <- as written in G32  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2363.543365
    H:I  =IF(H$2="","", IF(E32="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B32,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E32))   <- as written in H32  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M32="","",IF(COUNTIF(Countries!$B$1:$H$271,M32)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M32)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L32  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.795875  fmt [$$]#,##0.00
    O  =N32*365*1.28   <- as written in O32  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=839.0328
    P  entered values: P=0.9184651  fmt 0%
    Q  entered values: Q=0.00906  fmt 0.0%
    R  =IFERROR(O32/(P32*(1-Q32)),"")   <- as written in R32  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=921.8683842
    J:K  EMPTY (no value, no formula)
[33] M="Cambodia" | N="NA"
    A  =Countries!B32   <- as written in A33  (pattern 1 of 9 in this row)
        values: A=Canada
    B  =Countries!I32   <- as written in B33  (pattern 2 of 9 in this row)
        values: B=North America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B32,$M$3:$M$1003,0),MATCH(Countries!$C32,$M$3:$M$1003,0)),MATCH(Countries!$D32,$M$3:$M$1003,0)),MATCH(Countries!$E32,$M$3:$M$1003,0)),MATCH(Countries!$F32,$M$3:$M$1003,0)),MATCH(Countries!$G32,$M$3:$M$1003,0)),MATCH(Countries!$H32,$M$3:$M$1003,0)),"X")   <- as written in C33  (pattern 3 of 9 in this row)
        values: C=33
    D:F  =IF(G$2="","",IF($C33="X","",INDEX($N$3:$CC$1003,$C33,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D33  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=52398.10287, E=, F=
    G  =IF(A33="","",IF(G$2="","", IF(D33="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B33,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D33)))   <- as written in G33  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=52398.10287
    H:I  =IF(H$2="","", IF(E33="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B33,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E33))   <- as written in H33  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M33="","",IF(COUNTIF(Countries!$B$1:$H$271,M33)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M33)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L33  (pattern 7 of 9 in this row)
        values: L=
    O  =N33*365*1.28   <- as written in O33  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.56424873  fmt 0%
    Q  entered values: Q=0.00226  fmt 0.0%
    R  =IFERROR(O33/(P33*(1-Q33)),"")   <- as written in R33  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[34] M="Cameroon"
    A  =Countries!B33   <- as written in A34  (pattern 1 of 9 in this row)
        values: A=Cape Verde
    B  =Countries!I33   <- as written in B34  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B33,$M$3:$M$1003,0),MATCH(Countries!$C33,$M$3:$M$1003,0)),MATCH(Countries!$D33,$M$3:$M$1003,0)),MATCH(Countries!$E33,$M$3:$M$1003,0)),MATCH(Countries!$F33,$M$3:$M$1003,0)),MATCH(Countries!$G33,$M$3:$M$1003,0)),MATCH(Countries!$H33,$M$3:$M$1003,0)),"X")   <- as written in C34  (pattern 3 of 9 in this row)
        values: C=34
    D:F  =IF(G$2="","",IF($C34="X","",INDEX($N$3:$CC$1003,$C34,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D34  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7304.754314, E=, F=
    G  =IF(A34="","",IF(G$2="","", IF(D34="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B34,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D34)))   <- as written in G34  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7304.754314
    H:I  =IF(H$2="","", IF(E34="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B34,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E34))   <- as written in H34  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M34="","",IF(COUNTIF(Countries!$B$1:$H$271,M34)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M34)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L34  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.9085712  fmt [$$]#,##0.00
    O  =N34*365*1.28   <- as written in O34  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1826.084465
    P  entered values: P=0.802948  fmt 0%
    Q  entered values: Q=0.03779  fmt 0.0%
    R  =IFERROR(O34/(P34*(1-Q34)),"")   <- as written in R34  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2363.543365
    J:K  EMPTY (no value, no formula)
[35] M="Canada"
    A  =Countries!B34   <- as written in A35  (pattern 1 of 9 in this row)
        values: A=Central African Republic
    B  =Countries!I34   <- as written in B35  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B34,$M$3:$M$1003,0),MATCH(Countries!$C34,$M$3:$M$1003,0)),MATCH(Countries!$D34,$M$3:$M$1003,0)),MATCH(Countries!$E34,$M$3:$M$1003,0)),MATCH(Countries!$F34,$M$3:$M$1003,0)),MATCH(Countries!$G34,$M$3:$M$1003,0)),MATCH(Countries!$H34,$M$3:$M$1003,0)),"X")   <- as written in C35  (pattern 3 of 9 in this row)
        values: C=35
    D:F  =IF(G$2="","",IF($C35="X","",INDEX($N$3:$CC$1003,$C35,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D35  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=742.9967538, E=, F=
    G  =IF(A35="","",IF(G$2="","", IF(D35="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B35,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D35)))   <- as written in G35  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=742.9967538
    H:I  =IF(H$2="","", IF(E35="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B35,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E35))   <- as written in H35  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M35="","",IF(COUNTIF(Countries!$B$1:$H$271,M35)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M35)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L35  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=56.303295  fmt [$$]#,##0.00
    O  =N35*365*1.28   <- as written in O35  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=26304.89942
    P  entered values: P=0.5300043  fmt 0%
    Q  entered values: Q=0.0528  fmt 0.0%
    R  =IFERROR(O35/(P35*(1-Q35)),"")   <- as written in R35  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=52398.10287
    J:K  EMPTY (no value, no formula)
[36] M="Cape Verde"
    A  =Countries!B35   <- as written in A36  (pattern 1 of 9 in this row)
        values: A=Chad
    B  =Countries!I35   <- as written in B36  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B35,$M$3:$M$1003,0),MATCH(Countries!$C35,$M$3:$M$1003,0)),MATCH(Countries!$D35,$M$3:$M$1003,0)),MATCH(Countries!$E35,$M$3:$M$1003,0)),MATCH(Countries!$F35,$M$3:$M$1003,0)),MATCH(Countries!$G35,$M$3:$M$1003,0)),MATCH(Countries!$H35,$M$3:$M$1003,0)),"X")   <- as written in C36  (pattern 3 of 9 in this row)
        values: C=36
    D:F  =IF(G$2="","",IF($C36="X","",INDEX($N$3:$CC$1003,$C36,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D36  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1539.038291, E=, F=
    G  =IF(A36="","",IF(G$2="","", IF(D36="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B36,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D36)))   <- as written in G36  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1539.038291
    H:I  =IF(H$2="","", IF(E36="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B36,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E36))   <- as written in H36  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M36="","",IF(COUNTIF(Countries!$B$1:$H$271,M36)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M36)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L36  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.7278094  fmt [$$]#,##0.00
    O  =N36*365*1.28   <- as written in O36  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3143.232552
    P  entered values: P=0.49143394  fmt 0%
    Q  entered values: Q=0.1244  fmt 0.0%
    R  =IFERROR(O36/(P36*(1-Q36)),"")   <- as written in R36  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7304.754314
    J:K  EMPTY (no value, no formula)
[37] M="Central African Republic"
    A  =Countries!B36   <- as written in A37  (pattern 1 of 9 in this row)
        values: A=Chile
    B  =Countries!I36   <- as written in B37  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B36,$M$3:$M$1003,0),MATCH(Countries!$C36,$M$3:$M$1003,0)),MATCH(Countries!$D36,$M$3:$M$1003,0)),MATCH(Countries!$E36,$M$3:$M$1003,0)),MATCH(Countries!$F36,$M$3:$M$1003,0)),MATCH(Countries!$G36,$M$3:$M$1003,0)),MATCH(Countries!$H36,$M$3:$M$1003,0)),"X")   <- as written in C37  (pattern 3 of 9 in this row)
        values: C=37
    D:F  =IF(G$2="","",IF($C37="X","",INDEX($N$3:$CC$1003,$C37,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D37  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=22587.33328, E=, F=
    G  =IF(A37="","",IF(G$2="","", IF(D37="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B37,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D37)))   <- as written in G37  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=22587.33328
    H:I  =IF(H$2="","", IF(E37="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B37,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E37))   <- as written in H37  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M37="","",IF(COUNTIF(Countries!$B$1:$H$271,M37)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M37)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L37  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.5665926  fmt [$$]#,##0.00
    O  =N37*365*1.28   <- as written in O37  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=731.9120627
    P  entered values: P=1.0517741  fmt 0%
    Q  entered values: Q=0.06341  fmt 0.0%
    R  =IFERROR(O37/(P37*(1-Q37)),"")   <- as written in R37  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=742.9967538
    J:K  EMPTY (no value, no formula)
[38] M="Chad"
    A  =Countries!B37   <- as written in A38  (pattern 1 of 9 in this row)
        values: A=China
    B  =Countries!I37   <- as written in B38  (pattern 2 of 9 in this row)
        values: B=East Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B37,$M$3:$M$1003,0),MATCH(Countries!$C37,$M$3:$M$1003,0)),MATCH(Countries!$D37,$M$3:$M$1003,0)),MATCH(Countries!$E37,$M$3:$M$1003,0)),MATCH(Countries!$F37,$M$3:$M$1003,0)),MATCH(Countries!$G37,$M$3:$M$1003,0)),MATCH(Countries!$H37,$M$3:$M$1003,0)),"X")   <- as written in C38  (pattern 3 of 9 in this row)
        values: C=38
    D:F  =IF(G$2="","",IF($C38="X","",INDEX($N$3:$CC$1003,$C38,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D38  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=11426.32947, E=, F=
    G  =IF(A38="","",IF(G$2="","", IF(D38="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B38,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D38)))   <- as written in G38  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11426.32947
    H:I  =IF(H$2="","", IF(E38="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B38,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E38))   <- as written in H38  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M38="","",IF(COUNTIF(Countries!$B$1:$H$271,M38)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M38)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L38  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.106669  fmt [$$]#,##0.00
    O  =N38*365*1.28   <- as written in O38  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1451.435757
    P  entered values: P=0.95356895  fmt 0%
    Q  entered values: Q=0.011  fmt 0.0%
    R  =IFERROR(O38/(P38*(1-Q38)),"")   <- as written in R38  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1539.038291
    J:K  EMPTY (no value, no formula)
[39] M="Chile"
    A  =Countries!B38   <- as written in A39  (pattern 1 of 9 in this row)
        values: A=Colombia
    B  =Countries!I38   <- as written in B39  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B38,$M$3:$M$1003,0),MATCH(Countries!$C38,$M$3:$M$1003,0)),MATCH(Countries!$D38,$M$3:$M$1003,0)),MATCH(Countries!$E38,$M$3:$M$1003,0)),MATCH(Countries!$F38,$M$3:$M$1003,0)),MATCH(Countries!$G38,$M$3:$M$1003,0)),MATCH(Countries!$H38,$M$3:$M$1003,0)),"X")   <- as written in C39  (pattern 3 of 9 in this row)
        values: C=39
    D:F  =IF(G$2="","",IF($C39="X","",INDEX($N$3:$CC$1003,$C39,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D39  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=11818.44794, E=, F=
    G  =IF(A39="","",IF(G$2="","", IF(D39="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B39,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D39)))   <- as written in G39  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11818.44794
    H:I  =IF(H$2="","", IF(E39="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B39,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E39))   <- as written in H39  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M39="","",IF(COUNTIF(Countries!$B$1:$H$271,M39)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M39)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L39  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=19.984573  fmt [$$]#,##0.00
    O  =N39*365*1.28   <- as written in O39  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=9336.792506
    P  entered values: P=0.45053307  fmt 0%
    Q  entered values: Q=0.0825  fmt 0.0%
    R  =IFERROR(O39/(P39*(1-Q39)),"")   <- as written in R39  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=22587.33328
    J:K  EMPTY (no value, no formula)
[40] M="China"
    A  =Countries!B39   <- as written in A40  (pattern 1 of 9 in this row)
        values: A=Comoros
    B  =Countries!I39   <- as written in B40  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B39,$M$3:$M$1003,0),MATCH(Countries!$C39,$M$3:$M$1003,0)),MATCH(Countries!$D39,$M$3:$M$1003,0)),MATCH(Countries!$E39,$M$3:$M$1003,0)),MATCH(Countries!$F39,$M$3:$M$1003,0)),MATCH(Countries!$G39,$M$3:$M$1003,0)),MATCH(Countries!$H39,$M$3:$M$1003,0)),"X")   <- as written in C40  (pattern 3 of 9 in this row)
        values: C=40
    D:F  =IF(G$2="","",IF($C40="X","",INDEX($N$3:$CC$1003,$C40,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D40  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=3020.023007, E=, F=
    G  =IF(A40="","",IF(G$2="","", IF(D40="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B40,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D40)))   <- as written in G40  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=3020.023007
    H:I  =IF(H$2="","", IF(E40="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B40,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E40))   <- as written in H40  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M40="","",IF(COUNTIF(Countries!$B$1:$H$271,M40)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M40)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L40  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.393845  fmt [$$]#,##0.00
    O  =N40*365*1.28   <- as written in O40  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4856.004384
    P  entered values: P=0.44725716  fmt 0%
    Q  entered values: Q=0.0498  fmt 0.0%
    R  =IFERROR(O40/(P40*(1-Q40)),"")   <- as written in R40  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=11426.32947
    J:K  EMPTY (no value, no formula)
[41] M="Colombia"
    A  =Countries!B40   <- as written in A41  (pattern 1 of 9 in this row)
        values: A=Congo
    B  =Countries!I40   <- as written in B41  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B40,$M$3:$M$1003,0),MATCH(Countries!$C40,$M$3:$M$1003,0)),MATCH(Countries!$D40,$M$3:$M$1003,0)),MATCH(Countries!$E40,$M$3:$M$1003,0)),MATCH(Countries!$F40,$M$3:$M$1003,0)),MATCH(Countries!$G40,$M$3:$M$1003,0)),MATCH(Countries!$H40,$M$3:$M$1003,0)),"X")   <- as written in C41  (pattern 3 of 9 in this row)
        values: C=41
    D:F  =IF(G$2="","",IF($C41="X","",INDEX($N$3:$CC$1003,$C41,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D41  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2246.853646, E=, F=
    G  =IF(A41="","",IF(G$2="","", IF(D41="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B41,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D41)))   <- as written in G41  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2246.853646
    H:I  =IF(H$2="","", IF(E41="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B41,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E41))   <- as written in H41  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M41="","",IF(COUNTIF(Countries!$B$1:$H$271,M41)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M41)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L41  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=9.6840725  fmt [$$]#,##0.00
    O  =N41*365*1.28   <- as written in O41  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4524.398672
    P  entered values: P=0.42797665  fmt 0%
    Q  entered values: Q=0.1055  fmt 0.0%
    R  =IFERROR(O41/(P41*(1-Q41)),"")   <- as written in R41  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=11818.44794
    J:K  EMPTY (no value, no formula)
[42] M="Comoros"
    A  =Countries!B41   <- as written in A42  (pattern 1 of 9 in this row)
        values: A=Cook Islands
    B  =Countries!I41   <- as written in B42  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B41,$M$3:$M$1003,0),MATCH(Countries!$C41,$M$3:$M$1003,0)),MATCH(Countries!$D41,$M$3:$M$1003,0)),MATCH(Countries!$E41,$M$3:$M$1003,0)),MATCH(Countries!$F41,$M$3:$M$1003,0)),MATCH(Countries!$G41,$M$3:$M$1003,0)),MATCH(Countries!$H41,$M$3:$M$1003,0)),"X")   <- as written in C42  (pattern 3 of 9 in this row)
        values: C=42
    D:F  =IF(G$2="","",IF($C42="X","",INDEX($N$3:$CC$1003,$C42,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D42  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A42="","",IF(G$2="","", IF(D42="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B42,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D42)))   <- as written in G42  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E42="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B42,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E42))   <- as written in H42  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M42="","",IF(COUNTIF(Countries!$B$1:$H$271,M42)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M42)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L42  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.389313  fmt [$$]#,##0.00
    O  =N42*365*1.28   <- as written in O42  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2050.687034
    P  entered values: P=0.7204183  fmt 0%
    Q  entered values: Q=0.05745  fmt 0.0%
    R  =IFERROR(O42/(P42*(1-Q42)),"")   <- as written in R42  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=3020.023007
    J:K  EMPTY (no value, no formula)
[43] M="Congo"
    A  =Countries!B42   <- as written in A43  (pattern 1 of 9 in this row)
        values: A=Costa Rica
    B  =Countries!I42   <- as written in B43  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B42,$M$3:$M$1003,0),MATCH(Countries!$C42,$M$3:$M$1003,0)),MATCH(Countries!$D42,$M$3:$M$1003,0)),MATCH(Countries!$E42,$M$3:$M$1003,0)),MATCH(Countries!$F42,$M$3:$M$1003,0)),MATCH(Countries!$G42,$M$3:$M$1003,0)),MATCH(Countries!$H42,$M$3:$M$1003,0)),"X")   <- as written in C43  (pattern 3 of 9 in this row)
        values: C=43
    D:F  =IF(G$2="","",IF($C43="X","",INDEX($N$3:$CC$1003,$C43,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D43  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=18562.65055, E=, F=
    G  =IF(A43="","",IF(G$2="","", IF(D43="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B43,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D43)))   <- as written in G43  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=18562.65055
    H:I  =IF(H$2="","", IF(E43="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B43,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E43))   <- as written in H43  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M43="","",IF(COUNTIF(Countries!$B$1:$H$271,M43)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M43)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L43  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.9803798  fmt [$$]#,##0.00
    O  =N43*365*1.28   <- as written in O43  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1392.433443
    P  entered values: P=0.779304  fmt 0%
    Q  entered values: Q=0.20477  fmt 0.0%
    R  =IFERROR(O43/(P43*(1-Q43)),"")   <- as written in R43  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2246.853646
    J:K  EMPTY (no value, no formula)
[44] M="Cook Islands" | N="NA"
    A  =Countries!B43   <- as written in A44  (pattern 1 of 9 in this row)
        values: A=Côte d'Ivoire
    B  =Countries!I43   <- as written in B44  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B43,$M$3:$M$1003,0),MATCH(Countries!$C43,$M$3:$M$1003,0)),MATCH(Countries!$D43,$M$3:$M$1003,0)),MATCH(Countries!$E43,$M$3:$M$1003,0)),MATCH(Countries!$F43,$M$3:$M$1003,0)),MATCH(Countries!$G43,$M$3:$M$1003,0)),MATCH(Countries!$H43,$M$3:$M$1003,0)),"X")   <- as written in C44  (pattern 3 of 9 in this row)
        values: C=44
    D:F  =IF(G$2="","",IF($C44="X","",INDEX($N$3:$CC$1003,$C44,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D44  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2661.219518, E=, F=
    G  =IF(A44="","",IF(G$2="","", IF(D44="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B44,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D44)))   <- as written in G44  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2661.219518
    H:I  =IF(H$2="","", IF(E44="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B44,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E44))   <- as written in H44  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M44="","",IF(COUNTIF(Countries!$B$1:$H$271,M44)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M44)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L44  (pattern 7 of 9 in this row)
        values: L=
    O  =N44*365*1.28   <- as written in O44  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.6057497  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O44/(P44*(1-Q44)),"")   <- as written in R44  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[45] M="Costa Rica"
    A  =Countries!B44   <- as written in A45  (pattern 1 of 9 in this row)
        values: A=Croatia
    B  =Countries!I44   <- as written in B45  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B44,$M$3:$M$1003,0),MATCH(Countries!$C44,$M$3:$M$1003,0)),MATCH(Countries!$D44,$M$3:$M$1003,0)),MATCH(Countries!$E44,$M$3:$M$1003,0)),MATCH(Countries!$F44,$M$3:$M$1003,0)),MATCH(Countries!$G44,$M$3:$M$1003,0)),MATCH(Countries!$H44,$M$3:$M$1003,0)),"X")   <- as written in C45  (pattern 3 of 9 in this row)
        values: C=45
    D:F  =IF(G$2="","",IF($C45="X","",INDEX($N$3:$CC$1003,$C45,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D45  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=24645.27528, E=, F=
    G  =IF(A45="","",IF(G$2="","", IF(D45="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B45,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D45)))   <- as written in G45  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24645.27528
    H:I  =IF(H$2="","", IF(E45="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B45,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E45))   <- as written in H45  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M45="","",IF(COUNTIF(Countries!$B$1:$H$271,M45)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M45)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L45  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=15.86023  fmt [$$]#,##0.00
    O  =N45*365*1.28   <- as written in O45  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=7409.899456
    P  entered values: P=0.450139  fmt 0%
    Q  entered values: Q=0.1132  fmt 0.0%
    R  =IFERROR(O45/(P45*(1-Q45)),"")   <- as written in R45  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=18562.65055
    J:K  EMPTY (no value, no formula)
[46] M="Cote d'Ivoire"
    A  =Countries!B45   <- as written in A46  (pattern 1 of 9 in this row)
        values: A=Cuba
    B  =Countries!I45   <- as written in B46  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B45,$M$3:$M$1003,0),MATCH(Countries!$C45,$M$3:$M$1003,0)),MATCH(Countries!$D45,$M$3:$M$1003,0)),MATCH(Countries!$E45,$M$3:$M$1003,0)),MATCH(Countries!$F45,$M$3:$M$1003,0)),MATCH(Countries!$G45,$M$3:$M$1003,0)),MATCH(Countries!$H45,$M$3:$M$1003,0)),"X")   <- as written in C46  (pattern 3 of 9 in this row)
        values: C=46
    D:F  =IF(G$2="","",IF($C46="X","",INDEX($N$3:$CC$1003,$C46,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D46  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A46="","",IF(G$2="","", IF(D46="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B46,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D46)))   <- as written in G46  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E46="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B46,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E46))   <- as written in H46  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M46="","",IF(COUNTIF(Countries!$B$1:$H$271,M46)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M46)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L46  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.336595  fmt [$$]#,##0.00
    O  =N46*365*1.28   <- as written in O46  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2026.057184
    P  entered values: P=0.7807597  fmt 0%
    Q  entered values: Q=0.02489  fmt 0.0%
    R  =IFERROR(O46/(P46*(1-Q46)),"")   <- as written in R46  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2661.219518
    J:K  EMPTY (no value, no formula)
[47] M="Croatia"
    A  =Countries!B46   <- as written in A47  (pattern 1 of 9 in this row)
        values: A=Cyprus
    B  =Countries!I46   <- as written in B47  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B46,$M$3:$M$1003,0),MATCH(Countries!$C46,$M$3:$M$1003,0)),MATCH(Countries!$D46,$M$3:$M$1003,0)),MATCH(Countries!$E46,$M$3:$M$1003,0)),MATCH(Countries!$F46,$M$3:$M$1003,0)),MATCH(Countries!$G46,$M$3:$M$1003,0)),MATCH(Countries!$H46,$M$3:$M$1003,0)),"X")   <- as written in C47  (pattern 3 of 9 in this row)
        values: C=48
    D:F  =IF(G$2="","",IF($C47="X","",INDEX($N$3:$CC$1003,$C47,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D47  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=52479.12976, E=, F=
    G  =IF(A47="","",IF(G$2="","", IF(D47="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B47,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D47)))   <- as written in G47  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=52479.12976
    H:I  =IF(H$2="","", IF(E47="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B47,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E47))   <- as written in H47  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M47="","",IF(COUNTIF(Countries!$B$1:$H$271,M47)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M47)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L47  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=28.754229  fmt [$$]#,##0.00
    O  =N47*365*1.28   <- as written in O47  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=13433.97579
    P  entered values: P=0.5858699  fmt 0%
    Q  entered values: Q=0.0696  fmt 0.0%
    R  =IFERROR(O47/(P47*(1-Q47)),"")   <- as written in R47  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=24645.27528
    J:K  EMPTY (no value, no formula)
[48] M="Cuba" | N="NA"
    A  =Countries!B47   <- as written in A48  (pattern 1 of 9 in this row)
        values: A=Czechia
    B  =Countries!I47   <- as written in B48  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B47,$M$3:$M$1003,0),MATCH(Countries!$C47,$M$3:$M$1003,0)),MATCH(Countries!$D47,$M$3:$M$1003,0)),MATCH(Countries!$E47,$M$3:$M$1003,0)),MATCH(Countries!$F47,$M$3:$M$1003,0)),MATCH(Countries!$G47,$M$3:$M$1003,0)),MATCH(Countries!$H47,$M$3:$M$1003,0)),"X")   <- as written in C48  (pattern 3 of 9 in this row)
        values: C=49
    D:F  =IF(G$2="","",IF($C48="X","",INDEX($N$3:$CC$1003,$C48,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D48  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=30930.22833, E=, F=
    G  =IF(A48="","",IF(G$2="","", IF(D48="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B48,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D48)))   <- as written in G48  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=30930.22833
    H:I  =IF(H$2="","", IF(E48="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B48,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E48))   <- as written in H48  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M48="","",IF(COUNTIF(Countries!$B$1:$H$271,M48)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M48)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L48  (pattern 7 of 9 in this row)
        values: L=
    O  =N48*365*1.28   <- as written in O48  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.46398045  fmt 0%
    Q  entered values: Q=0.01254  fmt 0.0%
    R  =IFERROR(O48/(P48*(1-Q48)),"")   <- as written in R48  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[49] M="Curacao" | N="NA"
    A  =Countries!B48   <- as written in A49  (pattern 1 of 9 in this row)
        values: A=Denmark
    B  =Countries!I48   <- as written in B49  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B48,$M$3:$M$1003,0),MATCH(Countries!$C48,$M$3:$M$1003,0)),MATCH(Countries!$D48,$M$3:$M$1003,0)),MATCH(Countries!$E48,$M$3:$M$1003,0)),MATCH(Countries!$F48,$M$3:$M$1003,0)),MATCH(Countries!$G48,$M$3:$M$1003,0)),MATCH(Countries!$H48,$M$3:$M$1003,0)),"X")   <- as written in C49  (pattern 3 of 9 in this row)
        values: C=51
    D:F  =IF(G$2="","",IF($C49="X","",INDEX($N$3:$CC$1003,$C49,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D49  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=48649.70581, E=, F=
    G  =IF(A49="","",IF(G$2="","", IF(D49="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B49,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D49)))   <- as written in G49  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=48649.70581
    H:I  =IF(H$2="","", IF(E49="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B49,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E49))   <- as written in H49  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M49="","",IF(COUNTIF(Countries!$B$1:$H$271,M49)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M49)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L49  (pattern 7 of 9 in this row)
        values: L=Not a country
    O  =N49*365*1.28   <- as written in O49  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.46034683  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O49/(P49*(1-Q49)),"")   <- as written in R49  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[50] M="Cyprus"
    A  =Countries!B49   <- as written in A50  (pattern 1 of 9 in this row)
        values: A=Djibouti
    B  =Countries!I49   <- as written in B50  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B49,$M$3:$M$1003,0),MATCH(Countries!$C49,$M$3:$M$1003,0)),MATCH(Countries!$D49,$M$3:$M$1003,0)),MATCH(Countries!$E49,$M$3:$M$1003,0)),MATCH(Countries!$F49,$M$3:$M$1003,0)),MATCH(Countries!$G49,$M$3:$M$1003,0)),MATCH(Countries!$H49,$M$3:$M$1003,0)),"X")   <- as written in C50  (pattern 3 of 9 in this row)
        values: C=52
    D:F  =IF(G$2="","",IF($C50="X","",INDEX($N$3:$CC$1003,$C50,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D50  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4982.762035, E=, F=
    G  =IF(A50="","",IF(G$2="","", IF(D50="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B50,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D50)))   <- as written in G50  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4982.762035
    H:I  =IF(H$2="","", IF(E50="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B50,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E50))   <- as written in H50  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M50="","",IF(COUNTIF(Countries!$B$1:$H$271,M50)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M50)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L50  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=45.669167  fmt [$$]#,##0.00
    O  =N50*365*1.28   <- as written in O50  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=21336.63482
    P  entered values: P=0.4361443  fmt 0%
    Q  entered values: Q=0.0678  fmt 0.0%
    R  =IFERROR(O50/(P50*(1-Q50)),"")   <- as written in R50  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=52479.12976
    J:K  EMPTY (no value, no formula)
[51] M="Czechia"
    A  =Countries!B50   <- as written in A51  (pattern 1 of 9 in this row)
        values: A=Dominica
    B  =Countries!I50   <- as written in B51  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B50,$M$3:$M$1003,0),MATCH(Countries!$C50,$M$3:$M$1003,0)),MATCH(Countries!$D50,$M$3:$M$1003,0)),MATCH(Countries!$E50,$M$3:$M$1003,0)),MATCH(Countries!$F50,$M$3:$M$1003,0)),MATCH(Countries!$G50,$M$3:$M$1003,0)),MATCH(Countries!$H50,$M$3:$M$1003,0)),"X")   <- as written in C51  (pattern 3 of 9 in this row)
        values: C=53
    D:F  =IF(G$2="","",IF($C51="X","",INDEX($N$3:$CC$1003,$C51,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D51  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A51="","",IF(G$2="","", IF(D51="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B51,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D51)))   <- as written in G51  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E51="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B51,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E51))   <- as written in H51  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M51="","",IF(COUNTIF(Countries!$B$1:$H$271,M51)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M51)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L51  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=36.751797  fmt [$$]#,##0.00
    O  =N51*365*1.28   <- as written in O51  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=17170.43956
    P  entered values: P=0.56773838  fmt 0%
    Q  entered values: Q=0.0222  fmt 0.0%
    R  =IFERROR(O51/(P51*(1-Q51)),"")   <- as written in R51  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=30930.22833
    J:K  EMPTY (no value, no formula)
[52] M="Democratic Republic of Congo"
    A  =Countries!B51   <- as written in A52  (pattern 1 of 9 in this row)
        values: A=Dominican Republic
    B  =Countries!I51   <- as written in B52  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B51,$M$3:$M$1003,0),MATCH(Countries!$C51,$M$3:$M$1003,0)),MATCH(Countries!$D51,$M$3:$M$1003,0)),MATCH(Countries!$E51,$M$3:$M$1003,0)),MATCH(Countries!$F51,$M$3:$M$1003,0)),MATCH(Countries!$G51,$M$3:$M$1003,0)),MATCH(Countries!$H51,$M$3:$M$1003,0)),"X")   <- as written in C52  (pattern 3 of 9 in this row)
        values: C=54
    D:F  =IF(G$2="","",IF($C52="X","",INDEX($N$3:$CC$1003,$C52,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D52  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=10647.23914, E=, F=
    G  =IF(A52="","",IF(G$2="","", IF(D52="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B52,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D52)))   <- as written in G52  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=10647.23914
    H:I  =IF(H$2="","", IF(E52="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B52,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E52))   <- as written in H52  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M52="","",IF(COUNTIF(Countries!$B$1:$H$271,M52)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M52)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L52  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.1797127  fmt [$$]#,##0.00
    O  =N52*365*1.28   <- as written in O52  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=551.1617734
    P  entered values: P=0.9668238  fmt 0%
    Q  entered values: Q=0.04685  fmt 0.0%
    R  =IFERROR(O52/(P52*(1-Q52)),"")   <- as written in R52  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=598.0954574
    J:K  EMPTY (no value, no formula)
[53] M="Denmark"
    A  =Countries!B52   <- as written in A53  (pattern 1 of 9 in this row)
        values: A=DR Congo
    B  =Countries!I52   <- as written in B53  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B52,$M$3:$M$1003,0),MATCH(Countries!$C52,$M$3:$M$1003,0)),MATCH(Countries!$D52,$M$3:$M$1003,0)),MATCH(Countries!$E52,$M$3:$M$1003,0)),MATCH(Countries!$F52,$M$3:$M$1003,0)),MATCH(Countries!$G52,$M$3:$M$1003,0)),MATCH(Countries!$H52,$M$3:$M$1003,0)),"X")   <- as written in C53  (pattern 3 of 9 in this row)
        values: C=50
    D:F  =IF(G$2="","",IF($C53="X","",INDEX($N$3:$CC$1003,$C53,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D53  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=598.0954574, E=, F=
    G  =IF(A53="","",IF(G$2="","", IF(D53="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B53,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D53)))   <- as written in G53  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=598.0954574
    H:I  =IF(H$2="","", IF(E53="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B53,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E53))   <- as written in H53  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M53="","",IF(COUNTIF(Countries!$B$1:$H$271,M53)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M53)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L53  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=57.08956  fmt [$$]#,##0.00
    O  =N53*365*1.28   <- as written in O53  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=26672.24243
    P  entered values: P=0.57366417  fmt 0%
    Q  entered values: Q=0.0443  fmt 0.0%
    R  =IFERROR(O53/(P53*(1-Q53)),"")   <- as written in R53  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=48649.70581
    J:K  EMPTY (no value, no formula)
[54] M="Djibouti"
    A  =Countries!B53   <- as written in A54  (pattern 1 of 9 in this row)
        values: A=Ecuador
    B  =Countries!I53   <- as written in B54  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B53,$M$3:$M$1003,0),MATCH(Countries!$C53,$M$3:$M$1003,0)),MATCH(Countries!$D53,$M$3:$M$1003,0)),MATCH(Countries!$E53,$M$3:$M$1003,0)),MATCH(Countries!$F53,$M$3:$M$1003,0)),MATCH(Countries!$G53,$M$3:$M$1003,0)),MATCH(Countries!$H53,$M$3:$M$1003,0)),"X")   <- as written in C54  (pattern 3 of 9 in this row)
        values: C=56
    D:F  =IF(G$2="","",IF($C54="X","",INDEX($N$3:$CC$1003,$C54,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D54  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=10457.20263, E=, F=
    G  =IF(A54="","",IF(G$2="","", IF(D54="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B54,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D54)))   <- as written in G54  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=10457.20263
    H:I  =IF(H$2="","", IF(E54="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B54,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E54))   <- as written in H54  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M54="","",IF(COUNTIF(Countries!$B$1:$H$271,M54)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M54)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L54  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.0851326  fmt [$$]#,##0.00
    O  =N54*365*1.28   <- as written in O54  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1908.573951
    P  entered values: P=0.52231617  fmt 0%
    Q  entered values: Q=0.26666  fmt 0.0%
    R  =IFERROR(O54/(P54*(1-Q54)),"")   <- as written in R54  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4982.762035
    J:K  EMPTY (no value, no formula)
[55] M="Dominica" | N="NA"
    A  =Countries!B54   <- as written in A55  (pattern 1 of 9 in this row)
        values: A=Egypt
    B  =Countries!I54   <- as written in B55  (pattern 2 of 9 in this row)
        values: B=North Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B54,$M$3:$M$1003,0),MATCH(Countries!$C54,$M$3:$M$1003,0)),MATCH(Countries!$D54,$M$3:$M$1003,0)),MATCH(Countries!$E54,$M$3:$M$1003,0)),MATCH(Countries!$F54,$M$3:$M$1003,0)),MATCH(Countries!$G54,$M$3:$M$1003,0)),MATCH(Countries!$H54,$M$3:$M$1003,0)),"X")   <- as written in C55  (pattern 3 of 9 in this row)
        values: C=57
    D:F  =IF(G$2="","",IF($C55="X","",INDEX($N$3:$CC$1003,$C55,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D55  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4529.494752, E=, F=
    G  =IF(A55="","",IF(G$2="","", IF(D55="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B55,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D55)))   <- as written in G55  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4529.494752
    H:I  =IF(H$2="","", IF(E55="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B55,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E55))   <- as written in H55  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M55="","",IF(COUNTIF(Countries!$B$1:$H$271,M55)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M55)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L55  (pattern 7 of 9 in this row)
        values: L=
    O  =N55*365*1.28   <- as written in O55  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.4463746  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O55/(P55*(1-Q55)),"")   <- as written in R55  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[56] M="Dominican Republic"
    A  =Countries!B55   <- as written in A56  (pattern 1 of 9 in this row)
        values: A=El Salvador
    B  =Countries!I55   <- as written in B56  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B55,$M$3:$M$1003,0),MATCH(Countries!$C55,$M$3:$M$1003,0)),MATCH(Countries!$D55,$M$3:$M$1003,0)),MATCH(Countries!$E55,$M$3:$M$1003,0)),MATCH(Countries!$F55,$M$3:$M$1003,0)),MATCH(Countries!$G55,$M$3:$M$1003,0)),MATCH(Countries!$H55,$M$3:$M$1003,0)),"X")   <- as written in C56  (pattern 3 of 9 in this row)
        values: C=58
    D:F  =IF(G$2="","",IF($C56="X","",INDEX($N$3:$CC$1003,$C56,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D56  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=10031.11407, E=, F=
    G  =IF(A56="","",IF(G$2="","", IF(D56="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B56,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D56)))   <- as written in G56  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=10031.11407
    H:I  =IF(H$2="","", IF(E56="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B56,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E56))   <- as written in H56  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M56="","",IF(COUNTIF(Countries!$B$1:$H$271,M56)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M56)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L56  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=11.336495  fmt [$$]#,##0.00
    O  =N56*365*1.28   <- as written in O56  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5296.410464
    P  entered values: P=0.52641857  fmt 0%
    Q  entered values: Q=0.05504  fmt 0.0%
    R  =IFERROR(O56/(P56*(1-Q56)),"")   <- as written in R56  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=10647.23914
    J:K  EMPTY (no value, no formula)
[57] M="East Timor"
    A  =Countries!B56   <- as written in A57  (pattern 1 of 9 in this row)
        values: A=Equatorial Guinea
    B  =Countries!I56   <- as written in B57  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B56,$M$3:$M$1003,0),MATCH(Countries!$C56,$M$3:$M$1003,0)),MATCH(Countries!$D56,$M$3:$M$1003,0)),MATCH(Countries!$E56,$M$3:$M$1003,0)),MATCH(Countries!$F56,$M$3:$M$1003,0)),MATCH(Countries!$G56,$M$3:$M$1003,0)),MATCH(Countries!$H56,$M$3:$M$1003,0)),"X")   <- as written in C57  (pattern 3 of 9 in this row)
        values: C=59
    D:F  =IF(G$2="","",IF($C57="X","",INDEX($N$3:$CC$1003,$C57,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D57  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A57="","",IF(G$2="","", IF(D57="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B57,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D57)))   <- as written in G57  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2791.469713
    H:I  =IF(H$2="","", IF(E57="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B57,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E57))   <- as written in H57  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M57="","",IF(COUNTIF(Countries!$B$1:$H$271,M57)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M57)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L57  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.8969195  fmt [$$]#,##0.00
    O  =N57*365*1.28   <- as written in O57  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1353.44079
    P  entered values: P=0.6546412  fmt 0%
    Q  entered values: Q=0.01786  fmt 0.0%
    R  =IFERROR(O57/(P57*(1-Q57)),"")   <- as written in R57  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2105.050543
    J:K  EMPTY (no value, no formula)
[58] M="Ecuador"
    A  =Countries!B57   <- as written in A58  (pattern 1 of 9 in this row)
        values: A=Eritrea
    B  =Countries!I57   <- as written in B58  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B57,$M$3:$M$1003,0),MATCH(Countries!$C57,$M$3:$M$1003,0)),MATCH(Countries!$D57,$M$3:$M$1003,0)),MATCH(Countries!$E57,$M$3:$M$1003,0)),MATCH(Countries!$F57,$M$3:$M$1003,0)),MATCH(Countries!$G57,$M$3:$M$1003,0)),MATCH(Countries!$H57,$M$3:$M$1003,0)),"X")   <- as written in C58  (pattern 3 of 9 in this row)
        values: C=60
    D:F  =IF(G$2="","",IF($C58="X","",INDEX($N$3:$CC$1003,$C58,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D58  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A58="","",IF(G$2="","", IF(D58="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B58,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D58)))   <- as written in G58  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2791.469713
    H:I  =IF(H$2="","", IF(E58="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B58,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E58))   <- as written in H58  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M58="","",IF(COUNTIF(Countries!$B$1:$H$271,M58)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M58)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L58  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.6552725  fmt [$$]#,##0.00
    O  =N58*365*1.28   <- as written in O58  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4978.143312
    P  entered values: P=0.494648  fmt 0%
    Q  entered values: Q=0.0376  fmt 0.0%
    R  =IFERROR(O58/(P58*(1-Q58)),"")   <- as written in R58  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=10457.20263
    J:K  EMPTY (no value, no formula)
[59] M="Egypt"
    A  =Countries!B58   <- as written in A59  (pattern 1 of 9 in this row)
        values: A=Estonia
    B  =Countries!I58   <- as written in B59  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B58,$M$3:$M$1003,0),MATCH(Countries!$C58,$M$3:$M$1003,0)),MATCH(Countries!$D58,$M$3:$M$1003,0)),MATCH(Countries!$E58,$M$3:$M$1003,0)),MATCH(Countries!$F58,$M$3:$M$1003,0)),MATCH(Countries!$G58,$M$3:$M$1003,0)),MATCH(Countries!$H58,$M$3:$M$1003,0)),"X")   <- as written in C59  (pattern 3 of 9 in this row)
        values: C=61
    D:F  =IF(G$2="","",IF($C59="X","",INDEX($N$3:$CC$1003,$C59,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D59  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=33931.19161, E=, F=
    G  =IF(A59="","",IF(G$2="","", IF(D59="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B59,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D59)))   <- as written in G59  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=33931.19161
    H:I  =IF(H$2="","", IF(E59="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B59,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E59))   <- as written in H59  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M59="","",IF(COUNTIF(Countries!$B$1:$H$271,M59)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M59)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L59  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.422779  fmt [$$]#,##0.00
    O  =N59*365*1.28   <- as written in O59  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2533.522349
    P  entered values: P=0.59756508  fmt 0%
    Q  entered values: Q=0.06397  fmt 0.0%
    R  =IFERROR(O59/(P59*(1-Q59)),"")   <- as written in R59  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4529.494752
    J:K  EMPTY (no value, no formula)
[60] M="El Salvador"
    A  =Countries!B59   <- as written in A60  (pattern 1 of 9 in this row)
        values: A=Eswatini
    B  =Countries!I59   <- as written in B60  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B59,$M$3:$M$1003,0),MATCH(Countries!$C59,$M$3:$M$1003,0)),MATCH(Countries!$D59,$M$3:$M$1003,0)),MATCH(Countries!$E59,$M$3:$M$1003,0)),MATCH(Countries!$F59,$M$3:$M$1003,0)),MATCH(Countries!$G59,$M$3:$M$1003,0)),MATCH(Countries!$H59,$M$3:$M$1003,0)),"X")   <- as written in C60  (pattern 3 of 9 in this row)
        values: C=62
    D:F  =IF(G$2="","",IF($C60="X","",INDEX($N$3:$CC$1003,$C60,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D60  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2933.488824, E=, F=
    G  =IF(A60="","",IF(G$2="","", IF(D60="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B60,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D60)))   <- as written in G60  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2933.488824
    H:I  =IF(H$2="","", IF(E60="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B60,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E60))   <- as written in H60  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M60="","",IF(COUNTIF(Countries!$B$1:$H$271,M60)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M60)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L60  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.355628  fmt [$$]#,##0.00
    O  =N60*365*1.28   <- as written in O60  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4838.149402
    P  entered values: P=0.4972312  fmt 0%
    Q  entered values: Q=0.03  fmt 0.0%
    R  =IFERROR(O60/(P60*(1-Q60)),"")   <- as written in R60  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=10031.11407
    J:K  EMPTY (no value, no formula)
[61] M="Equatorial Guinea" | N="NA"
    A  =Countries!B60   <- as written in A61  (pattern 1 of 9 in this row)
        values: A=Ethiopia
    B  =Countries!I60   <- as written in B61  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B60,$M$3:$M$1003,0),MATCH(Countries!$C60,$M$3:$M$1003,0)),MATCH(Countries!$D60,$M$3:$M$1003,0)),MATCH(Countries!$E60,$M$3:$M$1003,0)),MATCH(Countries!$F60,$M$3:$M$1003,0)),MATCH(Countries!$G60,$M$3:$M$1003,0)),MATCH(Countries!$H60,$M$3:$M$1003,0)),"X")   <- as written in C61  (pattern 3 of 9 in this row)
        values: C=63
    D:F  =IF(G$2="","",IF($C61="X","",INDEX($N$3:$CC$1003,$C61,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D61  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2000.81077, E=, F=
    G  =IF(A61="","",IF(G$2="","", IF(D61="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B61,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D61)))   <- as written in G61  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2000.81077
    H:I  =IF(H$2="","", IF(E61="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B61,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E61))   <- as written in H61  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M61="","",IF(COUNTIF(Countries!$B$1:$H$271,M61)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M61)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L61  (pattern 7 of 9 in this row)
        values: L=
    O  =N61*365*1.28   <- as written in O61  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.6980037  fmt 0%
    Q  entered values: Q=0.08584  fmt 0.0%
    R  =IFERROR(O61/(P61*(1-Q61)),"")   <- as written in R61  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[62] M="Eritrea" | N="NA"
    A  =Countries!B61   <- as written in A62  (pattern 1 of 9 in this row)
        values: A=Fiji
    B  =Countries!I61   <- as written in B62  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B61,$M$3:$M$1003,0),MATCH(Countries!$C61,$M$3:$M$1003,0)),MATCH(Countries!$D61,$M$3:$M$1003,0)),MATCH(Countries!$E61,$M$3:$M$1003,0)),MATCH(Countries!$F61,$M$3:$M$1003,0)),MATCH(Countries!$G61,$M$3:$M$1003,0)),MATCH(Countries!$H61,$M$3:$M$1003,0)),"X")   <- as written in C62  (pattern 3 of 9 in this row)
        values: C=64
    D:F  =IF(G$2="","",IF($C62="X","",INDEX($N$3:$CC$1003,$C62,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D62  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=6390.018006, E=, F=
    G  =IF(A62="","",IF(G$2="","", IF(D62="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B62,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D62)))   <- as written in G62  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=6390.018006
    H:I  =IF(H$2="","", IF(E62="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B62,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E62))   <- as written in H62  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M62="","",IF(COUNTIF(Countries!$B$1:$H$271,M62)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M62)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L62  (pattern 7 of 9 in this row)
        values: L=
    O  =N62*365*1.28   <- as written in O62  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.7491229  fmt 0%
    Q  entered values: Q=0.05974  fmt 0.0%
    R  =IFERROR(O62/(P62*(1-Q62)),"")   <- as written in R62  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[63] M="Estonia"
    A  =Countries!B62   <- as written in A63  (pattern 1 of 9 in this row)
        values: A=Finland
    B  =Countries!I62   <- as written in B63  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B62,$M$3:$M$1003,0),MATCH(Countries!$C62,$M$3:$M$1003,0)),MATCH(Countries!$D62,$M$3:$M$1003,0)),MATCH(Countries!$E62,$M$3:$M$1003,0)),MATCH(Countries!$F62,$M$3:$M$1003,0)),MATCH(Countries!$G62,$M$3:$M$1003,0)),MATCH(Countries!$H62,$M$3:$M$1003,0)),"X")   <- as written in C63  (pattern 3 of 9 in this row)
        values: C=65
    D:F  =IF(G$2="","",IF($C63="X","",INDEX($N$3:$CC$1003,$C63,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D63  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=41473.72658, E=, F=
    G  =IF(A63="","",IF(G$2="","", IF(D63="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B63,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D63)))   <- as written in G63  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=41473.72658
    H:I  =IF(H$2="","", IF(E63="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B63,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E63))   <- as written in H63  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M63="","",IF(COUNTIF(Countries!$B$1:$H$271,M63)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M63)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L63  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=40.0546  fmt [$$]#,##0.00
    O  =N63*365*1.28   <- as written in O63  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=18713.50912
    P  entered values: P=0.58404476  fmt 0%
    Q  entered values: Q=0.0557  fmt 0.0%
    R  =IFERROR(O63/(P63*(1-Q63)),"")   <- as written in R63  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=33931.19161
    J:K  EMPTY (no value, no formula)
[64] M="Eswatini"
    A  =Countries!B63   <- as written in A64  (pattern 1 of 9 in this row)
        values: A=France
    B  =Countries!I63   <- as written in B64  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B63,$M$3:$M$1003,0),MATCH(Countries!$C63,$M$3:$M$1003,0)),MATCH(Countries!$D63,$M$3:$M$1003,0)),MATCH(Countries!$E63,$M$3:$M$1003,0)),MATCH(Countries!$F63,$M$3:$M$1003,0)),MATCH(Countries!$G63,$M$3:$M$1003,0)),MATCH(Countries!$H63,$M$3:$M$1003,0)),"X")   <- as written in C64  (pattern 3 of 9 in this row)
        values: C=66
    D:F  =IF(G$2="","",IF($C64="X","",INDEX($N$3:$CC$1003,$C64,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D64  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=40069.4626, E=, F=
    G  =IF(A64="","",IF(G$2="","", IF(D64="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B64,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D64)))   <- as written in G64  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=40069.4626
    H:I  =IF(H$2="","", IF(E64="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B64,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E64))   <- as written in H64  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M64="","",IF(COUNTIF(Countries!$B$1:$H$271,M64)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M64)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L64  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.9537303  fmt [$$]#,##0.00
    O  =N64*365*1.28   <- as written in O64  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1379.982796
    P  entered values: P=0.60812046  fmt 0%
    Q  entered values: Q=0.22643  fmt 0.0%
    R  =IFERROR(O64/(P64*(1-Q64)),"")   <- as written in R64  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2933.488824
    J:K  EMPTY (no value, no formula)
[65] M="Ethiopia"
    A  =Countries!B64   <- as written in A65  (pattern 1 of 9 in this row)
        values: A=Gabon
    B  =Countries!I64   <- as written in B65  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B64,$M$3:$M$1003,0),MATCH(Countries!$C64,$M$3:$M$1003,0)),MATCH(Countries!$D64,$M$3:$M$1003,0)),MATCH(Countries!$E64,$M$3:$M$1003,0)),MATCH(Countries!$F64,$M$3:$M$1003,0)),MATCH(Countries!$G64,$M$3:$M$1003,0)),MATCH(Countries!$H64,$M$3:$M$1003,0)),"X")   <- as written in C65  (pattern 3 of 9 in this row)
        values: C=67
    D:F  =IF(G$2="","",IF($C65="X","",INDEX($N$3:$CC$1003,$C65,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D65  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=8292.939973, E=, F=
    G  =IF(A65="","",IF(G$2="","", IF(D65="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B65,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D65)))   <- as written in G65  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=8292.939973
    H:I  =IF(H$2="","", IF(E65="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B65,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E65))   <- as written in H65  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M65="","",IF(COUNTIF(Countries!$B$1:$H$271,M65)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M65)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L65  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.0618846  fmt [$$]#,##0.00
    O  =N65*365*1.28   <- as written in O65  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1430.512485
    P  entered values: P=0.7402458  fmt 0%
    Q  entered values: Q=0.03415  fmt 0.0%
    R  =IFERROR(O65/(P65*(1-Q65)),"")   <- as written in R65  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2000.81077
    J:K  EMPTY (no value, no formula)
[66] M="Fiji"
    A  =Countries!B65   <- as written in A66  (pattern 1 of 9 in this row)
        values: A=Gambia
    B  =Countries!I65   <- as written in B66  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B65,$M$3:$M$1003,0),MATCH(Countries!$C65,$M$3:$M$1003,0)),MATCH(Countries!$D65,$M$3:$M$1003,0)),MATCH(Countries!$E65,$M$3:$M$1003,0)),MATCH(Countries!$F65,$M$3:$M$1003,0)),MATCH(Countries!$G65,$M$3:$M$1003,0)),MATCH(Countries!$H65,$M$3:$M$1003,0)),"X")   <- as written in C66  (pattern 3 of 9 in this row)
        values: C=68
    D:F  =IF(G$2="","",IF($C66="X","",INDEX($N$3:$CC$1003,$C66,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D66  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2400.652421, E=, F=
    G  =IF(A66="","",IF(G$2="","", IF(D66="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B66,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D66)))   <- as written in G66  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2400.652421
    H:I  =IF(H$2="","", IF(E66="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B66,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E66))   <- as written in H66  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M66="","",IF(COUNTIF(Countries!$B$1:$H$271,M66)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M66)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L66  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.643387  fmt [$$]#,##0.00
    O  =N66*365*1.28   <- as written in O66  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3103.790406
    P  entered values: P=0.5089428  fmt 0%
    Q  entered values: Q=0.04562  fmt 0.0%
    R  =IFERROR(O66/(P66*(1-Q66)),"")   <- as written in R66  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=6390.018006
    J:K  EMPTY (no value, no formula)
[67] M="Finland"
    A  =Countries!B66   <- as written in A67  (pattern 1 of 9 in this row)
        values: A=Georgia
    B  =Countries!I66   <- as written in B67  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B66,$M$3:$M$1003,0),MATCH(Countries!$C66,$M$3:$M$1003,0)),MATCH(Countries!$D66,$M$3:$M$1003,0)),MATCH(Countries!$E66,$M$3:$M$1003,0)),MATCH(Countries!$F66,$M$3:$M$1003,0)),MATCH(Countries!$G66,$M$3:$M$1003,0)),MATCH(Countries!$H66,$M$3:$M$1003,0)),"X")   <- as written in C67  (pattern 3 of 9 in this row)
        values: C=69
    D:F  =IF(G$2="","",IF($C67="X","",INDEX($N$3:$CC$1003,$C67,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D67  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=5875.057777, E=, F=
    G  =IF(A67="","",IF(G$2="","", IF(D67="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B67,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D67)))   <- as written in G67  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=5875.057777
    H:I  =IF(H$2="","", IF(E67="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B67,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E67))   <- as written in H67  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M67="","",IF(COUNTIF(Countries!$B$1:$H$271,M67)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M67)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L67  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=51.83912  fmt [$$]#,##0.00
    O  =N67*365*1.28   <- as written in O67  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=24219.23686
    P  entered values: P=0.62603535  fmt 0%
    Q  entered values: Q=0.0672  fmt 0.0%
    R  =IFERROR(O67/(P67*(1-Q67)),"")   <- as written in R67  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=41473.72658
    J:K  EMPTY (no value, no formula)
[68] M="France"
    A  =Countries!B67   <- as written in A68  (pattern 1 of 9 in this row)
        values: A=Germany
    B  =Countries!I67   <- as written in B68  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B67,$M$3:$M$1003,0),MATCH(Countries!$C67,$M$3:$M$1003,0)),MATCH(Countries!$D67,$M$3:$M$1003,0)),MATCH(Countries!$E67,$M$3:$M$1003,0)),MATCH(Countries!$F67,$M$3:$M$1003,0)),MATCH(Countries!$G67,$M$3:$M$1003,0)),MATCH(Countries!$H67,$M$3:$M$1003,0)),"X")   <- as written in C68  (pattern 3 of 9 in this row)
        values: C=70
    D:F  =IF(G$2="","",IF($C68="X","",INDEX($N$3:$CC$1003,$C68,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D68  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=46342.34403, E=, F=
    G  =IF(A68="","",IF(G$2="","", IF(D68="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B68,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D68)))   <- as written in G68  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=46342.34403
    H:I  =IF(H$2="","", IF(E68="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B68,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E68))   <- as written in H68  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M68="","",IF(COUNTIF(Countries!$B$1:$H$271,M68)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M68)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L68  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=49.779552  fmt [$$]#,##0.00
    O  =N68*365*1.28   <- as written in O68  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=23257.00669
    P  entered values: P=0.62619186  fmt 0%
    Q  entered values: Q=0.0731  fmt 0.0%
    R  =IFERROR(O68/(P68*(1-Q68)),"")   <- as written in R68  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=40069.4626
    J:K  EMPTY (no value, no formula)
[69] M="Gabon"
    A  =Countries!B68   <- as written in A69  (pattern 1 of 9 in this row)
        values: A=Ghana
    B  =Countries!I68   <- as written in B69  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B68,$M$3:$M$1003,0),MATCH(Countries!$C68,$M$3:$M$1003,0)),MATCH(Countries!$D68,$M$3:$M$1003,0)),MATCH(Countries!$E68,$M$3:$M$1003,0)),MATCH(Countries!$F68,$M$3:$M$1003,0)),MATCH(Countries!$G68,$M$3:$M$1003,0)),MATCH(Countries!$H68,$M$3:$M$1003,0)),"X")   <- as written in C69  (pattern 3 of 9 in this row)
        values: C=71
    D:F  =IF(G$2="","",IF($C69="X","",INDEX($N$3:$CC$1003,$C69,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D69  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2736.577102, E=, F=
    G  =IF(A69="","",IF(G$2="","", IF(D69="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B69,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D69)))   <- as written in G69  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2736.577102
    H:I  =IF(H$2="","", IF(E69="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B69,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E69))   <- as written in H69  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M69="","",IF(COUNTIF(Countries!$B$1:$H$271,M69)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M69)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L69  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=9.673192  fmt [$$]#,##0.00
    O  =N69*365*1.28   <- as written in O69  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4519.315302
    P  entered values: P=0.68643326  fmt 0%
    Q  entered values: Q=0.2061  fmt 0.0%
    R  =IFERROR(O69/(P69*(1-Q69)),"")   <- as written in R69  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=8292.939973
    J:K  EMPTY (no value, no formula)
[70] M="Gambia"
    A  =Countries!B69   <- as written in A70  (pattern 1 of 9 in this row)
        values: A=Greece
    B  =Countries!I69   <- as written in B70  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B69,$M$3:$M$1003,0),MATCH(Countries!$C69,$M$3:$M$1003,0)),MATCH(Countries!$D69,$M$3:$M$1003,0)),MATCH(Countries!$E69,$M$3:$M$1003,0)),MATCH(Countries!$F69,$M$3:$M$1003,0)),MATCH(Countries!$G69,$M$3:$M$1003,0)),MATCH(Countries!$H69,$M$3:$M$1003,0)),"X")   <- as written in C70  (pattern 3 of 9 in this row)
        values: C=72
    D:F  =IF(G$2="","",IF($C70="X","",INDEX($N$3:$CC$1003,$C70,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D70  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=23959.56799, E=, F=
    G  =IF(A70="","",IF(G$2="","", IF(D70="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B70,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D70)))   <- as written in G70  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=23959.56799
    H:I  =IF(H$2="","", IF(E70="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B70,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E70))   <- as written in H70  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M70="","",IF(COUNTIF(Countries!$B$1:$H$271,M70)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M70)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L70  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.8196523  fmt [$$]#,##0.00
    O  =N70*365*1.28   <- as written in O70  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1784.541555
    P  entered values: P=0.7764735  fmt 0%
    Q  entered values: Q=0.04265  fmt 0.0%
    R  =IFERROR(O70/(P70*(1-Q70)),"")   <- as written in R70  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2400.652421
    J:K  EMPTY (no value, no formula)
[71] M="Georgia"
    A  =Countries!B70   <- as written in A71  (pattern 1 of 9 in this row)
        values: A=Grenada
    B  =Countries!I70   <- as written in B71  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B70,$M$3:$M$1003,0),MATCH(Countries!$C70,$M$3:$M$1003,0)),MATCH(Countries!$D70,$M$3:$M$1003,0)),MATCH(Countries!$E70,$M$3:$M$1003,0)),MATCH(Countries!$F70,$M$3:$M$1003,0)),MATCH(Countries!$G70,$M$3:$M$1003,0)),MATCH(Countries!$H70,$M$3:$M$1003,0)),"X")   <- as written in C71  (pattern 3 of 9 in this row)
        values: C=73
    D:F  =IF(G$2="","",IF($C71="X","",INDEX($N$3:$CC$1003,$C71,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D71  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A71="","",IF(G$2="","", IF(D71="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B71,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D71)))   <- as written in G71  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E71="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B71,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E71))   <- as written in H71  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M71="","",IF(COUNTIF(Countries!$B$1:$H$271,M71)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M71)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L71  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.3433757  fmt [$$]#,##0.00
    O  =N71*365*1.28   <- as written in O71  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2963.625127
    P  entered values: P=0.57117188  fmt 0%
    Q  entered values: Q=0.11683  fmt 0.0%
    R  =IFERROR(O71/(P71*(1-Q71)),"")   <- as written in R71  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=5875.057777
    J:K  EMPTY (no value, no formula)
[72] M="Germany"
    A  =Countries!B71   <- as written in A72  (pattern 1 of 9 in this row)
        values: A=Guatemala
    B  =Countries!I71   <- as written in B72  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B71,$M$3:$M$1003,0),MATCH(Countries!$C71,$M$3:$M$1003,0)),MATCH(Countries!$D71,$M$3:$M$1003,0)),MATCH(Countries!$E71,$M$3:$M$1003,0)),MATCH(Countries!$F71,$M$3:$M$1003,0)),MATCH(Countries!$G71,$M$3:$M$1003,0)),MATCH(Countries!$H71,$M$3:$M$1003,0)),"X")   <- as written in C72  (pattern 3 of 9 in this row)
        values: C=74
    D:F  =IF(G$2="","",IF($C72="X","",INDEX($N$3:$CC$1003,$C72,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D72  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=5090.14304, E=, F=
    G  =IF(A72="","",IF(G$2="","", IF(D72="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B72,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D72)))   <- as written in G72  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=5090.14304
    H:I  =IF(H$2="","", IF(E72="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B72,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E72))   <- as written in H72  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M72="","",IF(COUNTIF(Countries!$B$1:$H$271,M72)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M72)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L72  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=55.684296  fmt [$$]#,##0.00
    O  =N72*365*1.28   <- as written in O72  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=26015.70309
    P  entered values: P=0.57957962  fmt 0%
    Q  entered values: Q=0.0314  fmt 0.0%
    R  =IFERROR(O72/(P72*(1-Q72)),"")   <- as written in R72  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=46342.34403
    J:K  EMPTY (no value, no formula)
[73] M="Ghana"
    A  =Countries!B72   <- as written in A73  (pattern 1 of 9 in this row)
        values: A=Guinea
    B  =Countries!I72   <- as written in B73  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B72,$M$3:$M$1003,0),MATCH(Countries!$C72,$M$3:$M$1003,0)),MATCH(Countries!$D72,$M$3:$M$1003,0)),MATCH(Countries!$E72,$M$3:$M$1003,0)),MATCH(Countries!$F72,$M$3:$M$1003,0)),MATCH(Countries!$G72,$M$3:$M$1003,0)),MATCH(Countries!$H72,$M$3:$M$1003,0)),"X")   <- as written in C73  (pattern 3 of 9 in this row)
        values: C=75
    D:F  =IF(G$2="","",IF($C73="X","",INDEX($N$3:$CC$1003,$C73,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D73  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2328.664993, E=, F=
    G  =IF(A73="","",IF(G$2="","", IF(D73="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B73,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D73)))   <- as written in G73  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2328.664993
    H:I  =IF(H$2="","", IF(E73="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B73,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E73))   <- as written in H73  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M73="","",IF(COUNTIF(Countries!$B$1:$H$271,M73)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M73)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L73  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.7379272  fmt [$$]#,##0.00
    O  =N73*365*1.28   <- as written in O73  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1746.359588
    P  entered values: P=0.6614236  fmt 0%
    Q  entered values: Q=0.03518  fmt 0.0%
    R  =IFERROR(O73/(P73*(1-Q73)),"")   <- as written in R73  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2736.577102
    J:K  EMPTY (no value, no formula)
[74] M="Greece"
    A  =Countries!B73   <- as written in A74  (pattern 1 of 9 in this row)
        values: A=Guinea-Bissau
    B  =Countries!I73   <- as written in B74  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B73,$M$3:$M$1003,0),MATCH(Countries!$C73,$M$3:$M$1003,0)),MATCH(Countries!$D73,$M$3:$M$1003,0)),MATCH(Countries!$E73,$M$3:$M$1003,0)),MATCH(Countries!$F73,$M$3:$M$1003,0)),MATCH(Countries!$G73,$M$3:$M$1003,0)),MATCH(Countries!$H73,$M$3:$M$1003,0)),"X")   <- as written in C74  (pattern 3 of 9 in this row)
        values: C=76
    D:F  =IF(G$2="","",IF($C74="X","",INDEX($N$3:$CC$1003,$C74,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D74  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2042.586434, E=, F=
    G  =IF(A74="","",IF(G$2="","", IF(D74="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B74,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D74)))   <- as written in G74  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2042.586434
    H:I  =IF(H$2="","", IF(E74="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B74,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E74))   <- as written in H74  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M74="","",IF(COUNTIF(Countries!$B$1:$H$271,M74)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M74)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L74  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=26.430964  fmt [$$]#,##0.00
    O  =N74*365*1.28   <- as written in O74  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=12348.54638
    P  entered values: P=0.58854748  fmt 0%
    Q  entered values: Q=0.1243  fmt 0.0%
    R  =IFERROR(O74/(P74*(1-Q74)),"")   <- as written in R74  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=23959.56799
    J:K  EMPTY (no value, no formula)
[75] M="Grenada"
    A  =Countries!B74   <- as written in A75  (pattern 1 of 9 in this row)
        values: A=Guyana
    B  =Countries!I74   <- as written in B75  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B74,$M$3:$M$1003,0),MATCH(Countries!$C74,$M$3:$M$1003,0)),MATCH(Countries!$D74,$M$3:$M$1003,0)),MATCH(Countries!$E74,$M$3:$M$1003,0)),MATCH(Countries!$F74,$M$3:$M$1003,0)),MATCH(Countries!$G74,$M$3:$M$1003,0)),MATCH(Countries!$H74,$M$3:$M$1003,0)),"X")   <- as written in C75  (pattern 3 of 9 in this row)
        values: C=77
    D:F  =IF(G$2="","",IF($C75="X","",INDEX($N$3:$CC$1003,$C75,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D75  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=5772.80182, E=, F=
    G  =IF(A75="","",IF(G$2="","", IF(D75="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B75,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D75)))   <- as written in G75  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=5772.80182
    H:I  =IF(H$2="","", IF(E75="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B75,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E75))   <- as written in H75  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M75="","",IF(COUNTIF(Countries!$B$1:$H$271,M75)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M75)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L75  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=14.055036  fmt [$$]#,##0.00
    O  =N75*365*1.28   <- as written in O75  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6566.512819
    P  entered values: P=0.4642951  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O75/(P75*(1-Q75)),"")   <- as written in R75  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[76] M="Guatemala"
    A  =Countries!B75   <- as written in A76  (pattern 1 of 9 in this row)
        values: A=Haiti
    B  =Countries!I75   <- as written in B76  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B75,$M$3:$M$1003,0),MATCH(Countries!$C75,$M$3:$M$1003,0)),MATCH(Countries!$D75,$M$3:$M$1003,0)),MATCH(Countries!$E75,$M$3:$M$1003,0)),MATCH(Countries!$F75,$M$3:$M$1003,0)),MATCH(Countries!$G75,$M$3:$M$1003,0)),MATCH(Countries!$H75,$M$3:$M$1003,0)),"X")   <- as written in C76  (pattern 3 of 9 in this row)
        values: C=78
    D:F  =IF(G$2="","",IF($C76="X","",INDEX($N$3:$CC$1003,$C76,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D76  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1648.158535, E=, F=
    G  =IF(A76="","",IF(G$2="","", IF(D76="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B76,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D76)))   <- as written in G76  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1648.158535
    H:I  =IF(H$2="","", IF(E76="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B76,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E76))   <- as written in H76  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M76="","",IF(COUNTIF(Countries!$B$1:$H$271,M76)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M76)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L76  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.169567  fmt [$$]#,##0.00
    O  =N76*365*1.28   <- as written in O76  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2882.421702
    P  entered values: P=0.58408993  fmt 0%
    Q  entered values: Q=0.0305  fmt 0.0%
    R  =IFERROR(O76/(P76*(1-Q76)),"")   <- as written in R76  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=5090.14304
    J:K  EMPTY (no value, no formula)
[77] M="Guinea"
    A  =Countries!B76   <- as written in A77  (pattern 1 of 9 in this row)
        values: A=Honduras
    B  =Countries!I76   <- as written in B77  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B76,$M$3:$M$1003,0),MATCH(Countries!$C76,$M$3:$M$1003,0)),MATCH(Countries!$D76,$M$3:$M$1003,0)),MATCH(Countries!$E76,$M$3:$M$1003,0)),MATCH(Countries!$F76,$M$3:$M$1003,0)),MATCH(Countries!$G76,$M$3:$M$1003,0)),MATCH(Countries!$H76,$M$3:$M$1003,0)),"X")   <- as written in C77  (pattern 3 of 9 in this row)
        values: C=79
    D:F  =IF(G$2="","",IF($C77="X","",INDEX($N$3:$CC$1003,$C77,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D77  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=6381.804881, E=, F=
    G  =IF(A77="","",IF(G$2="","", IF(D77="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B77,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D77)))   <- as written in G77  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=6381.804881
    H:I  =IF(H$2="","", IF(E77="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B77,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E77))   <- as written in H77  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M77="","",IF(COUNTIF(Countries!$B$1:$H$271,M77)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M77)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L77  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.8037891  fmt [$$]#,##0.00
    O  =N77*365*1.28   <- as written in O77  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1777.130268
    P  entered values: P=0.80779274  fmt 0%
    Q  entered values: Q=0.05526  fmt 0.0%
    R  =IFERROR(O77/(P77*(1-Q77)),"")   <- as written in R77  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2328.664993
    J:K  EMPTY (no value, no formula)
[78] M="Guinea-Bissau"
    A  =Countries!B77   <- as written in A78  (pattern 1 of 9 in this row)
        values: A=Hungary
    B  =Countries!I77   <- as written in B78  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B77,$M$3:$M$1003,0),MATCH(Countries!$C77,$M$3:$M$1003,0)),MATCH(Countries!$D77,$M$3:$M$1003,0)),MATCH(Countries!$E77,$M$3:$M$1003,0)),MATCH(Countries!$F77,$M$3:$M$1003,0)),MATCH(Countries!$G77,$M$3:$M$1003,0)),MATCH(Countries!$H77,$M$3:$M$1003,0)),"X")   <- as written in C78  (pattern 3 of 9 in this row)
        values: C=80
    D:F  =IF(G$2="","",IF($C78="X","",INDEX($N$3:$CC$1003,$C78,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D78  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=25580.55757, E=, F=
    G  =IF(A78="","",IF(G$2="","", IF(D78="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B78,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D78)))   <- as written in G78  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=25580.55757
    H:I  =IF(H$2="","", IF(E78="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B78,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E78))   <- as written in H78  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M78="","",IF(COUNTIF(Countries!$B$1:$H$271,M78)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M78)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L78  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.1120498  fmt [$$]#,##0.00
    O  =N78*365*1.28   <- as written in O78  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1453.949667
    P  entered values: P=0.7356531  fmt 0%
    Q  entered values: Q=0.0324  fmt 0.0%
    R  =IFERROR(O78/(P78*(1-Q78)),"")   <- as written in R78  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2042.586434
    J:K  EMPTY (no value, no formula)
[79] M="Guyana"
    A  =Countries!B78   <- as written in A79  (pattern 1 of 9 in this row)
        values: A=Iceland
    B  =Countries!I78   <- as written in B79  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B78,$M$3:$M$1003,0),MATCH(Countries!$C78,$M$3:$M$1003,0)),MATCH(Countries!$D78,$M$3:$M$1003,0)),MATCH(Countries!$E78,$M$3:$M$1003,0)),MATCH(Countries!$F78,$M$3:$M$1003,0)),MATCH(Countries!$G78,$M$3:$M$1003,0)),MATCH(Countries!$H78,$M$3:$M$1003,0)),"X")   <- as written in C79  (pattern 3 of 9 in this row)
        values: C=81
    D:F  =IF(G$2="","",IF($C79="X","",INDEX($N$3:$CC$1003,$C79,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D79  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=54739.30086, E=, F=
    G  =IF(A79="","",IF(G$2="","", IF(D79="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B79,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D79)))   <- as written in G79  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=54739.30086
    H:I  =IF(H$2="","", IF(E79="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B79,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E79))   <- as written in H79  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M79="","",IF(COUNTIF(Countries!$B$1:$H$271,M79)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M79)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L79  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.042705  fmt [$$]#,##0.00
    O  =N79*365*1.28   <- as written in O79  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2823.151776
    P  entered values: P=0.55763874  fmt 0%
    Q  entered values: Q=0.12301  fmt 0.0%
    R  =IFERROR(O79/(P79*(1-Q79)),"")   <- as written in R79  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=5772.80182
    J:K  EMPTY (no value, no formula)
[80] M="Haiti"
    A  =Countries!B79   <- as written in A80  (pattern 1 of 9 in this row)
        values: A=India
    B  =Countries!I79   <- as written in B80  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B79,$M$3:$M$1003,0),MATCH(Countries!$C79,$M$3:$M$1003,0)),MATCH(Countries!$D79,$M$3:$M$1003,0)),MATCH(Countries!$E79,$M$3:$M$1003,0)),MATCH(Countries!$F79,$M$3:$M$1003,0)),MATCH(Countries!$G79,$M$3:$M$1003,0)),MATCH(Countries!$H79,$M$3:$M$1003,0)),"X")   <- as written in C80  (pattern 3 of 9 in this row)
        values: C=82
    D:F  =IF(G$2="","",IF($C80="X","",INDEX($N$3:$CC$1003,$C80,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D80  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4115.970245, E=, F=
    G  =IF(A80="","",IF(G$2="","", IF(D80="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B80,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D80)))   <- as written in G80  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4115.970245
    H:I  =IF(H$2="","", IF(E80="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B80,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E80))   <- as written in H80  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M80="","",IF(COUNTIF(Countries!$B$1:$H$271,M80)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M80)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L80  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.7051569  fmt [$$]#,##0.00
    O  =N80*365*1.28   <- as written in O80  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=796.6493037
    P  entered values: P=0.5671609  fmt 0%
    Q  entered values: Q=0.14776  fmt 0.0%
    R  =IFERROR(O80/(P80*(1-Q80)),"")   <- as written in R80  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1648.158535
    J:K  EMPTY (no value, no formula)
[81] M="Honduras"
    A  =Countries!B80   <- as written in A81  (pattern 1 of 9 in this row)
        values: A=Indonesia
    B  =Countries!I80   <- as written in B81  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B80,$M$3:$M$1003,0),MATCH(Countries!$C80,$M$3:$M$1003,0)),MATCH(Countries!$D80,$M$3:$M$1003,0)),MATCH(Countries!$E80,$M$3:$M$1003,0)),MATCH(Countries!$F80,$M$3:$M$1003,0)),MATCH(Countries!$G80,$M$3:$M$1003,0)),MATCH(Countries!$H80,$M$3:$M$1003,0)),"X")   <- as written in C81  (pattern 3 of 9 in this row)
        values: C=83
    D:F  =IF(G$2="","",IF($C81="X","",INDEX($N$3:$CC$1003,$C81,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D81  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=6152.372222, E=, F=
    G  =IF(A81="","",IF(G$2="","", IF(D81="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B81,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D81)))   <- as written in G81  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=6152.372222
    H:I  =IF(H$2="","", IF(E81="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B81,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E81))   <- as written in H81  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M81="","",IF(COUNTIF(Countries!$B$1:$H$271,M81)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M81)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L81  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.9277115  fmt [$$]#,##0.00
    O  =N81*365*1.28   <- as written in O81  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3236.626813
    P  entered values: P=0.54532677  fmt 0%
    Q  entered values: Q=0.06998  fmt 0.0%
    R  =IFERROR(O81/(P81*(1-Q81)),"")   <- as written in R81  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=6381.804881
    J:K  EMPTY (no value, no formula)
[82] M="Hungary"
    A  =Countries!B81   <- as written in A82  (pattern 1 of 9 in this row)
        values: A=Iran
    B  =Countries!I81   <- as written in B82  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B81,$M$3:$M$1003,0),MATCH(Countries!$C81,$M$3:$M$1003,0)),MATCH(Countries!$D81,$M$3:$M$1003,0)),MATCH(Countries!$E81,$M$3:$M$1003,0)),MATCH(Countries!$F81,$M$3:$M$1003,0)),MATCH(Countries!$G81,$M$3:$M$1003,0)),MATCH(Countries!$H81,$M$3:$M$1003,0)),"X")   <- as written in C82  (pattern 3 of 9 in this row)
        values: C=84
    D:F  =IF(G$2="","",IF($C82="X","",INDEX($N$3:$CC$1003,$C82,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D82  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=12588.78904, E=, F=
    G  =IF(A82="","",IF(G$2="","", IF(D82="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B82,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D82)))   <- as written in G82  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12588.78904
    H:I  =IF(H$2="","", IF(E82="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B82,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E82))   <- as written in H82  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M82="","",IF(COUNTIF(Countries!$B$1:$H$271,M82)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M82)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L82  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=28.789747  fmt [$$]#,##0.00
    O  =N82*365*1.28   <- as written in O82  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=13450.5698
    P  entered values: P=0.54550495  fmt 0%
    Q  entered values: Q=0.0361  fmt 0.0%
    R  =IFERROR(O82/(P82*(1-Q82)),"")   <- as written in R82  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=25580.55757
    J:K  EMPTY (no value, no formula)
[83] M="Iceland"
    A  =Countries!B82   <- as written in A83  (pattern 1 of 9 in this row)
        values: A=Iraq
    B  =Countries!I82   <- as written in B83  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B82,$M$3:$M$1003,0),MATCH(Countries!$C82,$M$3:$M$1003,0)),MATCH(Countries!$D82,$M$3:$M$1003,0)),MATCH(Countries!$E82,$M$3:$M$1003,0)),MATCH(Countries!$F82,$M$3:$M$1003,0)),MATCH(Countries!$G82,$M$3:$M$1003,0)),MATCH(Countries!$H82,$M$3:$M$1003,0)),"X")   <- as written in C83  (pattern 3 of 9 in this row)
        values: C=85
    D:F  =IF(G$2="","",IF($C83="X","",INDEX($N$3:$CC$1003,$C83,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D83  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7797.012536, E=, F=
    G  =IF(A83="","",IF(G$2="","", IF(D83="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B83,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D83)))   <- as written in G83  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7797.012536
    H:I  =IF(H$2="","", IF(E83="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B83,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E83))   <- as written in H83  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M83="","",IF(COUNTIF(Countries!$B$1:$H$271,M83)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M83)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L83  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=56.521667  fmt [$$]#,##0.00
    O  =N83*365*1.28   <- as written in O83  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=26406.92282
    P  entered values: P=0.50141617  fmt 0%
    Q  entered values: Q=0.0379  fmt 0.0%
    R  =IFERROR(O83/(P83*(1-Q83)),"")   <- as written in R83  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=54739.30086
    J:K  EMPTY (no value, no formula)
[84] M="India"
    A  =Countries!B83   <- as written in A84  (pattern 1 of 9 in this row)
        values: A=Ireland
    B  =Countries!I83   <- as written in B84  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B83,$M$3:$M$1003,0),MATCH(Countries!$C83,$M$3:$M$1003,0)),MATCH(Countries!$D83,$M$3:$M$1003,0)),MATCH(Countries!$E83,$M$3:$M$1003,0)),MATCH(Countries!$F83,$M$3:$M$1003,0)),MATCH(Countries!$G83,$M$3:$M$1003,0)),MATCH(Countries!$H83,$M$3:$M$1003,0)),"X")   <- as written in C84  (pattern 3 of 9 in this row)
        values: C=86
    D:F  =IF(G$2="","",IF($C84="X","",INDEX($N$3:$CC$1003,$C84,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D84  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=46453.84481, E=, F=
    G  =IF(A84="","",IF(G$2="","", IF(D84="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B84,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D84)))   <- as written in G84  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=46453.84481
    H:I  =IF(H$2="","", IF(E84="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B84,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E84))   <- as written in H84  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M84="","",IF(COUNTIF(Countries!$B$1:$H$271,M84)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M84)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L84  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.9418383  fmt [$$]#,##0.00
    O  =N84*365*1.28   <- as written in O84  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1841.626854
    P  entered values: P=0.4701028  fmt 0%
    Q  entered values: Q=0.04822  fmt 0.0%
    R  =IFERROR(O84/(P84*(1-Q84)),"")   <- as written in R84  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4115.970245
    J:K  EMPTY (no value, no formula)
[85] M="Indonesia"
    A  =Countries!B84   <- as written in A85  (pattern 1 of 9 in this row)
        values: A=Israel
    B  =Countries!I84   <- as written in B85  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B84,$M$3:$M$1003,0),MATCH(Countries!$C84,$M$3:$M$1003,0)),MATCH(Countries!$D84,$M$3:$M$1003,0)),MATCH(Countries!$E84,$M$3:$M$1003,0)),MATCH(Countries!$F84,$M$3:$M$1003,0)),MATCH(Countries!$G84,$M$3:$M$1003,0)),MATCH(Countries!$H84,$M$3:$M$1003,0)),"X")   <- as written in C85  (pattern 3 of 9 in this row)
        values: C=87
    D:F  =IF(G$2="","",IF($C85="X","",INDEX($N$3:$CC$1003,$C85,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D85  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=23943.40895, E=, F=
    G  =IF(A85="","",IF(G$2="","", IF(D85="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B85,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D85)))   <- as written in G85  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=23943.40895
    H:I  =IF(H$2="","", IF(E85="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B85,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E85))   <- as written in H85  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M85="","",IF(COUNTIF(Countries!$B$1:$H$271,M85)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M85)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L85  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.977867  fmt [$$]#,##0.00
    O  =N85*365*1.28   <- as written in O85  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2792.859462
    P  entered values: P=0.47021793  fmt 0%
    Q  entered values: Q=0.0346  fmt 0.0%
    R  =IFERROR(O85/(P85*(1-Q85)),"")   <- as written in R85  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=6152.372222
    J:K  EMPTY (no value, no formula)
[86] M="Iran"
    A  =Countries!B85   <- as written in A86  (pattern 1 of 9 in this row)
        values: A=Italy
    B  =Countries!I85   <- as written in B86  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B85,$M$3:$M$1003,0),MATCH(Countries!$C85,$M$3:$M$1003,0)),MATCH(Countries!$D85,$M$3:$M$1003,0)),MATCH(Countries!$E85,$M$3:$M$1003,0)),MATCH(Countries!$F85,$M$3:$M$1003,0)),MATCH(Countries!$G85,$M$3:$M$1003,0)),MATCH(Countries!$H85,$M$3:$M$1003,0)),"X")   <- as written in C86  (pattern 3 of 9 in this row)
        values: C=88
    D:F  =IF(G$2="","",IF($C86="X","",INDEX($N$3:$CC$1003,$C86,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D86  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=38618.31695, E=, F=
    G  =IF(A86="","",IF(G$2="","", IF(D86="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B86,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D86)))   <- as written in G86  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=38618.31695
    H:I  =IF(H$2="","", IF(E86="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B86,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E86))   <- as written in H86  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M86="","",IF(COUNTIF(Countries!$B$1:$H$271,M86)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M86)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L86  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.912499  fmt [$$]#,##0.00
    O  =N86*365*1.28   <- as written in O86  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5098.319533
    P  entered values: P=0.4441398  fmt 0%
    Q  entered values: Q=0.08815  fmt 0.0%
    R  =IFERROR(O86/(P86*(1-Q86)),"")   <- as written in R86  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=12588.78904
    J:K  EMPTY (no value, no formula)
[87] M="Iraq"
    A  =Countries!B86   <- as written in A87  (pattern 1 of 9 in this row)
        values: A=Jamaica
    B  =Countries!I86   <- as written in B87  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B86,$M$3:$M$1003,0),MATCH(Countries!$C86,$M$3:$M$1003,0)),MATCH(Countries!$D86,$M$3:$M$1003,0)),MATCH(Countries!$E86,$M$3:$M$1003,0)),MATCH(Countries!$F86,$M$3:$M$1003,0)),MATCH(Countries!$G86,$M$3:$M$1003,0)),MATCH(Countries!$H86,$M$3:$M$1003,0)),"X")   <- as written in C87  (pattern 3 of 9 in this row)
        values: C=89
    D:F  =IF(G$2="","",IF($C87="X","",INDEX($N$3:$CC$1003,$C87,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D87  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=20307.33229, E=, F=
    G  =IF(A87="","",IF(G$2="","", IF(D87="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B87,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D87)))   <- as written in G87  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=20307.33229
    H:I  =IF(H$2="","", IF(E87="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B87,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E87))   <- as written in H87  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M87="","",IF(COUNTIF(Countries!$B$1:$H$271,M87)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M87)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L87  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=9.614323  fmt [$$]#,##0.00
    O  =N87*365*1.28   <- as written in O87  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4491.811706
    P  entered values: P=0.68033485  fmt 0%
    Q  entered values: Q=0.15322  fmt 0.0%
    R  =IFERROR(O87/(P87*(1-Q87)),"")   <- as written in R87  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7797.012536
    J:K  EMPTY (no value, no formula)
[88] M="Ireland"
    A  =Countries!B87   <- as written in A88  (pattern 1 of 9 in this row)
        values: A=Japan
    B  =Countries!I87   <- as written in B88  (pattern 2 of 9 in this row)
        values: B=East Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B87,$M$3:$M$1003,0),MATCH(Countries!$C87,$M$3:$M$1003,0)),MATCH(Countries!$D87,$M$3:$M$1003,0)),MATCH(Countries!$E87,$M$3:$M$1003,0)),MATCH(Countries!$F87,$M$3:$M$1003,0)),MATCH(Countries!$G87,$M$3:$M$1003,0)),MATCH(Countries!$H87,$M$3:$M$1003,0)),"X")   <- as written in C88  (pattern 3 of 9 in this row)
        values: C=90
    D:F  =IF(G$2="","",IF($C88="X","",INDEX($N$3:$CC$1003,$C88,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D88  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=28458.28149, E=, F=
    G  =IF(A88="","",IF(G$2="","", IF(D88="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B88,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D88)))   <- as written in G88  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=28458.28149
    H:I  =IF(H$2="","", IF(E88="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B88,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E88))   <- as written in H88  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M88="","",IF(COUNTIF(Countries!$B$1:$H$271,M88)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M88)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L88  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=50.1327  fmt [$$]#,##0.00
    O  =N88*365*1.28   <- as written in O88  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=23421.99744
    P  entered values: P=0.52784687  fmt 0%
    Q  entered values: Q=0.0448  fmt 0.0%
    R  =IFERROR(O88/(P88*(1-Q88)),"")   <- as written in R88  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=46453.84481
    J:K  EMPTY (no value, no formula)
[89] M="Israel"
    A  =Countries!B88   <- as written in A89  (pattern 1 of 9 in this row)
        values: A=Jordan
    B  =Countries!I88   <- as written in B89  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B88,$M$3:$M$1003,0),MATCH(Countries!$C88,$M$3:$M$1003,0)),MATCH(Countries!$D88,$M$3:$M$1003,0)),MATCH(Countries!$E88,$M$3:$M$1003,0)),MATCH(Countries!$F88,$M$3:$M$1003,0)),MATCH(Countries!$G88,$M$3:$M$1003,0)),MATCH(Countries!$H88,$M$3:$M$1003,0)),"X")   <- as written in C89  (pattern 3 of 9 in this row)
        values: C=91
    D:F  =IF(G$2="","",IF($C89="X","",INDEX($N$3:$CC$1003,$C89,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D89  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=14037.91285, E=, F=
    G  =IF(A89="","",IF(G$2="","", IF(D89="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B89,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D89)))   <- as written in G89  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=14037.91285
    H:I  =IF(H$2="","", IF(E89="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B89,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E89))   <- as written in H89  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M89="","",IF(COUNTIF(Countries!$B$1:$H$271,M89)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M89)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L89  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=32.92121  fmt [$$]#,##0.00
    O  =N89*365*1.28   <- as written in O89  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=15380.78931
    P  entered values: P=0.6670276  fmt 0%
    Q  entered values: Q=0.03695  fmt 0.0%
    R  =IFERROR(O89/(P89*(1-Q89)),"")   <- as written in R89  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=23943.40895
    J:K  EMPTY (no value, no formula)
[90] M="Italy"
    A  =Countries!B89   <- as written in A90  (pattern 1 of 9 in this row)
        values: A=Kazakhstan
    B  =Countries!I89   <- as written in B90  (pattern 2 of 9 in this row)
        values: B=Central Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B89,$M$3:$M$1003,0),MATCH(Countries!$C89,$M$3:$M$1003,0)),MATCH(Countries!$D89,$M$3:$M$1003,0)),MATCH(Countries!$E89,$M$3:$M$1003,0)),MATCH(Countries!$F89,$M$3:$M$1003,0)),MATCH(Countries!$G89,$M$3:$M$1003,0)),MATCH(Countries!$H89,$M$3:$M$1003,0)),"X")   <- as written in C90  (pattern 3 of 9 in this row)
        values: C=92
    D:F  =IF(G$2="","",IF($C90="X","",INDEX($N$3:$CC$1003,$C90,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D90  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=8718.471298, E=, F=
    G  =IF(A90="","",IF(G$2="","", IF(D90="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B90,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D90)))   <- as written in G90  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=8718.471298
    H:I  =IF(H$2="","", IF(E90="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B90,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E90))   <- as written in H90  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M90="","",IF(COUNTIF(Countries!$B$1:$H$271,M90)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M90)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L90  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=43.379395  fmt [$$]#,##0.00
    O  =N90*365*1.28   <- as written in O90  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=20266.85334
    P  entered values: P=0.57086803  fmt 0%
    Q  entered values: Q=0.0807  fmt 0.0%
    R  =IFERROR(O90/(P90*(1-Q90)),"")   <- as written in R90  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=38618.31695
    J:K  EMPTY (no value, no formula)
[91] M="Jamaica"
    A  =Countries!B90   <- as written in A91  (pattern 1 of 9 in this row)
        values: A=Kenya
    B  =Countries!I90   <- as written in B91  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B90,$M$3:$M$1003,0),MATCH(Countries!$C90,$M$3:$M$1003,0)),MATCH(Countries!$D90,$M$3:$M$1003,0)),MATCH(Countries!$E90,$M$3:$M$1003,0)),MATCH(Countries!$F90,$M$3:$M$1003,0)),MATCH(Countries!$G90,$M$3:$M$1003,0)),MATCH(Countries!$H90,$M$3:$M$1003,0)),"X")   <- as written in C91  (pattern 3 of 9 in this row)
        values: C=93
    D:F  =IF(G$2="","",IF($C91="X","",INDEX($N$3:$CC$1003,$C91,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D91  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1912.272376, E=, F=
    G  =IF(A91="","",IF(G$2="","", IF(D91="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B91,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D91)))   <- as written in G91  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1912.272376
    H:I  =IF(H$2="","", IF(E91="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B91,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E91))   <- as written in H91  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M91="","",IF(COUNTIF(Countries!$B$1:$H$271,M91)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M91)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L91  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=15.188954  fmt [$$]#,##0.00
    O  =N91*365*1.28   <- as written in O91  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=7096.279309
    P  entered values: P=0.3697783  fmt 0%
    Q  entered values: Q=0.05499  fmt 0.0%
    R  =IFERROR(O91/(P91*(1-Q91)),"")   <- as written in R91  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=20307.33229
    J:K  EMPTY (no value, no formula)
[92] M="Japan"
    A  =Countries!B91   <- as written in A92  (pattern 1 of 9 in this row)
        values: A=Kiribati
    B  =Countries!I91   <- as written in B92  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B91,$M$3:$M$1003,0),MATCH(Countries!$C91,$M$3:$M$1003,0)),MATCH(Countries!$D91,$M$3:$M$1003,0)),MATCH(Countries!$E91,$M$3:$M$1003,0)),MATCH(Countries!$F91,$M$3:$M$1003,0)),MATCH(Countries!$G91,$M$3:$M$1003,0)),MATCH(Countries!$H91,$M$3:$M$1003,0)),"X")   <- as written in C92  (pattern 3 of 9 in this row)
        values: C=94
    D:F  =IF(G$2="","",IF($C92="X","",INDEX($N$3:$CC$1003,$C92,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D92  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A92="","",IF(G$2="","", IF(D92="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B92,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D92)))   <- as written in G92  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E92="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B92,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E92))   <- as written in H92  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M92="","",IF(COUNTIF(Countries!$B$1:$H$271,M92)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M92)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L92  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=41.49211  fmt [$$]#,##0.00
    O  =N92*365*1.28   <- as written in O92  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=19385.11379
    P  entered values: P=0.6993599  fmt 0%
    Q  entered values: Q=0.026  fmt 0.0%
    R  =IFERROR(O92/(P92*(1-Q92)),"")   <- as written in R92  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=28458.28149
    J:K  EMPTY (no value, no formula)
[93] M="Jordan"
    A  =Countries!B92   <- as written in A93  (pattern 1 of 9 in this row)
        values: A=Kuwait
    B  =Countries!I92   <- as written in B93  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B92,$M$3:$M$1003,0),MATCH(Countries!$C92,$M$3:$M$1003,0)),MATCH(Countries!$D92,$M$3:$M$1003,0)),MATCH(Countries!$E92,$M$3:$M$1003,0)),MATCH(Countries!$F92,$M$3:$M$1003,0)),MATCH(Countries!$G92,$M$3:$M$1003,0)),MATCH(Countries!$H92,$M$3:$M$1003,0)),"X")   <- as written in C93  (pattern 3 of 9 in this row)
        values: C=96
    D:F  =IF(G$2="","",IF($C93="X","",INDEX($N$3:$CC$1003,$C93,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D93  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A93="","",IF(G$2="","", IF(D93="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B93,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D93)))   <- as written in G93  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24646.4047
    H:I  =IF(H$2="","", IF(E93="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B93,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E93))   <- as written in H93  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M93="","",IF(COUNTIF(Countries!$B$1:$H$271,M93)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M93)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L93  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=13.392007  fmt [$$]#,##0.00
    O  =N93*365*1.28   <- as written in O93  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6256.74567
    P  entered values: P=0.5515517  fmt 0%
    Q  entered values: Q=0.19191  fmt 0.0%
    R  =IFERROR(O93/(P93*(1-Q93)),"")   <- as written in R93  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=14037.91285
    J:K  EMPTY (no value, no formula)
[94] M="Kazakhstan"
    A  =Countries!B93   <- as written in A94  (pattern 1 of 9 in this row)
        values: A=Kyrgyzstan
    B  =Countries!I93   <- as written in B94  (pattern 2 of 9 in this row)
        values: B=Central Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B93,$M$3:$M$1003,0),MATCH(Countries!$C93,$M$3:$M$1003,0)),MATCH(Countries!$D93,$M$3:$M$1003,0)),MATCH(Countries!$E93,$M$3:$M$1003,0)),MATCH(Countries!$F93,$M$3:$M$1003,0)),MATCH(Countries!$G93,$M$3:$M$1003,0)),MATCH(Countries!$H93,$M$3:$M$1003,0)),"X")   <- as written in C94  (pattern 3 of 9 in this row)
        values: C=97
    D:F  =IF(G$2="","",IF($C94="X","",INDEX($N$3:$CC$1003,$C94,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D94  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4662.002114, E=, F=
    G  =IF(A94="","",IF(G$2="","", IF(D94="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B94,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D94)))   <- as written in G94  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4662.002114
    H:I  =IF(H$2="","", IF(E94="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B94,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E94))   <- as written in H94  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M94="","",IF(COUNTIF(Countries!$B$1:$H$271,M94)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M94)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L94  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.810688  fmt [$$]#,##0.00
    O  =N94*365*1.28   <- as written in O94  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5050.753434
    P  entered values: P=0.6089094  fmt 0%
    Q  entered values: Q=0.0486  fmt 0.0%
    R  =IFERROR(O94/(P94*(1-Q94)),"")   <- as written in R94  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=8718.471298
    J:K  EMPTY (no value, no formula)
[95] M="Kenya"
    A  =Countries!B94   <- as written in A95  (pattern 1 of 9 in this row)
        values: A=Laos
    B  =Countries!I94   <- as written in B95  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B94,$M$3:$M$1003,0),MATCH(Countries!$C94,$M$3:$M$1003,0)),MATCH(Countries!$D94,$M$3:$M$1003,0)),MATCH(Countries!$E94,$M$3:$M$1003,0)),MATCH(Countries!$F94,$M$3:$M$1003,0)),MATCH(Countries!$G94,$M$3:$M$1003,0)),MATCH(Countries!$H94,$M$3:$M$1003,0)),"X")   <- as written in C95  (pattern 3 of 9 in this row)
        values: C=98
    D:F  =IF(G$2="","",IF($C95="X","",INDEX($N$3:$CC$1003,$C95,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D95  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4274.255358, E=, F=
    G  =IF(A95="","",IF(G$2="","", IF(D95="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B95,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D95)))   <- as written in G95  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4274.255358
    H:I  =IF(H$2="","", IF(E95="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B95,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E95))   <- as written in H95  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M95="","",IF(COUNTIF(Countries!$B$1:$H$271,M95)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M95)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L95  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.6132443  fmt [$$]#,##0.00
    O  =N95*365*1.28   <- as written in O95  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1220.907737
    P  entered values: P=0.6766492  fmt 0%
    Q  entered values: Q=0.05644  fmt 0.0%
    R  =IFERROR(O95/(P95*(1-Q95)),"")   <- as written in R95  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1912.272376
    J:K  EMPTY (no value, no formula)
[96] M="Kiribati"
    A  =Countries!B95   <- as written in A96  (pattern 1 of 9 in this row)
        values: A=Latvia
    B  =Countries!I95   <- as written in B96  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B95,$M$3:$M$1003,0),MATCH(Countries!$C95,$M$3:$M$1003,0)),MATCH(Countries!$D95,$M$3:$M$1003,0)),MATCH(Countries!$E95,$M$3:$M$1003,0)),MATCH(Countries!$F95,$M$3:$M$1003,0)),MATCH(Countries!$G95,$M$3:$M$1003,0)),MATCH(Countries!$H95,$M$3:$M$1003,0)),"X")   <- as written in C96  (pattern 3 of 9 in this row)
        values: C=99
    D:F  =IF(G$2="","",IF($C96="X","",INDEX($N$3:$CC$1003,$C96,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D96  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=26246.11685, E=, F=
    G  =IF(A96="","",IF(G$2="","", IF(D96="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B96,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D96)))   <- as written in G96  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=26246.11685
    H:I  =IF(H$2="","", IF(E96="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B96,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E96))   <- as written in H96  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M96="","",IF(COUNTIF(Countries!$B$1:$H$271,M96)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M96)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L96  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.325838  fmt [$$]#,##0.00
    O  =N96*365*1.28   <- as written in O96  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2488.231514
    P  entered values: P=0.6406387  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O96/(P96*(1-Q96)),"")   <- as written in R96  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[97] M="Kosovo"
    A  =Countries!B96   <- as written in A97  (pattern 1 of 9 in this row)
        values: A=Lebanon
    B  =Countries!I96   <- as written in B97  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B96,$M$3:$M$1003,0),MATCH(Countries!$C96,$M$3:$M$1003,0)),MATCH(Countries!$D96,$M$3:$M$1003,0)),MATCH(Countries!$E96,$M$3:$M$1003,0)),MATCH(Countries!$F96,$M$3:$M$1003,0)),MATCH(Countries!$G96,$M$3:$M$1003,0)),MATCH(Countries!$H96,$M$3:$M$1003,0)),"X")   <- as written in C97  (pattern 3 of 9 in this row)
        values: C=100
    D:F  =IF(G$2="","",IF($C97="X","",INDEX($N$3:$CC$1003,$C97,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D97  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=24012.78738, E=, F=
    G  =IF(A97="","",IF(G$2="","", IF(D97="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B97,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D97)))   <- as written in G97  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24012.78738
    H:I  =IF(H$2="","", IF(E97="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B97,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E97))   <- as written in H97  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M97="","",IF(COUNTIF(Countries!$B$1:$H$271,M97)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M97)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L97  (pattern 7 of 9 in this row)
        values: L=Not a country
    N  entered values: N=8.108823  fmt [$$]#,##0.00
    O  =N97*365*1.28   <- as written in O97  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3788.442106
    P  entered values: P=0.4479782  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O97/(P97*(1-Q97)),"")   <- as written in R97  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[98] M="Kuwait" | N="NA"
    A  =Countries!B97   <- as written in A98  (pattern 1 of 9 in this row)
        values: A=Lesotho
    B  =Countries!I97   <- as written in B98  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B97,$M$3:$M$1003,0),MATCH(Countries!$C97,$M$3:$M$1003,0)),MATCH(Countries!$D97,$M$3:$M$1003,0)),MATCH(Countries!$E97,$M$3:$M$1003,0)),MATCH(Countries!$F97,$M$3:$M$1003,0)),MATCH(Countries!$G97,$M$3:$M$1003,0)),MATCH(Countries!$H97,$M$3:$M$1003,0)),"X")   <- as written in C98  (pattern 3 of 9 in this row)
        values: C=101
    D:F  =IF(G$2="","",IF($C98="X","",INDEX($N$3:$CC$1003,$C98,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D98  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2871.780398, E=, F=
    G  =IF(A98="","",IF(G$2="","", IF(D98="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B98,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D98)))   <- as written in G98  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2871.780398
    H:I  =IF(H$2="","", IF(E98="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B98,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E98))   <- as written in H98  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M98="","",IF(COUNTIF(Countries!$B$1:$H$271,M98)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M98)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L98  (pattern 7 of 9 in this row)
        values: L=
    O  =N98*365*1.28   <- as written in O98  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.2747854  fmt 0%
    Q  entered values: Q=0.02198  fmt 0.0%
    R  =IFERROR(O98/(P98*(1-Q98)),"")   <- as written in R98  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[99] M="Kyrgyzstan"
    A  =Countries!B98   <- as written in A99  (pattern 1 of 9 in this row)
        values: A=Liberia
    B  =Countries!I98   <- as written in B99  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B98,$M$3:$M$1003,0),MATCH(Countries!$C98,$M$3:$M$1003,0)),MATCH(Countries!$D98,$M$3:$M$1003,0)),MATCH(Countries!$E98,$M$3:$M$1003,0)),MATCH(Countries!$F98,$M$3:$M$1003,0)),MATCH(Countries!$G98,$M$3:$M$1003,0)),MATCH(Countries!$H98,$M$3:$M$1003,0)),"X")   <- as written in C99  (pattern 3 of 9 in this row)
        values: C=102
    D:F  =IF(G$2="","",IF($C99="X","",INDEX($N$3:$CC$1003,$C99,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D99  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1954.599045, E=, F=
    G  =IF(A99="","",IF(G$2="","", IF(D99="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B99,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D99)))   <- as written in G99  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1954.599045
    H:I  =IF(H$2="","", IF(E99="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B99,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E99))   <- as written in H99  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M99="","",IF(COUNTIF(Countries!$B$1:$H$271,M99)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M99)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L99  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.89488  fmt [$$]#,##0.00
    O  =N99*365*1.28   <- as written in O99  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2754.087936
    P  entered values: P=0.61547585  fmt 0%
    Q  entered values: Q=0.04017  fmt 0.0%
    R  =IFERROR(O99/(P99*(1-Q99)),"")   <- as written in R99  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4662.002114
    J:K  EMPTY (no value, no formula)
[100] M="Laos"
    A  =Countries!B99   <- as written in A100  (pattern 1 of 9 in this row)
        values: A=Libya
    B  =Countries!I99   <- as written in B100  (pattern 2 of 9 in this row)
        values: B=North Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B99,$M$3:$M$1003,0),MATCH(Countries!$C99,$M$3:$M$1003,0)),MATCH(Countries!$D99,$M$3:$M$1003,0)),MATCH(Countries!$E99,$M$3:$M$1003,0)),MATCH(Countries!$F99,$M$3:$M$1003,0)),MATCH(Countries!$G99,$M$3:$M$1003,0)),MATCH(Countries!$H99,$M$3:$M$1003,0)),"X")   <- as written in C100  (pattern 3 of 9 in this row)
        values: C=103
    D:F  =IF(G$2="","",IF($C100="X","",INDEX($N$3:$CC$1003,$C100,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D100  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A100="","",IF(G$2="","", IF(D100="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B100,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D100)))   <- as written in G100  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=8263.324979
    H:I  =IF(H$2="","", IF(E100="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B100,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E100))   <- as written in H100  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M100="","",IF(COUNTIF(Countries!$B$1:$H$271,M100)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M100)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L100  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.7573843  fmt [$$]#,##0.00
    O  =N100*365*1.28   <- as written in O100  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2222.649945
    P  entered values: P=0.54065636  fmt 0%
    Q  entered values: Q=0.03819  fmt 0.0%
    R  =IFERROR(O100/(P100*(1-Q100)),"")   <- as written in R100  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4274.255358
    J:K  EMPTY (no value, no formula)
[101] M="Latvia"
    A  =Countries!B100   <- as written in A101  (pattern 1 of 9 in this row)
        values: A=Liechtenstein
    B  =Countries!I100   <- as written in B101  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B100,$M$3:$M$1003,0),MATCH(Countries!$C100,$M$3:$M$1003,0)),MATCH(Countries!$D100,$M$3:$M$1003,0)),MATCH(Countries!$E100,$M$3:$M$1003,0)),MATCH(Countries!$F100,$M$3:$M$1003,0)),MATCH(Countries!$G100,$M$3:$M$1003,0)),MATCH(Countries!$H100,$M$3:$M$1003,0)),"X")   <- as written in C101  (pattern 3 of 9 in this row)
        values: C=104
    D:F  =IF(G$2="","",IF($C101="X","",INDEX($N$3:$CC$1003,$C101,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D101  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A101="","",IF(G$2="","", IF(D101="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B101,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D101)))   <- as written in G101  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=33330.00328
    H:I  =IF(H$2="","", IF(E101="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B101,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E101))   <- as written in H101  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M101="","",IF(COUNTIF(Countries!$B$1:$H$271,M101)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M101)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L101  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=30.76944  fmt [$$]#,##0.00
    O  =N101*365*1.28   <- as written in O101  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=14375.48237
    P  entered values: P=0.5877438  fmt 0%
    Q  entered values: Q=0.0681  fmt 0.0%
    R  =IFERROR(O101/(P101*(1-Q101)),"")   <- as written in R101  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=26246.11685
    J:K  EMPTY (no value, no formula)
[102] M="Lebanon"
    A  =Countries!B101   <- as written in A102  (pattern 1 of 9 in this row)
        values: A=Lithuania
    B  =Countries!I101   <- as written in B102  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B101,$M$3:$M$1003,0),MATCH(Countries!$C101,$M$3:$M$1003,0)),MATCH(Countries!$D101,$M$3:$M$1003,0)),MATCH(Countries!$E101,$M$3:$M$1003,0)),MATCH(Countries!$F101,$M$3:$M$1003,0)),MATCH(Countries!$G101,$M$3:$M$1003,0)),MATCH(Countries!$H101,$M$3:$M$1003,0)),"X")   <- as written in C102  (pattern 3 of 9 in this row)
        values: C=105
    D:F  =IF(G$2="","",IF($C102="X","",INDEX($N$3:$CC$1003,$C102,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D102  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=32587.65108, E=, F=
    G  =IF(A102="","",IF(G$2="","", IF(D102="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B102,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D102)))   <- as written in G102  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=32587.65108
    H:I  =IF(H$2="","", IF(E102="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B102,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E102))   <- as written in H102  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M102="","",IF(COUNTIF(Countries!$B$1:$H$271,M102)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M102)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L102  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=26.116678  fmt [$$]#,##0.00
    O  =N102*365*1.28   <- as written in O102  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=12201.71196
    P  entered values: P=0.57576958  fmt 0%
    Q  entered values: Q=0.11747  fmt 0.0%
    R  =IFERROR(O102/(P102*(1-Q102)),"")   <- as written in R102  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=24012.78738
    J:K  EMPTY (no value, no formula)
[103] M="Lesotho"
    A  =Countries!B102   <- as written in A103  (pattern 1 of 9 in this row)
        values: A=Luxembourg
    B  =Countries!I102   <- as written in B103  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B102,$M$3:$M$1003,0),MATCH(Countries!$C102,$M$3:$M$1003,0)),MATCH(Countries!$D102,$M$3:$M$1003,0)),MATCH(Countries!$E102,$M$3:$M$1003,0)),MATCH(Countries!$F102,$M$3:$M$1003,0)),MATCH(Countries!$G102,$M$3:$M$1003,0)),MATCH(Countries!$H102,$M$3:$M$1003,0)),"X")   <- as written in C103  (pattern 3 of 9 in this row)
        values: C=106
    D:F  =IF(G$2="","",IF($C103="X","",INDEX($N$3:$CC$1003,$C103,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D103  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=87203.58869, E=, F=
    G  =IF(A103="","",IF(G$2="","", IF(D103="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B103,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D103)))   <- as written in G103  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=87203.58869
    H:I  =IF(H$2="","", IF(E103="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B103,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E103))   <- as written in H103  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M103="","",IF(COUNTIF(Countries!$B$1:$H$271,M103)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M103)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L103  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.2375739  fmt [$$]#,##0.00
    O  =N103*365*1.28   <- as written in O103  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1512.594526
    P  entered values: P=0.6326463  fmt 0%
    Q  entered values: Q=0.16745  fmt 0.0%
    R  =IFERROR(O103/(P103*(1-Q103)),"")   <- as written in R103  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2871.780398
    J:K  EMPTY (no value, no formula)
[104] M="Liberia"
    A  =Countries!B103   <- as written in A104  (pattern 1 of 9 in this row)
        values: A=Madagascar
    B  =Countries!I103   <- as written in B104  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B103,$M$3:$M$1003,0),MATCH(Countries!$C103,$M$3:$M$1003,0)),MATCH(Countries!$D103,$M$3:$M$1003,0)),MATCH(Countries!$E103,$M$3:$M$1003,0)),MATCH(Countries!$F103,$M$3:$M$1003,0)),MATCH(Countries!$G103,$M$3:$M$1003,0)),MATCH(Countries!$H103,$M$3:$M$1003,0)),"X")   <- as written in C104  (pattern 3 of 9 in this row)
        values: C=107
    D:F  =IF(G$2="","",IF($C104="X","",INDEX($N$3:$CC$1003,$C104,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D104  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=708.9295285, E=, F=
    G  =IF(A104="","",IF(G$2="","", IF(D104="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B104,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D104)))   <- as written in G104  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=708.9295285
    H:I  =IF(H$2="","", IF(E104="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B104,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E104))   <- as written in H104  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M104="","",IF(COUNTIF(Countries!$B$1:$H$271,M104)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M104)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L104  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.0950387  fmt [$$]#,##0.00
    O  =N104*365*1.28   <- as written in O104  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1446.002081
    P  entered values: P=0.7628716  fmt 0%
    Q  entered values: Q=0.03025  fmt 0.0%
    R  =IFERROR(O104/(P104*(1-Q104)),"")   <- as written in R104  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1954.599045
    J:K  EMPTY (no value, no formula)
[105] M="Libya" | N="NA"
    A  =Countries!B104   <- as written in A105  (pattern 1 of 9 in this row)
        values: A=Malawi
    B  =Countries!I104   <- as written in B105  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B104,$M$3:$M$1003,0),MATCH(Countries!$C104,$M$3:$M$1003,0)),MATCH(Countries!$D104,$M$3:$M$1003,0)),MATCH(Countries!$E104,$M$3:$M$1003,0)),MATCH(Countries!$F104,$M$3:$M$1003,0)),MATCH(Countries!$G104,$M$3:$M$1003,0)),MATCH(Countries!$H104,$M$3:$M$1003,0)),"X")   <- as written in C105  (pattern 3 of 9 in this row)
        values: C=108
    D:F  =IF(G$2="","",IF($C105="X","",INDEX($N$3:$CC$1003,$C105,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D105  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=964.8443565, E=, F=
    G  =IF(A105="","",IF(G$2="","", IF(D105="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B105,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D105)))   <- as written in G105  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=964.8443565
    H:I  =IF(H$2="","", IF(E105="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B105,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E105))   <- as written in H105  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M105="","",IF(COUNTIF(Countries!$B$1:$H$271,M105)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M105)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L105  (pattern 7 of 9 in this row)
        values: L=
    O  =N105*365*1.28   <- as written in O105  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.48895706  fmt 0%
    Q  entered values: Q=0.19302  fmt 0.0%
    R  =IFERROR(O105/(P105*(1-Q105)),"")   <- as written in R105  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[106] M="Liechtenstein" | N="NA"
    A  =Countries!B105   <- as written in A106  (pattern 1 of 9 in this row)
        values: A=Malaysia
    B  =Countries!I105   <- as written in B106  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B105,$M$3:$M$1003,0),MATCH(Countries!$C105,$M$3:$M$1003,0)),MATCH(Countries!$D105,$M$3:$M$1003,0)),MATCH(Countries!$E105,$M$3:$M$1003,0)),MATCH(Countries!$F105,$M$3:$M$1003,0)),MATCH(Countries!$G105,$M$3:$M$1003,0)),MATCH(Countries!$H105,$M$3:$M$1003,0)),"X")   <- as written in C106  (pattern 3 of 9 in this row)
        values: C=109
    D:F  =IF(G$2="","",IF($C106="X","",INDEX($N$3:$CC$1003,$C106,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D106  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=29630.47826, E=, F=
    G  =IF(A106="","",IF(G$2="","", IF(D106="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B106,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D106)))   <- as written in G106  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=29630.47826
    H:I  =IF(H$2="","", IF(E106="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B106,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E106))   <- as written in H106  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M106="","",IF(COUNTIF(Countries!$B$1:$H$271,M106)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M106)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L106  (pattern 7 of 9 in this row)
        values: L=
    O  =N106*365*1.28   <- as written in O106  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.52704006  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O106/(P106*(1-Q106)),"")   <- as written in R106  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[107] M="Lithuania"
    A  =Countries!B106   <- as written in A107  (pattern 1 of 9 in this row)
        values: A=Maldives
    B  =Countries!I106   <- as written in B107  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B106,$M$3:$M$1003,0),MATCH(Countries!$C106,$M$3:$M$1003,0)),MATCH(Countries!$D106,$M$3:$M$1003,0)),MATCH(Countries!$E106,$M$3:$M$1003,0)),MATCH(Countries!$F106,$M$3:$M$1003,0)),MATCH(Countries!$G106,$M$3:$M$1003,0)),MATCH(Countries!$H106,$M$3:$M$1003,0)),"X")   <- as written in C107  (pattern 3 of 9 in this row)
        values: C=110
    D:F  =IF(G$2="","",IF($C107="X","",INDEX($N$3:$CC$1003,$C107,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D107  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=23973.61832, E=, F=
    G  =IF(A107="","",IF(G$2="","", IF(D107="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B107,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D107)))   <- as written in G107  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=23973.61832
    H:I  =IF(H$2="","", IF(E107="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B107,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E107))   <- as written in H107  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M107="","",IF(COUNTIF(Countries!$B$1:$H$271,M107)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M107)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L107  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=34.91118  fmt [$$]#,##0.00
    O  =N107*365*1.28   <- as written in O107  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=16310.5033
    P  entered values: P=0.53223286  fmt 0%
    Q  entered values: Q=0.0596  fmt 0.0%
    R  =IFERROR(O107/(P107*(1-Q107)),"")   <- as written in R107  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=32587.65108
    J:K  EMPTY (no value, no formula)
[108] M="Luxembourg"
    A  =Countries!B107   <- as written in A108  (pattern 1 of 9 in this row)
        values: A=Mali
    B  =Countries!I107   <- as written in B108  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B107,$M$3:$M$1003,0),MATCH(Countries!$C107,$M$3:$M$1003,0)),MATCH(Countries!$D107,$M$3:$M$1003,0)),MATCH(Countries!$E107,$M$3:$M$1003,0)),MATCH(Countries!$F107,$M$3:$M$1003,0)),MATCH(Countries!$G107,$M$3:$M$1003,0)),MATCH(Countries!$H107,$M$3:$M$1003,0)),"X")   <- as written in C108  (pattern 3 of 9 in this row)
        values: C=111
    D:F  =IF(G$2="","",IF($C108="X","",INDEX($N$3:$CC$1003,$C108,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D108  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1690.302763, E=, F=
    G  =IF(A108="","",IF(G$2="","", IF(D108="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B108,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D108)))   <- as written in G108  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1690.302763
    H:I  =IF(H$2="","", IF(E108="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B108,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E108))   <- as written in H108  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M108="","",IF(COUNTIF(Countries!$B$1:$H$271,M108)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M108)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L108  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=79.70014  fmt [$$]#,##0.00
    O  =N108*365*1.28   <- as written in O108  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=37235.90541
    P  entered values: P=0.44749496  fmt 0%
    Q  entered values: Q=0.0458  fmt 0.0%
    R  =IFERROR(O108/(P108*(1-Q108)),"")   <- as written in R108  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=87203.58869
    J:K  EMPTY (no value, no formula)
[109] M="Madagascar"
    A  =Countries!B108   <- as written in A109  (pattern 1 of 9 in this row)
        values: A=Malta
    B  =Countries!I108   <- as written in B109  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B108,$M$3:$M$1003,0),MATCH(Countries!$C108,$M$3:$M$1003,0)),MATCH(Countries!$D108,$M$3:$M$1003,0)),MATCH(Countries!$E108,$M$3:$M$1003,0)),MATCH(Countries!$F108,$M$3:$M$1003,0)),MATCH(Countries!$G108,$M$3:$M$1003,0)),MATCH(Countries!$H108,$M$3:$M$1003,0)),"X")   <- as written in C109  (pattern 3 of 9 in this row)
        values: C=112
    D:F  =IF(G$2="","",IF($C109="X","",INDEX($N$3:$CC$1003,$C109,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D109  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=47156.30463, E=, F=
    G  =IF(A109="","",IF(G$2="","", IF(D109="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B109,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D109)))   <- as written in G109  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=47156.30463
    H:I  =IF(H$2="","", IF(E109="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B109,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E109))   <- as written in H109  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M109="","",IF(COUNTIF(Countries!$B$1:$H$271,M109)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M109)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L109  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.1187238  fmt [$$]#,##0.00
    O  =N109*365*1.28   <- as written in O109  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=522.6677594
    P  entered values: P=0.751535  fmt 0%
    Q  entered values: Q=0.01899  fmt 0.0%
    R  =IFERROR(O109/(P109*(1-Q109)),"")   <- as written in R109  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=708.9295285
    J:K  EMPTY (no value, no formula)
[110] M="Malawi"
    A  =Countries!B109   <- as written in A110  (pattern 1 of 9 in this row)
        values: A=Marshall Islands
    B  =Countries!I109   <- as written in B110  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B109,$M$3:$M$1003,0),MATCH(Countries!$C109,$M$3:$M$1003,0)),MATCH(Countries!$D109,$M$3:$M$1003,0)),MATCH(Countries!$E109,$M$3:$M$1003,0)),MATCH(Countries!$F109,$M$3:$M$1003,0)),MATCH(Countries!$G109,$M$3:$M$1003,0)),MATCH(Countries!$H109,$M$3:$M$1003,0)),"X")   <- as written in C110  (pattern 3 of 9 in this row)
        values: C=113
    D:F  =IF(G$2="","",IF($C110="X","",INDEX($N$3:$CC$1003,$C110,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D110  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A110="","",IF(G$2="","", IF(D110="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B110,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D110)))   <- as written in G110  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E110="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B110,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E110))   <- as written in H110  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M110="","",IF(COUNTIF(Countries!$B$1:$H$271,M110)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M110)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L110  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.5339028  fmt [$$]#,##0.00
    O  =N110*365*1.28   <- as written in O110  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=716.6393882
    P  entered values: P=0.7827828  fmt 0%
    Q  entered values: Q=0.05114  fmt 0.0%
    R  =IFERROR(O110/(P110*(1-Q110)),"")   <- as written in R110  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=964.8443565
    J:K  EMPTY (no value, no formula)
[111] M="Malaysia"
    A  =Countries!B110   <- as written in A111  (pattern 1 of 9 in this row)
        values: A=Mauritania
    B  =Countries!I110   <- as written in B111  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B110,$M$3:$M$1003,0),MATCH(Countries!$C110,$M$3:$M$1003,0)),MATCH(Countries!$D110,$M$3:$M$1003,0)),MATCH(Countries!$E110,$M$3:$M$1003,0)),MATCH(Countries!$F110,$M$3:$M$1003,0)),MATCH(Countries!$G110,$M$3:$M$1003,0)),MATCH(Countries!$H110,$M$3:$M$1003,0)),"X")   <- as written in C111  (pattern 3 of 9 in this row)
        values: C=114
    D:F  =IF(G$2="","",IF($C111="X","",INDEX($N$3:$CC$1003,$C111,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D111  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=3211.468245, E=, F=
    G  =IF(A111="","",IF(G$2="","", IF(D111="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B111,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D111)))   <- as written in G111  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=3211.468245
    H:I  =IF(H$2="","", IF(E111="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B111,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E111))   <- as written in H111  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M111="","",IF(COUNTIF(Countries!$B$1:$H$271,M111)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M111)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L111  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=25.865078  fmt [$$]#,##0.00
    O  =N111*365*1.28   <- as written in O111  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=12084.16444
    P  entered values: P=0.4231863  fmt 0%
    Q  entered values: Q=0.03629  fmt 0.0%
    R  =IFERROR(O111/(P111*(1-Q111)),"")   <- as written in R111  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=29630.47826
    J:K  EMPTY (no value, no formula)
[112] M="Maldives"
    A  =Countries!B111   <- as written in A112  (pattern 1 of 9 in this row)
        values: A=Mauritius
    B  =Countries!I111   <- as written in B112  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B111,$M$3:$M$1003,0),MATCH(Countries!$C111,$M$3:$M$1003,0)),MATCH(Countries!$D111,$M$3:$M$1003,0)),MATCH(Countries!$E111,$M$3:$M$1003,0)),MATCH(Countries!$F111,$M$3:$M$1003,0)),MATCH(Countries!$G111,$M$3:$M$1003,0)),MATCH(Countries!$H111,$M$3:$M$1003,0)),"X")   <- as written in C112  (pattern 3 of 9 in this row)
        values: C=115
    D:F  =IF(G$2="","",IF($C112="X","",INDEX($N$3:$CC$1003,$C112,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D112  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=16279.01, E=, F=
    G  =IF(A112="","",IF(G$2="","", IF(D112="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B112,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D112)))   <- as written in G112  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=16279.01
    H:I  =IF(H$2="","", IF(E112="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B112,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E112))   <- as written in H112  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M112="","",IF(COUNTIF(Countries!$B$1:$H$271,M112)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M112)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L112  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=15.8306  fmt [$$]#,##0.00
    O  =N112*365*1.28   <- as written in O112  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=7396.05632
    P  entered values: P=0.32265663  fmt 0%
    Q  entered values: Q=0.04385  fmt 0.0%
    R  =IFERROR(O112/(P112*(1-Q112)),"")   <- as written in R112  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=23973.61832
    J:K  EMPTY (no value, no formula)
[113] M="Mali"
    A  =Countries!B112   <- as written in A113  (pattern 1 of 9 in this row)
        values: A=Mexico
    B  =Countries!I112   <- as written in B113  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B112,$M$3:$M$1003,0),MATCH(Countries!$C112,$M$3:$M$1003,0)),MATCH(Countries!$D112,$M$3:$M$1003,0)),MATCH(Countries!$E112,$M$3:$M$1003,0)),MATCH(Countries!$F112,$M$3:$M$1003,0)),MATCH(Countries!$G112,$M$3:$M$1003,0)),MATCH(Countries!$H112,$M$3:$M$1003,0)),"X")   <- as written in C113  (pattern 3 of 9 in this row)
        values: C=116
    D:F  =IF(G$2="","",IF($C113="X","",INDEX($N$3:$CC$1003,$C113,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D113  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=11452.57062, E=, F=
    G  =IF(A113="","",IF(G$2="","", IF(D113="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B113,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D113)))   <- as written in G113  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11452.57062
    H:I  =IF(H$2="","", IF(E113="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B113,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E113))   <- as written in H113  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M113="","",IF(COUNTIF(Countries!$B$1:$H$271,M113)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M113)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L113  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.3488104  fmt [$$]#,##0.00
    O  =N113*365*1.28   <- as written in O113  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1564.564219
    P  entered values: P=0.9556281  fmt 0%
    Q  entered values: Q=0.03141  fmt 0.0%
    R  =IFERROR(O113/(P113*(1-Q113)),"")   <- as written in R113  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1690.302763
    J:K  EMPTY (no value, no formula)
[114] M="Malta"
    A  =Countries!B113   <- as written in A114  (pattern 1 of 9 in this row)
        values: A=Micronesia (Federated States of)
    B  =Countries!I113   <- as written in B114  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B113,$M$3:$M$1003,0),MATCH(Countries!$C113,$M$3:$M$1003,0)),MATCH(Countries!$D113,$M$3:$M$1003,0)),MATCH(Countries!$E113,$M$3:$M$1003,0)),MATCH(Countries!$F113,$M$3:$M$1003,0)),MATCH(Countries!$G113,$M$3:$M$1003,0)),MATCH(Countries!$H113,$M$3:$M$1003,0)),"X")   <- as written in C114  (pattern 3 of 9 in this row)
        values: C=117
    D:F  =IF(G$2="","",IF($C114="X","",INDEX($N$3:$CC$1003,$C114,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D114  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A114="","",IF(G$2="","", IF(D114="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B114,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D114)))   <- as written in G114  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E114="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B114,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E114))   <- as written in H114  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M114="","",IF(COUNTIF(Countries!$B$1:$H$271,M114)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M114)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L114  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=48.106636  fmt [$$]#,##0.00
    O  =N114*365*1.28   <- as written in O114  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=22475.42034
    P  entered values: P=0.49095116  fmt 0%
    Q  entered values: Q=0.0292  fmt 0.0%
    R  =IFERROR(O114/(P114*(1-Q114)),"")   <- as written in R114  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=47156.30463
    J:K  EMPTY (no value, no formula)
[115] M="Marshall Islands"
    A  =Countries!B114   <- as written in A115  (pattern 1 of 9 in this row)
        values: A=Moldova
    B  =Countries!I114   <- as written in B115  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B114,$M$3:$M$1003,0),MATCH(Countries!$C114,$M$3:$M$1003,0)),MATCH(Countries!$D114,$M$3:$M$1003,0)),MATCH(Countries!$E114,$M$3:$M$1003,0)),MATCH(Countries!$F114,$M$3:$M$1003,0)),MATCH(Countries!$G114,$M$3:$M$1003,0)),MATCH(Countries!$H114,$M$3:$M$1003,0)),"X")   <- as written in C115  (pattern 3 of 9 in this row)
        values: C=118
    D:F  =IF(G$2="","",IF($C115="X","",INDEX($N$3:$CC$1003,$C115,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D115  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=9048.103139, E=, F=
    G  =IF(A115="","",IF(G$2="","", IF(D115="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B115,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D115)))   <- as written in G115  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9048.103139
    H:I  =IF(H$2="","", IF(E115="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B115,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E115))   <- as written in H115  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M115="","",IF(COUNTIF(Countries!$B$1:$H$271,M115)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M115)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L115  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=9.188247  fmt [$$]#,##0.00
    O  =N115*365*1.28   <- as written in O115  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4292.748998
    P  entered values: P=0.6419002  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O115/(P115*(1-Q115)),"")   <- as written in R115  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[116] M="Mauritania"
    A  =Countries!B115   <- as written in A116  (pattern 1 of 9 in this row)
        values: A=Monaco
    B  =Countries!I115   <- as written in B116  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B115,$M$3:$M$1003,0),MATCH(Countries!$C115,$M$3:$M$1003,0)),MATCH(Countries!$D115,$M$3:$M$1003,0)),MATCH(Countries!$E115,$M$3:$M$1003,0)),MATCH(Countries!$F115,$M$3:$M$1003,0)),MATCH(Countries!$G115,$M$3:$M$1003,0)),MATCH(Countries!$H115,$M$3:$M$1003,0)),"X")   <- as written in C116  (pattern 3 of 9 in this row)
        values: C=119
    D:F  =IF(G$2="","",IF($C116="X","",INDEX($N$3:$CC$1003,$C116,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D116  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A116="","",IF(G$2="","", IF(D116="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B116,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D116)))   <- as written in G116  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=33330.00328
    H:I  =IF(H$2="","", IF(E116="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B116,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E116))   <- as written in H116  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M116="","",IF(COUNTIF(Countries!$B$1:$H$271,M116)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M116)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L116  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.2766995  fmt [$$]#,##0.00
    O  =N116*365*1.28   <- as written in O116  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2465.274006
    P  entered values: P=0.860504  fmt 0%
    Q  entered values: Q=0.10791  fmt 0.0%
    R  =IFERROR(O116/(P116*(1-Q116)),"")   <- as written in R116  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=3211.468245
    J:K  EMPTY (no value, no formula)
[117] M="Mauritius"
    A  =Countries!B116   <- as written in A117  (pattern 1 of 9 in this row)
        values: A=Mongolia
    B  =Countries!I116   <- as written in B117  (pattern 2 of 9 in this row)
        values: B=East Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B116,$M$3:$M$1003,0),MATCH(Countries!$C116,$M$3:$M$1003,0)),MATCH(Countries!$D116,$M$3:$M$1003,0)),MATCH(Countries!$E116,$M$3:$M$1003,0)),MATCH(Countries!$F116,$M$3:$M$1003,0)),MATCH(Countries!$G116,$M$3:$M$1003,0)),MATCH(Countries!$H116,$M$3:$M$1003,0)),"X")   <- as written in C117  (pattern 3 of 9 in this row)
        values: C=120
    D:F  =IF(G$2="","",IF($C117="X","",INDEX($N$3:$CC$1003,$C117,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D117  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=8573.151659, E=, F=
    G  =IF(A117="","",IF(G$2="","", IF(D117="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B117,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D117)))   <- as written in G117  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=8573.151659
    H:I  =IF(H$2="","", IF(E117="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B117,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E117))   <- as written in H117  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M117="","",IF(COUNTIF(Countries!$B$1:$H$271,M117)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M117)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L117  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.731154  fmt [$$]#,##0.00
    O  =N117*365*1.28   <- as written in O117  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5947.995149
    P  entered values: P=0.39003628  fmt 0%
    Q  entered values: Q=0.06322  fmt 0.0%
    R  =IFERROR(O117/(P117*(1-Q117)),"")   <- as written in R117  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=16279.01
    J:K  EMPTY (no value, no formula)
[118] M="Mexico"
    A  =Countries!B117   <- as written in A118  (pattern 1 of 9 in this row)
        values: A=Montenegro
    B  =Countries!I117   <- as written in B118  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B117,$M$3:$M$1003,0),MATCH(Countries!$C117,$M$3:$M$1003,0)),MATCH(Countries!$D117,$M$3:$M$1003,0)),MATCH(Countries!$E117,$M$3:$M$1003,0)),MATCH(Countries!$F117,$M$3:$M$1003,0)),MATCH(Countries!$G117,$M$3:$M$1003,0)),MATCH(Countries!$H117,$M$3:$M$1003,0)),"X")   <- as written in C118  (pattern 3 of 9 in this row)
        values: C=121
    D:F  =IF(G$2="","",IF($C118="X","",INDEX($N$3:$CC$1003,$C118,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D118  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=16095.09137, E=, F=
    G  =IF(A118="","",IF(G$2="","", IF(D118="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B118,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D118)))   <- as written in G118  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=16095.09137
    H:I  =IF(H$2="","", IF(E118="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B118,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E118))   <- as written in H118  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M118="","",IF(COUNTIF(Countries!$B$1:$H$271,M118)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M118)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L118  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=11.628478  fmt [$$]#,##0.00
    O  =N118*365*1.28   <- as written in O118  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5432.824922
    P  entered values: P=0.49036182  fmt 0%
    Q  entered values: Q=0.0326  fmt 0.0%
    R  =IFERROR(O118/(P118*(1-Q118)),"")   <- as written in R118  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=11452.57062
    J:K  EMPTY (no value, no formula)
[119] M="Micronesia (country)"
    A  =Countries!B118   <- as written in A119  (pattern 1 of 9 in this row)
        values: A=Morocco
    B  =Countries!I118   <- as written in B119  (pattern 2 of 9 in this row)
        values: B=North Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B118,$M$3:$M$1003,0),MATCH(Countries!$C118,$M$3:$M$1003,0)),MATCH(Countries!$D118,$M$3:$M$1003,0)),MATCH(Countries!$E118,$M$3:$M$1003,0)),MATCH(Countries!$F118,$M$3:$M$1003,0)),MATCH(Countries!$G118,$M$3:$M$1003,0)),MATCH(Countries!$H118,$M$3:$M$1003,0)),"X")   <- as written in C119  (pattern 3 of 9 in this row)
        values: C=123
    D:F  =IF(G$2="","",IF($C119="X","",INDEX($N$3:$CC$1003,$C119,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D119  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7819.18021, E=, F=
    G  =IF(A119="","",IF(G$2="","", IF(D119="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B119,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D119)))   <- as written in G119  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7819.18021
    H:I  =IF(H$2="","", IF(E119="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B119,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E119))   <- as written in H119  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M119="","",IF(COUNTIF(Countries!$B$1:$H$271,M119)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M119)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L119  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.2220106  fmt [$$]#,##0.00
    O  =N119*365*1.28   <- as written in O119  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1972.523352
    P  entered values: P=0.60932053  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O119/(P119*(1-Q119)),"")   <- as written in R119  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[120] M="Moldova"
    A  =Countries!B119   <- as written in A120  (pattern 1 of 9 in this row)
        values: A=Mozambique
    B  =Countries!I119   <- as written in B120  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B119,$M$3:$M$1003,0),MATCH(Countries!$C119,$M$3:$M$1003,0)),MATCH(Countries!$D119,$M$3:$M$1003,0)),MATCH(Countries!$E119,$M$3:$M$1003,0)),MATCH(Countries!$F119,$M$3:$M$1003,0)),MATCH(Countries!$G119,$M$3:$M$1003,0)),MATCH(Countries!$H119,$M$3:$M$1003,0)),"X")   <- as written in C120  (pattern 3 of 9 in this row)
        values: C=124
    D:F  =IF(G$2="","",IF($C120="X","",INDEX($N$3:$CC$1003,$C120,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D120  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=693.9047167, E=, F=
    G  =IF(A120="","",IF(G$2="","", IF(D120="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B120,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D120)))   <- as written in G120  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=693.9047167
    H:I  =IF(H$2="","", IF(E120="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B120,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E120))   <- as written in H120  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M120="","",IF(COUNTIF(Countries!$B$1:$H$271,M120)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M120)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L120  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.60901  fmt [$$]#,##0.00
    O  =N120*365*1.28   <- as written in O120  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4956.529472
    P  entered values: P=0.55282837  fmt 0%
    Q  entered values: Q=0.0091  fmt 0.0%
    R  =IFERROR(O120/(P120*(1-Q120)),"")   <- as written in R120  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=9048.103139
    J:K  EMPTY (no value, no formula)
[121] M="Monaco" | N="NA"
    A  =Countries!B120   <- as written in A121  (pattern 1 of 9 in this row)
        values: A=Myanmar
    B  =Countries!I120   <- as written in B121  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B120,$M$3:$M$1003,0),MATCH(Countries!$C120,$M$3:$M$1003,0)),MATCH(Countries!$D120,$M$3:$M$1003,0)),MATCH(Countries!$E120,$M$3:$M$1003,0)),MATCH(Countries!$F120,$M$3:$M$1003,0)),MATCH(Countries!$G120,$M$3:$M$1003,0)),MATCH(Countries!$H120,$M$3:$M$1003,0)),"X")   <- as written in C121  (pattern 3 of 9 in this row)
        values: C=125
    D:F  =IF(G$2="","",IF($C121="X","",INDEX($N$3:$CC$1003,$C121,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D121  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=5700.381937, E=, F=
    G  =IF(A121="","",IF(G$2="","", IF(D121="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B121,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D121)))   <- as written in G121  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=5700.381937
    H:I  =IF(H$2="","", IF(E121="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B121,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E121))   <- as written in H121  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M121="","",IF(COUNTIF(Countries!$B$1:$H$271,M121)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M121)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L121  (pattern 7 of 9 in this row)
        values: L=
    O  =N121*365*1.28   <- as written in O121  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.9622248  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O121/(P121*(1-Q121)),"")   <- as written in R121  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[122] M="Mongolia"
    A  =Countries!B121   <- as written in A122  (pattern 1 of 9 in this row)
        values: A=Namibia
    B  =Countries!I121   <- as written in B122  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B121,$M$3:$M$1003,0),MATCH(Countries!$C121,$M$3:$M$1003,0)),MATCH(Countries!$D121,$M$3:$M$1003,0)),MATCH(Countries!$E121,$M$3:$M$1003,0)),MATCH(Countries!$F121,$M$3:$M$1003,0)),MATCH(Countries!$G121,$M$3:$M$1003,0)),MATCH(Countries!$H121,$M$3:$M$1003,0)),"X")   <- as written in C122  (pattern 3 of 9 in this row)
        values: C=126
    D:F  =IF(G$2="","",IF($C122="X","",INDEX($N$3:$CC$1003,$C122,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D122  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4803.413827, E=, F=
    G  =IF(A122="","",IF(G$2="","", IF(D122="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B122,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D122)))   <- as written in G122  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4803.413827
    H:I  =IF(H$2="","", IF(E122="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B122,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E122))   <- as written in H122  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M122="","",IF(COUNTIF(Countries!$B$1:$H$271,M122)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M122)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L122  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.326545  fmt [$$]#,##0.00
    O  =N122*365*1.28   <- as written in O122  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4824.561824
    P  entered values: P=0.60001324  fmt 0%
    Q  entered values: Q=0.0621  fmt 0.0%
    R  =IFERROR(O122/(P122*(1-Q122)),"")   <- as written in R122  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=8573.151659
    J:K  EMPTY (no value, no formula)
[123] M="Montenegro"
    A  =Countries!B122   <- as written in A123  (pattern 1 of 9 in this row)
        values: A=Nauru
    B  =Countries!I122   <- as written in B123  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B122,$M$3:$M$1003,0),MATCH(Countries!$C122,$M$3:$M$1003,0)),MATCH(Countries!$D122,$M$3:$M$1003,0)),MATCH(Countries!$E122,$M$3:$M$1003,0)),MATCH(Countries!$F122,$M$3:$M$1003,0)),MATCH(Countries!$G122,$M$3:$M$1003,0)),MATCH(Countries!$H122,$M$3:$M$1003,0)),"X")   <- as written in C123  (pattern 3 of 9 in this row)
        values: C=127
    D:F  =IF(G$2="","",IF($C123="X","",INDEX($N$3:$CC$1003,$C123,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D123  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A123="","",IF(G$2="","", IF(D123="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B123,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D123)))   <- as written in G123  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E123="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B123,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E123))   <- as written in H123  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M123="","",IF(COUNTIF(Countries!$B$1:$H$271,M123)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M123)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L123  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=16.274788  fmt [$$]#,##0.00
    O  =N123*365*1.28   <- as written in O123  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=7603.580954
    P  entered values: P=0.55743633  fmt 0%
    Q  entered values: Q=0.15252  fmt 0.0%
    R  =IFERROR(O123/(P123*(1-Q123)),"")   <- as written in R123  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=16095.09137
    J:K  EMPTY (no value, no formula)
[124] M="Montserrat" | N="NA"
    A  =Countries!B123   <- as written in A124  (pattern 1 of 9 in this row)
        values: A=Nepal
    B  =Countries!I123   <- as written in B124  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B123,$M$3:$M$1003,0),MATCH(Countries!$C123,$M$3:$M$1003,0)),MATCH(Countries!$D123,$M$3:$M$1003,0)),MATCH(Countries!$E123,$M$3:$M$1003,0)),MATCH(Countries!$F123,$M$3:$M$1003,0)),MATCH(Countries!$G123,$M$3:$M$1003,0)),MATCH(Countries!$H123,$M$3:$M$1003,0)),"X")   <- as written in C124  (pattern 3 of 9 in this row)
        values: C=128
    D:F  =IF(G$2="","",IF($C124="X","",INDEX($N$3:$CC$1003,$C124,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D124  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4077.964473, E=, F=
    G  =IF(A124="","",IF(G$2="","", IF(D124="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B124,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D124)))   <- as written in G124  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4077.964473
    H:I  =IF(H$2="","", IF(E124="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B124,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E124))   <- as written in H124  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M124="","",IF(COUNTIF(Countries!$B$1:$H$271,M124)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M124)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L124  (pattern 7 of 9 in this row)
        values: L=Not a country
    O  =N124*365*1.28   <- as written in O124  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.56338028  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O124/(P124*(1-Q124)),"")   <- as written in R124  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[125] M="Morocco"
    A  =Countries!B124   <- as written in A125  (pattern 1 of 9 in this row)
        values: A=Netherlands
    B  =Countries!I124   <- as written in B125  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B124,$M$3:$M$1003,0),MATCH(Countries!$C124,$M$3:$M$1003,0)),MATCH(Countries!$D124,$M$3:$M$1003,0)),MATCH(Countries!$E124,$M$3:$M$1003,0)),MATCH(Countries!$F124,$M$3:$M$1003,0)),MATCH(Countries!$G124,$M$3:$M$1003,0)),MATCH(Countries!$H124,$M$3:$M$1003,0)),"X")   <- as written in C125  (pattern 3 of 9 in this row)
        values: C=129
    D:F  =IF(G$2="","",IF($C125="X","",INDEX($N$3:$CC$1003,$C125,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D125  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=52966.77529, E=, F=
    G  =IF(A125="","",IF(G$2="","", IF(D125="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B125,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D125)))   <- as written in G125  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=52966.77529
    H:I  =IF(H$2="","", IF(E125="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B125,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E125))   <- as written in H125  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M125="","",IF(COUNTIF(Countries!$B$1:$H$271,M125)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M125)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L125  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=7.7121487  fmt [$$]#,##0.00
    O  =N125*365*1.28   <- as written in O125  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3603.115873
    P  entered values: P=0.51195984  fmt 0%
    Q  entered values: Q=0.09992  fmt 0.0%
    R  =IFERROR(O125/(P125*(1-Q125)),"")   <- as written in R125  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7819.18021
    J:K  EMPTY (no value, no formula)
[126] M="Mozambique"
    A  =Countries!B125   <- as written in A126  (pattern 1 of 9 in this row)
        values: A=New Zealand
    B  =Countries!I125   <- as written in B126  (pattern 2 of 9 in this row)
        values: B=Australia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B125,$M$3:$M$1003,0),MATCH(Countries!$C125,$M$3:$M$1003,0)),MATCH(Countries!$D125,$M$3:$M$1003,0)),MATCH(Countries!$E125,$M$3:$M$1003,0)),MATCH(Countries!$F125,$M$3:$M$1003,0)),MATCH(Countries!$G125,$M$3:$M$1003,0)),MATCH(Countries!$H125,$M$3:$M$1003,0)),"X")   <- as written in C126  (pattern 3 of 9 in this row)
        values: C=130
    D:F  =IF(G$2="","",IF($C126="X","",INDEX($N$3:$CC$1003,$C126,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D126  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A126="","",IF(G$2="","", IF(D126="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B126,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D126)))   <- as written in G126  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=46966.2632
    H:I  =IF(H$2="","", IF(E126="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B126,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E126))   <- as written in H126  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M126="","",IF(COUNTIF(Countries!$B$1:$H$271,M126)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M126)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L126  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.2939788  fmt [$$]#,##0.00
    O  =N126*365*1.28   <- as written in O126  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=604.5468954
    P  entered values: P=0.9055448  fmt 0%
    Q  entered values: Q=0.0379  fmt 0.0%
    R  =IFERROR(O126/(P126*(1-Q126)),"")   <- as written in R126  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=693.9047167
    J:K  EMPTY (no value, no formula)
[127] M="Myanmar"
    A  =Countries!B126   <- as written in A127  (pattern 1 of 9 in this row)
        values: A=Nicaragua
    B  =Countries!I126   <- as written in B127  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B126,$M$3:$M$1003,0),MATCH(Countries!$C126,$M$3:$M$1003,0)),MATCH(Countries!$D126,$M$3:$M$1003,0)),MATCH(Countries!$E126,$M$3:$M$1003,0)),MATCH(Countries!$F126,$M$3:$M$1003,0)),MATCH(Countries!$G126,$M$3:$M$1003,0)),MATCH(Countries!$H126,$M$3:$M$1003,0)),"X")   <- as written in C127  (pattern 3 of 9 in this row)
        values: C=131
    D:F  =IF(G$2="","",IF($C127="X","",INDEX($N$3:$CC$1003,$C127,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D127  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7510.402457, E=, F=
    G  =IF(A127="","",IF(G$2="","", IF(D127="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B127,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D127)))   <- as written in G127  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7510.402457
    H:I  =IF(H$2="","", IF(E127="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B127,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E127))   <- as written in H127  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M127="","",IF(COUNTIF(Countries!$B$1:$H$271,M127)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M127)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L127  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.47138  fmt [$$]#,##0.00
    O  =N127*365*1.28   <- as written in O127  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2556.228736
    P  entered values: P=0.46209053  fmt 0%
    Q  entered values: Q=0.02956  fmt 0.0%
    R  =IFERROR(O127/(P127*(1-Q127)),"")   <- as written in R127  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=5700.381937
    J:K  EMPTY (no value, no formula)
[128] M="Namibia"
    A  =Countries!B127   <- as written in A128  (pattern 1 of 9 in this row)
        values: A=Niger
    B  =Countries!I127   <- as written in B128  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B127,$M$3:$M$1003,0),MATCH(Countries!$C127,$M$3:$M$1003,0)),MATCH(Countries!$D127,$M$3:$M$1003,0)),MATCH(Countries!$E127,$M$3:$M$1003,0)),MATCH(Countries!$F127,$M$3:$M$1003,0)),MATCH(Countries!$G127,$M$3:$M$1003,0)),MATCH(Countries!$H127,$M$3:$M$1003,0)),"X")   <- as written in C128  (pattern 3 of 9 in this row)
        values: C=132
    D:F  =IF(G$2="","",IF($C128="X","",INDEX($N$3:$CC$1003,$C128,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D128  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1020.448933, E=, F=
    G  =IF(A128="","",IF(G$2="","", IF(D128="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B128,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D128)))   <- as written in G128  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1020.448933
    H:I  =IF(H$2="","", IF(E128="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B128,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E128))   <- as written in H128  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M128="","",IF(COUNTIF(Countries!$B$1:$H$271,M128)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M128)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L128  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.6841736  fmt [$$]#,##0.00
    O  =N128*365*1.28   <- as written in O128  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2655.645906
    P  entered values: P=0.6909793  fmt 0%
    Q  entered values: Q=0.19988  fmt 0.0%
    R  =IFERROR(O128/(P128*(1-Q128)),"")   <- as written in R128  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4803.413827
    J:K  EMPTY (no value, no formula)
[129] M="Nauru"
    A  =Countries!B128   <- as written in A129  (pattern 1 of 9 in this row)
        values: A=Nigeria
    B  =Countries!I128   <- as written in B129  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B128,$M$3:$M$1003,0),MATCH(Countries!$C128,$M$3:$M$1003,0)),MATCH(Countries!$D128,$M$3:$M$1003,0)),MATCH(Countries!$E128,$M$3:$M$1003,0)),MATCH(Countries!$F128,$M$3:$M$1003,0)),MATCH(Countries!$G128,$M$3:$M$1003,0)),MATCH(Countries!$H128,$M$3:$M$1003,0)),"X")   <- as written in C129  (pattern 3 of 9 in this row)
        values: C=133
    D:F  =IF(G$2="","",IF($C129="X","",INDEX($N$3:$CC$1003,$C129,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D129  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1787.893315, E=, F=
    G  =IF(A129="","",IF(G$2="","", IF(D129="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B129,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D129)))   <- as written in G129  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1787.893315
    H:I  =IF(H$2="","", IF(E129="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B129,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E129))   <- as written in H129  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M129="","",IF(COUNTIF(Countries!$B$1:$H$271,M129)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M129)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L129  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.6519923  fmt [$$]#,##0.00
    O  =N129*365*1.28   <- as written in O129  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2640.610803
    P  entered values: P=0.69058105  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O129/(P129*(1-Q129)),"")   <- as written in R129  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[130] M="Nepal"
    A  =Countries!B129   <- as written in A130  (pattern 1 of 9 in this row)
        values: A=Niue
    B  =Countries!I129   <- as written in B130  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B129,$M$3:$M$1003,0),MATCH(Countries!$C129,$M$3:$M$1003,0)),MATCH(Countries!$D129,$M$3:$M$1003,0)),MATCH(Countries!$E129,$M$3:$M$1003,0)),MATCH(Countries!$F129,$M$3:$M$1003,0)),MATCH(Countries!$G129,$M$3:$M$1003,0)),MATCH(Countries!$H129,$M$3:$M$1003,0)),"X")   <- as written in C130  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C130="X","",INDEX($N$3:$CC$1003,$C130,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D130  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A130="","",IF(G$2="","", IF(D130="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B130,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D130)))   <- as written in G130  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E130="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B130,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E130))   <- as written in H130  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M130="","",IF(COUNTIF(Countries!$B$1:$H$271,M130)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M130)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L130  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.200243  fmt [$$]#,##0.00
    O  =N130*365*1.28   <- as written in O130  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1962.35353
    P  entered values: P=0.54021698  fmt 0%
    Q  entered values: Q=0.10923  fmt 0.0%
    R  =IFERROR(O130/(P130*(1-Q130)),"")   <- as written in R130  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4077.964473
    J:K  EMPTY (no value, no formula)
[131] M="Netherlands"
    A  =Countries!B130   <- as written in A131  (pattern 1 of 9 in this row)
        values: A=North Korea
    B  =Countries!I130   <- as written in B131  (pattern 2 of 9 in this row)
        values: B=East Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B130,$M$3:$M$1003,0),MATCH(Countries!$C130,$M$3:$M$1003,0)),MATCH(Countries!$D130,$M$3:$M$1003,0)),MATCH(Countries!$E130,$M$3:$M$1003,0)),MATCH(Countries!$F130,$M$3:$M$1003,0)),MATCH(Countries!$G130,$M$3:$M$1003,0)),MATCH(Countries!$H130,$M$3:$M$1003,0)),"X")   <- as written in C131  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C131="X","",INDEX($N$3:$CC$1003,$C131,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D131  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A131="","",IF(G$2="","", IF(D131="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B131,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D131)))   <- as written in G131  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=23032.43722
    H:I  =IF(H$2="","", IF(E131="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B131,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E131))   <- as written in H131  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M131="","",IF(COUNTIF(Countries!$B$1:$H$271,M131)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M131)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L131  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=59.726303  fmt [$$]#,##0.00
    O  =N131*365*1.28   <- as written in O131  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=27904.12876
    P  entered values: P=0.546044  fmt 0%
    Q  entered values: Q=0.0352  fmt 0.0%
    R  =IFERROR(O131/(P131*(1-Q131)),"")   <- as written in R131  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=52966.77529
    J:K  EMPTY (no value, no formula)
[132] M="New Zealand" | N="NA"
    A  =Countries!B131   <- as written in A132  (pattern 1 of 9 in this row)
        values: A=North Macedonia
    B  =Countries!I131   <- as written in B132  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B131,$M$3:$M$1003,0),MATCH(Countries!$C131,$M$3:$M$1003,0)),MATCH(Countries!$D131,$M$3:$M$1003,0)),MATCH(Countries!$E131,$M$3:$M$1003,0)),MATCH(Countries!$F131,$M$3:$M$1003,0)),MATCH(Countries!$G131,$M$3:$M$1003,0)),MATCH(Countries!$H131,$M$3:$M$1003,0)),"X")   <- as written in C132  (pattern 3 of 9 in this row)
        values: C=134
    D:F  =IF(G$2="","",IF($C132="X","",INDEX($N$3:$CC$1003,$C132,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D132  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=13927.00913, E=, F=
    G  =IF(A132="","",IF(G$2="","", IF(D132="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B132,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D132)))   <- as written in G132  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=13927.00913
    H:I  =IF(H$2="","", IF(E132="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B132,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E132))   <- as written in H132  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M132="","",IF(COUNTIF(Countries!$B$1:$H$271,M132)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M132)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L132  (pattern 7 of 9 in this row)
        values: L=
    O  =N132*365*1.28   <- as written in O132  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.54234253  fmt 0%
    Q  entered values: Q=0.033  fmt 0.0%
    R  =IFERROR(O132/(P132*(1-Q132)),"")   <- as written in R132  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[133] M="Nicaragua"
    A  =Countries!B132   <- as written in A133  (pattern 1 of 9 in this row)
        values: A=Norway
    B  =Countries!I132   <- as written in B133  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B132,$M$3:$M$1003,0),MATCH(Countries!$C132,$M$3:$M$1003,0)),MATCH(Countries!$D132,$M$3:$M$1003,0)),MATCH(Countries!$E132,$M$3:$M$1003,0)),MATCH(Countries!$F132,$M$3:$M$1003,0)),MATCH(Countries!$G132,$M$3:$M$1003,0)),MATCH(Countries!$H132,$M$3:$M$1003,0)),"X")   <- as written in C133  (pattern 3 of 9 in this row)
        values: C=135
    D:F  =IF(G$2="","",IF($C133="X","",INDEX($N$3:$CC$1003,$C133,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D133  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=58480.98116, E=, F=
    G  =IF(A133="","",IF(G$2="","", IF(D133="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B133,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D133)))   <- as written in G133  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=58480.98116
    H:I  =IF(H$2="","", IF(E133="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B133,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E133))   <- as written in H133  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M133="","",IF(COUNTIF(Countries!$B$1:$H$271,M133)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M133)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L133  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=8.074234  fmt [$$]#,##0.00
    O  =N133*365*1.28   <- as written in O133  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3772.282125
    P  entered values: P=0.52865414  fmt 0%
    Q  entered values: Q=0.0499  fmt 0.0%
    R  =IFERROR(O133/(P133*(1-Q133)),"")   <- as written in R133  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7510.402457
    J:K  EMPTY (no value, no formula)
[134] M="Niger"
    A  =Countries!B133   <- as written in A134  (pattern 1 of 9 in this row)
        values: A=Oman
    B  =Countries!I133   <- as written in B134  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B133,$M$3:$M$1003,0),MATCH(Countries!$C133,$M$3:$M$1003,0)),MATCH(Countries!$D133,$M$3:$M$1003,0)),MATCH(Countries!$E133,$M$3:$M$1003,0)),MATCH(Countries!$F133,$M$3:$M$1003,0)),MATCH(Countries!$G133,$M$3:$M$1003,0)),MATCH(Countries!$H133,$M$3:$M$1003,0)),"X")   <- as written in C134  (pattern 3 of 9 in this row)
        values: C=136
    D:F  =IF(G$2="","",IF($C134="X","",INDEX($N$3:$CC$1003,$C134,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D134  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A134="","",IF(G$2="","", IF(D134="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B134,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D134)))   <- as written in G134  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24646.4047
    H:I  =IF(H$2="","", IF(E134="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B134,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E134))   <- as written in H134  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M134="","",IF(COUNTIF(Countries!$B$1:$H$271,M134)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M134)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L134  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.1318378  fmt [$$]#,##0.00
    O  =N134*365*1.28   <- as written in O134  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=995.9946202
    P  entered values: P=0.9816409  fmt 0%
    Q  entered values: Q=0.00571  fmt 0.0%
    R  =IFERROR(O134/(P134*(1-Q134)),"")   <- as written in R134  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1020.448933
    J:K  EMPTY (no value, no formula)
[135] M="Nigeria"
    A  =Countries!B134   <- as written in A135  (pattern 1 of 9 in this row)
        values: A=Pakistan
    B  =Countries!I134   <- as written in B135  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B134,$M$3:$M$1003,0),MATCH(Countries!$C134,$M$3:$M$1003,0)),MATCH(Countries!$D134,$M$3:$M$1003,0)),MATCH(Countries!$E134,$M$3:$M$1003,0)),MATCH(Countries!$F134,$M$3:$M$1003,0)),MATCH(Countries!$G134,$M$3:$M$1003,0)),MATCH(Countries!$H134,$M$3:$M$1003,0)),"X")   <- as written in C135  (pattern 3 of 9 in this row)
        values: C=137
    D:F  =IF(G$2="","",IF($C135="X","",INDEX($N$3:$CC$1003,$C135,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D135  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2872.803972, E=, F=
    G  =IF(A135="","",IF(G$2="","", IF(D135="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B135,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D135)))   <- as written in G135  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2872.803972
    H:I  =IF(H$2="","", IF(E135="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B135,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E135))   <- as written in H135  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M135="","",IF(COUNTIF(Countries!$B$1:$H$271,M135)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M135)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L135  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.9532702  fmt [$$]#,##0.00
    O  =N135*365*1.28   <- as written in O135  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1379.767837
    P  entered values: P=0.8024626  fmt 0%
    Q  entered values: Q=0.0383  fmt 0.0%
    R  =IFERROR(O135/(P135*(1-Q135)),"")   <- as written in R135  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1787.893315
    J:K  EMPTY (no value, no formula)
[136] M="North Macedonia"
    A  =Countries!B135   <- as written in A136  (pattern 1 of 9 in this row)
        values: A=Palau
    B  =Countries!I135   <- as written in B136  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B135,$M$3:$M$1003,0),MATCH(Countries!$C135,$M$3:$M$1003,0)),MATCH(Countries!$D135,$M$3:$M$1003,0)),MATCH(Countries!$E135,$M$3:$M$1003,0)),MATCH(Countries!$F135,$M$3:$M$1003,0)),MATCH(Countries!$G135,$M$3:$M$1003,0)),MATCH(Countries!$H135,$M$3:$M$1003,0)),"X")   <- as written in C136  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C136="X","",INDEX($N$3:$CC$1003,$C136,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D136  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A136="","",IF(G$2="","", IF(D136="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B136,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D136)))   <- as written in G136  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E136="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B136,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E136))   <- as written in H136  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M136="","",IF(COUNTIF(Countries!$B$1:$H$271,M136)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M136)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L136  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=13.475552  fmt [$$]#,##0.00
    O  =N136*365*1.28   <- as written in O136  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6295.777894
    P  entered values: P=0.5282871  fmt 0%
    Q  entered values: Q=0.1443  fmt 0.0%
    R  =IFERROR(O136/(P136*(1-Q136)),"")   <- as written in R136  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=13927.00913
    J:K  EMPTY (no value, no formula)
[137] M="Norway"
    A  =Countries!B136   <- as written in A137  (pattern 1 of 9 in this row)
        values: A=Palestine
    B  =Countries!I136   <- as written in B137  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B136,$M$3:$M$1003,0),MATCH(Countries!$C136,$M$3:$M$1003,0)),MATCH(Countries!$D136,$M$3:$M$1003,0)),MATCH(Countries!$E136,$M$3:$M$1003,0)),MATCH(Countries!$F136,$M$3:$M$1003,0)),MATCH(Countries!$G136,$M$3:$M$1003,0)),MATCH(Countries!$H136,$M$3:$M$1003,0)),"X")   <- as written in C137  (pattern 3 of 9 in this row)
        values: C=138
    D:F  =IF(G$2="","",IF($C137="X","",INDEX($N$3:$CC$1003,$C137,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D137  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=9680.649415, E=, F=
    G  =IF(A137="","",IF(G$2="","", IF(D137="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B137,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D137)))   <- as written in G137  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9680.649415
    H:I  =IF(H$2="","", IF(E137="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B137,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E137))   <- as written in H137  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M137="","",IF(COUNTIF(Countries!$B$1:$H$271,M137)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M137)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L137  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=65.29984  fmt [$$]#,##0.00
    O  =N137*365*1.28   <- as written in O137  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=30508.08525
    P  entered values: P=0.53908787  fmt 0%
    Q  entered values: Q=0.0323  fmt 0.0%
    R  =IFERROR(O137/(P137*(1-Q137)),"")   <- as written in R137  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=58480.98116
    J:K  EMPTY (no value, no formula)
[138] M="Oman" | N="NA"
    A  =Countries!B137   <- as written in A138  (pattern 1 of 9 in this row)
        values: A=Panama
    B  =Countries!I137   <- as written in B138  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B137,$M$3:$M$1003,0),MATCH(Countries!$C137,$M$3:$M$1003,0)),MATCH(Countries!$D137,$M$3:$M$1003,0)),MATCH(Countries!$E137,$M$3:$M$1003,0)),MATCH(Countries!$F137,$M$3:$M$1003,0)),MATCH(Countries!$G137,$M$3:$M$1003,0)),MATCH(Countries!$H137,$M$3:$M$1003,0)),"X")   <- as written in C138  (pattern 3 of 9 in this row)
        values: C=139
    D:F  =IF(G$2="","",IF($C138="X","",INDEX($N$3:$CC$1003,$C138,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D138  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=19216.97015, E=, F=
    G  =IF(A138="","",IF(G$2="","", IF(D138="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B138,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D138)))   <- as written in G138  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=19216.97015
    H:I  =IF(H$2="","", IF(E138="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B138,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E138))   <- as written in H138  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M138="","",IF(COUNTIF(Countries!$B$1:$H$271,M138)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M138)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L138  (pattern 7 of 9 in this row)
        values: L=
    O  =N138*365*1.28   <- as written in O138  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.38672493  fmt 0%
    Q  entered values: Q=0.01531  fmt 0.0%
    R  =IFERROR(O138/(P138*(1-Q138)),"")   <- as written in R138  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[139] M="Pakistan"
    A  =Countries!B138   <- as written in A139  (pattern 1 of 9 in this row)
        values: A=Papua New Guinea
    B  =Countries!I138   <- as written in B139  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B138,$M$3:$M$1003,0),MATCH(Countries!$C138,$M$3:$M$1003,0)),MATCH(Countries!$D138,$M$3:$M$1003,0)),MATCH(Countries!$E138,$M$3:$M$1003,0)),MATCH(Countries!$F138,$M$3:$M$1003,0)),MATCH(Countries!$G138,$M$3:$M$1003,0)),MATCH(Countries!$H138,$M$3:$M$1003,0)),"X")   <- as written in C139  (pattern 3 of 9 in this row)
        values: C=140
    D:F  =IF(G$2="","",IF($C139="X","",INDEX($N$3:$CC$1003,$C139,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D139  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2128.231083, E=, F=
    G  =IF(A139="","",IF(G$2="","", IF(D139="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B139,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D139)))   <- as written in G139  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2128.231083
    H:I  =IF(H$2="","", IF(E139="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B139,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E139))   <- as written in H139  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M139="","",IF(COUNTIF(Countries!$B$1:$H$271,M139)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M139)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L139  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.0731707  fmt [$$]#,##0.00
    O  =N139*365*1.28   <- as written in O139  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1902.985351
    P  entered values: P=0.7016725  fmt 0%
    Q  entered values: Q=0.05595  fmt 0.0%
    R  =IFERROR(O139/(P139*(1-Q139)),"")   <- as written in R139  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2872.803972
    J:K  EMPTY (no value, no formula)
[140] M="Palestine"
    A  =Countries!B139   <- as written in A140  (pattern 1 of 9 in this row)
        values: A=Paraguay
    B  =Countries!I139   <- as written in B140  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B139,$M$3:$M$1003,0),MATCH(Countries!$C139,$M$3:$M$1003,0)),MATCH(Countries!$D139,$M$3:$M$1003,0)),MATCH(Countries!$E139,$M$3:$M$1003,0)),MATCH(Countries!$F139,$M$3:$M$1003,0)),MATCH(Countries!$G139,$M$3:$M$1003,0)),MATCH(Countries!$H139,$M$3:$M$1003,0)),"X")   <- as written in C140  (pattern 3 of 9 in this row)
        values: C=141
    D:F  =IF(G$2="","",IF($C140="X","",INDEX($N$3:$CC$1003,$C140,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D140  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=11684.31701, E=, F=
    G  =IF(A140="","",IF(G$2="","", IF(D140="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B140,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D140)))   <- as written in G140  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11684.31701
    H:I  =IF(H$2="","", IF(E140="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B140,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E140))   <- as written in H140  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M140="","",IF(COUNTIF(Countries!$B$1:$H$271,M140)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M140)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L140  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=11.421007  fmt [$$]#,##0.00
    O  =N140*365*1.28   <- as written in O140  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5335.89447
    P  entered values: P=0.7292826  fmt 0%
    Q  entered values: Q=0.2442  fmt 0.0%
    R  =IFERROR(O140/(P140*(1-Q140)),"")   <- as written in R140  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=9680.649415
    J:K  EMPTY (no value, no formula)
[141] M="Panama"
    A  =Countries!B140   <- as written in A141  (pattern 1 of 9 in this row)
        values: A=Peru
    B  =Countries!I140   <- as written in B141  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B140,$M$3:$M$1003,0),MATCH(Countries!$C140,$M$3:$M$1003,0)),MATCH(Countries!$D140,$M$3:$M$1003,0)),MATCH(Countries!$E140,$M$3:$M$1003,0)),MATCH(Countries!$F140,$M$3:$M$1003,0)),MATCH(Countries!$G140,$M$3:$M$1003,0)),MATCH(Countries!$H140,$M$3:$M$1003,0)),"X")   <- as written in C141  (pattern 3 of 9 in this row)
        values: C=142
    D:F  =IF(G$2="","",IF($C141="X","",INDEX($N$3:$CC$1003,$C141,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D141  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=9124.968156, E=, F=
    G  =IF(A141="","",IF(G$2="","", IF(D141="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B141,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D141)))   <- as written in G141  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9124.968156
    H:I  =IF(H$2="","", IF(E141="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B141,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E141))   <- as written in H141  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M141="","",IF(COUNTIF(Countries!$B$1:$H$271,M141)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M141)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L141  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=19.735992  fmt [$$]#,##0.00
    O  =N141*365*1.28   <- as written in O141  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=9220.655462
    P  entered values: P=0.52268936  fmt 0%
    Q  entered values: Q=0.08202  fmt 0.0%
    R  =IFERROR(O141/(P141*(1-Q141)),"")   <- as written in R141  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=19216.97015
    J:K  EMPTY (no value, no formula)
[142] M="Papua New Guinea"
    A  =Countries!B141   <- as written in A142  (pattern 1 of 9 in this row)
        values: A=Philippines
    B  =Countries!I141   <- as written in B142  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B141,$M$3:$M$1003,0),MATCH(Countries!$C141,$M$3:$M$1003,0)),MATCH(Countries!$D141,$M$3:$M$1003,0)),MATCH(Countries!$E141,$M$3:$M$1003,0)),MATCH(Countries!$F141,$M$3:$M$1003,0)),MATCH(Countries!$G141,$M$3:$M$1003,0)),MATCH(Countries!$H141,$M$3:$M$1003,0)),"X")   <- as written in C142  (pattern 3 of 9 in this row)
        values: C=143
    D:F  =IF(G$2="","",IF($C142="X","",INDEX($N$3:$CC$1003,$C142,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D142  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4649.872403, E=, F=
    G  =IF(A142="","",IF(G$2="","", IF(D142="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B142,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D142)))   <- as written in G142  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4649.872403
    H:I  =IF(H$2="","", IF(E142="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B142,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E142))   <- as written in H142  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M142="","",IF(COUNTIF(Countries!$B$1:$H$271,M142)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M142)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L142  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.6180224  fmt [$$]#,##0.00
    O  =N142*365*1.28   <- as written in O142  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1223.140065
    P  entered values: P=0.5911495  fmt 0%
    Q  entered values: Q=0.02779  fmt 0.0%
    R  =IFERROR(O142/(P142*(1-Q142)),"")   <- as written in R142  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2128.231083
    J:K  EMPTY (no value, no formula)
[143] M="Paraguay"
    A  =Countries!B142   <- as written in A143  (pattern 1 of 9 in this row)
        values: A=Poland
    B  =Countries!I142   <- as written in B143  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B142,$M$3:$M$1003,0),MATCH(Countries!$C142,$M$3:$M$1003,0)),MATCH(Countries!$D142,$M$3:$M$1003,0)),MATCH(Countries!$E142,$M$3:$M$1003,0)),MATCH(Countries!$F142,$M$3:$M$1003,0)),MATCH(Countries!$G142,$M$3:$M$1003,0)),MATCH(Countries!$H142,$M$3:$M$1003,0)),"X")   <- as written in C143  (pattern 3 of 9 in this row)
        values: C=144
    D:F  =IF(G$2="","",IF($C143="X","",INDEX($N$3:$CC$1003,$C143,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D143  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=30746.52347, E=, F=
    G  =IF(A143="","",IF(G$2="","", IF(D143="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B143,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D143)))   <- as written in G143  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=30746.52347
    H:I  =IF(H$2="","", IF(E143="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B143,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E143))   <- as written in H143  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M143="","",IF(COUNTIF(Countries!$B$1:$H$271,M143)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M143)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L143  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.639644  fmt [$$]#,##0.00
    O  =N143*365*1.28   <- as written in O143  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5905.241677
    P  entered values: P=0.5419828  fmt 0%
    Q  entered values: Q=0.0675  fmt 0.0%
    R  =IFERROR(O143/(P143*(1-Q143)),"")   <- as written in R143  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=11684.31701
    J:K  EMPTY (no value, no formula)
[144] M="Peru"
    A  =Countries!B143   <- as written in A144  (pattern 1 of 9 in this row)
        values: A=Portugal
    B  =Countries!I143   <- as written in B144  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B143,$M$3:$M$1003,0),MATCH(Countries!$C143,$M$3:$M$1003,0)),MATCH(Countries!$D143,$M$3:$M$1003,0)),MATCH(Countries!$E143,$M$3:$M$1003,0)),MATCH(Countries!$F143,$M$3:$M$1003,0)),MATCH(Countries!$G143,$M$3:$M$1003,0)),MATCH(Countries!$H143,$M$3:$M$1003,0)),"X")   <- as written in C144  (pattern 3 of 9 in this row)
        values: C=145
    D:F  =IF(G$2="","",IF($C144="X","",INDEX($N$3:$CC$1003,$C144,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D144  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=24760.88796, E=, F=
    G  =IF(A144="","",IF(G$2="","", IF(D144="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B144,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D144)))   <- as written in G144  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24760.88796
    H:I  =IF(H$2="","", IF(E144="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B144,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E144))   <- as written in H144  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M144="","",IF(COUNTIF(Countries!$B$1:$H$271,M144)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M144)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L144  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=9.394887  fmt [$$]#,##0.00
    O  =N144*365*1.28   <- as written in O144  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4389.291206
    P  entered values: P=0.5002807  fmt 0%
    Q  entered values: Q=0.0385  fmt 0.0%
    R  =IFERROR(O144/(P144*(1-Q144)),"")   <- as written in R144  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=9124.968156
    J:K  EMPTY (no value, no formula)
[145] M="Philippines"
    A  =Countries!B144   <- as written in A145  (pattern 1 of 9 in this row)
        values: A=Puerto Rico
    B  =Countries!I144   <- as written in B145  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B144,$M$3:$M$1003,0),MATCH(Countries!$C144,$M$3:$M$1003,0)),MATCH(Countries!$D144,$M$3:$M$1003,0)),MATCH(Countries!$E144,$M$3:$M$1003,0)),MATCH(Countries!$F144,$M$3:$M$1003,0)),MATCH(Countries!$G144,$M$3:$M$1003,0)),MATCH(Countries!$H144,$M$3:$M$1003,0)),"X")   <- as written in C145  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C145="X","",INDEX($N$3:$CC$1003,$C145,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D145  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A145="","",IF(G$2="","", IF(D145="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B145,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D145)))   <- as written in G145  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E145="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B145,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E145))   <- as written in H145  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M145="","",IF(COUNTIF(Countries!$B$1:$H$271,M145)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M145)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L145  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.9763155  fmt [$$]#,##0.00
    O  =N145*365*1.28   <- as written in O145  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2324.934602
    P  entered values: P=0.51216354  fmt 0%
    Q  entered values: Q=0.02375  fmt 0.0%
    R  =IFERROR(O145/(P145*(1-Q145)),"")   <- as written in R145  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4649.872403
    J:K  EMPTY (no value, no formula)
[146] M="Poland"
    A  =Countries!B145   <- as written in A146  (pattern 1 of 9 in this row)
        values: A=Qatar
    B  =Countries!I145   <- as written in B146  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B145,$M$3:$M$1003,0),MATCH(Countries!$C145,$M$3:$M$1003,0)),MATCH(Countries!$D145,$M$3:$M$1003,0)),MATCH(Countries!$E145,$M$3:$M$1003,0)),MATCH(Countries!$F145,$M$3:$M$1003,0)),MATCH(Countries!$G145,$M$3:$M$1003,0)),MATCH(Countries!$H145,$M$3:$M$1003,0)),"X")   <- as written in C146  (pattern 3 of 9 in this row)
        values: C=146
    D:F  =IF(G$2="","",IF($C146="X","",INDEX($N$3:$CC$1003,$C146,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D146  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A146="","",IF(G$2="","", IF(D146="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B146,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D146)))   <- as written in G146  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24646.4047
    H:I  =IF(H$2="","", IF(E146="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B146,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E146))   <- as written in H146  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M146="","",IF(COUNTIF(Countries!$B$1:$H$271,M146)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M146)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L146  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=33.879444  fmt [$$]#,##0.00
    O  =N146*365*1.28   <- as written in O146  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=15828.47624
    P  entered values: P=0.53012604  fmt 0%
    Q  entered values: Q=0.0289  fmt 0.0%
    R  =IFERROR(O146/(P146*(1-Q146)),"")   <- as written in R146  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=30746.52347
    J:K  EMPTY (no value, no formula)
[147] M="Portugal"
    A  =Countries!B146   <- as written in A147  (pattern 1 of 9 in this row)
        values: A=Romania
    B  =Countries!I146   <- as written in B147  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B146,$M$3:$M$1003,0),MATCH(Countries!$C146,$M$3:$M$1003,0)),MATCH(Countries!$D146,$M$3:$M$1003,0)),MATCH(Countries!$E146,$M$3:$M$1003,0)),MATCH(Countries!$F146,$M$3:$M$1003,0)),MATCH(Countries!$G146,$M$3:$M$1003,0)),MATCH(Countries!$H146,$M$3:$M$1003,0)),"X")   <- as written in C147  (pattern 3 of 9 in this row)
        values: C=147
    D:F  =IF(G$2="","",IF($C147="X","",INDEX($N$3:$CC$1003,$C147,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D147  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=20746.55561, E=, F=
    G  =IF(A147="","",IF(G$2="","", IF(D147="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B147,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D147)))   <- as written in G147  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=20746.55561
    H:I  =IF(H$2="","", IF(E147="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B147,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E147))   <- as written in H147  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M147="","",IF(COUNTIF(Countries!$B$1:$H$271,M147)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M147)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L147  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=29.239334  fmt [$$]#,##0.00
    O  =N147*365*1.28   <- as written in O147  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=13660.61684
    P  entered values: P=0.58697884  fmt 0%
    Q  entered values: Q=0.0601  fmt 0.0%
    R  =IFERROR(O147/(P147*(1-Q147)),"")   <- as written in R147  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=24760.88796
    J:K  EMPTY (no value, no formula)
[148] M="Qatar" | N="NA"
    A  =Countries!B147   <- as written in A148  (pattern 1 of 9 in this row)
        values: A=Russia
    B  =Countries!I147   <- as written in B148  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B147,$M$3:$M$1003,0),MATCH(Countries!$C147,$M$3:$M$1003,0)),MATCH(Countries!$D147,$M$3:$M$1003,0)),MATCH(Countries!$E147,$M$3:$M$1003,0)),MATCH(Countries!$F147,$M$3:$M$1003,0)),MATCH(Countries!$G147,$M$3:$M$1003,0)),MATCH(Countries!$H147,$M$3:$M$1003,0)),"X")   <- as written in C148  (pattern 3 of 9 in this row)
        values: C=148
    D:F  =IF(G$2="","",IF($C148="X","",INDEX($N$3:$CC$1003,$C148,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D148  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=16338.70579, E=, F=
    G  =IF(A148="","",IF(G$2="","", IF(D148="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B148,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D148)))   <- as written in G148  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=16338.70579
    H:I  =IF(H$2="","", IF(E148="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B148,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E148))   <- as written in H148  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M148="","",IF(COUNTIF(Countries!$B$1:$H$271,M148)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M148)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L148  (pattern 7 of 9 in this row)
        values: L=
    O  =N148*365*1.28   <- as written in O148  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.20095161  fmt 0%
    Q  entered values: Q=0.0013  fmt 0.0%
    R  =IFERROR(O148/(P148*(1-Q148)),"")   <- as written in R148  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[149] M="Romania"
    A  =Countries!B148   <- as written in A149  (pattern 1 of 9 in this row)
        values: A=Rwanda
    B  =Countries!I148   <- as written in B149  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B148,$M$3:$M$1003,0),MATCH(Countries!$C148,$M$3:$M$1003,0)),MATCH(Countries!$D148,$M$3:$M$1003,0)),MATCH(Countries!$E148,$M$3:$M$1003,0)),MATCH(Countries!$F148,$M$3:$M$1003,0)),MATCH(Countries!$G148,$M$3:$M$1003,0)),MATCH(Countries!$H148,$M$3:$M$1003,0)),"X")   <- as written in C149  (pattern 3 of 9 in this row)
        values: C=149
    D:F  =IF(G$2="","",IF($C149="X","",INDEX($N$3:$CC$1003,$C149,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D149  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1604.791787, E=, F=
    G  =IF(A149="","",IF(G$2="","", IF(D149="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B149,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D149)))   <- as written in G149  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1604.791787
    H:I  =IF(H$2="","", IF(E149="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B149,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E149))   <- as written in H149  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M149="","",IF(COUNTIF(Countries!$B$1:$H$271,M149)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M149)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L149  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=23.197407  fmt [$$]#,##0.00
    O  =N149*365*1.28   <- as written in O149  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=10837.82855
    P  entered values: P=0.55343967  fmt 0%
    Q  entered values: Q=0.0561  fmt 0.0%
    R  =IFERROR(O149/(P149*(1-Q149)),"")   <- as written in R149  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=20746.55561
    J:K  EMPTY (no value, no formula)
[150] M="Russia"
    A  =Countries!B149   <- as written in A150  (pattern 1 of 9 in this row)
        values: A=Saint Kitts and Nevis
    B  =Countries!I149   <- as written in B150  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B149,$M$3:$M$1003,0),MATCH(Countries!$C149,$M$3:$M$1003,0)),MATCH(Countries!$D149,$M$3:$M$1003,0)),MATCH(Countries!$E149,$M$3:$M$1003,0)),MATCH(Countries!$F149,$M$3:$M$1003,0)),MATCH(Countries!$G149,$M$3:$M$1003,0)),MATCH(Countries!$H149,$M$3:$M$1003,0)),"X")   <- as written in C150  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C150="X","",INDEX($N$3:$CC$1003,$C150,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D150  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A150="","",IF(G$2="","", IF(D150="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B150,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D150)))   <- as written in G150  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E150="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B150,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E150))   <- as written in H150  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M150="","",IF(COUNTIF(Countries!$B$1:$H$271,M150)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M150)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L150  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=17.40708  fmt [$$]#,##0.00
    O  =N150*365*1.28   <- as written in O150  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=8132.587776
    P  entered values: P=0.51777206  fmt 0%
    Q  entered values: Q=0.03867  fmt 0.0%
    R  =IFERROR(O150/(P150*(1-Q150)),"")   <- as written in R150  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=16338.70579
    J:K  EMPTY (no value, no formula)
[151] M="Rwanda"
    A  =Countries!B150   <- as written in A151  (pattern 1 of 9 in this row)
        values: A=Saint Lucia
    B  =Countries!I150   <- as written in B151  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B150,$M$3:$M$1003,0),MATCH(Countries!$C150,$M$3:$M$1003,0)),MATCH(Countries!$D150,$M$3:$M$1003,0)),MATCH(Countries!$E150,$M$3:$M$1003,0)),MATCH(Countries!$F150,$M$3:$M$1003,0)),MATCH(Countries!$G150,$M$3:$M$1003,0)),MATCH(Countries!$H150,$M$3:$M$1003,0)),"X")   <- as written in C151  (pattern 3 of 9 in this row)
        values: C=150
    D:F  =IF(G$2="","",IF($C151="X","",INDEX($N$3:$CC$1003,$C151,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D151  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=19366.08984, E=, F=
    G  =IF(A151="","",IF(G$2="","", IF(D151="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B151,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D151)))   <- as written in G151  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=19366.08984
    H:I  =IF(H$2="","", IF(E151="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B151,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E151))   <- as written in H151  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M151="","",IF(COUNTIF(Countries!$B$1:$H$271,M151)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M151)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L151  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.0738049  fmt [$$]#,##0.00
    O  =N151*365*1.28   <- as written in O151  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=968.8816493
    P  entered values: P=0.7109549  fmt 0%
    Q  entered values: Q=0.1508  fmt 0.0%
    R  =IFERROR(O151/(P151*(1-Q151)),"")   <- as written in R151  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1604.791787
    J:K  EMPTY (no value, no formula)
[152] M="Saint Lucia"
    A  =Countries!B151   <- as written in A152  (pattern 1 of 9 in this row)
        values: A=Saint Vincent and the Grenadines
    B  =Countries!I151   <- as written in B152  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B151,$M$3:$M$1003,0),MATCH(Countries!$C151,$M$3:$M$1003,0)),MATCH(Countries!$D151,$M$3:$M$1003,0)),MATCH(Countries!$E151,$M$3:$M$1003,0)),MATCH(Countries!$F151,$M$3:$M$1003,0)),MATCH(Countries!$G151,$M$3:$M$1003,0)),MATCH(Countries!$H151,$M$3:$M$1003,0)),"X")   <- as written in C152  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C152="X","",INDEX($N$3:$CC$1003,$C152,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D152  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A152="","",IF(G$2="","", IF(D152="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B152,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D152)))   <- as written in G152  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=12713.17965
    H:I  =IF(H$2="","", IF(E152="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B152,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E152))   <- as written in H152  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M152="","",IF(COUNTIF(Countries!$B$1:$H$271,M152)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M152)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L152  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=13.024724  fmt [$$]#,##0.00
    O  =N152*365*1.28   <- as written in O152  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6085.151053
    P  entered values: P=0.3730462  fmt 0%
    Q  entered values: Q=0.1577  fmt 0.0%
    R  =IFERROR(O152/(P152*(1-Q152)),"")   <- as written in R152  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=19366.08984
    J:K  EMPTY (no value, no formula)
[153] M="Samoa"
    A  =Countries!B152   <- as written in A153  (pattern 1 of 9 in this row)
        values: A=Samoa
    B  =Countries!I152   <- as written in B153  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B152,$M$3:$M$1003,0),MATCH(Countries!$C152,$M$3:$M$1003,0)),MATCH(Countries!$D152,$M$3:$M$1003,0)),MATCH(Countries!$E152,$M$3:$M$1003,0)),MATCH(Countries!$F152,$M$3:$M$1003,0)),MATCH(Countries!$G152,$M$3:$M$1003,0)),MATCH(Countries!$H152,$M$3:$M$1003,0)),"X")   <- as written in C153  (pattern 3 of 9 in this row)
        values: C=151
    D:F  =IF(G$2="","",IF($C153="X","",INDEX($N$3:$CC$1003,$C153,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D153  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=4920.842352, E=, F=
    G  =IF(A153="","",IF(G$2="","", IF(D153="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B153,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D153)))   <- as written in G153  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4920.842352
    H:I  =IF(H$2="","", IF(E153="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B153,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E153))   <- as written in H153  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M153="","",IF(COUNTIF(Countries!$B$1:$H$271,M153)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M153)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L153  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=7.5771036  fmt [$$]#,##0.00
    O  =N153*365*1.28   <- as written in O153  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3540.022802
    P  entered values: P=0.79964615  fmt 0%
    Q  entered values: Q=0.10036  fmt 0.0%
    R  =IFERROR(O153/(P153*(1-Q153)),"")   <- as written in R153  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=4920.842352
    J:K  EMPTY (no value, no formula)
[154] M="Sao Tome and Principe"
    A  =Countries!B153   <- as written in A154  (pattern 1 of 9 in this row)
        values: A=San Marino
    B  =Countries!I153   <- as written in B154  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B153,$M$3:$M$1003,0),MATCH(Countries!$C153,$M$3:$M$1003,0)),MATCH(Countries!$D153,$M$3:$M$1003,0)),MATCH(Countries!$E153,$M$3:$M$1003,0)),MATCH(Countries!$F153,$M$3:$M$1003,0)),MATCH(Countries!$G153,$M$3:$M$1003,0)),MATCH(Countries!$H153,$M$3:$M$1003,0)),"X")   <- as written in C154  (pattern 3 of 9 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C154="X","",INDEX($N$3:$CC$1003,$C154,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D154  (pattern 4 of 9 in this row)
        values: D=, E=, F=
    G  =IF(A154="","",IF(G$2="","", IF(D154="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B154,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D154)))   <- as written in G154  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=33330.00328
    H:I  =IF(H$2="","", IF(E154="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B154,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E154))   <- as written in H154  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M154="","",IF(COUNTIF(Countries!$B$1:$H$271,M154)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M154)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L154  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.998577  fmt [$$]#,##0.00
    O  =N154*365*1.28   <- as written in O154  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1868.135174
    P  entered values: P=0.7285652  fmt 0%
    Q  entered values: Q=0.14354  fmt 0.0%
    R  =IFERROR(O154/(P154*(1-Q154)),"")   <- as written in R154  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2993.868976
    J:K  EMPTY (no value, no formula)
[155] M="Saudi Arabia" | N="NA"
    A  =Countries!B154   <- as written in A155  (pattern 1 of 9 in this row)
        values: A=Sao Tome and Principe
    B  =Countries!I154   <- as written in B155  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B154,$M$3:$M$1003,0),MATCH(Countries!$C154,$M$3:$M$1003,0)),MATCH(Countries!$D154,$M$3:$M$1003,0)),MATCH(Countries!$E154,$M$3:$M$1003,0)),MATCH(Countries!$F154,$M$3:$M$1003,0)),MATCH(Countries!$G154,$M$3:$M$1003,0)),MATCH(Countries!$H154,$M$3:$M$1003,0)),"X")   <- as written in C155  (pattern 3 of 9 in this row)
        values: C=152
    D:F  =IF(G$2="","",IF($C155="X","",INDEX($N$3:$CC$1003,$C155,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D155  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2993.868976, E=, F=
    G  =IF(A155="","",IF(G$2="","", IF(D155="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B155,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D155)))   <- as written in G155  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2993.868976
    H:I  =IF(H$2="","", IF(E155="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B155,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E155))   <- as written in H155  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M155="","",IF(COUNTIF(Countries!$B$1:$H$271,M155)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M155)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L155  (pattern 7 of 9 in this row)
        values: L=
    O  =N155*365*1.28   <- as written in O155  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.36829594  fmt 0%
    Q  entered values: Q=0.0559  fmt 0.0%
    R  =IFERROR(O155/(P155*(1-Q155)),"")   <- as written in R155  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[156] M="Senegal"
    A  =Countries!B155   <- as written in A156  (pattern 1 of 9 in this row)
        values: A=Saudi Arabia
    B  =Countries!I155   <- as written in B156  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B155,$M$3:$M$1003,0),MATCH(Countries!$C155,$M$3:$M$1003,0)),MATCH(Countries!$D155,$M$3:$M$1003,0)),MATCH(Countries!$E155,$M$3:$M$1003,0)),MATCH(Countries!$F155,$M$3:$M$1003,0)),MATCH(Countries!$G155,$M$3:$M$1003,0)),MATCH(Countries!$H155,$M$3:$M$1003,0)),"X")   <- as written in C156  (pattern 3 of 9 in this row)
        values: C=153
    D:F  =IF(G$2="","",IF($C156="X","",INDEX($N$3:$CC$1003,$C156,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D156  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A156="","",IF(G$2="","", IF(D156="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B156,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D156)))   <- as written in G156  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=24646.4047
    H:I  =IF(H$2="","", IF(E156="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B156,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E156))   <- as written in H156  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M156="","",IF(COUNTIF(Countries!$B$1:$H$271,M156)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M156)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L156  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.4646606  fmt [$$]#,##0.00
    O  =N156*365*1.28   <- as written in O156  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2085.889432
    P  entered values: P=0.730702  fmt 0%
    Q  entered values: Q=0.03012  fmt 0.0%
    R  =IFERROR(O156/(P156*(1-Q156)),"")   <- as written in R156  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2943.28952
    J:K  EMPTY (no value, no formula)
[157] M="Serbia"
    A  =Countries!B156   <- as written in A157  (pattern 1 of 9 in this row)
        values: A=Senegal
    B  =Countries!I156   <- as written in B157  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B156,$M$3:$M$1003,0),MATCH(Countries!$C156,$M$3:$M$1003,0)),MATCH(Countries!$D156,$M$3:$M$1003,0)),MATCH(Countries!$E156,$M$3:$M$1003,0)),MATCH(Countries!$F156,$M$3:$M$1003,0)),MATCH(Countries!$G156,$M$3:$M$1003,0)),MATCH(Countries!$H156,$M$3:$M$1003,0)),"X")   <- as written in C157  (pattern 3 of 9 in this row)
        values: C=154
    D:F  =IF(G$2="","",IF($C157="X","",INDEX($N$3:$CC$1003,$C157,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D157  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2943.28952, E=, F=
    G  =IF(A157="","",IF(G$2="","", IF(D157="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B157,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D157)))   <- as written in G157  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2943.28952
    H:I  =IF(H$2="","", IF(E157="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B157,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E157))   <- as written in H157  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M157="","",IF(COUNTIF(Countries!$B$1:$H$271,M157)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M157)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L157  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=16.992344  fmt [$$]#,##0.00
    O  =N157*365*1.28   <- as written in O157  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=7938.823117
    P  entered values: P=0.57926895  fmt 0%
    Q  entered values: Q=0.08684  fmt 0.0%
    R  =IFERROR(O157/(P157*(1-Q157)),"")   <- as written in R157  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=15008.2134
    J:K  EMPTY (no value, no formula)
[158] M="Seychelles"
    A  =Countries!B157   <- as written in A158  (pattern 1 of 9 in this row)
        values: A=Serbia
    B  =Countries!I157   <- as written in B158  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B157,$M$3:$M$1003,0),MATCH(Countries!$C157,$M$3:$M$1003,0)),MATCH(Countries!$D157,$M$3:$M$1003,0)),MATCH(Countries!$E157,$M$3:$M$1003,0)),MATCH(Countries!$F157,$M$3:$M$1003,0)),MATCH(Countries!$G157,$M$3:$M$1003,0)),MATCH(Countries!$H157,$M$3:$M$1003,0)),"X")   <- as written in C158  (pattern 3 of 9 in this row)
        values: C=155
    D:F  =IF(G$2="","",IF($C158="X","",INDEX($N$3:$CC$1003,$C158,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D158  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=15008.2134, E=, F=
    G  =IF(A158="","",IF(G$2="","", IF(D158="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B158,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D158)))   <- as written in G158  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=15008.2134
    H:I  =IF(H$2="","", IF(E158="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B158,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E158))   <- as written in H158  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M158="","",IF(COUNTIF(Countries!$B$1:$H$271,M158)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M158)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L158  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=19.497965  fmt [$$]#,##0.00
    O  =N158*365*1.28   <- as written in O158  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=9109.449248
    P  entered values: P=0.39803333  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O158/(P158*(1-Q158)),"")   <- as written in R158  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[159] M="Sierra Leone"
    A  =Countries!B158   <- as written in A159  (pattern 1 of 9 in this row)
        values: A=Seychelles
    B  =Countries!I158   <- as written in B159  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B158,$M$3:$M$1003,0),MATCH(Countries!$C158,$M$3:$M$1003,0)),MATCH(Countries!$D158,$M$3:$M$1003,0)),MATCH(Countries!$E158,$M$3:$M$1003,0)),MATCH(Countries!$F158,$M$3:$M$1003,0)),MATCH(Countries!$G158,$M$3:$M$1003,0)),MATCH(Countries!$H158,$M$3:$M$1003,0)),"X")   <- as written in C159  (pattern 3 of 9 in this row)
        values: C=156
    D:F  =IF(G$2="","",IF($C159="X","",INDEX($N$3:$CC$1003,$C159,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D159  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A159="","",IF(G$2="","", IF(D159="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B159,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D159)))   <- as written in G159  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2791.469713
    H:I  =IF(H$2="","", IF(E159="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B159,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E159))   <- as written in H159  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M159="","",IF(COUNTIF(Countries!$B$1:$H$271,M159)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M159)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L159  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.9593496  fmt [$$]#,##0.00
    O  =N159*365*1.28   <- as written in O159  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1382.608133
    P  entered values: P=0.7163949  fmt 0%
    Q  entered values: Q=0.03269  fmt 0.0%
    R  =IFERROR(O159/(P159*(1-Q159)),"")   <- as written in R159  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1995.17477
    J:K  EMPTY (no value, no formula)
[160] M="Singapore" | N="NA"
    A  =Countries!B159   <- as written in A160  (pattern 1 of 9 in this row)
        values: A=Sierra Leone
    B  =Countries!I159   <- as written in B160  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B159,$M$3:$M$1003,0),MATCH(Countries!$C159,$M$3:$M$1003,0)),MATCH(Countries!$D159,$M$3:$M$1003,0)),MATCH(Countries!$E159,$M$3:$M$1003,0)),MATCH(Countries!$F159,$M$3:$M$1003,0)),MATCH(Countries!$G159,$M$3:$M$1003,0)),MATCH(Countries!$H159,$M$3:$M$1003,0)),"X")   <- as written in C160  (pattern 3 of 9 in this row)
        values: C=157
    D:F  =IF(G$2="","",IF($C160="X","",INDEX($N$3:$CC$1003,$C160,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D160  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1995.17477, E=, F=
    G  =IF(A160="","",IF(G$2="","", IF(D160="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B160,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D160)))   <- as written in G160  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1995.17477
    H:I  =IF(H$2="","", IF(E160="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B160,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E160))   <- as written in H160  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M160="","",IF(COUNTIF(Countries!$B$1:$H$271,M160)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M160)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L160  (pattern 7 of 9 in this row)
        values: L=
    O  =N160*365*1.28   <- as written in O160  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.3309974  fmt 0%
    Q  entered values: Q=0.0359  fmt 0.0%
    R  =IFERROR(O160/(P160*(1-Q160)),"")   <- as written in R160  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[161] M="Slovakia"
    A  =Countries!B160   <- as written in A161  (pattern 1 of 9 in this row)
        values: A=Singapore
    B  =Countries!I160   <- as written in B161  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B160,$M$3:$M$1003,0),MATCH(Countries!$C160,$M$3:$M$1003,0)),MATCH(Countries!$D160,$M$3:$M$1003,0)),MATCH(Countries!$E160,$M$3:$M$1003,0)),MATCH(Countries!$F160,$M$3:$M$1003,0)),MATCH(Countries!$G160,$M$3:$M$1003,0)),MATCH(Countries!$H160,$M$3:$M$1003,0)),"X")   <- as written in C161  (pattern 3 of 9 in this row)
        values: C=158
    D:F  =IF(G$2="","",IF($C161="X","",INDEX($N$3:$CC$1003,$C161,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D161  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A161="","",IF(G$2="","", IF(D161="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B161,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D161)))   <- as written in G161  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=9788.635641
    H:I  =IF(H$2="","", IF(E161="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B161,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E161))   <- as written in H161  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M161="","",IF(COUNTIF(Countries!$B$1:$H$271,M161)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M161)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L161  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=23.478302  fmt [$$]#,##0.00
    O  =N161*365*1.28   <- as written in O161  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=10969.06269
    P  entered values: P=0.5140828  fmt 0%
    Q  entered values: Q=0.0614  fmt 0.0%
    R  =IFERROR(O161/(P161*(1-Q161)),"")   <- as written in R161  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=22732.95516
    J:K  EMPTY (no value, no formula)
[162] M="Slovenia"
    A  =Countries!B161   <- as written in A162  (pattern 1 of 9 in this row)
        values: A=Slovakia
    B  =Countries!I161   <- as written in B162  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B161,$M$3:$M$1003,0),MATCH(Countries!$C161,$M$3:$M$1003,0)),MATCH(Countries!$D161,$M$3:$M$1003,0)),MATCH(Countries!$E161,$M$3:$M$1003,0)),MATCH(Countries!$F161,$M$3:$M$1003,0)),MATCH(Countries!$G161,$M$3:$M$1003,0)),MATCH(Countries!$H161,$M$3:$M$1003,0)),"X")   <- as written in C162  (pattern 3 of 9 in this row)
        values: C=159
    D:F  =IF(G$2="","",IF($C162="X","",INDEX($N$3:$CC$1003,$C162,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D162  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=22732.95516, E=, F=
    G  =IF(A162="","",IF(G$2="","", IF(D162="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B162,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D162)))   <- as written in G162  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=22732.95516
    H:I  =IF(H$2="","", IF(E162="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B162,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E162))   <- as written in H162  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M162="","",IF(COUNTIF(Countries!$B$1:$H$271,M162)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M162)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L162  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=43.440727  fmt [$$]#,##0.00
    O  =N162*365*1.28   <- as written in O162  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=20295.50765
    P  entered values: P=0.56854797  fmt 0%
    Q  entered values: Q=0.0401  fmt 0.0%
    R  =IFERROR(O162/(P162*(1-Q162)),"")   <- as written in R162  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=37188.3418
    J:K  EMPTY (no value, no formula)
[163] M="Solomon Islands"
    A  =Countries!B162   <- as written in A163  (pattern 1 of 9 in this row)
        values: A=Slovenia
    B  =Countries!I162   <- as written in B163  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B162,$M$3:$M$1003,0),MATCH(Countries!$C162,$M$3:$M$1003,0)),MATCH(Countries!$D162,$M$3:$M$1003,0)),MATCH(Countries!$E162,$M$3:$M$1003,0)),MATCH(Countries!$F162,$M$3:$M$1003,0)),MATCH(Countries!$G162,$M$3:$M$1003,0)),MATCH(Countries!$H162,$M$3:$M$1003,0)),"X")   <- as written in C163  (pattern 3 of 9 in this row)
        values: C=160
    D:F  =IF(G$2="","",IF($C163="X","",INDEX($N$3:$CC$1003,$C163,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D163  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=37188.3418, E=, F=
    G  =IF(A163="","",IF(G$2="","", IF(D163="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B163,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D163)))   <- as written in G163  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=37188.3418
    H:I  =IF(H$2="","", IF(E163="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B163,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E163))   <- as written in H163  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M163="","",IF(COUNTIF(Countries!$B$1:$H$271,M163)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M163)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L163  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.103404  fmt [$$]#,##0.00
    O  =N163*365*1.28   <- as written in O163  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1449.910349
    P  entered values: P=0.6946184  fmt 0%
    Q  entered values: Q=0.01609  fmt 0.0%
    R  =IFERROR(O163/(P163*(1-Q163)),"")   <- as written in R163  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2121.482686
    J:K  EMPTY (no value, no formula)
[164] M="Somalia" | N="NA"
    A  =Countries!B163   <- as written in A164  (pattern 1 of 9 in this row)
        values: A=Solomon Islands
    B  =Countries!I163   <- as written in B164  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B163,$M$3:$M$1003,0),MATCH(Countries!$C163,$M$3:$M$1003,0)),MATCH(Countries!$D163,$M$3:$M$1003,0)),MATCH(Countries!$E163,$M$3:$M$1003,0)),MATCH(Countries!$F163,$M$3:$M$1003,0)),MATCH(Countries!$G163,$M$3:$M$1003,0)),MATCH(Countries!$H163,$M$3:$M$1003,0)),"X")   <- as written in C164  (pattern 3 of 9 in this row)
        values: C=161
    D:F  =IF(G$2="","",IF($C164="X","",INDEX($N$3:$CC$1003,$C164,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D164  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2121.482686, E=, F=
    G  =IF(A164="","",IF(G$2="","", IF(D164="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B164,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D164)))   <- as written in G164  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2121.482686
    H:I  =IF(H$2="","", IF(E164="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B164,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E164))   <- as written in H164  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M164="","",IF(COUNTIF(Countries!$B$1:$H$271,M164)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M164)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L164  (pattern 7 of 9 in this row)
        values: L=
    O  =N164*365*1.28   <- as written in O164  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=#VALUE!
    P  entered values: P=0.9701818  fmt 0%
    Q  entered values: Q=0.19291  fmt 0.0%
    R  =IFERROR(O164/(P164*(1-Q164)),"")   <- as written in R164  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[165] M="South Africa"
    A  =Countries!B164   <- as written in A165  (pattern 1 of 9 in this row)
        values: A=Somalia
    B  =Countries!I164   <- as written in B165  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B164,$M$3:$M$1003,0),MATCH(Countries!$C164,$M$3:$M$1003,0)),MATCH(Countries!$D164,$M$3:$M$1003,0)),MATCH(Countries!$E164,$M$3:$M$1003,0)),MATCH(Countries!$F164,$M$3:$M$1003,0)),MATCH(Countries!$G164,$M$3:$M$1003,0)),MATCH(Countries!$H164,$M$3:$M$1003,0)),"X")   <- as written in C165  (pattern 3 of 9 in this row)
        values: C=162
    D:F  =IF(G$2="","",IF($C165="X","",INDEX($N$3:$CC$1003,$C165,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D165  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A165="","",IF(G$2="","", IF(D165="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B165,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D165)))   <- as written in G165  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2791.469713
    H:I  =IF(H$2="","", IF(E165="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B165,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E165))   <- as written in H165  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M165="","",IF(COUNTIF(Countries!$B$1:$H$271,M165)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M165)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L165  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.7534223  fmt [$$]#,##0.00
    O  =N165*365*1.28   <- as written in O165  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2220.798899
    P  entered values: P=0.48354927  fmt 0%
    Q  entered values: Q=0.2884  fmt 0.0%
    R  =IFERROR(O165/(P165*(1-Q165)),"")   <- as written in R165  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=6454.053513
    J:K  EMPTY (no value, no formula)
[166] M="South Korea"
    A  =Countries!B165   <- as written in A166  (pattern 1 of 9 in this row)
        values: A=South Africa
    B  =Countries!I165   <- as written in B166  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B165,$M$3:$M$1003,0),MATCH(Countries!$C165,$M$3:$M$1003,0)),MATCH(Countries!$D165,$M$3:$M$1003,0)),MATCH(Countries!$E165,$M$3:$M$1003,0)),MATCH(Countries!$F165,$M$3:$M$1003,0)),MATCH(Countries!$G165,$M$3:$M$1003,0)),MATCH(Countries!$H165,$M$3:$M$1003,0)),"X")   <- as written in C166  (pattern 3 of 9 in this row)
        values: C=163
    D:F  =IF(G$2="","",IF($C166="X","",INDEX($N$3:$CC$1003,$C166,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D166  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=6454.053513, E=, F=
    G  =IF(A166="","",IF(G$2="","", IF(D166="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B166,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D166)))   <- as written in G166  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=6454.053513
    H:I  =IF(H$2="","", IF(E166="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B166,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E166))   <- as written in H166  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M166="","",IF(COUNTIF(Countries!$B$1:$H$271,M166)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M166)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L166  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=37.620308  fmt [$$]#,##0.00
    O  =N166*365*1.28   <- as written in O166  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=17576.2079
    P  entered values: P=0.41430878  fmt 0%
    Q  entered values: Q=0.0286  fmt 0.0%
    R  =IFERROR(O166/(P166*(1-Q166)),"")   <- as written in R166  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=43671.98628
    J:K  EMPTY (no value, no formula)
[167] M="South Sudan"
    A  =Countries!B166   <- as written in A167  (pattern 1 of 9 in this row)
        values: A=South Korea
    B  =Countries!I166   <- as written in B167  (pattern 2 of 9 in this row)
        values: B=East Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B166,$M$3:$M$1003,0),MATCH(Countries!$C166,$M$3:$M$1003,0)),MATCH(Countries!$D166,$M$3:$M$1003,0)),MATCH(Countries!$E166,$M$3:$M$1003,0)),MATCH(Countries!$F166,$M$3:$M$1003,0)),MATCH(Countries!$G166,$M$3:$M$1003,0)),MATCH(Countries!$H166,$M$3:$M$1003,0)),"X")   <- as written in C167  (pattern 3 of 9 in this row)
        values: C=164
    D:F  =IF(G$2="","",IF($C167="X","",INDEX($N$3:$CC$1003,$C167,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D167  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=43671.98628, E=, F=
    G  =IF(A167="","",IF(G$2="","", IF(D167="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B167,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D167)))   <- as written in G167  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=43671.98628
    H:I  =IF(H$2="","", IF(E167="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B167,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E167))   <- as written in H167  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M167="","",IF(COUNTIF(Countries!$B$1:$H$271,M167)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M167)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L167  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.5208117  fmt [$$]#,##0.00
    O  =N167*365*1.28   <- as written in O167  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=710.5232262
    P  entered values: P=0.74714775  fmt 0%
    Q  entered values: Q=0.12442  fmt 0.0%
    R  =IFERROR(O167/(P167*(1-Q167)),"")   <- as written in R167  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1086.115354
    J:K  EMPTY (no value, no formula)
[168] M="Spain"
    A  =Countries!B167   <- as written in A168  (pattern 1 of 9 in this row)
        values: A=South Sudan
    B  =Countries!I167   <- as written in B168  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B167,$M$3:$M$1003,0),MATCH(Countries!$C167,$M$3:$M$1003,0)),MATCH(Countries!$D167,$M$3:$M$1003,0)),MATCH(Countries!$E167,$M$3:$M$1003,0)),MATCH(Countries!$F167,$M$3:$M$1003,0)),MATCH(Countries!$G167,$M$3:$M$1003,0)),MATCH(Countries!$H167,$M$3:$M$1003,0)),"X")   <- as written in C168  (pattern 3 of 9 in this row)
        values: C=165
    D:F  =IF(G$2="","",IF($C168="X","",INDEX($N$3:$CC$1003,$C168,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D168  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1086.115354, E=, F=
    G  =IF(A168="","",IF(G$2="","", IF(D168="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B168,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D168)))   <- as written in G168  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1086.115354
    H:I  =IF(H$2="","", IF(E168="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B168,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E168))   <- as written in H168  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M168="","",IF(COUNTIF(Countries!$B$1:$H$271,M168)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M168)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L168  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=41.36567  fmt [$$]#,##0.00
    O  =N168*365*1.28   <- as written in O168  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=19326.04102
    P  entered values: P=0.51269157  fmt 0%
    Q  entered values: Q=0.1292  fmt 0.0%
    R  =IFERROR(O168/(P168*(1-Q168)),"")   <- as written in R168  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=43288.07767
    J:K  EMPTY (no value, no formula)
[169] M="Sri Lanka"
    A  =Countries!B168   <- as written in A169  (pattern 1 of 9 in this row)
        values: A=Spain
    B  =Countries!I168   <- as written in B169  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B168,$M$3:$M$1003,0),MATCH(Countries!$C168,$M$3:$M$1003,0)),MATCH(Countries!$D168,$M$3:$M$1003,0)),MATCH(Countries!$E168,$M$3:$M$1003,0)),MATCH(Countries!$F168,$M$3:$M$1003,0)),MATCH(Countries!$G168,$M$3:$M$1003,0)),MATCH(Countries!$H168,$M$3:$M$1003,0)),"X")   <- as written in C169  (pattern 3 of 9 in this row)
        values: C=166
    D:F  =IF(G$2="","",IF($C169="X","",INDEX($N$3:$CC$1003,$C169,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D169  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=43288.07767, E=, F=
    G  =IF(A169="","",IF(G$2="","", IF(D169="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B169,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D169)))   <- as written in G169  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=43288.07767
    H:I  =IF(H$2="","", IF(E169="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B169,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E169))   <- as written in H169  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M169="","",IF(COUNTIF(Countries!$B$1:$H$271,M169)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M169)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L169  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.91304  fmt [$$]#,##0.00
    O  =N169*365*1.28   <- as written in O169  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3229.772288
    P  entered values: P=0.51741558  fmt 0%
    Q  entered values: Q=0.06178  fmt 0.0%
    R  =IFERROR(O169/(P169*(1-Q169)),"")   <- as written in R169  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=6653.156137
    J:K  EMPTY (no value, no formula)
[170] M="Sudan"
    A  =Countries!B169   <- as written in A170  (pattern 1 of 9 in this row)
        values: A=Sri Lanka
    B  =Countries!I169   <- as written in B170  (pattern 2 of 9 in this row)
        values: B=South Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B169,$M$3:$M$1003,0),MATCH(Countries!$C169,$M$3:$M$1003,0)),MATCH(Countries!$D169,$M$3:$M$1003,0)),MATCH(Countries!$E169,$M$3:$M$1003,0)),MATCH(Countries!$F169,$M$3:$M$1003,0)),MATCH(Countries!$G169,$M$3:$M$1003,0)),MATCH(Countries!$H169,$M$3:$M$1003,0)),"X")   <- as written in C170  (pattern 3 of 9 in this row)
        values: C=167
    D:F  =IF(G$2="","",IF($C170="X","",INDEX($N$3:$CC$1003,$C170,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D170  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=6653.156137, E=, F=
    G  =IF(A170="","",IF(G$2="","", IF(D170="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B170,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D170)))   <- as written in G170  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=6653.156137
    H:I  =IF(H$2="","", IF(E170="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B170,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E170))   <- as written in H170  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M170="","",IF(COUNTIF(Countries!$B$1:$H$271,M170)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M170)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L170  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.6616235  fmt [$$]#,##0.00
    O  =N170*365*1.28   <- as written in O170  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1710.710499
    P  entered values: P=0.78129105  fmt 0%
    Q  entered values: Q=0.17585  fmt 0.0%
    R  =IFERROR(O170/(P170*(1-Q170)),"")   <- as written in R170  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2656.791105
    J:K  EMPTY (no value, no formula)
[171] M="Suriname"
    A  =Countries!B170   <- as written in A171  (pattern 1 of 9 in this row)
        values: A=Sudan
    B  =Countries!I170   <- as written in B171  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B170,$M$3:$M$1003,0),MATCH(Countries!$C170,$M$3:$M$1003,0)),MATCH(Countries!$D170,$M$3:$M$1003,0)),MATCH(Countries!$E170,$M$3:$M$1003,0)),MATCH(Countries!$F170,$M$3:$M$1003,0)),MATCH(Countries!$G170,$M$3:$M$1003,0)),MATCH(Countries!$H170,$M$3:$M$1003,0)),"X")   <- as written in C171  (pattern 3 of 9 in this row)
        values: C=168
    D:F  =IF(G$2="","",IF($C171="X","",INDEX($N$3:$CC$1003,$C171,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D171  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2656.791105, E=, F=
    G  =IF(A171="","",IF(G$2="","", IF(D171="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B171,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D171)))   <- as written in G171  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2656.791105
    H:I  =IF(H$2="","", IF(E171="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B171,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E171))   <- as written in H171  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M171="","",IF(COUNTIF(Countries!$B$1:$H$271,M171)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M171)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L171  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=13.008748  fmt [$$]#,##0.00
    O  =N171*365*1.28   <- as written in O171  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6077.687066
    P  entered values: P=0.50523956  fmt 0%
    Q  entered values: Q=0.08226  fmt 0.0%
    R  =IFERROR(O171/(P171*(1-Q171)),"")   <- as written in R171  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=13107.54404
    J:K  EMPTY (no value, no formula)
[172] M="Sweden"
    A  =Countries!B171   <- as written in A172  (pattern 1 of 9 in this row)
        values: A=Suriname
    B  =Countries!I171   <- as written in B172  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B171,$M$3:$M$1003,0),MATCH(Countries!$C171,$M$3:$M$1003,0)),MATCH(Countries!$D171,$M$3:$M$1003,0)),MATCH(Countries!$E171,$M$3:$M$1003,0)),MATCH(Countries!$F171,$M$3:$M$1003,0)),MATCH(Countries!$G171,$M$3:$M$1003,0)),MATCH(Countries!$H171,$M$3:$M$1003,0)),"X")   <- as written in C172  (pattern 3 of 9 in this row)
        values: C=169
    D:F  =IF(G$2="","",IF($C172="X","",INDEX($N$3:$CC$1003,$C172,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D172  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=13107.54404, E=, F=
    G  =IF(A172="","",IF(G$2="","", IF(D172="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B172,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D172)))   <- as written in G172  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=13107.54404
    H:I  =IF(H$2="","", IF(E172="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B172,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E172))   <- as written in H172  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M172="","",IF(COUNTIF(Countries!$B$1:$H$271,M172)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M172)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L172  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=51.530468  fmt [$$]#,##0.00
    O  =N172*365*1.28   <- as written in O172  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=24075.03465
    P  entered values: P=0.60694847  fmt 0%
    Q  entered values: Q=0.0739  fmt 0.0%
    R  =IFERROR(O172/(P172*(1-Q172)),"")   <- as written in R172  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=42830.90152
    J:K  EMPTY (no value, no formula)
[173] M="Switzerland"
    A  =Countries!B172   <- as written in A173  (pattern 1 of 9 in this row)
        values: A=Sweden
    B  =Countries!I172   <- as written in B173  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B172,$M$3:$M$1003,0),MATCH(Countries!$C172,$M$3:$M$1003,0)),MATCH(Countries!$D172,$M$3:$M$1003,0)),MATCH(Countries!$E172,$M$3:$M$1003,0)),MATCH(Countries!$F172,$M$3:$M$1003,0)),MATCH(Countries!$G172,$M$3:$M$1003,0)),MATCH(Countries!$H172,$M$3:$M$1003,0)),"X")   <- as written in C173  (pattern 3 of 9 in this row)
        values: C=170
    D:F  =IF(G$2="","",IF($C173="X","",INDEX($N$3:$CC$1003,$C173,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D173  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=42830.90152, E=, F=
    G  =IF(A173="","",IF(G$2="","", IF(D173="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B173,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D173)))   <- as written in G173  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=42830.90152
    H:I  =IF(H$2="","", IF(E173="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B173,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E173))   <- as written in H173  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M173="","",IF(COUNTIF(Countries!$B$1:$H$271,M173)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M173)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L173  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=65.79692  fmt [$$]#,##0.00
    O  =N173*365*1.28   <- as written in O173  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=30740.32102
    P  entered values: P=0.5292356  fmt 0%
    Q  entered values: Q=0.043  fmt 0.0%
    R  =IFERROR(O173/(P173*(1-Q173)),"")   <- as written in R173  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=60694.23064
    J:K  EMPTY (no value, no formula)
[174] M="Syria"
    A  =Countries!B173   <- as written in A174  (pattern 1 of 9 in this row)
        values: A=Switzerland
    B  =Countries!I173   <- as written in B174  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B173,$M$3:$M$1003,0),MATCH(Countries!$C173,$M$3:$M$1003,0)),MATCH(Countries!$D173,$M$3:$M$1003,0)),MATCH(Countries!$E173,$M$3:$M$1003,0)),MATCH(Countries!$F173,$M$3:$M$1003,0)),MATCH(Countries!$G173,$M$3:$M$1003,0)),MATCH(Countries!$H173,$M$3:$M$1003,0)),"X")   <- as written in C174  (pattern 3 of 9 in this row)
        values: C=171
    D:F  =IF(G$2="","",IF($C174="X","",INDEX($N$3:$CC$1003,$C174,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D174  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=60694.23064, E=, F=
    G  =IF(A174="","",IF(G$2="","", IF(D174="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B174,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D174)))   <- as written in G174  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=60694.23064
    H:I  =IF(H$2="","", IF(E174="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B174,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E174))   <- as written in H174  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M174="","",IF(COUNTIF(Countries!$B$1:$H$271,M174)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M174)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L174  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.959133  fmt [$$]#,##0.00
    O  =N174*365*1.28   <- as written in O174  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1382.506938
    P  entered values: P=0.53898754  fmt 0%
    Q  entered values: Q=0.13809  fmt 0.0%
    R  =IFERROR(O174/(P174*(1-Q174)),"")   <- as written in R174  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2975.957155
    J:K  EMPTY (no value, no formula)
[175] M="Taiwan"
    A  =Countries!B174   <- as written in A175  (pattern 1 of 9 in this row)
        values: A=Syria
    B  =Countries!I174   <- as written in B175  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B174,$M$3:$M$1003,0),MATCH(Countries!$C174,$M$3:$M$1003,0)),MATCH(Countries!$D174,$M$3:$M$1003,0)),MATCH(Countries!$E174,$M$3:$M$1003,0)),MATCH(Countries!$F174,$M$3:$M$1003,0)),MATCH(Countries!$G174,$M$3:$M$1003,0)),MATCH(Countries!$H174,$M$3:$M$1003,0)),"X")   <- as written in C175  (pattern 3 of 9 in this row)
        values: C=172
    D:F  =IF(G$2="","",IF($C175="X","",INDEX($N$3:$CC$1003,$C175,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D175  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2975.957155, E=, F=
    G  =IF(A175="","",IF(G$2="","", IF(D175="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B175,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D175)))   <- as written in G175  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2975.957155
    H:I  =IF(H$2="","", IF(E175="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B175,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E175))   <- as written in H175  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M175="","",IF(COUNTIF(Countries!$B$1:$H$271,M175)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M175)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L175  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=42.18017  fmt [$$]#,##0.00
    O  =N175*365*1.28   <- as written in O175  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=19706.57542
    P  entered values: P=0.43378227  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O175/(P175*(1-Q175)),"")   <- as written in R175  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[176] M="Tajikistan"
    A  =Countries!B175   <- as written in A176  (pattern 1 of 9 in this row)
        values: A=Taiwan
    B  =Countries!I175   <- as written in B176  (pattern 2 of 9 in this row)
        values: B=East Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B175,$M$3:$M$1003,0),MATCH(Countries!$C175,$M$3:$M$1003,0)),MATCH(Countries!$D175,$M$3:$M$1003,0)),MATCH(Countries!$E175,$M$3:$M$1003,0)),MATCH(Countries!$F175,$M$3:$M$1003,0)),MATCH(Countries!$G175,$M$3:$M$1003,0)),MATCH(Countries!$H175,$M$3:$M$1003,0)),"X")   <- as written in C176  (pattern 3 of 9 in this row)
        values: C=173
    D:F  =IF(G$2="","",IF($C176="X","",INDEX($N$3:$CC$1003,$C176,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D176  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A176="","",IF(G$2="","", IF(D176="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B176,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D176)))   <- as written in G176  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=23032.43722
    H:I  =IF(H$2="","", IF(E176="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B176,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E176))   <- as written in H176  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M176="","",IF(COUNTIF(Countries!$B$1:$H$271,M176)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M176)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L176  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=5.334834  fmt [$$]#,##0.00
    O  =N176*365*1.28   <- as written in O176  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2492.434445
    P  entered values: P=0.6710169  fmt 0%
    Q  entered values: Q=0.07001  fmt 0.0%
    R  =IFERROR(O176/(P176*(1-Q176)),"")   <- as written in R176  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=3994.036298
    J:K  EMPTY (no value, no formula)
[177] M="Tanzania"
    A  =Countries!B176   <- as written in A177  (pattern 1 of 9 in this row)
        values: A=Tajikistan
    B  =Countries!I176   <- as written in B177  (pattern 2 of 9 in this row)
        values: B=Central Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B176,$M$3:$M$1003,0),MATCH(Countries!$C176,$M$3:$M$1003,0)),MATCH(Countries!$D176,$M$3:$M$1003,0)),MATCH(Countries!$E176,$M$3:$M$1003,0)),MATCH(Countries!$F176,$M$3:$M$1003,0)),MATCH(Countries!$G176,$M$3:$M$1003,0)),MATCH(Countries!$H176,$M$3:$M$1003,0)),"X")   <- as written in C177  (pattern 3 of 9 in this row)
        values: C=174
    D:F  =IF(G$2="","",IF($C177="X","",INDEX($N$3:$CC$1003,$C177,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D177  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=3994.036298, E=, F=
    G  =IF(A177="","",IF(G$2="","", IF(D177="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B177,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D177)))   <- as written in G177  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=3994.036298
    H:I  =IF(H$2="","", IF(E177="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B177,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E177))   <- as written in H177  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M177="","",IF(COUNTIF(Countries!$B$1:$H$271,M177)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M177)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L177  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.3307555  fmt [$$]#,##0.00
    O  =N177*365*1.28   <- as written in O177  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1088.92897
    P  entered values: P=0.8438747  fmt 0%
    Q  entered values: Q=0.02603  fmt 0.0%
    R  =IFERROR(O177/(P177*(1-Q177)),"")   <- as written in R177  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1324.878356
    J:K  EMPTY (no value, no formula)
[178] M="Thailand"
    A  =Countries!B177   <- as written in A178  (pattern 1 of 9 in this row)
        values: A=Tanzania
    B  =Countries!I177   <- as written in B178  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B177,$M$3:$M$1003,0),MATCH(Countries!$C177,$M$3:$M$1003,0)),MATCH(Countries!$D177,$M$3:$M$1003,0)),MATCH(Countries!$E177,$M$3:$M$1003,0)),MATCH(Countries!$F177,$M$3:$M$1003,0)),MATCH(Countries!$G177,$M$3:$M$1003,0)),MATCH(Countries!$H177,$M$3:$M$1003,0)),"X")   <- as written in C178  (pattern 3 of 9 in this row)
        values: C=175
    D:F  =IF(G$2="","",IF($C178="X","",INDEX($N$3:$CC$1003,$C178,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D178  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1324.878356, E=, F=
    G  =IF(A178="","",IF(G$2="","", IF(D178="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B178,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D178)))   <- as written in G178  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1324.878356
    H:I  =IF(H$2="","", IF(E178="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B178,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E178))   <- as written in H178  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M178="","",IF(COUNTIF(Countries!$B$1:$H$271,M178)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M178)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L178  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.927706  fmt [$$]#,##0.00
    O  =N178*365*1.28   <- as written in O178  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=6039.824243
    P  entered values: P=0.42441383  fmt 0%
    Q  entered values: Q=0.0094  fmt 0.0%
    R  =IFERROR(O178/(P178*(1-Q178)),"")   <- as written in R178  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=14366.01944
    J:K  EMPTY (no value, no formula)
[179] M="Togo"
    A  =Countries!B178   <- as written in A179  (pattern 1 of 9 in this row)
        values: A=Thailand
    B  =Countries!I178   <- as written in B179  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B178,$M$3:$M$1003,0),MATCH(Countries!$C178,$M$3:$M$1003,0)),MATCH(Countries!$D178,$M$3:$M$1003,0)),MATCH(Countries!$E178,$M$3:$M$1003,0)),MATCH(Countries!$F178,$M$3:$M$1003,0)),MATCH(Countries!$G178,$M$3:$M$1003,0)),MATCH(Countries!$H178,$M$3:$M$1003,0)),"X")   <- as written in C179  (pattern 3 of 9 in this row)
        values: C=176
    D:F  =IF(G$2="","",IF($C179="X","",INDEX($N$3:$CC$1003,$C179,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D179  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=14366.01944, E=, F=
    G  =IF(A179="","",IF(G$2="","", IF(D179="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B179,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D179)))   <- as written in G179  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=14366.01944
    H:I  =IF(H$2="","", IF(E179="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B179,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E179))   <- as written in H179  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M179="","",IF(COUNTIF(Countries!$B$1:$H$271,M179)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M179)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L179  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.2011387  fmt [$$]#,##0.00
    O  =N179*365*1.28   <- as written in O179  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1495.572001
    P  entered values: P=0.7558125  fmt 0%
    Q  entered values: Q=0.03846  fmt 0.0%
    R  =IFERROR(O179/(P179*(1-Q179)),"")   <- as written in R179  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2057.907738
    J:K  EMPTY (no value, no formula)
[180] M="Tonga"
    A  =Countries!B179   <- as written in A180  (pattern 1 of 9 in this row)
        values: A=Timor-Leste
    B  =Countries!I179   <- as written in B180  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B179,$M$3:$M$1003,0),MATCH(Countries!$C179,$M$3:$M$1003,0)),MATCH(Countries!$D179,$M$3:$M$1003,0)),MATCH(Countries!$E179,$M$3:$M$1003,0)),MATCH(Countries!$F179,$M$3:$M$1003,0)),MATCH(Countries!$G179,$M$3:$M$1003,0)),MATCH(Countries!$H179,$M$3:$M$1003,0)),"X")   <- as written in C180  (pattern 3 of 9 in this row)
        values: C=55
    D:F  =IF(G$2="","",IF($C180="X","",INDEX($N$3:$CC$1003,$C180,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D180  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2105.050543, E=, F=
    G  =IF(A180="","",IF(G$2="","", IF(D180="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B180,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D180)))   <- as written in G180  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2105.050543
    H:I  =IF(H$2="","", IF(E180="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B180,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E180))   <- as written in H180  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M180="","",IF(COUNTIF(Countries!$B$1:$H$271,M180)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M180)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L180  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=9.959987  fmt [$$]#,##0.00
    O  =N180*365*1.28   <- as written in O180  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4653.305926
    P  entered values: P=0.7308405  fmt 0%
    Q  entered values: Q=0.02429  fmt 0.0%
    R  =IFERROR(O180/(P180*(1-Q180)),"")   <- as written in R180  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=6525.566857
    J:K  EMPTY (no value, no formula)
[181] M="Trinidad and Tobago"
    A  =Countries!B180   <- as written in A181  (pattern 1 of 9 in this row)
        values: A=Togo
    B  =Countries!I180   <- as written in B181  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B180,$M$3:$M$1003,0),MATCH(Countries!$C180,$M$3:$M$1003,0)),MATCH(Countries!$D180,$M$3:$M$1003,0)),MATCH(Countries!$E180,$M$3:$M$1003,0)),MATCH(Countries!$F180,$M$3:$M$1003,0)),MATCH(Countries!$G180,$M$3:$M$1003,0)),MATCH(Countries!$H180,$M$3:$M$1003,0)),"X")   <- as written in C181  (pattern 3 of 9 in this row)
        values: C=177
    D:F  =IF(G$2="","",IF($C181="X","",INDEX($N$3:$CC$1003,$C181,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D181  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2057.907738, E=, F=
    G  =IF(A181="","",IF(G$2="","", IF(D181="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B181,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D181)))   <- as written in G181  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2057.907738
    H:I  =IF(H$2="","", IF(E181="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B181,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E181))   <- as written in H181  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M181="","",IF(COUNTIF(Countries!$B$1:$H$271,M181)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M181)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L181  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=10.174442  fmt [$$]#,##0.00
    O  =N181*365*1.28   <- as written in O181  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=4753.499302
    P  entered values: P=0.4261318  fmt 0%
    Q  entered values: Q=0.03812  fmt 0.0%
    R  =IFERROR(O181/(P181*(1-Q181)),"")   <- as written in R181  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=11597.07846
    J:K  EMPTY (no value, no formula)
[182] M="Tunisia"
    A  =Countries!B181   <- as written in A182  (pattern 1 of 9 in this row)
        values: A=Tonga
    B  =Countries!I181   <- as written in B182  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B181,$M$3:$M$1003,0),MATCH(Countries!$C181,$M$3:$M$1003,0)),MATCH(Countries!$D181,$M$3:$M$1003,0)),MATCH(Countries!$E181,$M$3:$M$1003,0)),MATCH(Countries!$F181,$M$3:$M$1003,0)),MATCH(Countries!$G181,$M$3:$M$1003,0)),MATCH(Countries!$H181,$M$3:$M$1003,0)),"X")   <- as written in C182  (pattern 3 of 9 in this row)
        values: C=178
    D:F  =IF(G$2="","",IF($C182="X","",INDEX($N$3:$CC$1003,$C182,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D182  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=6525.566857, E=, F=
    G  =IF(A182="","",IF(G$2="","", IF(D182="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B182,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D182)))   <- as written in G182  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=6525.566857
    H:I  =IF(H$2="","", IF(E182="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B182,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E182))   <- as written in H182  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M182="","",IF(COUNTIF(Countries!$B$1:$H$271,M182)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M182)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L182  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=11.934058  fmt [$$]#,##0.00
    O  =N182*365*1.28   <- as written in O182  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5575.591898
    P  entered values: P=0.5060351  fmt 0%
    Q  entered values: Q=0.17759  fmt 0.0%
    R  =IFERROR(O182/(P182*(1-Q182)),"")   <- as written in R182  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=13397.44411
    J:K  EMPTY (no value, no formula)
[183] M="Turkey"
    A  =Countries!B182   <- as written in A183  (pattern 1 of 9 in this row)
        values: A=Trinidad and Tobago
    B  =Countries!I182   <- as written in B183  (pattern 2 of 9 in this row)
        values: B=Caribbean
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B182,$M$3:$M$1003,0),MATCH(Countries!$C182,$M$3:$M$1003,0)),MATCH(Countries!$D182,$M$3:$M$1003,0)),MATCH(Countries!$E182,$M$3:$M$1003,0)),MATCH(Countries!$F182,$M$3:$M$1003,0)),MATCH(Countries!$G182,$M$3:$M$1003,0)),MATCH(Countries!$H182,$M$3:$M$1003,0)),"X")   <- as written in C183  (pattern 3 of 9 in this row)
        values: C=179
    D:F  =IF(G$2="","",IF($C183="X","",INDEX($N$3:$CC$1003,$C183,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D183  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=11597.07846, E=, F=
    G  =IF(A183="","",IF(G$2="","", IF(D183="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B183,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D183)))   <- as written in G183  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11597.07846
    H:I  =IF(H$2="","", IF(E183="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B183,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E183))   <- as written in H183  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M183="","",IF(COUNTIF(Countries!$B$1:$H$271,M183)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M183)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L183  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=19.567127  fmt [$$]#,##0.00
    O  =N183*365*1.28   <- as written in O183  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=9141.761734
    P  entered values: P=0.46711246  fmt 0%
    Q  entered values: Q=0.1043  fmt 0.0%
    R  =IFERROR(O183/(P183*(1-Q183)),"")   <- as written in R183  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=21849.71978
    J:K  EMPTY (no value, no formula)
[184] M="Turkmenistan"
    A  =Countries!B183   <- as written in A184  (pattern 1 of 9 in this row)
        values: A=Tunisia
    B  =Countries!I183   <- as written in B184  (pattern 2 of 9 in this row)
        values: B=North Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B183,$M$3:$M$1003,0),MATCH(Countries!$C183,$M$3:$M$1003,0)),MATCH(Countries!$D183,$M$3:$M$1003,0)),MATCH(Countries!$E183,$M$3:$M$1003,0)),MATCH(Countries!$F183,$M$3:$M$1003,0)),MATCH(Countries!$G183,$M$3:$M$1003,0)),MATCH(Countries!$H183,$M$3:$M$1003,0)),"X")   <- as written in C184  (pattern 3 of 9 in this row)
        values: C=180
    D:F  =IF(G$2="","",IF($C184="X","",INDEX($N$3:$CC$1003,$C184,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D184  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=13397.44411, E=, F=
    G  =IF(A184="","",IF(G$2="","", IF(D184="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B184,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D184)))   <- as written in G184  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=13397.44411
    H:I  =IF(H$2="","", IF(E184="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B184,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E184))   <- as written in H184  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M184="","",IF(COUNTIF(Countries!$B$1:$H$271,M184)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M184)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L184  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.3988008  fmt [$$]#,##0.00
    O  =N184*365*1.28   <- as written in O184  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1120.719734
    P  entered values: P=0.56110096  fmt 0%
    Q  entered values: Q=0.04126  fmt 0.0%
    R  =IFERROR(O184/(P184*(1-Q184)),"")   <- as written in R184  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2083.316053
    J:K  EMPTY (no value, no formula)
[185] M="Tuvalu"
    A  =Countries!B184   <- as written in A185  (pattern 1 of 9 in this row)
        values: A=Turkey
    B  =Countries!I184   <- as written in B185  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B184,$M$3:$M$1003,0),MATCH(Countries!$C184,$M$3:$M$1003,0)),MATCH(Countries!$D184,$M$3:$M$1003,0)),MATCH(Countries!$E184,$M$3:$M$1003,0)),MATCH(Countries!$F184,$M$3:$M$1003,0)),MATCH(Countries!$G184,$M$3:$M$1003,0)),MATCH(Countries!$H184,$M$3:$M$1003,0)),"X")   <- as written in C185  (pattern 3 of 9 in this row)
        values: C=181
    D:F  =IF(G$2="","",IF($C185="X","",INDEX($N$3:$CC$1003,$C185,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D185  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=21849.71978, E=, F=
    G  =IF(A185="","",IF(G$2="","", IF(D185="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B185,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D185)))   <- as written in G185  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=21849.71978
    H:I  =IF(H$2="","", IF(E185="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B185,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E185))   <- as written in H185  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M185="","",IF(COUNTIF(Countries!$B$1:$H$271,M185)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M185)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L185  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=6.2684546  fmt [$$]#,##0.00
    O  =N185*365*1.28   <- as written in O185  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2928.621989
    P  entered values: P=0.63677204  fmt 0%
    Q  entered values: Q=#VALUE!  fmt 0.0%
    R  =IFERROR(O185/(P185*(1-Q185)),"")   <- as written in R185  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=
    J:K  EMPTY (no value, no formula)
[186] M="Uganda"
    A  =Countries!B185   <- as written in A186  (pattern 1 of 9 in this row)
        values: A=Turkmenistan
    B  =Countries!I185   <- as written in B186  (pattern 2 of 9 in this row)
        values: B=Central Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B185,$M$3:$M$1003,0),MATCH(Countries!$C185,$M$3:$M$1003,0)),MATCH(Countries!$D185,$M$3:$M$1003,0)),MATCH(Countries!$E185,$M$3:$M$1003,0)),MATCH(Countries!$F185,$M$3:$M$1003,0)),MATCH(Countries!$G185,$M$3:$M$1003,0)),MATCH(Countries!$H185,$M$3:$M$1003,0)),"X")   <- as written in C186  (pattern 3 of 9 in this row)
        values: C=182
    D:F  =IF(G$2="","",IF($C186="X","",INDEX($N$3:$CC$1003,$C186,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D186  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2083.316053, E=, F=
    G  =IF(A186="","",IF(G$2="","", IF(D186="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B186,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D186)))   <- as written in G186  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2083.316053
    H:I  =IF(H$2="","", IF(E186="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B186,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E186))   <- as written in H186  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M186="","",IF(COUNTIF(Countries!$B$1:$H$271,M186)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M186)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L186  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.4753115  fmt [$$]#,##0.00
    O  =N186*365*1.28   <- as written in O186  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1156.465533
    P  entered values: P=0.8548557  fmt 0%
    Q  entered values: Q=0.02938  fmt 0.0%
    R  =IFERROR(O186/(P186*(1-Q186)),"")   <- as written in R186  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1393.768503
    J:K  EMPTY (no value, no formula)
[187] M="Ukraine"
    A  =Countries!B186   <- as written in A187  (pattern 1 of 9 in this row)
        values: A=Tuvalu
    B  =Countries!I186   <- as written in B187  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B186,$M$3:$M$1003,0),MATCH(Countries!$C186,$M$3:$M$1003,0)),MATCH(Countries!$D186,$M$3:$M$1003,0)),MATCH(Countries!$E186,$M$3:$M$1003,0)),MATCH(Countries!$F186,$M$3:$M$1003,0)),MATCH(Countries!$G186,$M$3:$M$1003,0)),MATCH(Countries!$H186,$M$3:$M$1003,0)),"X")   <- as written in C187  (pattern 3 of 9 in this row)
        values: C=183
    D:F  =IF(G$2="","",IF($C187="X","",INDEX($N$3:$CC$1003,$C187,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D187  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=, E=, F=
    G  =IF(A187="","",IF(G$2="","", IF(D187="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B187,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D187)))   <- as written in G187  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=4193.580108
    H:I  =IF(H$2="","", IF(E187="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B187,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E187))   <- as written in H187  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M187="","",IF(COUNTIF(Countries!$B$1:$H$271,M187)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M187)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L187  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.599212  fmt [$$]#,##0.00
    O  =N187*365*1.28   <- as written in O187  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5886.351846
    P  entered values: P=0.4888664  fmt 0%
    Q  entered values: Q=0.0983  fmt 0.0%
    R  =IFERROR(O187/(P187*(1-Q187)),"")   <- as written in R187  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=13353.46459
    J:K  EMPTY (no value, no formula)
[188] M="United Arab Emirates"
    A  =Countries!B187   <- as written in A188  (pattern 1 of 9 in this row)
        values: A=Uganda
    B  =Countries!I187   <- as written in B188  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B187,$M$3:$M$1003,0),MATCH(Countries!$C187,$M$3:$M$1003,0)),MATCH(Countries!$D187,$M$3:$M$1003,0)),MATCH(Countries!$E187,$M$3:$M$1003,0)),MATCH(Countries!$F187,$M$3:$M$1003,0)),MATCH(Countries!$G187,$M$3:$M$1003,0)),MATCH(Countries!$H187,$M$3:$M$1003,0)),"X")   <- as written in C188  (pattern 3 of 9 in this row)
        values: C=184
    D:F  =IF(G$2="","",IF($C188="X","",INDEX($N$3:$CC$1003,$C188,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D188  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=1393.768503, E=, F=
    G  =IF(A188="","",IF(G$2="","", IF(D188="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B188,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D188)))   <- as written in G188  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=1393.768503
    H:I  =IF(H$2="","", IF(E188="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B188,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E188))   <- as written in H188  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M188="","",IF(COUNTIF(Countries!$B$1:$H$271,M188)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M188)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L188  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=65.14401  fmt [$$]#,##0.00
    O  =N188*365*1.28   <- as written in O188  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=30435.28147
    P  entered values: P=0.22002642  fmt 0%
    Q  entered values: Q=0.02971  fmt 0.0%
    R  =IFERROR(O188/(P188*(1-Q188)),"")   <- as written in R188  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=142561.0661
    J:K  EMPTY (no value, no formula)
[189] M="United Kingdom"
    A  =Countries!B188   <- as written in A189  (pattern 1 of 9 in this row)
        values: A=Ukraine
    B  =Countries!I188   <- as written in B189  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B188,$M$3:$M$1003,0),MATCH(Countries!$C188,$M$3:$M$1003,0)),MATCH(Countries!$D188,$M$3:$M$1003,0)),MATCH(Countries!$E188,$M$3:$M$1003,0)),MATCH(Countries!$F188,$M$3:$M$1003,0)),MATCH(Countries!$G188,$M$3:$M$1003,0)),MATCH(Countries!$H188,$M$3:$M$1003,0)),"X")   <- as written in C189  (pattern 3 of 9 in this row)
        values: C=185
    D:F  =IF(G$2="","",IF($C189="X","",INDEX($N$3:$CC$1003,$C189,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D189  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=13353.46459, E=, F=
    G  =IF(A189="","",IF(G$2="","", IF(D189="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B189,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D189)))   <- as written in G189  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=13353.46459
    H:I  =IF(H$2="","", IF(E189="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B189,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E189))   <- as written in H189  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M189="","",IF(COUNTIF(Countries!$B$1:$H$271,M189)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M189)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L189  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=46.870113  fmt [$$]#,##0.00
    O  =N189*365*1.28   <- as written in O189  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=21897.71679
    P  entered values: P=0.57805984  fmt 0%
    Q  entered values: Q=0.0373  fmt 0.0%
    R  =IFERROR(O189/(P189*(1-Q189)),"")   <- as written in R189  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=39349.12365
    J:K  EMPTY (no value, no formula)
[190] M="United States"
    A  =Countries!B189   <- as written in A190  (pattern 1 of 9 in this row)
        values: A=United Arab Emirates
    B  =Countries!I189   <- as written in B190  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B189,$M$3:$M$1003,0),MATCH(Countries!$C189,$M$3:$M$1003,0)),MATCH(Countries!$D189,$M$3:$M$1003,0)),MATCH(Countries!$E189,$M$3:$M$1003,0)),MATCH(Countries!$F189,$M$3:$M$1003,0)),MATCH(Countries!$G189,$M$3:$M$1003,0)),MATCH(Countries!$H189,$M$3:$M$1003,0)),"X")   <- as written in C190  (pattern 3 of 9 in this row)
        values: C=186
    D:F  =IF(G$2="","",IF($C190="X","",INDEX($N$3:$CC$1003,$C190,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D190  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=142561.0661, E=, F=
    G  =IF(A190="","",IF(G$2="","", IF(D190="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B190,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D190)))   <- as written in G190  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=142561.0661
    H:I  =IF(H$2="","", IF(E190="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B190,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E190))   <- as written in H190  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M190="","",IF(COUNTIF(Countries!$B$1:$H$271,M190)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M190)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L190  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=66.64519  fmt [$$]#,##0.00
    O  =N190*365*1.28   <- as written in O190  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=31136.63277
    P  entered values: P=0.5387894  fmt 0%
    Q  entered values: Q=0.0365  fmt 0.0%
    R  =IFERROR(O190/(P190*(1-Q190)),"")   <- as written in R190  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=59979.22952
    J:K  EMPTY (no value, no formula)
[191] M="Uruguay"
    A  =Countries!B190   <- as written in A191  (pattern 1 of 9 in this row)
        values: A=United Kingdom
    B  =Countries!I190   <- as written in B191  (pattern 2 of 9 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B190,$M$3:$M$1003,0),MATCH(Countries!$C190,$M$3:$M$1003,0)),MATCH(Countries!$D190,$M$3:$M$1003,0)),MATCH(Countries!$E190,$M$3:$M$1003,0)),MATCH(Countries!$F190,$M$3:$M$1003,0)),MATCH(Countries!$G190,$M$3:$M$1003,0)),MATCH(Countries!$H190,$M$3:$M$1003,0)),"X")   <- as written in C191  (pattern 3 of 9 in this row)
        values: C=187
    D:F  =IF(G$2="","",IF($C191="X","",INDEX($N$3:$CC$1003,$C191,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D191  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=39349.12365, E=, F=
    G  =IF(A191="","",IF(G$2="","", IF(D191="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B191,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D191)))   <- as written in G191  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=39349.12365
    H:I  =IF(H$2="","", IF(E191="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B191,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E191))   <- as written in H191  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M191="","",IF(COUNTIF(Countries!$B$1:$H$271,M191)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M191)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L191  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=20.99745  fmt [$$]#,##0.00
    O  =N191*365*1.28   <- as written in O191  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=9810.00864
    P  entered values: P=0.52547295  fmt 0%
    Q  entered values: Q=0.0787  fmt 0.0%
    R  =IFERROR(O191/(P191*(1-Q191)),"")   <- as written in R191  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=20263.663
    J:K  EMPTY (no value, no formula)
[192] M="Uzbekistan"
    A  =Countries!B191   <- as written in A192  (pattern 1 of 9 in this row)
        values: A=United States of America
    B  =Countries!I191   <- as written in B192  (pattern 2 of 9 in this row)
        values: B=North America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B191,$M$3:$M$1003,0),MATCH(Countries!$C191,$M$3:$M$1003,0)),MATCH(Countries!$D191,$M$3:$M$1003,0)),MATCH(Countries!$E191,$M$3:$M$1003,0)),MATCH(Countries!$F191,$M$3:$M$1003,0)),MATCH(Countries!$G191,$M$3:$M$1003,0)),MATCH(Countries!$H191,$M$3:$M$1003,0)),"X")   <- as written in C192  (pattern 3 of 9 in this row)
        values: C=188
    D:F  =IF(G$2="","",IF($C192="X","",INDEX($N$3:$CC$1003,$C192,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D192  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=59979.22952, E=, F=
    G  =IF(A192="","",IF(G$2="","", IF(D192="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B192,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D192)))   <- as written in G192  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=59979.22952
    H:I  =IF(H$2="","", IF(E192="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B192,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E192))   <- as written in H192  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M192="","",IF(COUNTIF(Countries!$B$1:$H$271,M192)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M192)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L192  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=12.050619  fmt [$$]#,##0.00
    O  =N192*365*1.28   <- as written in O192  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5630.049197
    P  entered values: P=0.57643635  fmt 0%
    Q  entered values: Q=0.04507  fmt 0.0%
    R  =IFERROR(O192/(P192*(1-Q192)),"")   <- as written in R192  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=10227.96641
    J:K  EMPTY (no value, no formula)
[193] M="Vanuatu"
    A  =Countries!B192   <- as written in A193  (pattern 1 of 9 in this row)
        values: A=Uruguay
    B  =Countries!I192   <- as written in B193  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B192,$M$3:$M$1003,0),MATCH(Countries!$C192,$M$3:$M$1003,0)),MATCH(Countries!$D192,$M$3:$M$1003,0)),MATCH(Countries!$E192,$M$3:$M$1003,0)),MATCH(Countries!$F192,$M$3:$M$1003,0)),MATCH(Countries!$G192,$M$3:$M$1003,0)),MATCH(Countries!$H192,$M$3:$M$1003,0)),"X")   <- as written in C193  (pattern 3 of 9 in this row)
        values: C=189
    D:F  =IF(G$2="","",IF($C193="X","",INDEX($N$3:$CC$1003,$C193,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D193  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=20263.663, E=, F=
    G  =IF(A193="","",IF(G$2="","", IF(D193="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B193,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D193)))   <- as written in G193  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=20263.663
    H:I  =IF(H$2="","", IF(E193="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B193,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E193))   <- as written in H193  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M193="","",IF(COUNTIF(Countries!$B$1:$H$271,M193)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M193)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L193  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=4.6742573  fmt [$$]#,##0.00
    O  =N193*365*1.28   <- as written in O193  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=2183.813011
    P  entered values: P=0.7492057  fmt 0%
    Q  entered values: Q=0.05219  fmt 0.0%
    R  =IFERROR(O193/(P193*(1-Q193)),"")   <- as written in R193  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=3075.339665
    J:K  EMPTY (no value, no formula)
[194] M="Venezuela"
    A  =Countries!B193   <- as written in A194  (pattern 1 of 9 in this row)
        values: A=Uzbekistan
    B  =Countries!I193   <- as written in B194  (pattern 2 of 9 in this row)
        values: B=Central Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B193,$M$3:$M$1003,0),MATCH(Countries!$C193,$M$3:$M$1003,0)),MATCH(Countries!$D193,$M$3:$M$1003,0)),MATCH(Countries!$E193,$M$3:$M$1003,0)),MATCH(Countries!$F193,$M$3:$M$1003,0)),MATCH(Countries!$G193,$M$3:$M$1003,0)),MATCH(Countries!$H193,$M$3:$M$1003,0)),"X")   <- as written in C194  (pattern 3 of 9 in this row)
        values: C=190
    D:F  =IF(G$2="","",IF($C194="X","",INDEX($N$3:$CC$1003,$C194,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D194  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=10227.96641, E=, F=
    G  =IF(A194="","",IF(G$2="","", IF(D194="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B194,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D194)))   <- as written in G194  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=10227.96641
    H:I  =IF(H$2="","", IF(E194="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B194,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E194))   <- as written in H194  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M194="","",IF(COUNTIF(Countries!$B$1:$H$271,M194)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M194)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L194  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=8.490453  fmt [$$]#,##0.00
    O  =N194*365*1.28   <- as written in O194  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3966.739642
    P  entered values: P=0.5500813  fmt 0%
    Q  entered values: Q=0.0562  fmt 0.0%
    R  =IFERROR(O194/(P194*(1-Q194)),"")   <- as written in R194  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7640.589054
    J:K  EMPTY (no value, no formula)
[195] M="Vietnam"
    A  =Countries!B194   <- as written in A195  (pattern 1 of 9 in this row)
        values: A=Vanuatu
    B  =Countries!I194   <- as written in B195  (pattern 2 of 9 in this row)
        values: B=Oceania
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B194,$M$3:$M$1003,0),MATCH(Countries!$C194,$M$3:$M$1003,0)),MATCH(Countries!$D194,$M$3:$M$1003,0)),MATCH(Countries!$E194,$M$3:$M$1003,0)),MATCH(Countries!$F194,$M$3:$M$1003,0)),MATCH(Countries!$G194,$M$3:$M$1003,0)),MATCH(Countries!$H194,$M$3:$M$1003,0)),"X")   <- as written in C195  (pattern 3 of 9 in this row)
        values: C=191
    D:F  =IF(G$2="","",IF($C195="X","",INDEX($N$3:$CC$1003,$C195,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D195  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=3075.339665, E=, F=
    G  =IF(A195="","",IF(G$2="","", IF(D195="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B195,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D195)))   <- as written in G195  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=3075.339665
    H:I  =IF(H$2="","", IF(E195="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B195,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E195))   <- as written in H195  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M195="","",IF(COUNTIF(Countries!$B$1:$H$271,M195)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M195)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L195  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=11.452532  fmt [$$]#,##0.00
    O  =N195*365*1.28   <- as written in O195  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=5350.62295
    P  entered values: P=0.47541557  fmt 0%
    Q  entered values: Q=0.0154  fmt 0.0%
    R  =IFERROR(O195/(P195*(1-Q195)),"")   <- as written in R195  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=11430.65496
    J:K  EMPTY (no value, no formula)
[196] M="World"
    A  =Countries!B195   <- as written in A196  (pattern 1 of 9 in this row)
        values: A=Venezuela
    B  =Countries!I195   <- as written in B196  (pattern 2 of 9 in this row)
        values: B=Latin America
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B195,$M$3:$M$1003,0),MATCH(Countries!$C195,$M$3:$M$1003,0)),MATCH(Countries!$D195,$M$3:$M$1003,0)),MATCH(Countries!$E195,$M$3:$M$1003,0)),MATCH(Countries!$F195,$M$3:$M$1003,0)),MATCH(Countries!$G195,$M$3:$M$1003,0)),MATCH(Countries!$H195,$M$3:$M$1003,0)),"X")   <- as written in C196  (pattern 3 of 9 in this row)
        values: C=192
    D:F  =IF(G$2="","",IF($C196="X","",INDEX($N$3:$CC$1003,$C196,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D196  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=7640.589054, E=, F=
    G  =IF(A196="","",IF(G$2="","", IF(D196="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B196,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D196)))   <- as written in G196  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=7640.589054
    H:I  =IF(H$2="","", IF(E196="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B196,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E196))   <- as written in H196  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M196="","",IF(COUNTIF(Countries!$B$1:$H$271,M196)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M196)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L196  (pattern 7 of 9 in this row)
        values: L=ERROR – NOT LISTED. Add alt spelling to …
    N  entered values: N=7.75  fmt [$$]#,##0.00
    O  =N196*365*1.28   <- as written in O196  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=3620.8
    P  entered values: P=0.53876415  fmt 0%
    Q  entered values: Q=0.05267477  fmt 0.0%
    R  =IFERROR(O196/(P196*(1-Q196)),"")   <- as written in R196  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=7094.254153
    J:K  EMPTY (no value, no formula)
[197] M="Yemen"
    A  =Countries!B196   <- as written in A197  (pattern 1 of 9 in this row)
        values: A=Vietnam
    B  =Countries!I196   <- as written in B197  (pattern 2 of 9 in this row)
        values: B=Southeast Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B196,$M$3:$M$1003,0),MATCH(Countries!$C196,$M$3:$M$1003,0)),MATCH(Countries!$D196,$M$3:$M$1003,0)),MATCH(Countries!$E196,$M$3:$M$1003,0)),MATCH(Countries!$F196,$M$3:$M$1003,0)),MATCH(Countries!$G196,$M$3:$M$1003,0)),MATCH(Countries!$H196,$M$3:$M$1003,0)),"X")   <- as written in C197  (pattern 3 of 9 in this row)
        values: C=193
    D:F  =IF(G$2="","",IF($C197="X","",INDEX($N$3:$CC$1003,$C197,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D197  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=11430.65496, E=, F=
    G  =IF(A197="","",IF(G$2="","", IF(D197="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B197,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D197)))   <- as written in G197  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=11430.65496
    H:I  =IF(H$2="","", IF(E197="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B197,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E197))   <- as written in H197  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M197="","",IF(COUNTIF(Countries!$B$1:$H$271,M197)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M197)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L197  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=3.4357183  fmt [$$]#,##0.00
    O  =N197*365*1.28   <- as written in O197  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1605.16759
    P  entered values: P=0.77726074  fmt 0%
    Q  entered values: Q=0.17613  fmt 0.0%
    R  =IFERROR(O197/(P197*(1-Q197)),"")   <- as written in R197  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=2506.657291
    J:K  EMPTY (no value, no formula)
[198] M="Zambia"
    A  =Countries!B197   <- as written in A198  (pattern 1 of 9 in this row)
        values: A=Yemen
    B  =Countries!I197   <- as written in B198  (pattern 2 of 9 in this row)
        values: B=West Asia
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B197,$M$3:$M$1003,0),MATCH(Countries!$C197,$M$3:$M$1003,0)),MATCH(Countries!$D197,$M$3:$M$1003,0)),MATCH(Countries!$E197,$M$3:$M$1003,0)),MATCH(Countries!$F197,$M$3:$M$1003,0)),MATCH(Countries!$G197,$M$3:$M$1003,0)),MATCH(Countries!$H197,$M$3:$M$1003,0)),"X")   <- as written in C198  (pattern 3 of 9 in this row)
        values: C=195
    D:F  =IF(G$2="","",IF($C198="X","",INDEX($N$3:$CC$1003,$C198,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D198  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=2506.657291, E=, F=
    G  =IF(A198="","",IF(G$2="","", IF(D198="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B198,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D198)))   <- as written in G198  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=2506.657291
    H:I  =IF(H$2="","", IF(E198="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B198,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E198))   <- as written in H198  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M198="","",IF(COUNTIF(Countries!$B$1:$H$271,M198)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M198)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L198  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=1.4850891  fmt [$$]#,##0.00
    O  =N198*365*1.28   <- as written in O198  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=693.8336275
    P  entered values: P=0.7810672  fmt 0%
    Q  entered values: Q=0.04374  fmt 0.0%
    R  =IFERROR(O198/(P198*(1-Q198)),"")   <- as written in R198  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=928.9470381
    J:K  EMPTY (no value, no formula)
[199] M="Zimbabwe"
    A  =Countries!B198   <- as written in A199  (pattern 1 of 9 in this row)
        values: A=Zambia
    B  =Countries!I198   <- as written in B199  (pattern 2 of 9 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B198,$M$3:$M$1003,0),MATCH(Countries!$C198,$M$3:$M$1003,0)),MATCH(Countries!$D198,$M$3:$M$1003,0)),MATCH(Countries!$E198,$M$3:$M$1003,0)),MATCH(Countries!$F198,$M$3:$M$1003,0)),MATCH(Countries!$G198,$M$3:$M$1003,0)),MATCH(Countries!$H198,$M$3:$M$1003,0)),"X")   <- as written in C199  (pattern 3 of 9 in this row)
        values: C=196
    D:F  =IF(G$2="","",IF($C199="X","",INDEX($N$3:$CC$1003,$C199,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D199  (pattern 4 of 9 in this row)  fmt [$$]#,##0
        values: D=928.9470381, E=, F=
    G  =IF(A199="","",IF(G$2="","", IF(D199="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B199,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D199)))   <- as written in G199  (pattern 5 of 9 in this row)  fmt [$$]#,##0
        values: G=928.9470381
    H:I  =IF(H$2="","", IF(E199="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B199,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E199))   <- as written in H199  (pattern 6 of 9 in this row)
        values: H=, I=
    L  =IF(M199="","",IF(COUNTIF(Countries!$B$1:$H$271,M199)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M199)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L199  (pattern 7 of 9 in this row)
        values: L=
    N  entered values: N=2.6548173  fmt [$$]#,##0.00
    O  =N199*365*1.28   <- as written in O199  (pattern 8 of 9 in this row)  fmt [$$]#,##0
        values: O=1240.330643
    P  entered values: P=0.81623924  fmt 0%
    Q  entered values: Q=0.09256  fmt 0.0%
    R  =IFERROR(O199/(P199*(1-Q199)),"")   <- as written in R199  (pattern 9 of 9 in this row)  fmt [$$]#,##0
        values: R=1674.565289
    J:K  EMPTY (no value, no formula)
[200] J="XX"
    A  =Countries!B199   <- as written in A200  (pattern 1 of 7 in this row)
        values: A=Zimbabwe
    B  =Countries!I199   <- as written in B200  (pattern 2 of 7 in this row)
        values: B=Sub-Saharan Africa
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B199,$M$3:$M$1003,0),MATCH(Countries!$C199,$M$3:$M$1003,0)),MATCH(Countries!$D199,$M$3:$M$1003,0)),MATCH(Countries!$E199,$M$3:$M$1003,0)),MATCH(Countries!$F199,$M$3:$M$1003,0)),MATCH(Countries!$G199,$M$3:$M$1003,0)),MATCH(Countries!$H199,$M$3:$M$1003,0)),"X")   <- as written in C200  (pattern 3 of 7 in this row)
        values: C=197
    D:F  =IF(G$2="","",IF($C200="X","",INDEX($N$3:$CC$1003,$C200,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D200  (pattern 4 of 7 in this row)  fmt [$$]#,##0
        values: D=1674.565289, E=, F=
    G  =IF(A200="","",IF(G$2="","", IF(D200="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B200,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D200)))   <- as written in G200  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=1674.565289
    H:I  =IF(H$2="","", IF(E200="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B200,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E200))   <- as written in H200  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M200="","",IF(COUNTIF(Countries!$B$1:$H$271,M200)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M200)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L200  (pattern 7 of 7 in this row)
        values: L=
    K  EMPTY (no value, no formula)
[201]
    A  =Countries!B200   <- as written in A201  (pattern 1 of 7 in this row)
        values: A=European Union
    B  =Countries!I200   <- as written in B201  (pattern 2 of 7 in this row)
        values: B=Europe
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B200,$M$3:$M$1003,0),MATCH(Countries!$C200,$M$3:$M$1003,0)),MATCH(Countries!$D200,$M$3:$M$1003,0)),MATCH(Countries!$E200,$M$3:$M$1003,0)),MATCH(Countries!$F200,$M$3:$M$1003,0)),MATCH(Countries!$G200,$M$3:$M$1003,0)),MATCH(Countries!$H200,$M$3:$M$1003,0)),"X")   <- as written in C201  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C201="X","",INDEX($N$3:$CC$1003,$C201,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D201  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A201="","",IF(G$2="","", IF(D201="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B201,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D201)))   <- as written in G201  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=33330.00328
    H:I  =IF(H$2="","", IF(E201="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B201,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E201))   <- as written in H201  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M201="","",IF(COUNTIF(Countries!$B$1:$H$271,M201)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M201)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L201  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[202]
    A  =Countries!B201   <- as written in A202  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I201   <- as written in B202  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B201,$M$3:$M$1003,0),MATCH(Countries!$C201,$M$3:$M$1003,0)),MATCH(Countries!$D201,$M$3:$M$1003,0)),MATCH(Countries!$E201,$M$3:$M$1003,0)),MATCH(Countries!$F201,$M$3:$M$1003,0)),MATCH(Countries!$G201,$M$3:$M$1003,0)),MATCH(Countries!$H201,$M$3:$M$1003,0)),"X")   <- as written in C202  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C202="X","",INDEX($N$3:$CC$1003,$C202,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D202  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A202="","",IF(G$2="","", IF(D202="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B202,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D202)))   <- as written in G202  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E202="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B202,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E202))   <- as written in H202  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M202="","",IF(COUNTIF(Countries!$B$1:$H$271,M202)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M202)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L202  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[203]
    A  =Countries!B202   <- as written in A203  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I202   <- as written in B203  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B202,$M$3:$M$1003,0),MATCH(Countries!$C202,$M$3:$M$1003,0)),MATCH(Countries!$D202,$M$3:$M$1003,0)),MATCH(Countries!$E202,$M$3:$M$1003,0)),MATCH(Countries!$F202,$M$3:$M$1003,0)),MATCH(Countries!$G202,$M$3:$M$1003,0)),MATCH(Countries!$H202,$M$3:$M$1003,0)),"X")   <- as written in C203  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C203="X","",INDEX($N$3:$CC$1003,$C203,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D203  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A203="","",IF(G$2="","", IF(D203="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B203,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D203)))   <- as written in G203  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E203="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B203,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E203))   <- as written in H203  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M203="","",IF(COUNTIF(Countries!$B$1:$H$271,M203)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M203)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L203  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[204]
    A  =Countries!B203   <- as written in A204  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I203   <- as written in B204  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B203,$M$3:$M$1003,0),MATCH(Countries!$C203,$M$3:$M$1003,0)),MATCH(Countries!$D203,$M$3:$M$1003,0)),MATCH(Countries!$E203,$M$3:$M$1003,0)),MATCH(Countries!$F203,$M$3:$M$1003,0)),MATCH(Countries!$G203,$M$3:$M$1003,0)),MATCH(Countries!$H203,$M$3:$M$1003,0)),"X")   <- as written in C204  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C204="X","",INDEX($N$3:$CC$1003,$C204,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D204  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A204="","",IF(G$2="","", IF(D204="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B204,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D204)))   <- as written in G204  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E204="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B204,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E204))   <- as written in H204  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M204="","",IF(COUNTIF(Countries!$B$1:$H$271,M204)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M204)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L204  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[205]
    A  =Countries!B204   <- as written in A205  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I204   <- as written in B205  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B204,$M$3:$M$1003,0),MATCH(Countries!$C204,$M$3:$M$1003,0)),MATCH(Countries!$D204,$M$3:$M$1003,0)),MATCH(Countries!$E204,$M$3:$M$1003,0)),MATCH(Countries!$F204,$M$3:$M$1003,0)),MATCH(Countries!$G204,$M$3:$M$1003,0)),MATCH(Countries!$H204,$M$3:$M$1003,0)),"X")   <- as written in C205  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C205="X","",INDEX($N$3:$CC$1003,$C205,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D205  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A205="","",IF(G$2="","", IF(D205="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B205,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D205)))   <- as written in G205  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E205="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B205,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E205))   <- as written in H205  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M205="","",IF(COUNTIF(Countries!$B$1:$H$271,M205)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M205)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L205  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[206]
    A  =Countries!B205   <- as written in A206  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I205   <- as written in B206  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B205,$M$3:$M$1003,0),MATCH(Countries!$C205,$M$3:$M$1003,0)),MATCH(Countries!$D205,$M$3:$M$1003,0)),MATCH(Countries!$E205,$M$3:$M$1003,0)),MATCH(Countries!$F205,$M$3:$M$1003,0)),MATCH(Countries!$G205,$M$3:$M$1003,0)),MATCH(Countries!$H205,$M$3:$M$1003,0)),"X")   <- as written in C206  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C206="X","",INDEX($N$3:$CC$1003,$C206,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D206  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A206="","",IF(G$2="","", IF(D206="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B206,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D206)))   <- as written in G206  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E206="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B206,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E206))   <- as written in H206  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M206="","",IF(COUNTIF(Countries!$B$1:$H$271,M206)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M206)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L206  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[207]
    A  =Countries!B206   <- as written in A207  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I206   <- as written in B207  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B206,$M$3:$M$1003,0),MATCH(Countries!$C206,$M$3:$M$1003,0)),MATCH(Countries!$D206,$M$3:$M$1003,0)),MATCH(Countries!$E206,$M$3:$M$1003,0)),MATCH(Countries!$F206,$M$3:$M$1003,0)),MATCH(Countries!$G206,$M$3:$M$1003,0)),MATCH(Countries!$H206,$M$3:$M$1003,0)),"X")   <- as written in C207  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C207="X","",INDEX($N$3:$CC$1003,$C207,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D207  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A207="","",IF(G$2="","", IF(D207="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B207,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D207)))   <- as written in G207  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E207="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B207,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E207))   <- as written in H207  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M207="","",IF(COUNTIF(Countries!$B$1:$H$271,M207)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M207)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L207  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[208]
    A  =Countries!B207   <- as written in A208  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I207   <- as written in B208  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B207,$M$3:$M$1003,0),MATCH(Countries!$C207,$M$3:$M$1003,0)),MATCH(Countries!$D207,$M$3:$M$1003,0)),MATCH(Countries!$E207,$M$3:$M$1003,0)),MATCH(Countries!$F207,$M$3:$M$1003,0)),MATCH(Countries!$G207,$M$3:$M$1003,0)),MATCH(Countries!$H207,$M$3:$M$1003,0)),"X")   <- as written in C208  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C208="X","",INDEX($N$3:$CC$1003,$C208,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D208  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A208="","",IF(G$2="","", IF(D208="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B208,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D208)))   <- as written in G208  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E208="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B208,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E208))   <- as written in H208  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M208="","",IF(COUNTIF(Countries!$B$1:$H$271,M208)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M208)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L208  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[209]
    A  =Countries!B208   <- as written in A209  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I208   <- as written in B209  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B208,$M$3:$M$1003,0),MATCH(Countries!$C208,$M$3:$M$1003,0)),MATCH(Countries!$D208,$M$3:$M$1003,0)),MATCH(Countries!$E208,$M$3:$M$1003,0)),MATCH(Countries!$F208,$M$3:$M$1003,0)),MATCH(Countries!$G208,$M$3:$M$1003,0)),MATCH(Countries!$H208,$M$3:$M$1003,0)),"X")   <- as written in C209  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C209="X","",INDEX($N$3:$CC$1003,$C209,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D209  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A209="","",IF(G$2="","", IF(D209="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B209,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D209)))   <- as written in G209  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E209="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B209,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E209))   <- as written in H209  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M209="","",IF(COUNTIF(Countries!$B$1:$H$271,M209)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M209)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L209  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[210]
    A  =Countries!B209   <- as written in A210  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I209   <- as written in B210  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B209,$M$3:$M$1003,0),MATCH(Countries!$C209,$M$3:$M$1003,0)),MATCH(Countries!$D209,$M$3:$M$1003,0)),MATCH(Countries!$E209,$M$3:$M$1003,0)),MATCH(Countries!$F209,$M$3:$M$1003,0)),MATCH(Countries!$G209,$M$3:$M$1003,0)),MATCH(Countries!$H209,$M$3:$M$1003,0)),"X")   <- as written in C210  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C210="X","",INDEX($N$3:$CC$1003,$C210,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D210  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A210="","",IF(G$2="","", IF(D210="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B210,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D210)))   <- as written in G210  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E210="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B210,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E210))   <- as written in H210  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M210="","",IF(COUNTIF(Countries!$B$1:$H$271,M210)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M210)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L210  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[211]
    A  =Countries!B210   <- as written in A211  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I210   <- as written in B211  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B210,$M$3:$M$1003,0),MATCH(Countries!$C210,$M$3:$M$1003,0)),MATCH(Countries!$D210,$M$3:$M$1003,0)),MATCH(Countries!$E210,$M$3:$M$1003,0)),MATCH(Countries!$F210,$M$3:$M$1003,0)),MATCH(Countries!$G210,$M$3:$M$1003,0)),MATCH(Countries!$H210,$M$3:$M$1003,0)),"X")   <- as written in C211  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C211="X","",INDEX($N$3:$CC$1003,$C211,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D211  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A211="","",IF(G$2="","", IF(D211="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B211,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D211)))   <- as written in G211  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E211="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B211,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E211))   <- as written in H211  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M211="","",IF(COUNTIF(Countries!$B$1:$H$271,M211)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M211)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L211  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[212]
    A  =Countries!B211   <- as written in A212  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I211   <- as written in B212  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B211,$M$3:$M$1003,0),MATCH(Countries!$C211,$M$3:$M$1003,0)),MATCH(Countries!$D211,$M$3:$M$1003,0)),MATCH(Countries!$E211,$M$3:$M$1003,0)),MATCH(Countries!$F211,$M$3:$M$1003,0)),MATCH(Countries!$G211,$M$3:$M$1003,0)),MATCH(Countries!$H211,$M$3:$M$1003,0)),"X")   <- as written in C212  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C212="X","",INDEX($N$3:$CC$1003,$C212,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D212  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A212="","",IF(G$2="","", IF(D212="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B212,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D212)))   <- as written in G212  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E212="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B212,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E212))   <- as written in H212  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M212="","",IF(COUNTIF(Countries!$B$1:$H$271,M212)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M212)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L212  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[213]
    A  =Countries!B212   <- as written in A213  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I212   <- as written in B213  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B212,$M$3:$M$1003,0),MATCH(Countries!$C212,$M$3:$M$1003,0)),MATCH(Countries!$D212,$M$3:$M$1003,0)),MATCH(Countries!$E212,$M$3:$M$1003,0)),MATCH(Countries!$F212,$M$3:$M$1003,0)),MATCH(Countries!$G212,$M$3:$M$1003,0)),MATCH(Countries!$H212,$M$3:$M$1003,0)),"X")   <- as written in C213  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C213="X","",INDEX($N$3:$CC$1003,$C213,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D213  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A213="","",IF(G$2="","", IF(D213="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B213,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D213)))   <- as written in G213  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E213="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B213,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E213))   <- as written in H213  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M213="","",IF(COUNTIF(Countries!$B$1:$H$271,M213)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M213)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L213  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[214]
    A  =Countries!B213   <- as written in A214  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I213   <- as written in B214  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B213,$M$3:$M$1003,0),MATCH(Countries!$C213,$M$3:$M$1003,0)),MATCH(Countries!$D213,$M$3:$M$1003,0)),MATCH(Countries!$E213,$M$3:$M$1003,0)),MATCH(Countries!$F213,$M$3:$M$1003,0)),MATCH(Countries!$G213,$M$3:$M$1003,0)),MATCH(Countries!$H213,$M$3:$M$1003,0)),"X")   <- as written in C214  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C214="X","",INDEX($N$3:$CC$1003,$C214,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D214  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A214="","",IF(G$2="","", IF(D214="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B214,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D214)))   <- as written in G214  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E214="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B214,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E214))   <- as written in H214  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M214="","",IF(COUNTIF(Countries!$B$1:$H$271,M214)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M214)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L214  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[215]
    A  =Countries!B214   <- as written in A215  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I214   <- as written in B215  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B214,$M$3:$M$1003,0),MATCH(Countries!$C214,$M$3:$M$1003,0)),MATCH(Countries!$D214,$M$3:$M$1003,0)),MATCH(Countries!$E214,$M$3:$M$1003,0)),MATCH(Countries!$F214,$M$3:$M$1003,0)),MATCH(Countries!$G214,$M$3:$M$1003,0)),MATCH(Countries!$H214,$M$3:$M$1003,0)),"X")   <- as written in C215  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C215="X","",INDEX($N$3:$CC$1003,$C215,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D215  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A215="","",IF(G$2="","", IF(D215="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B215,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D215)))   <- as written in G215  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E215="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B215,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E215))   <- as written in H215  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M215="","",IF(COUNTIF(Countries!$B$1:$H$271,M215)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M215)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L215  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[216]
    A  =Countries!B215   <- as written in A216  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I215   <- as written in B216  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B215,$M$3:$M$1003,0),MATCH(Countries!$C215,$M$3:$M$1003,0)),MATCH(Countries!$D215,$M$3:$M$1003,0)),MATCH(Countries!$E215,$M$3:$M$1003,0)),MATCH(Countries!$F215,$M$3:$M$1003,0)),MATCH(Countries!$G215,$M$3:$M$1003,0)),MATCH(Countries!$H215,$M$3:$M$1003,0)),"X")   <- as written in C216  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C216="X","",INDEX($N$3:$CC$1003,$C216,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D216  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A216="","",IF(G$2="","", IF(D216="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B216,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D216)))   <- as written in G216  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E216="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B216,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E216))   <- as written in H216  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M216="","",IF(COUNTIF(Countries!$B$1:$H$271,M216)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M216)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L216  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[217]
    A  =Countries!B216   <- as written in A217  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I216   <- as written in B217  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B216,$M$3:$M$1003,0),MATCH(Countries!$C216,$M$3:$M$1003,0)),MATCH(Countries!$D216,$M$3:$M$1003,0)),MATCH(Countries!$E216,$M$3:$M$1003,0)),MATCH(Countries!$F216,$M$3:$M$1003,0)),MATCH(Countries!$G216,$M$3:$M$1003,0)),MATCH(Countries!$H216,$M$3:$M$1003,0)),"X")   <- as written in C217  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C217="X","",INDEX($N$3:$CC$1003,$C217,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D217  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A217="","",IF(G$2="","", IF(D217="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B217,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D217)))   <- as written in G217  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E217="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B217,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E217))   <- as written in H217  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M217="","",IF(COUNTIF(Countries!$B$1:$H$271,M217)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M217)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L217  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[218]
    A  =Countries!B217   <- as written in A218  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I217   <- as written in B218  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B217,$M$3:$M$1003,0),MATCH(Countries!$C217,$M$3:$M$1003,0)),MATCH(Countries!$D217,$M$3:$M$1003,0)),MATCH(Countries!$E217,$M$3:$M$1003,0)),MATCH(Countries!$F217,$M$3:$M$1003,0)),MATCH(Countries!$G217,$M$3:$M$1003,0)),MATCH(Countries!$H217,$M$3:$M$1003,0)),"X")   <- as written in C218  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C218="X","",INDEX($N$3:$CC$1003,$C218,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D218  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A218="","",IF(G$2="","", IF(D218="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B218,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D218)))   <- as written in G218  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E218="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B218,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E218))   <- as written in H218  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M218="","",IF(COUNTIF(Countries!$B$1:$H$271,M218)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M218)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L218  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[219]
    A  =Countries!B218   <- as written in A219  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I218   <- as written in B219  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B218,$M$3:$M$1003,0),MATCH(Countries!$C218,$M$3:$M$1003,0)),MATCH(Countries!$D218,$M$3:$M$1003,0)),MATCH(Countries!$E218,$M$3:$M$1003,0)),MATCH(Countries!$F218,$M$3:$M$1003,0)),MATCH(Countries!$G218,$M$3:$M$1003,0)),MATCH(Countries!$H218,$M$3:$M$1003,0)),"X")   <- as written in C219  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C219="X","",INDEX($N$3:$CC$1003,$C219,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D219  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A219="","",IF(G$2="","", IF(D219="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B219,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D219)))   <- as written in G219  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E219="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B219,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E219))   <- as written in H219  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M219="","",IF(COUNTIF(Countries!$B$1:$H$271,M219)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M219)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L219  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[220]
    A  =Countries!B219   <- as written in A220  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I219   <- as written in B220  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B219,$M$3:$M$1003,0),MATCH(Countries!$C219,$M$3:$M$1003,0)),MATCH(Countries!$D219,$M$3:$M$1003,0)),MATCH(Countries!$E219,$M$3:$M$1003,0)),MATCH(Countries!$F219,$M$3:$M$1003,0)),MATCH(Countries!$G219,$M$3:$M$1003,0)),MATCH(Countries!$H219,$M$3:$M$1003,0)),"X")   <- as written in C220  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C220="X","",INDEX($N$3:$CC$1003,$C220,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D220  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A220="","",IF(G$2="","", IF(D220="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B220,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D220)))   <- as written in G220  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E220="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B220,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E220))   <- as written in H220  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M220="","",IF(COUNTIF(Countries!$B$1:$H$271,M220)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M220)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L220  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[221]
    A  =Countries!B220   <- as written in A221  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I220   <- as written in B221  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B220,$M$3:$M$1003,0),MATCH(Countries!$C220,$M$3:$M$1003,0)),MATCH(Countries!$D220,$M$3:$M$1003,0)),MATCH(Countries!$E220,$M$3:$M$1003,0)),MATCH(Countries!$F220,$M$3:$M$1003,0)),MATCH(Countries!$G220,$M$3:$M$1003,0)),MATCH(Countries!$H220,$M$3:$M$1003,0)),"X")   <- as written in C221  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C221="X","",INDEX($N$3:$CC$1003,$C221,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D221  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A221="","",IF(G$2="","", IF(D221="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B221,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D221)))   <- as written in G221  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E221="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B221,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E221))   <- as written in H221  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M221="","",IF(COUNTIF(Countries!$B$1:$H$271,M221)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M221)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L221  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[222]
    A  =Countries!B221   <- as written in A222  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I221   <- as written in B222  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B221,$M$3:$M$1003,0),MATCH(Countries!$C221,$M$3:$M$1003,0)),MATCH(Countries!$D221,$M$3:$M$1003,0)),MATCH(Countries!$E221,$M$3:$M$1003,0)),MATCH(Countries!$F221,$M$3:$M$1003,0)),MATCH(Countries!$G221,$M$3:$M$1003,0)),MATCH(Countries!$H221,$M$3:$M$1003,0)),"X")   <- as written in C222  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C222="X","",INDEX($N$3:$CC$1003,$C222,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D222  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A222="","",IF(G$2="","", IF(D222="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B222,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D222)))   <- as written in G222  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E222="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B222,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E222))   <- as written in H222  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M222="","",IF(COUNTIF(Countries!$B$1:$H$271,M222)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M222)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L222  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[223]
    A  =Countries!B222   <- as written in A223  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I222   <- as written in B223  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B222,$M$3:$M$1003,0),MATCH(Countries!$C222,$M$3:$M$1003,0)),MATCH(Countries!$D222,$M$3:$M$1003,0)),MATCH(Countries!$E222,$M$3:$M$1003,0)),MATCH(Countries!$F222,$M$3:$M$1003,0)),MATCH(Countries!$G222,$M$3:$M$1003,0)),MATCH(Countries!$H222,$M$3:$M$1003,0)),"X")   <- as written in C223  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C223="X","",INDEX($N$3:$CC$1003,$C223,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D223  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A223="","",IF(G$2="","", IF(D223="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B223,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D223)))   <- as written in G223  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E223="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B223,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E223))   <- as written in H223  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M223="","",IF(COUNTIF(Countries!$B$1:$H$271,M223)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M223)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L223  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[224]
    A  =Countries!B223   <- as written in A224  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I223   <- as written in B224  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B223,$M$3:$M$1003,0),MATCH(Countries!$C223,$M$3:$M$1003,0)),MATCH(Countries!$D223,$M$3:$M$1003,0)),MATCH(Countries!$E223,$M$3:$M$1003,0)),MATCH(Countries!$F223,$M$3:$M$1003,0)),MATCH(Countries!$G223,$M$3:$M$1003,0)),MATCH(Countries!$H223,$M$3:$M$1003,0)),"X")   <- as written in C224  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C224="X","",INDEX($N$3:$CC$1003,$C224,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D224  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A224="","",IF(G$2="","", IF(D224="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B224,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D224)))   <- as written in G224  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E224="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B224,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E224))   <- as written in H224  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M224="","",IF(COUNTIF(Countries!$B$1:$H$271,M224)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M224)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L224  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[225]
    A  =Countries!B224   <- as written in A225  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I224   <- as written in B225  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B224,$M$3:$M$1003,0),MATCH(Countries!$C224,$M$3:$M$1003,0)),MATCH(Countries!$D224,$M$3:$M$1003,0)),MATCH(Countries!$E224,$M$3:$M$1003,0)),MATCH(Countries!$F224,$M$3:$M$1003,0)),MATCH(Countries!$G224,$M$3:$M$1003,0)),MATCH(Countries!$H224,$M$3:$M$1003,0)),"X")   <- as written in C225  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C225="X","",INDEX($N$3:$CC$1003,$C225,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D225  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A225="","",IF(G$2="","", IF(D225="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B225,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D225)))   <- as written in G225  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E225="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B225,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E225))   <- as written in H225  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M225="","",IF(COUNTIF(Countries!$B$1:$H$271,M225)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M225)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L225  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[226]
    A  =Countries!B225   <- as written in A226  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I225   <- as written in B226  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B225,$M$3:$M$1003,0),MATCH(Countries!$C225,$M$3:$M$1003,0)),MATCH(Countries!$D225,$M$3:$M$1003,0)),MATCH(Countries!$E225,$M$3:$M$1003,0)),MATCH(Countries!$F225,$M$3:$M$1003,0)),MATCH(Countries!$G225,$M$3:$M$1003,0)),MATCH(Countries!$H225,$M$3:$M$1003,0)),"X")   <- as written in C226  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C226="X","",INDEX($N$3:$CC$1003,$C226,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D226  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A226="","",IF(G$2="","", IF(D226="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B226,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D226)))   <- as written in G226  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E226="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B226,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E226))   <- as written in H226  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M226="","",IF(COUNTIF(Countries!$B$1:$H$271,M226)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M226)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L226  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[227]
    A  =Countries!B226   <- as written in A227  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I226   <- as written in B227  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B226,$M$3:$M$1003,0),MATCH(Countries!$C226,$M$3:$M$1003,0)),MATCH(Countries!$D226,$M$3:$M$1003,0)),MATCH(Countries!$E226,$M$3:$M$1003,0)),MATCH(Countries!$F226,$M$3:$M$1003,0)),MATCH(Countries!$G226,$M$3:$M$1003,0)),MATCH(Countries!$H226,$M$3:$M$1003,0)),"X")   <- as written in C227  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C227="X","",INDEX($N$3:$CC$1003,$C227,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D227  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A227="","",IF(G$2="","", IF(D227="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B227,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D227)))   <- as written in G227  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E227="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B227,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E227))   <- as written in H227  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M227="","",IF(COUNTIF(Countries!$B$1:$H$271,M227)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M227)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L227  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[228]
    A  =Countries!B227   <- as written in A228  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I227   <- as written in B228  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B227,$M$3:$M$1003,0),MATCH(Countries!$C227,$M$3:$M$1003,0)),MATCH(Countries!$D227,$M$3:$M$1003,0)),MATCH(Countries!$E227,$M$3:$M$1003,0)),MATCH(Countries!$F227,$M$3:$M$1003,0)),MATCH(Countries!$G227,$M$3:$M$1003,0)),MATCH(Countries!$H227,$M$3:$M$1003,0)),"X")   <- as written in C228  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C228="X","",INDEX($N$3:$CC$1003,$C228,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D228  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A228="","",IF(G$2="","", IF(D228="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B228,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D228)))   <- as written in G228  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E228="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B228,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E228))   <- as written in H228  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M228="","",IF(COUNTIF(Countries!$B$1:$H$271,M228)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M228)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L228  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[229]
    A  =Countries!B228   <- as written in A229  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I228   <- as written in B229  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B228,$M$3:$M$1003,0),MATCH(Countries!$C228,$M$3:$M$1003,0)),MATCH(Countries!$D228,$M$3:$M$1003,0)),MATCH(Countries!$E228,$M$3:$M$1003,0)),MATCH(Countries!$F228,$M$3:$M$1003,0)),MATCH(Countries!$G228,$M$3:$M$1003,0)),MATCH(Countries!$H228,$M$3:$M$1003,0)),"X")   <- as written in C229  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C229="X","",INDEX($N$3:$CC$1003,$C229,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D229  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A229="","",IF(G$2="","", IF(D229="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B229,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D229)))   <- as written in G229  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E229="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B229,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E229))   <- as written in H229  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M229="","",IF(COUNTIF(Countries!$B$1:$H$271,M229)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M229)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L229  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[230]
    A  =Countries!B229   <- as written in A230  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I229   <- as written in B230  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B229,$M$3:$M$1003,0),MATCH(Countries!$C229,$M$3:$M$1003,0)),MATCH(Countries!$D229,$M$3:$M$1003,0)),MATCH(Countries!$E229,$M$3:$M$1003,0)),MATCH(Countries!$F229,$M$3:$M$1003,0)),MATCH(Countries!$G229,$M$3:$M$1003,0)),MATCH(Countries!$H229,$M$3:$M$1003,0)),"X")   <- as written in C230  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C230="X","",INDEX($N$3:$CC$1003,$C230,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D230  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A230="","",IF(G$2="","", IF(D230="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B230,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D230)))   <- as written in G230  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E230="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B230,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E230))   <- as written in H230  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M230="","",IF(COUNTIF(Countries!$B$1:$H$271,M230)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M230)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L230  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[231]
    A  =Countries!B230   <- as written in A231  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I230   <- as written in B231  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B230,$M$3:$M$1003,0),MATCH(Countries!$C230,$M$3:$M$1003,0)),MATCH(Countries!$D230,$M$3:$M$1003,0)),MATCH(Countries!$E230,$M$3:$M$1003,0)),MATCH(Countries!$F230,$M$3:$M$1003,0)),MATCH(Countries!$G230,$M$3:$M$1003,0)),MATCH(Countries!$H230,$M$3:$M$1003,0)),"X")   <- as written in C231  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C231="X","",INDEX($N$3:$CC$1003,$C231,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D231  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A231="","",IF(G$2="","", IF(D231="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B231,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D231)))   <- as written in G231  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E231="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B231,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E231))   <- as written in H231  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M231="","",IF(COUNTIF(Countries!$B$1:$H$271,M231)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M231)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L231  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[232]
    A  =Countries!B231   <- as written in A232  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I231   <- as written in B232  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B231,$M$3:$M$1003,0),MATCH(Countries!$C231,$M$3:$M$1003,0)),MATCH(Countries!$D231,$M$3:$M$1003,0)),MATCH(Countries!$E231,$M$3:$M$1003,0)),MATCH(Countries!$F231,$M$3:$M$1003,0)),MATCH(Countries!$G231,$M$3:$M$1003,0)),MATCH(Countries!$H231,$M$3:$M$1003,0)),"X")   <- as written in C232  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C232="X","",INDEX($N$3:$CC$1003,$C232,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D232  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A232="","",IF(G$2="","", IF(D232="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B232,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D232)))   <- as written in G232  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E232="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B232,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E232))   <- as written in H232  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M232="","",IF(COUNTIF(Countries!$B$1:$H$271,M232)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M232)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L232  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[233]
    A  =Countries!B232   <- as written in A233  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I232   <- as written in B233  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B232,$M$3:$M$1003,0),MATCH(Countries!$C232,$M$3:$M$1003,0)),MATCH(Countries!$D232,$M$3:$M$1003,0)),MATCH(Countries!$E232,$M$3:$M$1003,0)),MATCH(Countries!$F232,$M$3:$M$1003,0)),MATCH(Countries!$G232,$M$3:$M$1003,0)),MATCH(Countries!$H232,$M$3:$M$1003,0)),"X")   <- as written in C233  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C233="X","",INDEX($N$3:$CC$1003,$C233,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D233  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A233="","",IF(G$2="","", IF(D233="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B233,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D233)))   <- as written in G233  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E233="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B233,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E233))   <- as written in H233  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M233="","",IF(COUNTIF(Countries!$B$1:$H$271,M233)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M233)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L233  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[234]
    A  =Countries!B233   <- as written in A234  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I233   <- as written in B234  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B233,$M$3:$M$1003,0),MATCH(Countries!$C233,$M$3:$M$1003,0)),MATCH(Countries!$D233,$M$3:$M$1003,0)),MATCH(Countries!$E233,$M$3:$M$1003,0)),MATCH(Countries!$F233,$M$3:$M$1003,0)),MATCH(Countries!$G233,$M$3:$M$1003,0)),MATCH(Countries!$H233,$M$3:$M$1003,0)),"X")   <- as written in C234  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C234="X","",INDEX($N$3:$CC$1003,$C234,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D234  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A234="","",IF(G$2="","", IF(D234="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B234,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D234)))   <- as written in G234  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E234="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B234,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E234))   <- as written in H234  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M234="","",IF(COUNTIF(Countries!$B$1:$H$271,M234)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M234)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L234  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[235]
    A  =Countries!B234   <- as written in A235  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I234   <- as written in B235  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B234,$M$3:$M$1003,0),MATCH(Countries!$C234,$M$3:$M$1003,0)),MATCH(Countries!$D234,$M$3:$M$1003,0)),MATCH(Countries!$E234,$M$3:$M$1003,0)),MATCH(Countries!$F234,$M$3:$M$1003,0)),MATCH(Countries!$G234,$M$3:$M$1003,0)),MATCH(Countries!$H234,$M$3:$M$1003,0)),"X")   <- as written in C235  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C235="X","",INDEX($N$3:$CC$1003,$C235,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D235  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A235="","",IF(G$2="","", IF(D235="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B235,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D235)))   <- as written in G235  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E235="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B235,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E235))   <- as written in H235  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M235="","",IF(COUNTIF(Countries!$B$1:$H$271,M235)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M235)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L235  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[236]
    A  =Countries!B235   <- as written in A236  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I235   <- as written in B236  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B235,$M$3:$M$1003,0),MATCH(Countries!$C235,$M$3:$M$1003,0)),MATCH(Countries!$D235,$M$3:$M$1003,0)),MATCH(Countries!$E235,$M$3:$M$1003,0)),MATCH(Countries!$F235,$M$3:$M$1003,0)),MATCH(Countries!$G235,$M$3:$M$1003,0)),MATCH(Countries!$H235,$M$3:$M$1003,0)),"X")   <- as written in C236  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C236="X","",INDEX($N$3:$CC$1003,$C236,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D236  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A236="","",IF(G$2="","", IF(D236="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B236,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D236)))   <- as written in G236  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E236="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B236,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E236))   <- as written in H236  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M236="","",IF(COUNTIF(Countries!$B$1:$H$271,M236)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M236)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L236  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[237]
    A  =Countries!B236   <- as written in A237  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I236   <- as written in B237  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B236,$M$3:$M$1003,0),MATCH(Countries!$C236,$M$3:$M$1003,0)),MATCH(Countries!$D236,$M$3:$M$1003,0)),MATCH(Countries!$E236,$M$3:$M$1003,0)),MATCH(Countries!$F236,$M$3:$M$1003,0)),MATCH(Countries!$G236,$M$3:$M$1003,0)),MATCH(Countries!$H236,$M$3:$M$1003,0)),"X")   <- as written in C237  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C237="X","",INDEX($N$3:$CC$1003,$C237,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D237  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A237="","",IF(G$2="","", IF(D237="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B237,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D237)))   <- as written in G237  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E237="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B237,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E237))   <- as written in H237  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M237="","",IF(COUNTIF(Countries!$B$1:$H$271,M237)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M237)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L237  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[238]
    A  =Countries!B237   <- as written in A238  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I237   <- as written in B238  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B237,$M$3:$M$1003,0),MATCH(Countries!$C237,$M$3:$M$1003,0)),MATCH(Countries!$D237,$M$3:$M$1003,0)),MATCH(Countries!$E237,$M$3:$M$1003,0)),MATCH(Countries!$F237,$M$3:$M$1003,0)),MATCH(Countries!$G237,$M$3:$M$1003,0)),MATCH(Countries!$H237,$M$3:$M$1003,0)),"X")   <- as written in C238  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C238="X","",INDEX($N$3:$CC$1003,$C238,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D238  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A238="","",IF(G$2="","", IF(D238="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B238,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D238)))   <- as written in G238  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E238="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B238,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E238))   <- as written in H238  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M238="","",IF(COUNTIF(Countries!$B$1:$H$271,M238)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M238)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L238  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[239]
    A  =Countries!B238   <- as written in A239  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I238   <- as written in B239  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B238,$M$3:$M$1003,0),MATCH(Countries!$C238,$M$3:$M$1003,0)),MATCH(Countries!$D238,$M$3:$M$1003,0)),MATCH(Countries!$E238,$M$3:$M$1003,0)),MATCH(Countries!$F238,$M$3:$M$1003,0)),MATCH(Countries!$G238,$M$3:$M$1003,0)),MATCH(Countries!$H238,$M$3:$M$1003,0)),"X")   <- as written in C239  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C239="X","",INDEX($N$3:$CC$1003,$C239,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D239  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A239="","",IF(G$2="","", IF(D239="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B239,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D239)))   <- as written in G239  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E239="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B239,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E239))   <- as written in H239  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M239="","",IF(COUNTIF(Countries!$B$1:$H$271,M239)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M239)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L239  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[240]
    A  =Countries!B239   <- as written in A240  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I239   <- as written in B240  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B239,$M$3:$M$1003,0),MATCH(Countries!$C239,$M$3:$M$1003,0)),MATCH(Countries!$D239,$M$3:$M$1003,0)),MATCH(Countries!$E239,$M$3:$M$1003,0)),MATCH(Countries!$F239,$M$3:$M$1003,0)),MATCH(Countries!$G239,$M$3:$M$1003,0)),MATCH(Countries!$H239,$M$3:$M$1003,0)),"X")   <- as written in C240  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C240="X","",INDEX($N$3:$CC$1003,$C240,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D240  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A240="","",IF(G$2="","", IF(D240="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B240,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D240)))   <- as written in G240  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E240="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B240,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E240))   <- as written in H240  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M240="","",IF(COUNTIF(Countries!$B$1:$H$271,M240)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M240)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L240  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[241]
    A  =Countries!B240   <- as written in A241  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I240   <- as written in B241  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B240,$M$3:$M$1003,0),MATCH(Countries!$C240,$M$3:$M$1003,0)),MATCH(Countries!$D240,$M$3:$M$1003,0)),MATCH(Countries!$E240,$M$3:$M$1003,0)),MATCH(Countries!$F240,$M$3:$M$1003,0)),MATCH(Countries!$G240,$M$3:$M$1003,0)),MATCH(Countries!$H240,$M$3:$M$1003,0)),"X")   <- as written in C241  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C241="X","",INDEX($N$3:$CC$1003,$C241,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D241  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A241="","",IF(G$2="","", IF(D241="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B241,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D241)))   <- as written in G241  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E241="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B241,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E241))   <- as written in H241  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M241="","",IF(COUNTIF(Countries!$B$1:$H$271,M241)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M241)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L241  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[242]
    A  =Countries!B241   <- as written in A242  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I241   <- as written in B242  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B241,$M$3:$M$1003,0),MATCH(Countries!$C241,$M$3:$M$1003,0)),MATCH(Countries!$D241,$M$3:$M$1003,0)),MATCH(Countries!$E241,$M$3:$M$1003,0)),MATCH(Countries!$F241,$M$3:$M$1003,0)),MATCH(Countries!$G241,$M$3:$M$1003,0)),MATCH(Countries!$H241,$M$3:$M$1003,0)),"X")   <- as written in C242  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C242="X","",INDEX($N$3:$CC$1003,$C242,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D242  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A242="","",IF(G$2="","", IF(D242="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B242,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D242)))   <- as written in G242  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E242="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B242,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E242))   <- as written in H242  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M242="","",IF(COUNTIF(Countries!$B$1:$H$271,M242)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M242)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L242  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[243]
    A  =Countries!B242   <- as written in A243  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I242   <- as written in B243  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B242,$M$3:$M$1003,0),MATCH(Countries!$C242,$M$3:$M$1003,0)),MATCH(Countries!$D242,$M$3:$M$1003,0)),MATCH(Countries!$E242,$M$3:$M$1003,0)),MATCH(Countries!$F242,$M$3:$M$1003,0)),MATCH(Countries!$G242,$M$3:$M$1003,0)),MATCH(Countries!$H242,$M$3:$M$1003,0)),"X")   <- as written in C243  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C243="X","",INDEX($N$3:$CC$1003,$C243,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D243  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A243="","",IF(G$2="","", IF(D243="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B243,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D243)))   <- as written in G243  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E243="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B243,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E243))   <- as written in H243  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M243="","",IF(COUNTIF(Countries!$B$1:$H$271,M243)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M243)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L243  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[244]
    A  =Countries!B243   <- as written in A244  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I243   <- as written in B244  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B243,$M$3:$M$1003,0),MATCH(Countries!$C243,$M$3:$M$1003,0)),MATCH(Countries!$D243,$M$3:$M$1003,0)),MATCH(Countries!$E243,$M$3:$M$1003,0)),MATCH(Countries!$F243,$M$3:$M$1003,0)),MATCH(Countries!$G243,$M$3:$M$1003,0)),MATCH(Countries!$H243,$M$3:$M$1003,0)),"X")   <- as written in C244  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C244="X","",INDEX($N$3:$CC$1003,$C244,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D244  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A244="","",IF(G$2="","", IF(D244="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B244,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D244)))   <- as written in G244  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E244="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B244,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E244))   <- as written in H244  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M244="","",IF(COUNTIF(Countries!$B$1:$H$271,M244)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M244)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L244  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[245]
    A  =Countries!B244   <- as written in A245  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I244   <- as written in B245  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B244,$M$3:$M$1003,0),MATCH(Countries!$C244,$M$3:$M$1003,0)),MATCH(Countries!$D244,$M$3:$M$1003,0)),MATCH(Countries!$E244,$M$3:$M$1003,0)),MATCH(Countries!$F244,$M$3:$M$1003,0)),MATCH(Countries!$G244,$M$3:$M$1003,0)),MATCH(Countries!$H244,$M$3:$M$1003,0)),"X")   <- as written in C245  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C245="X","",INDEX($N$3:$CC$1003,$C245,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D245  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A245="","",IF(G$2="","", IF(D245="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B245,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D245)))   <- as written in G245  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E245="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B245,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E245))   <- as written in H245  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M245="","",IF(COUNTIF(Countries!$B$1:$H$271,M245)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M245)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L245  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[246]
    A  =Countries!B245   <- as written in A246  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I245   <- as written in B246  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B245,$M$3:$M$1003,0),MATCH(Countries!$C245,$M$3:$M$1003,0)),MATCH(Countries!$D245,$M$3:$M$1003,0)),MATCH(Countries!$E245,$M$3:$M$1003,0)),MATCH(Countries!$F245,$M$3:$M$1003,0)),MATCH(Countries!$G245,$M$3:$M$1003,0)),MATCH(Countries!$H245,$M$3:$M$1003,0)),"X")   <- as written in C246  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C246="X","",INDEX($N$3:$CC$1003,$C246,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D246  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A246="","",IF(G$2="","", IF(D246="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B246,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D246)))   <- as written in G246  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E246="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B246,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E246))   <- as written in H246  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M246="","",IF(COUNTIF(Countries!$B$1:$H$271,M246)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M246)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L246  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[247]
    A  =Countries!B246   <- as written in A247  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I246   <- as written in B247  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B246,$M$3:$M$1003,0),MATCH(Countries!$C246,$M$3:$M$1003,0)),MATCH(Countries!$D246,$M$3:$M$1003,0)),MATCH(Countries!$E246,$M$3:$M$1003,0)),MATCH(Countries!$F246,$M$3:$M$1003,0)),MATCH(Countries!$G246,$M$3:$M$1003,0)),MATCH(Countries!$H246,$M$3:$M$1003,0)),"X")   <- as written in C247  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C247="X","",INDEX($N$3:$CC$1003,$C247,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D247  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A247="","",IF(G$2="","", IF(D247="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B247,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D247)))   <- as written in G247  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E247="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B247,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E247))   <- as written in H247  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M247="","",IF(COUNTIF(Countries!$B$1:$H$271,M247)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M247)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L247  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[248]
    A  =Countries!B247   <- as written in A248  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I247   <- as written in B248  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B247,$M$3:$M$1003,0),MATCH(Countries!$C247,$M$3:$M$1003,0)),MATCH(Countries!$D247,$M$3:$M$1003,0)),MATCH(Countries!$E247,$M$3:$M$1003,0)),MATCH(Countries!$F247,$M$3:$M$1003,0)),MATCH(Countries!$G247,$M$3:$M$1003,0)),MATCH(Countries!$H247,$M$3:$M$1003,0)),"X")   <- as written in C248  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C248="X","",INDEX($N$3:$CC$1003,$C248,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D248  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A248="","",IF(G$2="","", IF(D248="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B248,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D248)))   <- as written in G248  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E248="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B248,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E248))   <- as written in H248  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M248="","",IF(COUNTIF(Countries!$B$1:$H$271,M248)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M248)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L248  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[249]
    A  =Countries!B248   <- as written in A249  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I248   <- as written in B249  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B248,$M$3:$M$1003,0),MATCH(Countries!$C248,$M$3:$M$1003,0)),MATCH(Countries!$D248,$M$3:$M$1003,0)),MATCH(Countries!$E248,$M$3:$M$1003,0)),MATCH(Countries!$F248,$M$3:$M$1003,0)),MATCH(Countries!$G248,$M$3:$M$1003,0)),MATCH(Countries!$H248,$M$3:$M$1003,0)),"X")   <- as written in C249  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C249="X","",INDEX($N$3:$CC$1003,$C249,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D249  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A249="","",IF(G$2="","", IF(D249="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B249,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D249)))   <- as written in G249  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E249="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B249,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E249))   <- as written in H249  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M249="","",IF(COUNTIF(Countries!$B$1:$H$271,M249)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M249)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L249  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[250]
    A  =Countries!B249   <- as written in A250  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I249   <- as written in B250  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B249,$M$3:$M$1003,0),MATCH(Countries!$C249,$M$3:$M$1003,0)),MATCH(Countries!$D249,$M$3:$M$1003,0)),MATCH(Countries!$E249,$M$3:$M$1003,0)),MATCH(Countries!$F249,$M$3:$M$1003,0)),MATCH(Countries!$G249,$M$3:$M$1003,0)),MATCH(Countries!$H249,$M$3:$M$1003,0)),"X")   <- as written in C250  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C250="X","",INDEX($N$3:$CC$1003,$C250,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D250  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A250="","",IF(G$2="","", IF(D250="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B250,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D250)))   <- as written in G250  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E250="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B250,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E250))   <- as written in H250  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M250="","",IF(COUNTIF(Countries!$B$1:$H$271,M250)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M250)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L250  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[251]
    A  =Countries!B250   <- as written in A251  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I250   <- as written in B251  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B250,$M$3:$M$1003,0),MATCH(Countries!$C250,$M$3:$M$1003,0)),MATCH(Countries!$D250,$M$3:$M$1003,0)),MATCH(Countries!$E250,$M$3:$M$1003,0)),MATCH(Countries!$F250,$M$3:$M$1003,0)),MATCH(Countries!$G250,$M$3:$M$1003,0)),MATCH(Countries!$H250,$M$3:$M$1003,0)),"X")   <- as written in C251  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C251="X","",INDEX($N$3:$CC$1003,$C251,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D251  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A251="","",IF(G$2="","", IF(D251="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B251,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D251)))   <- as written in G251  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E251="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B251,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E251))   <- as written in H251  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M251="","",IF(COUNTIF(Countries!$B$1:$H$271,M251)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M251)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L251  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[252]
    A  =Countries!B251   <- as written in A252  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I251   <- as written in B252  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B251,$M$3:$M$1003,0),MATCH(Countries!$C251,$M$3:$M$1003,0)),MATCH(Countries!$D251,$M$3:$M$1003,0)),MATCH(Countries!$E251,$M$3:$M$1003,0)),MATCH(Countries!$F251,$M$3:$M$1003,0)),MATCH(Countries!$G251,$M$3:$M$1003,0)),MATCH(Countries!$H251,$M$3:$M$1003,0)),"X")   <- as written in C252  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C252="X","",INDEX($N$3:$CC$1003,$C252,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D252  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A252="","",IF(G$2="","", IF(D252="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B252,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D252)))   <- as written in G252  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E252="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B252,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E252))   <- as written in H252  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M252="","",IF(COUNTIF(Countries!$B$1:$H$271,M252)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M252)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L252  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[253]
    A  =Countries!B252   <- as written in A253  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I252   <- as written in B253  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B252,$M$3:$M$1003,0),MATCH(Countries!$C252,$M$3:$M$1003,0)),MATCH(Countries!$D252,$M$3:$M$1003,0)),MATCH(Countries!$E252,$M$3:$M$1003,0)),MATCH(Countries!$F252,$M$3:$M$1003,0)),MATCH(Countries!$G252,$M$3:$M$1003,0)),MATCH(Countries!$H252,$M$3:$M$1003,0)),"X")   <- as written in C253  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C253="X","",INDEX($N$3:$CC$1003,$C253,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D253  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A253="","",IF(G$2="","", IF(D253="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B253,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D253)))   <- as written in G253  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E253="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B253,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E253))   <- as written in H253  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M253="","",IF(COUNTIF(Countries!$B$1:$H$271,M253)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M253)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L253  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[254]
    A  =Countries!B253   <- as written in A254  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I253   <- as written in B254  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B253,$M$3:$M$1003,0),MATCH(Countries!$C253,$M$3:$M$1003,0)),MATCH(Countries!$D253,$M$3:$M$1003,0)),MATCH(Countries!$E253,$M$3:$M$1003,0)),MATCH(Countries!$F253,$M$3:$M$1003,0)),MATCH(Countries!$G253,$M$3:$M$1003,0)),MATCH(Countries!$H253,$M$3:$M$1003,0)),"X")   <- as written in C254  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C254="X","",INDEX($N$3:$CC$1003,$C254,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D254  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A254="","",IF(G$2="","", IF(D254="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B254,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D254)))   <- as written in G254  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E254="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B254,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E254))   <- as written in H254  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M254="","",IF(COUNTIF(Countries!$B$1:$H$271,M254)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M254)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L254  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[255]
    A  =Countries!B254   <- as written in A255  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I254   <- as written in B255  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B254,$M$3:$M$1003,0),MATCH(Countries!$C254,$M$3:$M$1003,0)),MATCH(Countries!$D254,$M$3:$M$1003,0)),MATCH(Countries!$E254,$M$3:$M$1003,0)),MATCH(Countries!$F254,$M$3:$M$1003,0)),MATCH(Countries!$G254,$M$3:$M$1003,0)),MATCH(Countries!$H254,$M$3:$M$1003,0)),"X")   <- as written in C255  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C255="X","",INDEX($N$3:$CC$1003,$C255,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D255  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A255="","",IF(G$2="","", IF(D255="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B255,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D255)))   <- as written in G255  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E255="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B255,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E255))   <- as written in H255  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M255="","",IF(COUNTIF(Countries!$B$1:$H$271,M255)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M255)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L255  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[256]
    A  =Countries!B255   <- as written in A256  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I255   <- as written in B256  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B255,$M$3:$M$1003,0),MATCH(Countries!$C255,$M$3:$M$1003,0)),MATCH(Countries!$D255,$M$3:$M$1003,0)),MATCH(Countries!$E255,$M$3:$M$1003,0)),MATCH(Countries!$F255,$M$3:$M$1003,0)),MATCH(Countries!$G255,$M$3:$M$1003,0)),MATCH(Countries!$H255,$M$3:$M$1003,0)),"X")   <- as written in C256  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C256="X","",INDEX($N$3:$CC$1003,$C256,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D256  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A256="","",IF(G$2="","", IF(D256="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B256,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D256)))   <- as written in G256  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E256="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B256,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E256))   <- as written in H256  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M256="","",IF(COUNTIF(Countries!$B$1:$H$271,M256)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M256)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L256  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[257]
    A  =Countries!B256   <- as written in A257  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I256   <- as written in B257  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B256,$M$3:$M$1003,0),MATCH(Countries!$C256,$M$3:$M$1003,0)),MATCH(Countries!$D256,$M$3:$M$1003,0)),MATCH(Countries!$E256,$M$3:$M$1003,0)),MATCH(Countries!$F256,$M$3:$M$1003,0)),MATCH(Countries!$G256,$M$3:$M$1003,0)),MATCH(Countries!$H256,$M$3:$M$1003,0)),"X")   <- as written in C257  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C257="X","",INDEX($N$3:$CC$1003,$C257,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D257  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A257="","",IF(G$2="","", IF(D257="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B257,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D257)))   <- as written in G257  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E257="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B257,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E257))   <- as written in H257  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M257="","",IF(COUNTIF(Countries!$B$1:$H$271,M257)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M257)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L257  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[258]
    A  =Countries!B257   <- as written in A258  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I257   <- as written in B258  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B257,$M$3:$M$1003,0),MATCH(Countries!$C257,$M$3:$M$1003,0)),MATCH(Countries!$D257,$M$3:$M$1003,0)),MATCH(Countries!$E257,$M$3:$M$1003,0)),MATCH(Countries!$F257,$M$3:$M$1003,0)),MATCH(Countries!$G257,$M$3:$M$1003,0)),MATCH(Countries!$H257,$M$3:$M$1003,0)),"X")   <- as written in C258  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C258="X","",INDEX($N$3:$CC$1003,$C258,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D258  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A258="","",IF(G$2="","", IF(D258="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B258,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D258)))   <- as written in G258  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E258="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B258,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E258))   <- as written in H258  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M258="","",IF(COUNTIF(Countries!$B$1:$H$271,M258)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M258)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L258  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[259]
    A  =Countries!B258   <- as written in A259  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I258   <- as written in B259  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B258,$M$3:$M$1003,0),MATCH(Countries!$C258,$M$3:$M$1003,0)),MATCH(Countries!$D258,$M$3:$M$1003,0)),MATCH(Countries!$E258,$M$3:$M$1003,0)),MATCH(Countries!$F258,$M$3:$M$1003,0)),MATCH(Countries!$G258,$M$3:$M$1003,0)),MATCH(Countries!$H258,$M$3:$M$1003,0)),"X")   <- as written in C259  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C259="X","",INDEX($N$3:$CC$1003,$C259,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D259  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A259="","",IF(G$2="","", IF(D259="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B259,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D259)))   <- as written in G259  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E259="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B259,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E259))   <- as written in H259  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M259="","",IF(COUNTIF(Countries!$B$1:$H$271,M259)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M259)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L259  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[260]
    A  =Countries!B259   <- as written in A260  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I259   <- as written in B260  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B259,$M$3:$M$1003,0),MATCH(Countries!$C259,$M$3:$M$1003,0)),MATCH(Countries!$D259,$M$3:$M$1003,0)),MATCH(Countries!$E259,$M$3:$M$1003,0)),MATCH(Countries!$F259,$M$3:$M$1003,0)),MATCH(Countries!$G259,$M$3:$M$1003,0)),MATCH(Countries!$H259,$M$3:$M$1003,0)),"X")   <- as written in C260  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C260="X","",INDEX($N$3:$CC$1003,$C260,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D260  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A260="","",IF(G$2="","", IF(D260="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B260,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D260)))   <- as written in G260  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E260="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B260,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E260))   <- as written in H260  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M260="","",IF(COUNTIF(Countries!$B$1:$H$271,M260)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M260)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L260  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[261]
    A  =Countries!B260   <- as written in A261  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I260   <- as written in B261  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B260,$M$3:$M$1003,0),MATCH(Countries!$C260,$M$3:$M$1003,0)),MATCH(Countries!$D260,$M$3:$M$1003,0)),MATCH(Countries!$E260,$M$3:$M$1003,0)),MATCH(Countries!$F260,$M$3:$M$1003,0)),MATCH(Countries!$G260,$M$3:$M$1003,0)),MATCH(Countries!$H260,$M$3:$M$1003,0)),"X")   <- as written in C261  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C261="X","",INDEX($N$3:$CC$1003,$C261,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D261  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A261="","",IF(G$2="","", IF(D261="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B261,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D261)))   <- as written in G261  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E261="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B261,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E261))   <- as written in H261  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M261="","",IF(COUNTIF(Countries!$B$1:$H$271,M261)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M261)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L261  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[262]
    A  =Countries!B261   <- as written in A262  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I261   <- as written in B262  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B261,$M$3:$M$1003,0),MATCH(Countries!$C261,$M$3:$M$1003,0)),MATCH(Countries!$D261,$M$3:$M$1003,0)),MATCH(Countries!$E261,$M$3:$M$1003,0)),MATCH(Countries!$F261,$M$3:$M$1003,0)),MATCH(Countries!$G261,$M$3:$M$1003,0)),MATCH(Countries!$H261,$M$3:$M$1003,0)),"X")   <- as written in C262  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C262="X","",INDEX($N$3:$CC$1003,$C262,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D262  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A262="","",IF(G$2="","", IF(D262="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B262,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D262)))   <- as written in G262  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E262="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B262,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E262))   <- as written in H262  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M262="","",IF(COUNTIF(Countries!$B$1:$H$271,M262)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M262)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L262  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[263]
    A  =Countries!B262   <- as written in A263  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I262   <- as written in B263  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B262,$M$3:$M$1003,0),MATCH(Countries!$C262,$M$3:$M$1003,0)),MATCH(Countries!$D262,$M$3:$M$1003,0)),MATCH(Countries!$E262,$M$3:$M$1003,0)),MATCH(Countries!$F262,$M$3:$M$1003,0)),MATCH(Countries!$G262,$M$3:$M$1003,0)),MATCH(Countries!$H262,$M$3:$M$1003,0)),"X")   <- as written in C263  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C263="X","",INDEX($N$3:$CC$1003,$C263,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D263  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A263="","",IF(G$2="","", IF(D263="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B263,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D263)))   <- as written in G263  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E263="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B263,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E263))   <- as written in H263  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M263="","",IF(COUNTIF(Countries!$B$1:$H$271,M263)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M263)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L263  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[264]
    A  =Countries!B263   <- as written in A264  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I263   <- as written in B264  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B263,$M$3:$M$1003,0),MATCH(Countries!$C263,$M$3:$M$1003,0)),MATCH(Countries!$D263,$M$3:$M$1003,0)),MATCH(Countries!$E263,$M$3:$M$1003,0)),MATCH(Countries!$F263,$M$3:$M$1003,0)),MATCH(Countries!$G263,$M$3:$M$1003,0)),MATCH(Countries!$H263,$M$3:$M$1003,0)),"X")   <- as written in C264  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C264="X","",INDEX($N$3:$CC$1003,$C264,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D264  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A264="","",IF(G$2="","", IF(D264="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B264,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D264)))   <- as written in G264  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E264="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B264,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E264))   <- as written in H264  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M264="","",IF(COUNTIF(Countries!$B$1:$H$271,M264)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M264)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L264  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[265]
    A  =Countries!B264   <- as written in A265  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I264   <- as written in B265  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B264,$M$3:$M$1003,0),MATCH(Countries!$C264,$M$3:$M$1003,0)),MATCH(Countries!$D264,$M$3:$M$1003,0)),MATCH(Countries!$E264,$M$3:$M$1003,0)),MATCH(Countries!$F264,$M$3:$M$1003,0)),MATCH(Countries!$G264,$M$3:$M$1003,0)),MATCH(Countries!$H264,$M$3:$M$1003,0)),"X")   <- as written in C265  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C265="X","",INDEX($N$3:$CC$1003,$C265,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D265  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A265="","",IF(G$2="","", IF(D265="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B265,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D265)))   <- as written in G265  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E265="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B265,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E265))   <- as written in H265  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M265="","",IF(COUNTIF(Countries!$B$1:$H$271,M265)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M265)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L265  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[266]
    A  =Countries!B265   <- as written in A266  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I265   <- as written in B266  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B265,$M$3:$M$1003,0),MATCH(Countries!$C265,$M$3:$M$1003,0)),MATCH(Countries!$D265,$M$3:$M$1003,0)),MATCH(Countries!$E265,$M$3:$M$1003,0)),MATCH(Countries!$F265,$M$3:$M$1003,0)),MATCH(Countries!$G265,$M$3:$M$1003,0)),MATCH(Countries!$H265,$M$3:$M$1003,0)),"X")   <- as written in C266  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C266="X","",INDEX($N$3:$CC$1003,$C266,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D266  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A266="","",IF(G$2="","", IF(D266="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B266,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D266)))   <- as written in G266  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E266="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B266,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E266))   <- as written in H266  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M266="","",IF(COUNTIF(Countries!$B$1:$H$271,M266)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M266)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L266  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[267]
    A  =Countries!B266   <- as written in A267  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I266   <- as written in B267  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B266,$M$3:$M$1003,0),MATCH(Countries!$C266,$M$3:$M$1003,0)),MATCH(Countries!$D266,$M$3:$M$1003,0)),MATCH(Countries!$E266,$M$3:$M$1003,0)),MATCH(Countries!$F266,$M$3:$M$1003,0)),MATCH(Countries!$G266,$M$3:$M$1003,0)),MATCH(Countries!$H266,$M$3:$M$1003,0)),"X")   <- as written in C267  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C267="X","",INDEX($N$3:$CC$1003,$C267,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D267  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A267="","",IF(G$2="","", IF(D267="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B267,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D267)))   <- as written in G267  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E267="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B267,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E267))   <- as written in H267  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M267="","",IF(COUNTIF(Countries!$B$1:$H$271,M267)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M267)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L267  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[268]
    A  =Countries!B267   <- as written in A268  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I267   <- as written in B268  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B267,$M$3:$M$1003,0),MATCH(Countries!$C267,$M$3:$M$1003,0)),MATCH(Countries!$D267,$M$3:$M$1003,0)),MATCH(Countries!$E267,$M$3:$M$1003,0)),MATCH(Countries!$F267,$M$3:$M$1003,0)),MATCH(Countries!$G267,$M$3:$M$1003,0)),MATCH(Countries!$H267,$M$3:$M$1003,0)),"X")   <- as written in C268  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C268="X","",INDEX($N$3:$CC$1003,$C268,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D268  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A268="","",IF(G$2="","", IF(D268="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B268,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D268)))   <- as written in G268  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E268="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B268,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E268))   <- as written in H268  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M268="","",IF(COUNTIF(Countries!$B$1:$H$271,M268)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M268)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L268  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[269]
    A  =Countries!B268   <- as written in A269  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I268   <- as written in B269  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B268,$M$3:$M$1003,0),MATCH(Countries!$C268,$M$3:$M$1003,0)),MATCH(Countries!$D268,$M$3:$M$1003,0)),MATCH(Countries!$E268,$M$3:$M$1003,0)),MATCH(Countries!$F268,$M$3:$M$1003,0)),MATCH(Countries!$G268,$M$3:$M$1003,0)),MATCH(Countries!$H268,$M$3:$M$1003,0)),"X")   <- as written in C269  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C269="X","",INDEX($N$3:$CC$1003,$C269,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D269  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A269="","",IF(G$2="","", IF(D269="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B269,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D269)))   <- as written in G269  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E269="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B269,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E269))   <- as written in H269  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M269="","",IF(COUNTIF(Countries!$B$1:$H$271,M269)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M269)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L269  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[270]
    A  =Countries!B269   <- as written in A270  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I269   <- as written in B270  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B269,$M$3:$M$1003,0),MATCH(Countries!$C269,$M$3:$M$1003,0)),MATCH(Countries!$D269,$M$3:$M$1003,0)),MATCH(Countries!$E269,$M$3:$M$1003,0)),MATCH(Countries!$F269,$M$3:$M$1003,0)),MATCH(Countries!$G269,$M$3:$M$1003,0)),MATCH(Countries!$H269,$M$3:$M$1003,0)),"X")   <- as written in C270  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C270="X","",INDEX($N$3:$CC$1003,$C270,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D270  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A270="","",IF(G$2="","", IF(D270="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B270,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D270)))   <- as written in G270  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E270="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B270,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E270))   <- as written in H270  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M270="","",IF(COUNTIF(Countries!$B$1:$H$271,M270)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M270)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L270  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[271]
    A  =Countries!B270   <- as written in A271  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I270   <- as written in B271  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B270,$M$3:$M$1003,0),MATCH(Countries!$C270,$M$3:$M$1003,0)),MATCH(Countries!$D270,$M$3:$M$1003,0)),MATCH(Countries!$E270,$M$3:$M$1003,0)),MATCH(Countries!$F270,$M$3:$M$1003,0)),MATCH(Countries!$G270,$M$3:$M$1003,0)),MATCH(Countries!$H270,$M$3:$M$1003,0)),"X")   <- as written in C271  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C271="X","",INDEX($N$3:$CC$1003,$C271,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D271  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A271="","",IF(G$2="","", IF(D271="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B271,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D271)))   <- as written in G271  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E271="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B271,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E271))   <- as written in H271  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M271="","",IF(COUNTIF(Countries!$B$1:$H$271,M271)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M271)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L271  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[272]
    A  =Countries!B271   <- as written in A272  (pattern 1 of 7 in this row)
        values: A=
    B  =Countries!I271   <- as written in B272  (pattern 2 of 7 in this row)
        values: B=
    C  =IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(IFERROR(MATCH(Countries!$B271,$M$3:$M$1003,0),MATCH(Countries!$C271,$M$3:$M$1003,0)),MATCH(Countries!$D271,$M$3:$M$1003,0)),MATCH(Countries!$E271,$M$3:$M$1003,0)),MATCH(Countries!$F271,$M$3:$M$1003,0)),MATCH(Countries!$G271,$M$3:$M$1003,0)),MATCH(Countries!$H271,$M$3:$M$1003,0)),"X")   <- as written in C272  (pattern 3 of 7 in this row)
        values: C=X
    D:F  =IF(G$2="","",IF($C272="X","",INDEX($N$3:$CC$1003,$C272,MATCH(G$2,$N$2:$CC$2,0))))   <- as written in D272  (pattern 4 of 7 in this row)
        values: D=, E=, F=
    G  =IF(A272="","",IF(G$2="","", IF(D272="",IF($K$16="Use global average",D$276,IF($K$16="Use regional average",INDEX(D$280:D$296,MATCH($B272,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",D$277,"Fill out I16"))))), D272)))   <- as written in G272  (pattern 5 of 7 in this row)  fmt [$$]#,##0
        values: G=
    H:I  =IF(H$2="","", IF(E272="",IF($K$16="Use global average",E$276,IF($K$16="Use regional average",INDEX(E$280:E$296,MATCH($B272,$B$280:$B$296,0)),IF($K$16="Leave blank","",IF($K$16="Fill with zeros", 0,IF($K$16="Use global median",E$277,"Fill out I16"))))), E272))   <- as written in H272  (pattern 6 of 7 in this row)
        values: H=, I=
    L  =IF(M272="","",IF(COUNTIF(Countries!$B$1:$H$271,M272)>0,"",IF(COUNTIF(Countries!$M$1:$S$271,M272)>0,"Not a country","ERROR – NOT LISTED. Add alt spelling to ''Countries'' tab")))   <- as written in L272  (pattern 7 of 7 in this row)
        values: L=
    J:K  EMPTY (no value, no formula)
[276] B="GLOBAL AVERAGE"
    D:F  =IF(D$2="","",AVERAGE(D$3:D$199))   <- as written in D276  fmt [$$]#,##0
        values: D=16228.26431, E=, F=
[277] B="Global median"
    D:F  =IF(D$2="","",MEDIAN(D$3:D$199))   <- as written in D277  fmt [$$]#,##0
        values: D=8883.287219, E=, F=
[279] B="REGIONAL AVERAGES"
[280] B="Australia"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B280, D$3:D$275),D$276))   <- as written in D280  fmt #,##0.00
        values: D=46966.2632, E=, F=
[281] B="Caribbean"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B281, D$3:D$275),D$276))   <- as written in D281  fmt #,##0.00
        values: D=12713.17965, E=, F=
[282] B="Central Asia"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B282, D$3:D$275),D$276))   <- as written in D282  fmt #,##0.00
        values: D=5937.158434, E=, F=
[283] B="East Asia"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B283, D$3:D$275),D$276))   <- as written in D283  fmt #,##0.00
        values: D=23032.43722, E=, F=
[284] B="Europe"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B284, D$3:D$275),D$276))   <- as written in D284  fmt #,##0.00
        values: D=33330.00328, E=, F=
[285] B="Latin America"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B285, D$3:D$275),D$276))   <- as written in D285  fmt #,##0.00
        values: D=11787.24828, E=, F=
[286] B="North Africa"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B286, D$3:D$275),D$276))   <- as written in D286  fmt #,##0.00
        values: D=8263.324979, E=, F=
[287] B="North America"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B287, D$3:D$275),D$276))   <- as written in D287  fmt #,##0.00
        values: D=56188.66619, E=, F=
[288] B="Oceania"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B288, D$3:D$275),D$276))   <- as written in D288  fmt #,##0.00
        values: D=4193.580108, E=, F=
[289] B="South Asia"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B289, D$3:D$275),D$276))   <- as written in D289  fmt #,##0.00
        values: D=9135.283169, E=, F=
[290] B="Southeast Asia"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B290, D$3:D$275),D$276))   <- as written in D290  fmt #,##0.00
        values: D=9788.635641, E=, F=
[291] B="Sub-Saharan Africa"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B291, D$3:D$275),D$276))   <- as written in D291  fmt #,##0.00
        values: D=2791.469713, E=, F=
[292] B="West Asia"
    D:F  =IF(D$2="","",IFERROR(AVERAGEIF($B$3:$B$275, $B292, D$3:D$275),D$276))   <- as written in D292  fmt #,##0.00
        values: D=24646.4047, E=, F=
[294] B="STATES AVERAGES"
[295] B="Indian state" | C="South Asia"
    D:F  =IF(D$2="","",IFERROR(IFERROR(AVERAGEIF($B$3:$B$275, $B295, D$3:D$275),INDEX(D$280:D$292,MATCH($C295,$B$280:$B$292,0))),D$276))   <- as written in D295  fmt #,##0.00
        values: D=9135.283169, E=, F=
[296] B="Nigerian state" | C="Sub-Saharan Africa"
    D:F  =IF(D$2="","",IFERROR(IFERROR(AVERAGEIF($B$3:$B$275, $B296, D$3:D$275),INDEX(D$280:D$292,MATCH($C296,$B$280:$B$292,0))),D$276))   <- as written in D296  fmt #,##0.00
        values: D=2791.469713, E=, F=
```
