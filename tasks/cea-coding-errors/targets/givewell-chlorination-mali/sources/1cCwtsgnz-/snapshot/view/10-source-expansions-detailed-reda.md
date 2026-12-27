# Source Expansions detailed reda

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Scale-up phase (15 months)" | D="Maintenance Yr1" | E="Maintenance Yr2" | F="Maintenance Yr3" | G="Maintenance Yr4"
[2] A="UGANDA"
[3] A:G="[redacted]"
[4] A:G="[redacted]"
[5] A:G="[redacted]"
[6] A:G="[redacted]"
[7] A:G="[redacted]"
[8] A:G="[redacted]"
[9] A:G="[redacted]"
[10] A:G="[redacted]"
[11] A:G="[redacted]"
[12] A:G="[redacted]"
[13] A:G="[redacted]"
[14] A:G="[redacted]"
[15] A:G="[redacted]"
[16] A:G="[redacted]"
[17] A:G="[redacted]" | H="Total (excl scale-up phase)"
[18] A="TOTAL"
    B,D:H  entered values: B=5516885.253, D=2887637.042, E=3032018.894, F=3183619.839, G=3342800.831, H=12446076.6  fmt "$"#,##0
    C  EMPTY (no value, no formula)
[20] A="MALAWI"
[21] A:G="[redacted]"
[22] A:G="[redacted]"
[23] A:G="[redacted]"
[24] A:G="[redacted]"
[25] A:G="[redacted]"
[26] A:G="[redacted]"
[27] A:G="[redacted]"
[28] A:G="[redacted]"
[29] A:G="[redacted]"
[30] A:G="[redacted]"
[31] A:G="[redacted]"
[32] A:G="[redacted]"
[33] A:G="[redacted]"
[34] A:G="[redacted]"
[35] A:G="[redacted]" | H="Total (excl scale-up phase)"
[36] A="TOTAL"
    B,D:H  entered values: B=5366821.768, D=3073946.738, E=3227644.075, F=3389026.279, G=3558477.593, H=13249094.69  fmt "$"#,##0
    C  EMPTY (no value, no formula)
[38] A="Total Scale-up phase Uganda & Malawi" | G="Total maintenance phase Uganda & Malawi"
    B,H  entered values: B=10883707.02, H=25695171.29  fmt "$"#,##0
[43]
    B  =B38/H43   <- as written in B43  (pattern 1 of 2 in this row)
        values: B=20.3313662
    H  =H38/(12*4)   <- as written in H43  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: H=535316.0685
[44]
    D  =D36/(24000)   <- as written in D44  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: D=128.0811141
    E:G  =E36/(12000)   <- as written in E44  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: E=268.9703396, F=282.4188566, G=296.5397994
```
