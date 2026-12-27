# RFMF_MC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Room for more funding projections: Malaria Consortium's SMC program"
[3] A="Total RFMF (millions USD)"
[5] E="Total"
    B:D  entered values: B=2021, C=2022, D=2023
[6] A="Total funding gap"
    B:E  =sum(B10:B18)   <- as written in B6  fmt "$"#,##0.0
        values: B=0, C=0.6494476932, D=44.08010084, E=44.72954853
[8] A="RFMF by project (millions USD)"
[9] A="Project" | E="Total" | G="Charity prioritization" [note] | H="Expansion or extension?"
    B:D  entered values: B=2021, C=2022, D=2023
[10] A="Expansion in Chad in 2022" | B="-" | D="-" | H="Expansion"
    C  entered values: C=0.6494476932  fmt "$"#,##0.0
    E  =sum(B10:D10)   <- as written in E10  fmt "$"#,##0.0
        values: E=0.6494476932
    G  entered values: G=2
    F  EMPTY (no value, no formula)
[11] A="Maintain 2020 scale in Burkina Faso in 2023" | B:C="-" | H="Extension"
    D  entered values: D=8.024466449  fmt "$"#,##0.0
    E  =sum(B11:D11)   <- as written in E11  fmt "$"#,##0.0
        values: E=8.024466449
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[12] A="Maintain 2020 scale in Chad in 2023" | B:C="-" | H="Extension"
    D  entered values: D=6.662133693  fmt "$"#,##0.0
    E  =sum(B12:D12)   <- as written in E12  fmt "$"#,##0.0
        values: E=6.662133693
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[13] A="Maintain 2020 scale in Nigeria in 2023" | B:C="-" | H="Extension"
    D  entered values: D=19.75993208  fmt "$"#,##0.0
    E  =sum(B13:D13)   <- as written in E13  fmt "$"#,##0.0
        values: E=19.75993208
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[14] A="Maintain 2020 scale in Togo in 2023" | B:C="-" | H="Extension"
    D  entered values: D=2.083888122  fmt "$"#,##0.0
    E  =sum(B14:D14)   <- as written in E14  fmt "$"#,##0.0
        values: E=2.083888122
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[15] A="Maintain 2021 expansion in Burkina Faso in 2023" | B:C="-" | H="Extension of expansion"
    D  entered values: D=0.7914645732  fmt "$"#,##0.0
    E  =sum(B15:D15)   <- as written in E15  fmt "$"#,##0.0
        values: E=0.7914645732
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[16] A="Maintain 2021 expansion in Chad in 2023" | B:C="-" | H="Extension of expansion"
    D  entered values: D=0.4402435891  fmt "$"#,##0.0
    E  =sum(B16:D16)   <- as written in E16  fmt "$"#,##0.0
        values: E=0.4402435891
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[17] A="Maintain 2021 expansion in Nigeria in 2023" | B:C="-" | H="Extension of expansion"
    D  entered values: D=5.655587185  fmt "$"#,##0.0
    E  =sum(B17:D17)   <- as written in E17  fmt "$"#,##0.0
        values: E=5.655587185
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[18] A="Maintain 2022 expansion in Chad in 2023" | B:C="-" | H="Extension of expansion"
    D  entered values: D=0.6623851492  fmt "$"#,##0.0
    E  =sum(B18:D18)   <- as written in E18  fmt "$"#,##0.0
        values: E=0.6623851492
    G  entered values: G=3
    F  EMPTY (no value, no formula)
[20] A="Source:"
[21] A="[Post-OP] GiveWell's room for more funding analysis for Malaria Consortium's SMC program (2020)"
```
