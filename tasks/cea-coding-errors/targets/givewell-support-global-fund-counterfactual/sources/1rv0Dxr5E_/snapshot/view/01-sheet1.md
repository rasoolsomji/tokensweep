# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="SOURCE: https://malariajournal.biomedcentral.com/articles/10.1186/1475-2875-11-93#MOESM1, Additional File 5"
[2] A="Channel of delivery" | B="Country" | C="Year" | D="Source" | E="Cost of delivery*" | F="Commodity Cost (3 year life)*" | G="Total (Delivery + Commodity)*" | H="Cost per / year of availability (year of protection)**" | I="Cost of delivery**"
[3] A="Antenatal clinics (with charges for nets)" | B="Burkina Faso" | D="[24]"
    C,E:I  entered values: C=2006, E=3.68, F=5.18, G=8.86, H=3.33, I=3.91
[4] B="Kenya (WHO)" | D="[28]"
    C,E:I  entered values: C=2007, E=2.52, F=6.17, G=8.69, H=3.17, I=2.6
[5] B="Malawi" | D="[21]"
    C,E:I  entered values: C=2005, E=1.01, F=2.19, G=3.2, H=1.24, I=1.11
[6] B="Tanzania" | D="[22]"
    C,E:I  entered values: C=2005, E=2.06, F=3.4, G=5.46, H=2.12, I=2.26
[7] B="Malawi" | D="[22]"
    C,E:I  entered values: C=2005, E=0.7, F=1.54, G=2.24, H=0.87, I=0.77
[8] A="Antenatal clinics (nets provided free)" | B="DRC" | D="[25]"
    C,E:I  entered values: C=2006, E=1.51, F=8, G=9.51, H=3.57, I=1.61
[9] B="Kenya" | D="[28]"
    C,E:I  entered values: C=2008, E=1.97, F=5.2, G=7.17, H=2.57, I=1.99
[10] B="Uganda" | D="[18]"
    C,E:I  entered values: C=2007, E=2.27, F=5.26, G=7.53, H=2.75, I=2.35
[11] B="Zanzibar" | D="[26]"
    C,E:I  entered values: C=2005, E=2.07, F=6.52, G=8.59, H=3.33, I=2.27
[12] A="Average ANC (Free nets)"
    E:I  =average(E8:E11)   <- as written in E12  fmt "$"#,##0.00
        values: E=1.955, F=6.245, G=8.2, H=3.055, I=2.055
[13] A="Average ANC delivery"
    E:I  =average(E3:E11)   <- as written in E13  fmt "$"#,##0.00
        values: E=1.976666667, F=4.828888889, G=6.805555556, H=2.55, I=2.096666667
[14] A="Mass campaign (nets provided free)" | B="Uganda" | D="[18]"
    C,E:I  entered values: C=2007, E=1.23, F=5.74, G=6.97, H=2.55, I=1.27
[15] B="Uganda" | D="[18]"
    C,E:I  entered values: C=2007, E=0.76, F=5.26, G=6.02, H=2.2, I=0.79
[16] B="Uganda" | C="2005–06" | D="[27]"
    E:I  entered values: E=1.05, F=5.8, G=6.85, H=2.66, I=1.15
[17] B="Uganda" | C="2008–09" | D="[27]"
    E:I  entered values: E=1.24, F=5.63, G=6.87, H=2.46, I=1.25
[18] B="Zanzibar" | C="2005–06" | D="[26]"
    E:I  entered values: E=1.59, F=6.52, G=8.11, H=3.15, I=1.75
[19] B="Zanzibar" | C="2008–09" | D="[26]"
    E:I  entered values: E=1.62, F=6.13, G=7.75, H=2.77, I=1.64
[20] B="Togo" | D="[19]"
    C,E:I  entered values: C=2004, E=1.25, F=4.32, G=5.57, H=2.23, I=1.42
[21] B="Eritrea" | D="[23]"
    C,E:I  entered values: C=2005, E=1.47, F=1.36, G=2.83, H=1.1, I=1.61
[22] B="Ghana" | D="[17]"
    C,E:I  entered values: C=2002, E=0.32, F=3.42, G=3.74, H=1.58, I=0.38
[23] B="Tanzania" | D="[29]"
    C,E:I  entered values: C=2009, E=1.83, F=5.24, G=7.07, H=2.5, I=1.83
[24] A="Average mass campaigns"
    E:I  =average(E14:E23)   <- as written in E24  fmt "$"#,##0.00
        values: E=1.236, F=4.942, G=6.178, H=2.32, I=1.309
[25] A="Retail sales" | B="Burkina Faso" | D="[26]"
    C,E:I  entered values: C=2006, E=3.69, F=5.13, G=8.82, H=3.31, I=3.92
[26] B="Kenya" | D="[28]"
    C,E:I  entered values: C=2008, E=2.06, F=5.2, G=7.26, H=2.6, I=2.08
[27] B="Tanzania" | D="[22]"
    C,E:I  entered values: C=2006, E=4.66, F=2.98, G=7.64, H=2.87, I=4.95
[28] B="Senegal" | D="[22]"
    C,E,I  entered values: C=2005, E=3.64, I=3.99
    F:H  EMPTY (no value, no formula)
[29] A="Median Value"
    H:I  entered values: H=2.57, I=1.64
[30] A="Ratio of ANC delivery w/ free nets to mass campaigns"
    G  =G12/G24   <- as written in G30  fmt 0.00
        values: G=1.327290385
[31] A="Ratio of mass campaign costs to ANC delivery with free nets"
    G  =G24/G12   <- as written in G31  fmt 0.00
        values: G=0.7534146341
```
