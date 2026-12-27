# Integrated view

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | C="Without detailed political dynamics"
[3] C="Without behavioral & financial variables" | E="Investing to Give" | G="Hold without investment" | J="Political dynamics"
[4] C="Conservative" | D="Best Guess" | E="Conservative" | F="Best Guess" | G="Conservative" | H="Best Guess" | J="Best Guess"
[5]
    C  =Base!J76   <- as written in C5  (pattern 1 of 3 in this row)  fmt 0.0%
        values: C=0.09416275719
    D  =Base!K15   <- as written in D5  (pattern 2 of 3 in this row)  fmt 0.0%
        values: D=-0.0725
    E:H  =Base!J17   <- as written in E5  (pattern 3 of 3 in this row)  fmt 0.0%
        values: E=0.161, F=-0.0305, G=0.095, H=-0.0725
[6]
    A,C:H  entered values: A=2020, C=1, D=1, E=1, F=1, G=1, H=1
    J  =Leverage!I62   <- as written in J6  fmt 0
        values: J=2.978684211
    B,I  EMPTY (no value, no formula)
[7]
    A  entered values: A=2021
    C:H  =C6*(100%+C$5)   <- as written in C7  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.094162757, D=0.9275, E=1.161, F=0.9695, G=1.095, H=0.9275
    J  =Leverage!I63   <- as written in J7  (pattern 2 of 2 in this row)  fmt 0
        values: J=31.65710526
    B,I  EMPTY (no value, no formula)
[8]
    A  entered values: A=2022
    C:H  =C7*(100%+C$5)   <- as written in C8  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.197192139, D=0.86025625, E=1.347921, F=0.93993025, G=1.199025, H=0.86025625
    J  =Leverage!I64   <- as written in J8  (pattern 2 of 2 in this row)  fmt 0
        values: J=16.16200559
    B,I  EMPTY (no value, no formula)
[9]
    A  entered values: A=2023
    C:H  =C8*(100%+C$5)   <- as written in C9  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.309923052, D=0.7978876719, E=1.564936281, F=0.9112623774, G=1.312932375, H=0.7978876719
    J  =Leverage!I65   <- as written in J9  (pattern 2 of 2 in this row)  fmt 0
        values: J=14.61922697
    B,I  EMPTY (no value, no formula)
[10]
    A  entered values: A=2024
    C:H  =C9*(100%+C$5)   <- as written in C10  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.433269018, D=0.7400408157, E=1.816891022, F=0.8834688749, G=1.437660951, H=0.7400408157
    J  =Leverage!I66   <- as written in J10  (pattern 2 of 2 in this row)  fmt 0
        values: J=6.794851974
    B,I  EMPTY (no value, no formula)
[11]
    A  entered values: A=2025
    C:H  =C10*(100%+C$5)   <- as written in C11  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.568229581, D=0.6863878565, E=2.109410477, F=0.8565230742, G=1.574238741, H=0.6863878565
    J  =Leverage!I67   <- as written in J11  (pattern 2 of 2 in this row)  fmt 0
        values: J=14.99370898
    B,I  EMPTY (no value, no formula)
[12]
    A  entered values: A=2026
    C:H  =C11*(100%+C$5)   <- as written in C12  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.715898402, D=0.6366247369, E=2.449025564, F=0.8303991204, G=1.723791421, H=0.6366247369
    J  =Leverage!I68   <- as written in J12  (pattern 2 of 2 in this row)  fmt 0
        values: J=10.64553338
    B,I  EMPTY (no value, no formula)
[13]
    A  entered values: A=2027
    C:H  =C12*(100%+C$5)   <- as written in C13  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=1.877472127, D=0.5904694435, E=2.843318679, F=0.8050719472, G=1.887551606, H=0.5904694435
    J  =Leverage!I69   <- as written in J13  (pattern 2 of 2 in this row)  fmt 0
        values: J=10.53775566
    B,I  EMPTY (no value, no formula)
[14]
    A  entered values: A=2028
    C:H  =C13*(100%+C$5)   <- as written in C14  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=2.054260079, D=0.5476604088, E=3.301092987, F=0.7805172529, G=2.066869009, H=0.5476604088
    J  =Leverage!I70   <- as written in J14  (pattern 2 of 2 in this row)  fmt 0
        values: J=4.897830094
    B,I  EMPTY (no value, no formula)
