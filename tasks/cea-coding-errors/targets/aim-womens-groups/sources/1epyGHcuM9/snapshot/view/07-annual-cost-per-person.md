# Annual cost per person

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Mill size (installed capacity of mill (MT/day))" [note] | B="2-10" | C="10-20" | D="20-60" | E="60-100" | F="100+" | G="Total"
[3] A="Annual costs"
    B  =HYPERLINK("https://docs.google.com/spreadsheets/d/1x85jixKwNeDsFQIJl7aCDENleAKebl__vA9iH8ITYO4/edit#gid=882934621","Source 1")   <- as written in B3  (pattern 1 of 2 in this row)
        values: B=Source 1
    C  =HYPERLINK("https://docs.google.com/spreadsheets/d/1QJN8YbrTj0_OLjjrshTUtIp3rcyGgdrcf4wP24JIc-s/edit#gid=330424263","Source 2")   <- as written in C3  (pattern 2 of 2 in this row)
        values: C=Source 2
[5] A="Production costs"
[6] A="Average installed capacity (MT/day)"
    B  =(2+10)/2   <- as written in B6  (pattern 1 of 5 in this row)
        values: B=6
    C  =(10+20)/2   <- as written in C6  (pattern 2 of 5 in this row)
        values: C=15
    D  =(20+60)/2   <- as written in D6  (pattern 3 of 5 in this row)
        values: D=40
    E  =(60+100)/2   <- as written in E6  (pattern 4 of 5 in this row)
        values: E=80
    F  =125   <- as written in F6  (pattern 5 of 5 in this row)
        values: F=125
[7] A="Proportion of installed capacity actually utilised" [note]
    B:F  =(0.75*0.75)+(0.25*0.5)   <- as written in B7  fmt 0.00
        values: B=0.6875, C=0.6875, D=0.6875, E=0.6875, F=0.6875
[8] A="Average actual production volume (MT/day)" [note]
    B:F  =B7*B6   <- as written in B8  fmt 0.0
        values: B=4.125, C=10.3125, D=27.5, E=55, F=85.9375
[9] A="% Atta that Fortify Health expects to eventually fortify in steady state"
    B:F  entered values: B=0.38, C=0.57, D=0.55, E=0.614, F=0.51  fmt 0%
[10] A="MT/day of fortified atta per mill"
    B:F  =B8*B9   <- as written in B10
        values: B=1.5675, C=5.878125, D=15.125, E=33.77, F=43.828125
[11] A="Total number of mills"
    B:F  entered values: B=2, C=6, D=5, E=4, F=3
[12] A="Total MT/day of fortified atta"
    B:F  =B10*B11   <- as written in B12
        values: B=3.135, C=35.26875, D=75.625, E=135.08, F=131.484375
[13] A="Total MT/year fortified atta (assuming 25 days/month operation)"
    B:F  =B12*300   <- as written in B13
        values: B=940.5, C=10580.625, D=22687.5, E=40524, F=39445.3125
[14] A="Multiplier to incorporate "overages" for less precise equipment" [note]
    B:F  entered values: B=1.2, C=1.15, D=1.1, E=1.05, F=1  fmt 0%
[15] A="Premix cost"
[16] A="Premix cost per MT"
    B:F  =1.5*B14   <- as written in B16  fmt "$"#,##0.00
        values: B=1.8, C=1.725, D=1.65, E=1.575, F=1.5
[17] A="Total premix cost"
    B:F  =B13*B16   <- as written in B17  fmt "$"#,##0
        values: B=1692.9, C=18251.57813, D=37434.375, E=63825.3, F=59167.96875
[18] A="Equipment cost"
[19] A="Average equipment cost for mill size"
    B:F  entered values: B=1500, C=4000, D=5000, E=12000, F=15000  fmt "$"#,##0
[20] A="Total up-front equipment cost"
    B:F  =B19*B11   <- as written in B20  fmt "$"#,##0
        values: B=3000, C=24000, D=25000, E=48000, F=45000
[21] A="Annual equipment depreciation rate" [note]
    B:F  entered values: B=0.15, C=0.15, D=0.15, E=0.15, F=0.15  fmt 0.00
[22] A="Total equipment cost per year"
    B:F  =B20*B21   <- as written in B22  fmt "$"#,##0
        values: B=450, C=3600, D=3750, E=7200, F=6750
[23] A="Total costs per annum (premix + equipment)"
    B:F  =B22+B17   <- as written in B23  (pattern 1 of 2 in this row)  fmt "$"#,##0
        values: B=2142.9, C=21851.57813, D=41184.375, E=71025.3, F=65917.96875
    G  =SUM(B23:F23)   <- as written in G23  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: G=202122.1219
[25] A="Additional costs" | B="Total"
[26] A="Staff costs"
    B  entered values: B=265000  fmt "$"#,##0
[27] A="Mill operations"
    B  entered values: B=70000  fmt "$"#,##0
[28] A="Business and publications"
    B  entered values: B=33350  fmt "$"#,##0
[29] A="Travel"
    B  entered values: B=38800  fmt "$"#,##0
[30] A="Registration, legal fees and fiscal sponsorship fees"
    B  entered values: B=37311  fmt "$"#,##0
[31] A="Contingency"
    B  entered values: B=7200  fmt "$"#,##0
[32] A="Monitoring and evaluation" [note]
    B  entered values: B=100000  fmt "$"#,##0
[33] A="Total additional costs"
    B  =SUM(B26:B32)   <- as written in B33  fmt "$"#,##0
        values: B=551661
[35] A="Total cost per annum"
    B  =G23+B33   <- as written in B35  fmt "$"#,##0
        values: B=753783.1219
[38] A="Beneficiaries reached"
[39] A="Average consumption of atta per person per day (grams)" [note]
    B  entered values: B=164.38  fmt #,##0
[40] A="Average consumption of atta per person per year (grams)"
    B  =B39*365   <- as written in B40  fmt #,##0
        values: B=59998.7
[41] A="Total quantity of fortified atta produced per year (metric tons)" [note]
    B  =((B11*B10)+(C11*C10)+(D11*D10)+(E11*E10)+(F11*F10))*(300)   <- as written in B41  fmt #,##0
        values: B=114177.9375
[42] A="Wastage adjustment" [note]
    B  entered values: B=0.218  fmt 0%
[43] A="Total quantity of fortified atta produced per year after wastage (metric tons)"
    B  =(1-B42)*B41   <- as written in B43  fmt 0
        values: B=89287.14713
[44] A="Total beneficiaries"
    B  =(B43*1000000)/B40   <- as written in B44  fmt #,##0
        values: B=1488151.362
[46] A="Annual cost per person (nominal USD)"
    B  =B35/B44   <- as written in B46  fmt [$$-409]#,##0.00
        values: B=0.5065231542
[51] A="Notes:"
[52] A="Fortify Health worked out the number of beneficiaries per daily metric ton as follows:"
[53] A="Daily quantity of atta supply per metric ton produced (given production is 300 days per year) (grams)"
    B  =1000000*(300/365)   <- as written in B53  fmt #,##0
        values: B=821917.8082
[54] A="Total beneficiaries per daily metric ton of atta"
    B  =B53/B39   <- as written in B54  fmt #,##0
        values: B=5000.108336
```
