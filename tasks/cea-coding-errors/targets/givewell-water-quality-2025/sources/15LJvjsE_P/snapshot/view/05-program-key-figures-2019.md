# Program_key figures, 2019

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Current footprint"
[2] B="Kenya" | C="Uganda" | D="Malawi" | E="Total" | F="Source"
[3] A="Number of dispensers, 2019" | F=""Program calcs" tab"
    B:D  ='Program_calcs, 2019'!B6   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=18003, C=5302, D=3728
    E  =SUM(B3:D3)   <- as written in E3  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=27033
[4] A="No. People drinking water chlorinated by DSW, 2019" | F=""Program calcs" tab"
    B:D  ='Program_calcs, 2019'!B10   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1053731.649, C=820767.4306, D=436607.6077
    E  =SUM(B4:D4)   <- as written in E4  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=2311106.687
[5] A="Yearly maintenance budget" | F="DSW Grant size, costs and RFMF_2021 (redacted)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1998201915", "Source: Summary!D10:D10")/4   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 4 in this row)  fmt "$"#,##0
        values: B=3458361.5
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1998201915", "Source: Summary!c10:c10")/4   <- Google-only formula recovered from the export wrapper, as in C5; the stored result is all the export keeps  (pattern 2 of 4 in this row)  fmt "$"#,##0
        values: C=1900013.19
    D  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1998201915", "Source: Summary!b10:b10")/4   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt "$"#,##0
        values: D=1560562.75
    E  =SUM(B5:D5)   <- as written in E5  (pattern 4 of 4 in this row)  fmt "$"#,##0
        values: E=6918937.44
[7] A="Expansion"
[8] B="Uganda" | C="Malawi" | D="Total"
[9] F=""Program calcs" tab"
    A  ='Program_calcs, 2019'!A16   <- as written in A9  (pattern 1 of 3 in this row)
        values: A=New dispensers per country
    B:C  ='Program_calcs, 2019'!C16   <- as written in B9  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=12000, C=12000
    D  =sum(B9:C9)   <- as written in D9  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=24000
[10] F=""Program calcs" tab"
    A  ='Program_calcs, 2019'!A19   <- as written in A10  (pattern 1 of 3 in this row)
        values: A=No. People drinking water chlorinated by…
    B:C  ='Program_calcs, 2019'!C19   <- as written in B10  (pattern 2 of 3 in this row)  fmt #,##0
        values: B=1857640.356, C=1405389.295
    D  =sum(B10:C10)   <- as written in D10  (pattern 3 of 3 in this row)  fmt #,##0
        values: D=3263029.651
[11] A="Yearly maintenance budget" | F="DSW Grant size, costs and RFMF_2021 (redacted)"
    B  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1998201915", "Source: Summary!c7:c7")/4   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt "$"#,##0
        values: B=3111519.125
    C  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1az4JbTZ95Xdhf3NTwNABUqUL7pkM6WlLRTmCAB8Q7zg/edit#gid=1998201915", "Source: Summary!b7:b7")/4   <- Google-only formula recovered from the export wrapper, as in C11; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt "$"#,##0
        values: C=3312273.8
    D  =sum(B11:C11)   <- as written in D11  (pattern 3 of 3 in this row)  fmt "$"#,##0
        values: D=6423792.925
```