[15]
    A  entered values: A=2029
    C:H  =C14*(100%+C$5)   <- as written in C15  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=2.247694872, D=0.5079550292, E=3.832568958, F=0.7567114766, G=2.263221565, H=0.5079550292
    J  =Leverage!I71   <- as written in J15  (pattern 2 of 2 in this row)  fmt 0
        values: J=12.5025589
    B,I  EMPTY (no value, no formula)
[16]
    A  entered values: A=2030
    C:H  =C15*(100%+C$5)   <- as written in C16  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=2.459344018, D=0.4711282896, E=4.44961256, F=0.7336317766, G=2.478227613, H=0.4711282896
    J  =Leverage!I72   <- as written in J16  (pattern 2 of 2 in this row)  fmt 0
        values: J=8.876816818
    B,I  EMPTY (no value, no formula)
[18] B="Political dynamics" | C="Including political dynamics"
[19] B="Best Guess"
[20]
    A  entered values: A=2020
    B  =Leverage!I62   <- as written in B20  (pattern 1 of 2 in this row)  fmt 0
        values: B=2.978684211
    C:H  =$B20*C6   <- as written in C20  (pattern 2 of 2 in this row)  fmt 0
        values: C=2.978684211, D=2.978684211, E=2.978684211, F=2.978684211, G=2.978684211, H=2.978684211
[21]
    A  entered values: A=2021
    B  =Leverage!I63   <- as written in B21  (pattern 1 of 2 in this row)  fmt 0
        values: B=31.65710526
    C:H  =$B21*C7   <- as written in C21  (pattern 2 of 2 in this row)  fmt 0
        values: C=34.63802558, D=29.36196513, E=36.75389921, F=30.69156355, G=34.66453026, H=29.36196513
[22]
    A  entered values: A=2022
    B  =Leverage!I64   <- as written in B22  (pattern 1 of 2 in this row)  fmt 0
        values: B=16.16200559
    C:H  =$B22*C8   <- as written in C22  (pattern 2 of 2 in this row)  fmt 0
        values: C=19.34902605, D=13.90346632, E=21.78510674, F=15.19115796, G=19.37864876, H=13.90346632
[23]
    A  entered values: A=2023
    B  =Leverage!I65   <- as written in B23  (pattern 1 of 2 in this row)  fmt 0
        values: B=14.61922697
    C:H  =$B23*C9   <- as written in C23  (pattern 2 of 2 in this row)  fmt 0
        values: C=19.15006241, D=11.66450097, E=22.87815869, F=13.32195153, G=19.19405639, H=11.66450097
[24]
    A  entered values: A=2024
    B  =Leverage!I66   <- as written in B24  (pattern 1 of 2 in this row)  fmt 0
        values: B=6.794851974
    C:H  =$B24*C10   <- as written in C24  (pattern 2 of 2 in this row)  fmt 0
        values: C=9.738850817, D=5.028467797, E=12.34550555, F=6.003040228, G=9.768693348, H=5.028467797
[25]
    A  entered values: A=2025
    B  =Leverage!I67   <- as written in B25  (pattern 1 of 2 in this row)  fmt 0
        values: B=14.99370898
    C:H  =$B25*C11   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0
        values: C=23.51357795, D=10.29149977, E=31.62788682, F=12.84245771, G=23.60367755, H=10.29149977
[26]
    A  entered values: A=2026
    B  =Leverage!I68   <- as written in B26  (pattern 1 of 2 in this row)  fmt 0
        values: B=10.64553338
    C:H  =$B26*C12   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0
        values: C=18.26665371, D=6.777209887, E=26.07118338, F=8.840041554, G=18.35067911, H=6.777209887
[27]
    A  entered values: A=2027
    B  =Leverage!I69   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0
        values: B=10.53775566
    C:H  =$B27*C13   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0
        values: C=19.78434252, D=6.222222718, E=29.9621975, F=8.483651466, G=19.89055762, H=6.222222718
