# Cost Conversions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Labor Salary from AIM Big Costing Spreadsheet, monthly pay (2023 USD)"
    B:K  =Costing!F2   <- as written in B1  fmt #,##0.00
        values: B=Ghana, C=Nigeria, D=Pakistan, E=Ethiopia, F=India, G=Chad, H=Guinea-Bissau, I=Sierra Leone, J=Angola, K=Côte d'Ivoire
[2] A="Medium Skill" [note]
    B:K  =INDEX( FILTER( IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!G:G"), IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!F:F") = B1, IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!A:A") =$A$2 ) )   <- Google-only formula recovered from the export wrapper, as in B2; the stored result is all the export keeps  fmt 0
        values: B=197.4680439, C=127.5747041, D=149.631256, E=77.48313476, F=198.3516537, G=244.1321674, H=130.4401352, I=#N/A, J=111.7655366, K=181.0451806
[3]
    C  entered values: C=300  fmt 0
[4] A="Conversion Factor for Medium Skilled Workers" [note]
    B:C,E:I,K  =B2/$B$2   <- as written in B4  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=1, C=0.6460524024, E=0.3923831586, F=1.004474698, G=1.236312279, H=0.6605632621, I=#N/A, K=0.9168328052
    D,J  =D11   <- as written in D4  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.7879797138, J=0.8481767062
[6] A="High Skill" [note]
    B:K  =INDEX( FILTER( IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!G:G"), IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!F:F") = B1, IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!A:A") =$A$6 ) )   <- Google-only formula recovered from the export wrapper, as in B6; the stored result is all the export keeps  fmt 0
        values: B=292.7386775, C=201.9318396, D=286.4700242, E=184.3188347, F=404.5299718, G=378.0420218, H=200.8071107, I=#N/A, J=253.3976025, K=436.347562
[7] A="Conversion Factor for High Skilled Workers"
    C,E:I,K  =C6/$B$6   <- as written in C7  (pattern 1 of 2 in this row)  fmt 0.00
        values: C=0.6898023907, E=0.6296360847, F=1.381880848, G=1.291397588, H=0.6859602991, I=#N/A, K=1.490570245
    D,J  =D11   <- as written in D7  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.7879797138, J=0.8481767062
[10] A="PPP" [note]
    B:K  =INDEX( FILTER( IMPORTRANGE("https://docs.google.com/spreadsheets/d/14Bj3SJVXxzQWVZ2mw9buNOQ0oZEiNfUUa6-q2yCqWYs/edit?gid=835461868#gid=835461868","Data: PPP!L:L"), IMPORTRANGE("https://docs.google.com/spreadsheets/d/14Bj3SJVXxzQWVZ2mw9buNOQ0oZEiNfUUa6-q2yCqWYs/edit?gid=835461868#gid=835461868","Data: PPP!A:A") = B1 ) )   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  fmt 0.00
        values: B=0.2997065138, C=0.1253057666, D=0.236162653, E=, F=0.2416607829, G=0.3430493451, H=0.3154539994, I=0.2484349297, J=0.2542040837, K=0.3540749593
[11] A="Conversion Factor"
    B:K  =IF(B10/$B$10=0,B4,B10/$B$10)   <- as written in B11  fmt 0.00
        values: B=1, C=0.4180949057, D=0.7879797138, E=0.3923831586, F=0.8063247602, G=1.144617582, H=1.052543021, I=0.8289273613, J=0.8481767062, K=1.181405618
```
