# Supplementation interval

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Study" [note] | B="RR" [note] | C="RE weight" [note] | D="Treatment schedule" | E="Supplementation interval (mo)" [note] | F="Dose-per-frequency" [note] | G="Estimated annual dose (I.U.)"
[3] A="Agarwal et al. (1995)" [note] | D="Every 4 months" [note]
    B  entered values: B=1.218  fmt 0.00
    C  entered values: C=0.0385941  fmt 0.0%
    E:F  entered values: E=4, F=100000  fmt #,##0
    G  =F3*3   <- as written in G3  fmt #,##0
        values: G=300000
[4] A="Daulaire et al. (1992)" [note] | D="One-off, 5-month follow-up" [note]
    B  entered values: B=0.74  fmt 0.00
    C  entered values: C=0.0961523  fmt 0.0%
    E:F  entered values: E=5, F=200000  fmt #,##0
    G  =F4*1   <- as written in G4  fmt #,##0
        values: G=200000
[5] A="DEVTA trial (2013)" [note] | D="Every 6 months" [note]
    B  entered values: B=0.96  fmt 0.00
    C  entered values: C=0.1649903  fmt 0.0%
    E:F  entered values: E=6, F=200000  fmt #,##0
    G  =F5*2   <- as written in G5  fmt #,##0
        values: G=400000
[6] A="Fisker et al. (2014)" [note] | D="One-off, 6-month follow-up" [note]
    B  entered values: B=0.93  fmt 0.00
    C  entered values: C=0.0828745  fmt 0.0%
    E:F  entered values: E=6, F=200000  fmt #,##0
    G  =F6*1   <- as written in G6  fmt #,##0
        values: G=200000
[7] A="Herrera et al. (1992)" [note] | D="Every 6 months" [note]
    B  entered values: B=1.06  fmt 0.00
    C  entered values: C=0.1075068  fmt 0.0%
    E:F  entered values: E=6, F=200000  fmt #,##0
    G  =F7*2   <- as written in G7  fmt #,##0
        values: G=400000
[8] A="Pant et al. (1996)" [note] | D="Every 6 months" [note]
    B  entered values: B=0.57  fmt 0.00
    C  entered values: C=0.0631944  fmt 0.0%
    E:F  entered values: E=6, F=200000  fmt #,##0
    G  =F8*1   <- as written in G8  fmt #,##0
        values: G=200000
[9] A="Rahmathullah et al. (1990)" [note] | D="Every week" [note]
    B  entered values: B=0.46  fmt 0.00
    C  entered values: C=0.0636537  fmt 0.0%
    E  entered values: E=0.25  fmt #,##0.00
    F  entered values: F=8333  fmt #,##0
    G  =F9*52   <- as written in G9  fmt #,##0
        values: G=433316
[10] A="Ross SURVIVAL (1993)" [note] | D="Every 4 months" [note]
    B  entered values: B=0.81  fmt 0.00
    C  entered values: C=0.13144  fmt 0.0%
    E:F  entered values: E=4, F=200000  fmt #,##0
    G  =F10*3   <- as written in G10  fmt #,##0
        values: G=600000
[11] A="Sommer et al. (1986)" [note] | D="Every 6 months" [note]
    B  entered values: B=0.73  fmt 0.00
    C  entered values: C=0.092099  fmt 0.0%
    E:F  entered values: E=6, F=200000  fmt #,##0
    G  =F11*2   <- as written in G11  fmt #,##0
        values: G=400000
[12] A="Vijaravaghavan et al. (1990)" [note] | D="Every 6 months" [note]
    B  entered values: B=1.017  fmt 0.00
    C  entered values: C=0.0419856  fmt 0.0%
    E:F  entered values: E=6, F=200000  fmt #,##0
    G  =F12*2   <- as written in G12  fmt #,##0
        values: G=400000
[13] A="West et al. (1991)" [note] | D="Every 4 months" [note]
    B  entered values: B=0.7  fmt 0.00
    C  entered values: C=0.1175092  fmt 0.0%
    E:G  entered values: E=4, F=200000, G=600000  fmt #,##0
[17] A="Weighted average supplementation interval, mo"
    C  =AVERAGE.WEIGHTED(E3:E16,C3:C16)   <- Google-only formula recovered from the export wrapper, as in C17; the stored result is all the export keeps  fmt 0.00
        values: C=4.962752221
```
