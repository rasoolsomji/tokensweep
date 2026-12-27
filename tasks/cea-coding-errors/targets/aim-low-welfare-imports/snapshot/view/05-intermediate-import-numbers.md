# Intermediate - Import Numbers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Imports (from FAO data, aggregated sum)" | I="Imports (from FAO data, aggregated sum, corrected)"
[2] A="Animal" | B="All countries (t)" | C="Lower-welfare countries (t)" | D="Non-agreement countries (t)" | E="Lower-welfare, non-agreement countries (t)" | F="All countries (gov or industry source, t)" | G="Source for col D" | H="Correction factor" | I="All countries (t)" | J="Lower-welfare countries (t)" | K="Non-agreement countries (t)" | L="Lower-welfare, non-agreement countries (t)"
[3] A="Cheese" | F="About the same" | G="Defra"
    B:E,H  entered values: B=499421, C=42022, D=1610, E=63, H=1
    I:L  =B3*$H3   <- as written in I3  fmt #,##0
        values: I=499421, J=42022, K=1610, L=63
[4] A="Chickens" | G="Source: Poultry World"
    B:E  entered values: B=730137, C=187760, D=199395, E=162297
    F  entered values: F=939000  fmt #,##0
    H  =F4/B4   <- as written in H4  (pattern 1 of 2 in this row)
        values: H=1.286060013
    I:L  =B4*$H4   <- as written in I4  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=939000, J=241470.6281, K=256433.9364, L=208723.682
[5] A="Cows" | F="About the same" | G="Source: BMPA"
    B:E,H  entered values: B=303208, C=3080, D=27824, E=732, H=1
    I:L  =B5*$H5   <- as written in I5  fmt #,##0
        values: I=303208, J=3080, K=27824, L=732
[6] A="Eggs" | F="About the same" | G="Defra"
    B:E,H  entered values: B=76457, C=1668, D=391, E=388, H=1
    I:L  =B6*$H6   <- as written in I6  fmt #,##0
        values: I=76457, J=1668, K=391, L=388
[7] A="Goats" | F="Did not search"
    B:C,H  entered values: B=818, C=114, H=1
    I:L  =B7*$H7   <- as written in I7  fmt #,##0
        values: I=818, J=114, K=0, L=0
    D:E,G  EMPTY (no value, no formula)
[8] A="Milk" | F="About the same" | G="Defra"
    B:E,H  entered values: B=217227, C=8199, D=13, E=13, H=1
    I:L  =B8*$H8   <- as written in I8  fmt #,##0
        values: I=217227, J=8199, K=13, L=13
[9] A="Milk (condensed)" | F="Did not search"
    B:D,H  entered values: B=51014, C=135, D=0, H=1
    I:L  =B9*$H9   <- as written in I9  fmt #,##0
        values: I=51014, J=135, K=0, L=0
    E,G  EMPTY (no value, no formula)
[10] A="Milk (dried)" | F="Did not search"
    B:E,H  entered values: B=44729, C=961, D=837, E=0, H=1
    I:L  =B10*$H10   <- as written in I10  fmt #,##0
        values: I=44729, J=961, K=837, L=0
    G  EMPTY (no value, no formula)
[11] A="Non-chicken birds" | F="Included in Chickens"
    B:C,E,H  entered values: B=35882, C=5446, E=43, H=0
    I:L  =B11*$H11   <- as written in I11  fmt #,##0
        values: I=0, J=0, K=0, L=0
    D,G  EMPTY (no value, no formula)
[12] A="Other meat" | F="Did not search"
    B:E,H  entered values: B=53785, C=3256, D=41536, E=3210, H=1
    I:L  =B12*$H12   <- as written in I12  fmt #,##0
        values: I=53785, J=3256, K=41536, L=3210
    G  EMPTY (no value, no formula)
[13] A="Pigs" | G="Source: ADHB"
    B:E  entered values: B=823003, C=9721, D=1520, E=1466
    F  entered values: F=1008311  fmt #,##0
    H  =F13/B13   <- as written in H13  (pattern 1 of 2 in this row)
        values: H=1.225160783
    I:L  =B13*$H13   <- as written in I13  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=1008311, J=11909.78797, K=1862.24439, L=1796.085708
[14] A="Rabbit" | F="Did not search"
    B,H  entered values: B=53, H=1
    I:L  =B14*$H14   <- as written in I14  fmt #,##0
        values: I=53, J=0, K=0, L=0
    C:E,G  EMPTY (no value, no formula)
[15] A="Sheep" | G="UK production and trade data (2020)"
    B:E  entered values: B=58312, C=9199, D=1377, E=437
    F  entered values: F=71400  fmt #,##0
    H  =F15/B15   <- as written in H15  (pattern 1 of 2 in this row)
        values: H=1.224447798
    I:L  =B15*$H15   <- as written in I15  (pattern 2 of 2 in this row)  fmt #,##0
        values: I=71400, J=11263.69529, K=1686.064618, L=535.0836877
[16] A="Wool" | F="About the same" | G="Source: statista"
    B:E,H  entered values: B=22226, C=5617, D=9880, E=4688, H=1
    I:L  =B16*$H16   <- as written in I16  fmt #,##0
        values: I=22226, J=5617, K=9880, L=4688
[18] B="Columns B to E copied and pasted from "Intermediate - FAO Aggregate""
```
