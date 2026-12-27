# Data - API Predicted

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Since not every country is given an API score"
[2] A="My extremely problematic statistical model that predicts API - Farmed Animals from GDP Per Capita"
[3] A="(got an R file on my computer)"
[4] A="(it really is statistically problematic)"
[5] A="15,000 and lower is a F"
[6] A="16,000 to 35,000 is a E"
[7] A="36,000 to 56,000 is an D"
[8] A="57,000 to 76,000 is a C"
[9] A="77,000 to 96,000 is a B"
[10] A="97,000 up is an A"
[13] G="European Union"
[14] G="Country" | H="API - Farm Animals" | I="API - Farm Animals (no)"
[15] A="Country" | B="GDP Per Capita" | C="Predicted API - Farmed Animals" | G="Austria"
    H  ='Data - API'!C5   <- as written in H15  (pattern 1 of 2 in this row)
        values: H=B
    I  =COLUMN(INDIRECT(H15&"1"))   <- as written in I15  (pattern 2 of 2 in this row)
        values: I=2
[16] A="Iceland" | C="C" | G="Belgium" | K="Deliberately excluding from analysis:"
    B  entered values: B=59261
    H  =C27   <- as written in H16  (pattern 1 of 2 in this row)
        values: H=D
    I  =COLUMN(INDIRECT(H16&"1"))   <- as written in I16  (pattern 2 of 2 in this row)
        values: I=4
    D:F  EMPTY (no value, no formula)
[17] A="Norway" | C="C" | G="Bulgaria" | K="Luxembourg"
    B  entered values: B=67295
    H  =C33   <- as written in H17  (pattern 1 of 2 in this row)
        values: H=F
    I  =COLUMN(INDIRECT(H17&"1"))   <- as written in I17  (pattern 2 of 2 in this row)
        values: I=6
    D:F  EMPTY (no value, no formula)
[18] A="Faroe Islands" | C="C" | G="Croatia" | K="Malta"
    B  entered values: B=58585
    H  =C34   <- as written in H18  (pattern 1 of 2 in this row)
        values: H=F
    I  =COLUMN(INDIRECT(H18&"1"))   <- as written in I18  (pattern 2 of 2 in this row)
        values: I=6
    D:F  EMPTY (no value, no formula)
[19] A="Ecuador" | C="F" | G="Cyprus"
    B  entered values: B=5600
    H  =C35   <- as written in H19  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H19&"1"))   <- as written in I19  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[20] A="Seychelles" | C="F" | G="Czech Republic"
    B  entered values: B=11425
    H  =C36   <- as written in H20  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H20&"1"))   <- as written in I20  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[21] A="Mauritius" | C="F" | G="Denmark"
    B  entered values: B=8623
    H  ='Data - API'!C13   <- as written in H21  (pattern 1 of 2 in this row)
        values: H=C
    I  =COLUMN(INDIRECT(H21&"1"))   <- as written in I21  (pattern 2 of 2 in this row)
        values: I=3
    D:F  EMPTY (no value, no formula)
[22] A="Ghana" | C="F" | G="Estonia"
    B  entered values: B=2329
    H  =C37   <- as written in H22  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H22&"1"))   <- as written in I22  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[23] A="Lithuana" | C="E" | G="Finland"
    B  entered values: B=19998
    H  =C38   <- as written in H23  (pattern 1 of 2 in this row)
        values: H=D
    I  =COLUMN(INDIRECT(H23&"1"))   <- as written in I23  (pattern 2 of 2 in this row)
        values: I=4
    D:F  EMPTY (no value, no formula)
[24] A="Ireland" | C="B" | G="France"
    B  entered values: B=83813
    H  ='Data - API'!C16   <- as written in H24  (pattern 1 of 2 in this row)
        values: H=D
    I  =COLUMN(INDIRECT(H24&"1"))   <- as written in I24  (pattern 2 of 2 in this row)
        values: I=4
    D:F  EMPTY (no value, no formula)
[25] A="Portugal" | C="E" | G="Germany"
    B  entered values: B=22400
    H  ='Data - API'!C17   <- as written in H25  (pattern 1 of 2 in this row)
        values: H=D
    I  =COLUMN(INDIRECT(H25&"1"))   <- as written in I25  (pattern 2 of 2 in this row)
        values: I=4
    D:F  EMPTY (no value, no formula)
