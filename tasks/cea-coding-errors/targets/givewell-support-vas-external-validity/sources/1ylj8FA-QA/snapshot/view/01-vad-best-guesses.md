# VAD best guesses

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Best guesses of VAD prevalence in Ghana and Zambia"
[3] A="Ghana"
[4] A="VAD prevalence among "post-neonatal" (28-364 days of age) children, GBD 2017 data" [note]
    B  entered values: B=0.4475  fmt 0%
[5] A="VAD prevalence among one- to four-year-old children, GBD 2017 data" [note]
    B  entered values: B=0.3221  fmt 0%
[6] A="VAD prevalence among children aged 6 to 59 months, GBD 2017 data" [note]
    B  =(6/54)*B4+(48/54)*B5   <- as written in B6  fmt 0%
        values: B=0.3360333333
[7] A="Reference value 1: 2017 Retinol-binding protein (RBP) result"
    B  ='VMNIS VAD survey data'!F3   <- as written in B7  fmt 0%
        values: B=0.208
[8] A="Reference value 2: 2017 Modified relative dose response (MRDR) result"
    B  ='VMNIS VAD survey data'!F4   <- as written in B8  fmt 0%
        values: B=0.067
[9] A="Weight on RBP result" [note] | C="See cell note explanation"
    B  entered values: B=0.6  fmt 0%
[10] A="Weighted average prevalence survey reference result"
    B  =B9*B7+(1-B9)*B8   <- as written in B10  fmt 0%
        values: B=0.1516
[11] A="Guess of how much VAD has declined relative to 2017 survey" [note]
    B  entered values: B=0  fmt 0%
[12] A="Best guess of current VAD rate"
    B  =B10*(1-B11)   <- as written in B12  fmt 0.0%
        values: B=0.1516
[13] A="Difference from current input"
    B  =(B12-B6)/B6   <- as written in B13  fmt 0%
        values: B=-0.5488542803
[15] A="Zambia"
[16] A="VAD prevalence among "post-neonatal" (28-364 days of age) children, GBD 2017 data" [note]
    B  entered values: B=0.4005  fmt 0%
[17] A="VAD prevalence among one- to four-year-old children, GBD 2017 data" [note]
    B  entered values: B=0.2951  fmt 0%
[18] A="VAD prevalence among children aged 6 to 59 months, GBD 2017 data" [note]
    B  =(6/54)*B16+(48/54)*B17   <- as written in B18  fmt 0%
        values: B=0.3068111111
[19] A="Reference value: 2003 national VAD survey result" [note]
    B  ='VMNIS VAD survey data'!F6   <- as written in B19  fmt 0%
        values: B=0.54
[20] A="Guess of how much VAD has declined relative to 2003 survey" [note]
    B  entered values: B=0.35  fmt 0%
[21] A="Best guess of current VAD rate"
    B  =B19*(1-B20)   <- as written in B21  fmt 0.0%
        values: B=0.351
[22] A="Difference from current input"
    B  =(B21-B18)/B18   <- as written in B22  fmt 0%
        values: B=0.1440263644
```
