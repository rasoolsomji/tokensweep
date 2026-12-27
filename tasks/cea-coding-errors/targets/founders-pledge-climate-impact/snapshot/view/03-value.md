# Value

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Executive Control" | D="Legislative Politics"
[3] B="Democratic Presidency" | C="Republican Presidency" | D="D Trifecta" | E="Divided Gov - cooperative" | F="Divided Gov - obstruction" | G="R Trifecta"
[4]
    B:G  =B19   <- as written in B4  fmt 0.0
        values: B=13.26315789, C=4.684210526, D=18.36842105, E=9.973684211, F=4.342105263, G=3.552631579
[5] A="POLICY LEADERSHIP"
    B:G  entered values: B=3, C=1, D=1, E=0.5, F=0, G=0
[6] A="Relative value"
    B:G  entered values: B=1, C=1, D=1, E=1, F=1, G=1
[8] A="ENERGY INNOVATION"
    B:G  =B9*B10+B11*B12+B13*B14   <- as written in B8  fmt 0.00
        values: B=2.052631579, C=0.7368421053, D=3.473684211, E=1.894736842, F=0.8684210526, G=0.7105263158
[9] A="R&D policy"
    B:G  entered values: B=3, C=1, D=4, E=2.5, F=1, G=1
[10] A="Relative value"
    B:G  =3/9.5   <- as written in B10  fmt 0.00
        values: B=0.3157894737, C=0.3157894737, D=0.3157894737, E=0.3157894737, F=0.3157894737, G=0.3157894737
[11] A="Valley of death policy"
    B,D:G  entered values: B=1.5, D=3, E=1.5, F=0.75, G=0.75
    C  =1/3*1.5   <- as written in C11  fmt 0.00
        values: C=0.5
[12] A="Relative value"
    B:G  =5/9.5   <- as written in B12  fmt 0.00
        values: B=0.5263157895, C=0.5263157895, D=0.5263157895, E=0.5263157895, F=0.5263157895, G=0.5263157895
[13] A="Early deployment"
    B:G  entered values: B=2, C=1, D=4, E=2, F=1, G=0
[14] A="Relative value"
    B:G  =1.5/9.5   <- as written in B14  fmt 0.00
        values: B=0.1578947368, C=0.1578947368, D=0.1578947368, E=0.1578947368, F=0.1578947368, G=0.1578947368
[16] A="Sub-total Energy Innovation"
[17] A="Relative value"
    B:G  entered values: B=5, C=5, D=5, E=5, F=5, G=5
[19] A="OVERALL VALUE"
    B:G  =B5*B6+B8*B17   <- as written in B19
        values: B=13.26315789, C=4.684210526, D=18.36842105, E=9.973684211, F=4.342105263, G=3.552631579
[20] A="AS % OF TOTAL VALUE"
    B:G  =B19/SUM($B$19:$G$19)   <- as written in B20  fmt 0.00%
        values: B=0.2447790189, C=0.08644973288, D=0.3389995143, E=0.1840699369, F=0.08013598834, G=0.06556580864
```