[26] A="Latvia" | C="E" | G="Greece"
    B  entered values: B=17620
    H  =C29   <- as written in H26  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H26&"1"))   <- as written in I26  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[27] A="Belgium" | C="D" | G="Hungary"
    B  entered values: B=44594
    H  =C39   <- as written in H27  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H27&"1"))   <- as written in I27  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[28] A="Bangladesh" | C="F" | G="Ireland"
    B  entered values: B=1969
    H  =C24   <- as written in H28  (pattern 1 of 2 in this row)
        values: H=B
    I  =COLUMN(INDIRECT(H28&"1"))   <- as written in I28  (pattern 2 of 2 in this row)
        values: I=2
    D:F  EMPTY (no value, no formula)
[29] A="Greece" | C="E" | G="Italy"
    B  entered values: B=17677
    H  ='Data - API'!C21   <- as written in H29  (pattern 1 of 2 in this row)
        values: H=D
    I  =COLUMN(INDIRECT(H29&"1"))   <- as written in I29  (pattern 2 of 2 in this row)
        values: I=4
    D:F  EMPTY (no value, no formula)
[30] A="Cameroon" | C="F" | G="Latvia"
    B  entered values: B=1499
    H  =C26   <- as written in H30  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H30&"1"))   <- as written in I30  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[31] A="UAE" | C="D" | G="Lithuania"
    B  entered values: B=43103
    H  =C23   <- as written in H31  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H31&"1"))   <- as written in I31  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[32] G="Netherlands"
    H  ='Data - API'!C29   <- as written in H32  (pattern 1 of 2 in this row)
        values: H=C
    I  =COLUMN(INDIRECT(H32&"1"))   <- as written in I32  (pattern 2 of 2 in this row)
        values: I=3
[33] A="Bulgaria" | C="F" | G="Poland"
    B  entered values: B=9976
    H  ='Data - API'!C36   <- as written in H33  (pattern 1 of 2 in this row)
        values: H=C
    I  =COLUMN(INDIRECT(H33&"1"))   <- as written in I33  (pattern 2 of 2 in this row)
        values: I=3
    D:F  EMPTY (no value, no formula)
[34] A="Croatia" | C="F" | G="Portugal"
    B  entered values: B=13828
    H  =C25   <- as written in H34  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H34&"1"))   <- as written in I34  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[35] A="Cyprus" | C="E" | G="Romania"
    B  entered values: B=26624
    H  ='Data - API'!C37   <- as written in H35  (pattern 1 of 2 in this row)
        values: H=F
    I  =COLUMN(INDIRECT(H35&"1"))   <- as written in I35  (pattern 2 of 2 in this row)
        values: I=6
    D:F  EMPTY (no value, no formula)
[36] A="Czech Republic" | C="E" | G="Slovakia"
    B  entered values: B=22726
    H  =C40   <- as written in H36  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H36&"1"))   <- as written in I36  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[37] A="Estonia" | C="E" | G="Slovenia"
    B  entered values: B=23312
    H  =C41   <- as written in H37  (pattern 1 of 2 in this row)
        values: H=E
    I  =COLUMN(INDIRECT(H37&"1"))   <- as written in I37  (pattern 2 of 2 in this row)
        values: I=5
    D:F  EMPTY (no value, no formula)
[38] A="Finland" | C="D" | G="Spain"
    B  entered values: B=49041
    H  ='Data - API'!C40   <- as written in H38  (pattern 1 of 2 in this row)
        values: H=D
    I  =COLUMN(INDIRECT(H38&"1"))   <- as written in I38  (pattern 2 of 2 in this row)
        values: I=4
    D:F  EMPTY (no value, no formula)
[39] A="Hungary" | C="E" | G="Sweden"
    B  entered values: B=15899
    H  ='Data - API'!C41   <- as written in H39  (pattern 1 of 2 in this row)
        values: H=B
    I  =COLUMN(INDIRECT(H39&"1"))   <- as written in I39  (pattern 2 of 2 in this row)
        values: I=2
    D:F  EMPTY (no value, no formula)
[40] A="Slovakia" | C="E"
    B  entered values: B=19157
[41] A="Slovenia" | C="E" | H="Mean EU"
    B  entered values: B=25180
    I  =average(I15:I39)   <- as written in I41
        values: I=4.28
[42] H="Median EU"
    I  =median(I15:I39)   <- as written in I42
        values: I=5
[43] H="Mode EU"
    I  =mode(I15:I39)   <- as written in I43
        values: I=5
[45] G="So we'll call EU" | H="E"
    I  entered values: I=5
```
