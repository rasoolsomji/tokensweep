# Self-report bias for MICS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="MICS 2021" [note] | C="Percentage of children aged 12-23 months that are vaccinated, according to:"
[3] C="Vaccination card" | D="Mother's report" | E="Either" | F="Proportion of coverage from self-reports"
[4] B="BCG"
    C:E  entered values: C=0.551, D=0.189, E=0.741  fmt 0.0%
    F  =D4/E4   <- as written in F4  fmt 0%
        values: F=0.2550607287
[5] B="Penta1"
    C:E  entered values: C=0.534, D=0.169, E=0.703  fmt 0.0%
    F  =D5/E5   <- as written in F5  fmt 0%
        values: F=0.240398293
[6] B="Penta2"
    C:E  entered values: C=0.506, D=0.14, E=0.646  fmt 0.0%
    F  =D6/E6   <- as written in F6  fmt 0%
        values: F=0.2167182663
[7] B="Penta3"
    C:E  entered values: C=0.474, D=0.092, E=0.566  fmt 0.0%
    F  =D7/E7   <- as written in F7  fmt 0%
        values: F=0.1625441696
[8] B="PCV1"
    C:E  entered values: C=0.535, D=0.156, E=0.691  fmt 0.0%
    F  =D8/E8   <- as written in F8  fmt 0%
        values: F=0.2257597685
[9] B="PCV2"
    C:E  entered values: C=0.506, D=0.12, E=0.626  fmt 0.0%
    F  =D9/E9   <- as written in F9  fmt 0%
        values: F=0.1916932907
[10] B="PCV3"
    C:E  entered values: C=0.474, D=0.073, E=0.547  fmt 0.0%
    F  =D10/E10   <- as written in F10  fmt 0%
        values: F=0.1334552102
[11] B="Measles1"
    C:E  entered values: C=0.416, D=0.188, E=0.603  fmt 0.0%
    F  =D11/E11   <- as written in F11  fmt 0%
        values: F=0.311774461
[12] B="Average"
    C:F  =AVERAGE(C4:C11)   <- as written in C12  fmt 0.0%
        values: C=0.4995, D=0.140875, E=0.640375, F=0.2171755235
[14] B="MICS 2017" [note] | C="Percentage of children aged 12-23 months that are vaccinated, according to:"
[15] C="Vaccination card" | D="Mother's report" | E="Either" | F="Proportion of coverage from self-reports"
[16] B="BCG"
    C:E  entered values: C=0.278, D=0.253, E=0.531  fmt 0.0%
    F  =D16/E16   <- as written in F16  fmt 0%
        values: F=0.4764595104
[17] B="Penta1"
    C:E  entered values: C=0.269, D=0.223, E=0.493  fmt 0.0%
    F  =D17/E17   <- as written in F17  fmt 0%
        values: F=0.4523326572
[18] B="Penta2"
    C:E  entered values: C=0.247, D=0.16, E=0.408  fmt 0.0%
    F  =D18/E18   <- as written in F18  fmt 0%
        values: F=0.3921568627
[19] B="Penta3"
    C:E  entered values: C=0.23, D=0.114, E=0.344  fmt 0.0%
    F  =D19/E19   <- as written in F19  fmt 0%
        values: F=0.3313953488
[20] B="PCV1"
    C:E  entered values: C=0.193, D=0.204, E=0.396  fmt 0.0%
    F  =D20/E20   <- as written in F20  fmt 0%
        values: F=0.5151515152
[21] B="PCV2"
    C:E  entered values: C=0.179, D=0.152, E=0.331  fmt 0.0%
    F  =D21/E21   <- as written in F21  fmt 0%
        values: F=0.4592145015
[22] B="PCV3"
    C:E  entered values: C=0.166, D=0.107, E=0.272  fmt 0.0%
    F  =D22/E22   <- as written in F22  fmt 0%
        values: F=0.3933823529
[23] B="Measles1"
    C:E  entered values: C=0.204, D=0.214, E=0.418  fmt 0.0%
    F  =D23/E23   <- as written in F23  fmt 0%
        values: F=0.5119617225
[24] B="Average"
    C:F  =AVERAGE(C16:C23)   <- as written in C24  fmt 0.0%
        values: C=0.22075, D=0.178375, E=0.399125, F=0.4415068089
```
