# Coverage projection

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="2026 (expansion districts)" | C="2027 (expansion districts)" | D="2027 (currently supported districts)"
[2] A="Target population for SMC (mean per cycle)" | E="See "Source: Target population 2026_27" tab"
    B:C  ='Source Target population 2026_2'!E50   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=692412.8501, C=717339.7127
    D  ='Source Target population 2026_2'!F49   <- as written in D2  (pattern 2 of 2 in this row)  fmt #,##0
        values: D=300219.332
[4] A="Average coverage across cycles" | E="In 2024, Malaria Consortium was targeting 30 districts that had been receiving SMC for at least a few years; in 2026, Malaria Consortium will be targeting 43 districts, 31 of which have not previously received SMC. We expect coverage in these districts to be lower at first, and our rough guess is we'll see a reduction in coverage of 10 percentage points in 2026 relative to 2024 coverage achieved. …"
    B  =average(86.7%,86.5%,82.9%,90.5%)-10%   <- as written in B4  (pattern 1 of 3 in this row)  fmt 0.0%
        values: B=0.7665
    C  =B4+5%   <- as written in C4  (pattern 2 of 3 in this row)  fmt 0.0%
        values: C=0.8165
    D  =average(86.7%,86.5%,82.9%,90.5%)   <- as written in D4  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.8665
[5] A="Number of cycles" | E="See "Source: Target population 2026_27" tab"
    B  =average.weighted(filter('Source Target population 2026_2'!$D$3:$D$45,'Source Target population 2026_2'!$C$3:$C$45="N"),filter('Source Target population 2026_2'!$E$3:$E$45,'Source Target population 2026_2'!$C$3:$C$45="N"))   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0
        values: B=5
    C  =average.weighted(filter('Source Target population 2026_2'!$D$3:$D$45,'Source Target population 2026_2'!$C$3:$C$45="N"),filter('Source Target population 2026_2'!$F$3:$F$45,'Source Target population 2026_2'!$C$3:$C$45="N"))   <- Google-only formula recovered from the export wrapper, as in C5; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0
        values: C=5
    D  =average.weighted(filter('Source Target population 2026_2'!$D$3:$D$45,'Source Target population 2026_2'!$C$3:$C$45="Y"),filter('Source Target population 2026_2'!$F$3:$F$45,'Source Target population 2026_2'!$C$3:$C$45="Y"))   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0
        values: D=3.914537229
[6] A="Person-months of coverage" | E="Calculation"
    B:D  =B4*B5*B2   <- as written in B6  fmt #,##0
        values: B=2653672.248, C=2928539.377, D=1018327.915
```
