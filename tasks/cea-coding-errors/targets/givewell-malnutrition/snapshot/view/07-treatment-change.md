# Treatment change

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Niger, Dakoro and Mirriah departments" | C="Nigeria, Kaita local government area, Katsina state"
[2] A="Projected number treated by ALIMA"
[3] A="Number of MAM cases treated, 2023-2025"
    B  =(Caseload!I12+Caseload!I24)*3   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=147256.2923
    C  =Caseload!I45*3   <- as written in C3  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=64258.02547
[4] A="Number of SAM cases treated, 2023-2025"
    B  =(Caseload!I11+Caseload!I23)*3   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=65486.8891
    C  =Caseload!I42*3   <- as written in C4  (pattern 2 of 2 in this row)  fmt #,##0
        values: C=78360.37008
[5] A="Number of children treated as a percent of number of cases treated" [note]
    B:C  entered values: B=0.95, C=0.95  fmt 0%
[6] A="Number of MAM children treated, 2023-2025"
    B:C  =B3*B$5   <- as written in B6  fmt #,##0
        values: B=139893.4777, C=61045.1242
[7] A="Number of SAM children treated, 2023-2025"
    B:C  =B4*B$5   <- as written in B7  fmt #,##0
        values: B=62212.54465, C=74442.35158
[9] A="Estimated counterfactual number treated in the absence of ALIMA" [note]
[10] A="Percentage of MAM cases treated by ALIMA that would be treated without ALIMA"
    B  =average(Caseload!I13,Caseload!I25)   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.6111111111
    C  =Caseload!I40   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.0977866394
[11] A="Percentage of SAM cases treated by ALIMA that would be treated without ALIMA"
    B  =average(Caseload!I7,Caseload!I21)   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.7333333333
    C  =Caseload!I37   <- as written in C11  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1373333333
[12] A="Number of MAM cases treated in the absence of ALIMA, 2023-2025, government"
    B:C  =B3*B10   <- as written in B12  fmt #,##0
        values: B=89989.95643, C=6283.576365
[13] A="Number of SAM cases treated in the absence of ALIMA, 2023-2025, government"
    B:C  =B4*B11   <- as written in B13  fmt #,##0
        values: B=48023.71867, C=10761.49082
[14] A="Number of MAM cases untreated in the absence of ALIMA, 2023-2025, government"
    B:C  =B3-B12   <- as written in B14  fmt #,##0
        values: B=57266.33591, C=57974.44911
[15] A="Number of SAM cases untreated in the absence of ALIMA, 2023-2025, government"
    B:C  =B4-B13   <- as written in B15  fmt #,##0
        values: B=17463.17043, C=67598.87926
[16] A="Number of MAM children treated in the absence of ALIMA, 2023-2025, government"
    B:C  =B12*B$5   <- as written in B16  fmt #,##0
        values: B=85490.45861, C=5969.397547
[17] A="Number of SAM children treated in the absence of ALIMA, 2023-2025, government"
    B:C  =B13*B$5   <- as written in B17  fmt #,##0
        values: B=45622.53274, C=10223.41628
[18] A="Number of MAM children untreated in the absence of ALIMA, 2023-2025, government"
    B:C  =B14*B$5   <- as written in B18  fmt #,##0
        values: B=54403.01912, C=55075.72665
[19] A="Number of SAM children untreated in the absence of ALIMA, 2023-2025, government"
    B:C  =B15*B$5   <- as written in B19  fmt #,##0
        values: B=16590.01191, C=64218.93529
[21] A="Treatment change due to ALIMA program"
[22] A="Number of children with MAM who change from no treatment to ALIMA, 2023-2025"
    B:C  =B18   <- as written in B22  fmt #,##0
        values: B=54403.01912, C=55075.72665
[23] A="Number of children with SAM who change from no treatment to ALIMA, 2023-2025"
    B:C  =B19   <- as written in B23  fmt #,##0
        values: B=16590.01191, C=64218.93529
[24] A="Number of children with MAM who change from government treatment to ALIMA, 2023-2025"
    B:C  =B16   <- as written in B24  fmt #,##0
        values: B=85490.45861, C=5969.397547
[25] A="Number of children with SAM who change from government treatment to ALIMA, 2023-2025"
    B:C  =B17   <- as written in B25  fmt #,##0
        values: B=45622.53274, C=10223.41628
```
