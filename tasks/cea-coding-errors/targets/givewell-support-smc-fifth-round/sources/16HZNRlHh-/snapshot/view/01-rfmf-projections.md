# RFMF projections

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  ="RFMF projections: "&'Available and expected funding'!B5   <- as written in A1
        values: A=RFMF projections: Malaria Consortium's S…
[2] A="Total RFMF"
[4] E="Total"
    B:D  entered values: B=2022, C=2023, D=2024
[5] A="Total funding gap"
    B:D  =SUM(B10:B16)   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0.0
        values: B=8.842233857, C=42.1086235, D=58.60731094
    E  =sum(B5:D5)   <- as written in E5  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=109.5581683
[7] A="RFMF by project"
[9] A="Project" | E="Total" | G="Charity prioritization" [note] | H="Expansion or extension?"
    B:D  entered values: B=2022, C=2023, D=2024
[10] A="Maintain 2021 scale in Burkina Faso" | H="Extension"
    B  entered values: B=0  fmt #,##0.0
    C  ='Spending opportunities'!M8/10^6   <- as written in C10  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=7.351996155
    D  ='Spending opportunities'!M12/10^6   <- as written in D10  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: D=11.78304428
    E  =sum(B10:D10)   <- as written in E10  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: E=19.13504044
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[11] A="Maintain 2021 scale in Chad" | H="Extension"
    B  entered values: B=0  fmt #,##0.0
    C  ='Spending opportunities'!M9/10^6   <- as written in C11  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=3.84098288
    D  ='Spending opportunities'!M13/10^6   <- as written in D11  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: D=6.505423538
    E  =sum(B11:D11)   <- as written in E11  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: E=10.34640642
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[12] A="Maintain 2021 scale in Nigeria" | H="Extension"
    B  entered values: B=0  fmt #,##0.0
    C  ='Spending opportunities'!M10/10^6   <- as written in C12  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=21.08093219
    D  ='Spending opportunities'!M14/10^6   <- as written in D12  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: D=34.66381788
    E  =sum(B12:D12)   <- as written in E12  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: E=55.74475007
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[13] A="Maintain 2021 scale in Togo" | H="Extension"
    B  entered values: B=0  fmt #,##0.0
    C  ='Spending opportunities'!M11/10^6   <- as written in C13  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: C=0.9949537118
    D  ='Spending opportunities'!M15/10^6   <- as written in D13  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: D=1.572240356
    E  =sum(B13:D13)   <- as written in E13  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: E=2.567194068
    G  entered values: G=1
    F  EMPTY (no value, no formula)
[14] A="Scale up in Mozambique" | H="Expansion"
    B  ='Spending opportunities'!M16/10^6   <- as written in B14  (pattern 1 of 3 in this row)  fmt #,##0.0
        values: B=4.8831888
    C  ='Spending opportunities'!M17/10^6   <- as written in C14  (pattern 2 of 3 in this row)  fmt #,##0.0
        values: C=4.8831888
    D  entered values: D=0  fmt #,##0.0
    E  =sum(B14:D14)   <- as written in E14  (pattern 3 of 3 in this row)  fmt #,##0.0
        values: E=9.7663776
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[15] A="Expand (2022) and maintain expansion (2023-24) in Nigeria" | H="Expansion"
    B  ='Spending opportunities'!M18/10^6   <- as written in B15  (pattern 1 of 4 in this row)  fmt #,##0.0
        values: B=3.721997057
    C  ='Spending opportunities'!M19/10^6   <- as written in C15  (pattern 2 of 4 in this row)  fmt #,##0.0
        values: C=3.956569761
    D  ='Spending opportunities'!M20/10^6   <- as written in D15  (pattern 3 of 4 in this row)  fmt #,##0.0
        values: D=4.082784885
    E  =sum(B15:D15)   <- as written in E15  (pattern 4 of 4 in this row)  fmt #,##0.0
        values: E=11.7613517
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[16] A="Pilot new country" | H="Expansion"
    B  ='Spending opportunities'!M21/10^6   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=0.237048
    C:D  entered values: C=0, D=0  fmt #,##0.0
    E  =sum(B16:D16)   <- as written in E16  (pattern 2 of 2 in this row)  fmt #,##0.0
        values: E=0.237048
    G  entered values: G=4
    F  EMPTY (no value, no formula)
```
