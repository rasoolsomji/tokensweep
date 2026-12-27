# Source Population decline

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Forecasted changes in population over time, India, both sexes, under 20"
[2] A="Year"
    B:C  entered values: B=2021, C=2022
    D:N  =C2+1   <- as written in D2
        values: D=2023, E=2024, F=2025, G=2026, H=2027, I=2028, J=2029, K=2030, L=2031, M=2032, N=2033
[3] A="Population (in millions)" | O="Source: http://ihmeuw.org/5svp"
    B:N  entered values: B=515.68, C=510.82, D=506.03, E=501.07, F=495.8, G=490.13, H=484.06, I=477.57, J=470.7, K=463.52, L=456.12, M=448.62, N=440.85
[4] A="Percent decline per year"
    C:N  =C3/B3-1   <- as written in C4  fmt 0.00%
        values: C=-0.009424449271, D=-0.009377079989, E=-0.009801790408, F=-0.01051749257, G=-0.01143606293, H=-0.01238446943, I=-0.01340742883, J=-0.01438532571, K=-0.0152538772, L=-0.01596479116, M=-0.0164430413, N=-0.01731978066
```
