# Cost Conversions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Labor Salary from AIM Big Costing Spreadsheet"
    B:M  =Costs!G2   <- as written in B1  fmt #,##0.00
        values: B=India, C=Pakistan, D=China, E=Nigeria, F=Bangladesh, G=Indonesia, H=Egypt, I=Brazil, J=Tajikistan, K=Ethiopia, L=Malaysia, M=
[2] A="Medium Skill" [note]
    B:L  =INDEX( FILTER( IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!G:G"), IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!F:F") = B1, IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!A:A") =$A$2 ) )   <- Google-only formula recovered from the export wrapper, as in B2; the stored result is all the export keeps
        values: B=198.3516537, C=149.631256, D=#N/A, E=127.5747041, F=121.317, G=180.805, H=124.86, I=429.5545984, J=#N/A, K=77.48313476, L=#N/A
[3]
    E  entered values: E=300
[4] A="Conversion Factor for Medium Skilled Workers" [note]
    B:C,E:I,K  =B2/$B$2   <- as written in B4  (pattern 1 of 2 in this row)
        values: B=1, C=0.7543736246, E=0.6431743911, F=0.611625856, G=0.9115376484, H=0.6294880715, I=2.165621462, K=0.390635184
    D,J,L  =D10   <- as written in D4  (pattern 2 of 2 in this row)
        values: D=2.03095788, J=1.026629322, L=1.267968852
[5] A="High Skill" [note]
    B:L  =INDEX( FILTER( IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!G:G"), IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!F:F") = B1, IMPORTRANGE("1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60","Labor!A:A") =$A$5 ) )   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps
        values: B=404.5299718, C=286.4700242, D=#N/A, E=201.9318396, F=218.912, G=271.971, H=135.834, I=1020.184604, J=#N/A, K=184.3188347, L=#N/A
[6] A="Conversion Factor for High Skilled Workers"
    C,E:I,K  =C5/$B$5   <- as written in C6  (pattern 1 of 2 in this row)
        values: C=0.7081552522, E=0.4991764607, F=0.5411514974, G=0.6723135959, H=0.3357822892, I=2.521901158, K=0.4556370295
    D,J,L  =D10   <- as written in D6  (pattern 2 of 2 in this row)
        values: D=2.03095788, J=1.026629322, L=1.267968852
[9] A="PPP" [note]
    B:L  =INDEX( FILTER( IMPORTRANGE("1tfzAj6awe44_OmV5Ssf0zqfD_qpI22Y5Kq5gX5R48yw","Data: PPP!L:L"), IMPORTRANGE("1tfzAj6awe44_OmV5Ssf0zqfD_qpI22Y5Kq5gX5R48yw","Data: PPP!A:A") = B1 ) )   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps
        values: B=0.2416607829, C=0.236162653, D=0.4908028713, E=0.1253057666, F=0.2688377681, G=0.2994496585, H=0.1748427973, I=0.4603109913, J=0.2480960458, K=, L=0.3064183454
[10] A="Conversion Factor"
    B:L  =B9/$B$9   <- as written in B10
        values: B=1, C=0.9772485637, D=2.03095788, E=0.5185192448, F=1.112459228, G=1.239132204, H=0.7235050521, I=1.904781512, J=1.026629322, K=0, L=1.267968852
```