[28]
    A  entered values: A=2028
    B  =Leverage!I70   <- as written in B28  (pattern 1 of 2 in this row)  fmt 0
        values: B=4.897830094
    C:H  =$B28*C14   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0
        values: C=10.06141683, D=2.682347632, E=16.16819257, F=3.82284089, G=10.12317323, H=2.682347632
[29]
    A  entered values: A=2029
    B  =Leverage!I71   <- as written in B29  (pattern 1 of 2 in this row)  fmt 0
        values: B=12.5025589
    C:H  =$B29*C15   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0
        values: C=28.10193752, D=6.350737671, E=47.91691913, F=9.460829806, G=28.29606092, H=6.350737671
[30]
    A  entered values: A=2030
    B  =Leverage!I72   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0
        values: B=8.876816818
    C:H  =$B30*C16   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0
        values: C=21.83114634, D=4.182119525, E=39.4983956, F=6.512314893, G=21.99877256, H=4.182119525
[32] C="Normed at 2021"
[33] A="Year" | E="Conservative" | F="Best Guess" | G="Conservative (biased against argument)" | H="Best Guess"
[34]
    A  entered values: A=2020
    C:H  =C20/C$21   <- as written in C34  fmt 0.00
        values: C=0.08599463049, D=0.1014470318, E=0.08104403273, F=0.09705221454, G=0.08592887854, H=0.1014470318
    B  EMPTY (no value, no formula)
[35]
    A  entered values: A=2021
    C:H  =C21/C$21   <- as written in C35  fmt 0.00
        values: C=1, D=1, E=1, F=1, G=1, H=1
    B  EMPTY (no value, no formula)
[36]
    A  entered values: A=2022
    C:H  =C22/C$21   <- as written in C36  fmt 0.00
        values: C=0.5586064946, D=0.4735196115, E=0.592729131, F=0.494962009, G=0.5590339349, H=0.4735196115
    B  EMPTY (no value, no formula)
[37]
    A  entered values: A=2023
    C:H  =C23/C$21   <- as written in C37  fmt 0.00
        values: C=0.5528624133, D=0.3972656776, E=0.6224688858, F=0.4340590698, G=0.553708827, H=0.3972656776
    B  EMPTY (no value, no formula)
[38]
    A  entered values: A=2024
    C:H  =C24/C$21   <- as written in C38  fmt 0.00
        values: C=0.2811606798, D=0.1712578765, E=0.3358964848, F=0.195592519, G=0.2818065981, H=0.1712578765
    B  EMPTY (no value, no formula)
[39]
    A  entered values: A=2025
    C:H  =C25/C$21   <- as written in C39  fmt 0.00
        values: C=0.6788371323, D=0.3505044613, E=0.8605314673, F=0.4184360856, G=0.6809172769, H=0.3505044613
    B  EMPTY (no value, no formula)
[40]
    A  entered values: A=2026
    C:H  =C26/C$21   <- as written in C40  fmt 0.00
        values: C=0.527358399, D=0.2308159504, E=0.7093446938, F=0.2880283873, G=0.529379137, H=0.2308159504
    B  EMPTY (no value, no formula)
[41]
    A  entered values: A=2027
    C:H  =C27/C$21   <- as written in C41  fmt 0.00
        values: C=0.5711740837, D=0.2119143828, E=0.8152113963, F=0.2764163986, G=0.5738014468, H=0.2119143828
    B  EMPTY (no value, no formula)
[42]
    A  entered values: A=2028
    C:H  =C28/C$21   <- as written in C42  fmt 0.00
        values: C=0.2904731625, D=0.09135449959, E=0.439904144, F=0.1245567331, G=0.2920326096, H=0.09135449959
    B  EMPTY (no value, no formula)
[43]
    A  entered values: A=2029
    C:H  =C29/C$21   <- as written in C43  fmt 0.00
        values: C=0.8113030996, D=0.2162913021, E=1.303723419, F=0.3082550614, G=0.8162828315, H=0.2162913021
    B  EMPTY (no value, no formula)
[44]
    A  entered values: A=2030
    C:H  =C30/C$21   <- as written in C44  fmt 0.00
        values: C=0.6302653219, D=0.1424332297, E=1.074672251, F=0.2121858302, G=0.6346190873, H=0.1424332297
    B  EMPTY (no value, no formula)
```
