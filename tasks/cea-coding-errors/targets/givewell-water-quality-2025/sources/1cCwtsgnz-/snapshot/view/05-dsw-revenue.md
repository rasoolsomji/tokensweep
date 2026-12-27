# DSW Revenue

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="DSW expected revenue (GW calcs)"
[2] B="Nov 2021, rollover funds" | C="Expected revenue, 2022" | D="Expected revenue, 2023" | E="Expected revenue, 2024" | F="Expected revenue, 2025"
[3] A:F="[redacted]"
[4] A="[redacted]" | D:F="[redacted]"
[5] A="[redacted]" | C:F="[redacted]"
[6] A="[redacted]" | C:F="[redacted]"
[7] A="[redacted]" | C:F="[redacted]"
[8] A="Total Revenue, by year"
    B:F  entered values: B=2120000, C=3868175, D=2234977, E=2234977, F=2234977  fmt "$"#,##0
[9] A="Total Revenue, 5 years"
    B  entered values: B=12693106  fmt "$"#,##0
[11] A="DSW expected revenue - comparison with previous years (GW calcs)"
[12] B="2018-2020" | C="2022-2025 (exp)" | D="2018-2020, %" | E="% revenue decrease"
[13] A:E="[redacted]"
[14] A:E="[redacted]"
[15] A:E="[redacted]"
[16] A:E="[redacted]"
[17] A:E="[redacted]"
[18] A="Total Revenue"
    B:C  entered values: B=15661830.95, C=10573106  fmt "$"#,##0
    D  entered values: D=1  fmt 0%
    E  entered values: E=0.4936843894  fmt 0.00%
[20] A="Yearly average"
    B  =B18/3   <- as written in B20  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=5220610.317
    C  =C18/4   <- as written in C20  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: C=2643276.5
[22] A="DSW runway, months" | C="Calc"
    B  =B8/(sum('Grant size'!C7:E7)/4)*12   <- as written in B22  fmt #,##0
        values: B=4.247020809
```
