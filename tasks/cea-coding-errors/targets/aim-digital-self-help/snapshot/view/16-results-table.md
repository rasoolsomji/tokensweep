# Results Table

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="Method" | C="Description" | D="$/ DALY" | E="$/ WELLBY" | H="Scale (people reached)" | I="Staffing assumption" | J="$/ person reached" | K="$/ DALY" | L="$/ WELLBY" | M="Notes"
[3] B="AIM Estimates" | I="Proxy from Kaya Guides (720 participants)" | M="Based on Kaya’s observed costs; already near AIM’s ~$220/DALY bar"
    H  entered values: H=1000  fmt #,##0
    J  entered values: J=52.63  fmt "$"#,##0.00
    K:L  entered values: K=350, L=87  fmt "$"#,##0
[4] B="1. Converting PHQ-9 to DALYs" | C="Converting PHQ-9 Scores to DW and then to DALYs. See method 1 of section" | I="4 full-time staff + 2 co-founders" | J="–" | L="–"
    D  =Results!F15   <- as written in D4  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=120.3045601
    E  =Results!F18   <- as written in E4  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=31.49334033
    H  entered values: H=10000  fmt #,##0
    K  entered values: K=41  fmt "$"#,##0
    F:G  EMPTY (no value, no formula)
[5] B="2. Using SDs to WELLBYs (HLI-style)" | C="Using Standard-deviation approach using a similar methods to Happier Lives Institute. See Method 2 section" | I="7 full-time staff + 2 co-founders" | J="–" | L="–"
    D  =Results!F16   <- as written in D5  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=81.61191732
    E  =Results!F19   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=21.36437626
    H  entered values: H=50000  fmt #,##0
    K  entered values: K=15  fmt "$"#,##0
    F:G  EMPTY (no value, no formula)
[6] B="Average of 1 & 2" | C="Average of two methods above"
    D  =Results!F17   <- as written in D6  (pattern 1 of 2 in this row)  fmt [$$]#,##0.00
        values: D=97.25096174
    E  =Results!F20   <- as written in E6  (pattern 2 of 2 in this row)  fmt [$$]#,##0.00
        values: E=25.45836695
[7] B="Kaya Guides Estimates"
[8] B="Multiple Estimates" | C="This has 4 ways Kaya Guide estimated overall effect (see Kaya Public CEA)"
    D:E  =#REF!   <- as written in D8
        values: D=#REF!, E=#REF!
[10] B="Method" | C="Description" | D="DALY" | E="WELLBY"
[11] B="AIM Estimates"
[12] B="1. Converting PHQ-9 to DALYs" | C="Converting PHQ-9 Scores to DW and then to DALYs. See method 1 of section"
    D  =Effects!F67   <- as written in D12  (pattern 1 of 2 in this row)  fmt 0.00
        values: D=0.1139328791
    E  =Effects!F70   <- as written in E12  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.4352235981
[13] B="2. Using SDs to WELLBYs (HLI-style)" | C="Using Standard-deviation approach using a similar methods to Happier Lives Institute. See Method 2 section"
    D  =Effects!F68   <- as written in D13  (pattern 1 of 2 in this row)  fmt 0.00
        values: D=0.1679490612
    E  =Effects!F71   <- as written in E13  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.6415654136
[14] B="Average of 1 & 2" | C="Average of two methods above"
    D  =Effects!F69   <- as written in D14  (pattern 1 of 2 in this row)  fmt 0.00
        values: D=0.1409409701
    E  =Effects!F72   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=0.5383945059
[15] B="Kaya Guides Estimates"
[16] B="Multiple Estimates" | C="This is a weighted average of 6 ways Kaya Guide estimated overall effects (see Kaya Public CEA)"
    D:E  =#REF!   <- as written in D16
        values: D=#REF!, E=#REF!
```
