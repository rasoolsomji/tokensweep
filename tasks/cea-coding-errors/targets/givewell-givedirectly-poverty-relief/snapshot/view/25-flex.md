# Flex

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Notes: data shared by GiveDirectly"
[2] A="Update as of Oct. 2024"
[3] A="Program" | B="Allocation of flex + UR" | C="% lump sum"
[4] A="Rwanda lump sum (aka large transfers)"
    B  entered values: B=13014878  fmt "$"#,##0
    C  =B4/sum(B4:B5,B7,B8,B13)   <- as written in C4  fmt 0.00%
        values: C=0.30206188
[5] A="Malawi lump sum"
    B  entered values: B=14327686  fmt "$"#,##0
    C  =B5/sum(B4:B5,B7,B8,B13)   <- as written in C5  fmt 0.00%
        values: C=0.3325307982
[6] A="Fundraising"
    B  entered values: B=8649386  fmt "$"#,##0
[7] A="Uganda lump sum"
    B  entered values: B=7801000  fmt "$"#,##0
    C  =B7/sum(B4:B5,B7,B8,B13)   <- as written in C7  fmt 0.00%
        values: C=0.1810531552
[8] A="Kenya lump sum"
    B  entered values: B=7000000  fmt "$"#,##0
    C  =B8/sum(B4:B5,B7,B8,B13)   <- as written in C8  fmt 0.00%
        values: C=0.1624627722
[9] A="Bangladesh climate relief / anticipatory action"
    B  entered values: B=2634523  fmt "$"#,##0
[10] A="Liberia - other programs (urban slums, UBI)"
    B  entered values: B=2149875  fmt "$"#,##0
[11] A="Humanitarian response seed fund"
    B  entered values: B=1000000  fmt "$"#,##0
[12] A="Kenya - other programs (UBI, emergency response seed, refugees)"
    B  entered values: B=1466311  fmt "$"#,##0
[13] A="Mozambique lump sum"
    B  entered values: B=943230  fmt "$"#,##0
    C  =B13/sum(B4:B5,B7,B8,B13)   <- as written in C13  fmt 0.00%
        values: C=0.02189139438
[14] A="Mozambique - other programs (lump sum/UBI hybrid)"
    B  entered values: B=621874  fmt "$"#,##0
[15] A="Uganda lump sum for refugees"
    B  entered values: B=449541  fmt "$"#,##0
[16] A="Malawi - other programs (climate relief, UBI, etc.)"
    B  entered values: B=496804  fmt "$"#,##0
[17] A="Nigeria climate relief / anticipatory action"
    B  entered values: B=694969  fmt "$"#,##0
[18] A="DRC emergency relief for IDPs"
    B  entered values: B=437863  fmt "$"#,##0
[19] A="US programs - offset overages from global allocations"
    B  entered values: B=700000  fmt "$"#,##0
```
