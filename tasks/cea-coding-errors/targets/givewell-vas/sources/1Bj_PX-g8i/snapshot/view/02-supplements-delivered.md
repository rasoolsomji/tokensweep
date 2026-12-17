# Supplements delivered

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Year" | B="Supplementation round" | C="Geographic locations of NI-supported areas" | D="Size of targeted populations in NI-supported areas" | E="Target population adjustment" [note] | F="Adjusted size of targeted populations in NI-supported areas" | G="Coverage estimate based on coverage surveys" [note] | H="Estimated number of children receiving VAS in NI-supported areas, using coverage estimate" | I="Sources"
[2] C="National" | I="Nutrition International, 2022 S1 post-campaign survey: Chad"
    A:B  entered values: A=2022, B=1
    D  entered values: D=4608994  fmt #,##0
    E,G  entered values: E=0.7, G=0.76  fmt 0%
    F,H  =D2*E2   <- as written in F2  fmt #,##0
        values: F=3226295.8, H=2451984.808
[3] C="Rural"
    B  entered values: B=1
    G  entered values: G=0.772  fmt 0.0%
[4] C="Urban"
    B  entered values: B=1
    G  entered values: G=0.829  fmt 0.0%
[5] C="Urban (N'Djamena)"
    B  entered values: B=1
    G  entered values: G=0.514  fmt 0.0%
[6] C="National" | I="Nutrition International, 2022 S2 post-campaign survey: Chad"
    B  entered values: B=2
    D  entered values: D=4614215  fmt #,##0
    E  entered values: E=0.7  fmt 0%
    F,H  =D6*E6   <- as written in F6  fmt #,##0
        values: F=3229950.5, H=2386933.42
    G  entered values: G=0.739  fmt 0.0%
[7] C="Rural"
    B  entered values: B=2
    G  entered values: G=0.755  fmt 0.0%
[8] C="Urban"
    B  entered values: B=2
    G  entered values: G=0.735  fmt 0.0%
[9] C="Urban (N'Djamena)"
    B  entered values: B=2
    G  entered values: G=0.591  fmt 0.0%
[10] C="National" | I="Nutrition International, 2023 S1 post-campaign survey: Chad"
    A:B  entered values: A=2023, B=1
    D  entered values: D=4616611  fmt #,##0
    E  entered values: E=0.7  fmt 0%
    F,H  =D10*E10   <- as written in F10  fmt #,##0
        values: F=3231627.7, H=2465731.935
    G  entered values: G=0.763  fmt 0.0%
[11] C="Rural"
    B  entered values: B=1
    G  entered values: G=0.761  fmt 0.0%
[12] C="Urban"
    B  entered values: B=1
    G  entered values: G=0.769  fmt 0.0%
[13] C="Urban (N'Djamena)"
    B  entered values: B=1
    G  entered values: G=0.762  fmt 0.0%
[14] C="National" | I="Nutrition International, 2023 S2 post-campaign survey: Chad"
    B  entered values: B=2
    D  entered values: D=4850354  fmt #,##0
    E  entered values: E=0.7  fmt 0%
    F,H  =D14*E14   <- as written in F14  fmt #,##0
        values: F=3395247.8, H=2953865.586
    G  entered values: G=0.87  fmt 0.0%
[15] C="Rural"
    B  entered values: B=2
    G  entered values: G=0.859  fmt 0.0%
[16] C="Urban"
    B  entered values: B=2
    G  entered values: G=0.883  fmt 0.0%
[17] C="Urban (N'Djamena)"
    B  entered values: B=2
    G  entered values: G=0.866  fmt 0.0%
[19]
    H  =SUM(H2,H6,H10,H14)   <- as written in H19  fmt #,##0
        values: H=10258515.75
```
