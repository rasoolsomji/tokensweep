# Africa excise taxes

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Average excise tax rates in African countries (percent of total price). Source: Bird and Wallace (2010) https://icepp.gsu.edu/files/2015/03/ispwp1031.pdf"
[2] B="Beer" | C="Wine" | D="Spirits" | E="Average"
[3] A="Benin"
    B:D  entered values: B=10, C=10, D=10  fmt 0.0
    E  =average(B3:D3)   <- as written in E3  fmt 0.0
        values: E=10
[4] A="Burkina Faso"
    B:D  entered values: B=25, C=25, D=25  fmt 0.0
    E  =average(B4:D4)   <- as written in E4  fmt 0.0
        values: E=25
[5] A="Burundi"
    B:D  =(31+51)/2   <- as written in B5  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=41, C=41, D=41
    E  =average(B5:D5)   <- as written in E5  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=41
[6] A="Cote d'Ivoire"
    B:D  =(30+8)/2   <- as written in B6  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=19, C=19, D=19
    E  =average(B6:D6)   <- as written in E6  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=19
[7] A="DRC"
    B  =(20+25)/2   <- as written in B7  (pattern 1 of 3 in this row)  fmt 0.0
        values: B=22.5
    C  =(20+20+25+15+25+20)/6   <- as written in C7  (pattern 2 of 3 in this row)  fmt 0.0
        values: C=20.83333333
    D  entered values: D=40  fmt 0.0
    E  =average(B7:D7)   <- as written in E7  (pattern 3 of 3 in this row)  fmt 0.0
        values: E=27.77777778
[8] A="Ghana"
    B:D  entered values: B=30, C=30, D=25  fmt 0.0
    E  =average(B8:D8)   <- as written in E8  fmt 0.0
        values: E=28.33333333
[9] A="Guinea Bissau"
    B:D  entered values: B=5, C=5, D=30  fmt 0.0
    E  =average(B9:D9)   <- as written in E9  fmt 0.0
        values: E=13.33333333
[10] A="Kenya"
    B  =(85+85+60+60)/4   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=72.5
    C:D  entered values: C=45, D=65  fmt 0.0
    E  =average(B10:D10)   <- as written in E10  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=60.83333333
[11] A="Malawi"
    B  =(15+30+15+30)/4   <- as written in B11  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=22.5
    C:D  entered values: C=65, D=65  fmt 0.0
    E  =average(B11:D11)   <- as written in E11  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=50.83333333
[12] A="Mali"
    B:D  entered values: B=5, C=5, D=5  fmt 0.0
    E  =average(B12:D12)   <- as written in E12  fmt 0.0
        values: E=5
[13] A="Mauritius"
    B  entered values: B=37.8  fmt 0.0
    E  =average(B13:D13)   <- as written in E13  fmt 0.0
        values: E=37.8
[14] A="Niger"
    B  =(25+45)/2   <- as written in B14  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=35
    C:D  entered values: C=45, D=45  fmt 0.0
    E  =average(B14:D14)   <- as written in E14  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=41.66666667
[15] A="Rwana"
    B  =(57+22+57)/3   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=45.33333333
    C:D  entered values: C=70, D=70  fmt 0.0
    E  =average(B15:D15)   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=61.77777778
[16] A="Senegal"
    B:D  entered values: B=30, C=30, D=30  fmt 0.0
    E  =average(B16:D16)   <- as written in E16  fmt 0.0
        values: E=30
[17] A="Togo"
    B:D  entered values: B=10, C=15, D=15  fmt 0.0
    E  =average(B17:D17)   <- as written in E17  fmt 0.0
        values: E=13.33333333
[18] A="Uganda"
    B  =(60+30+60)/3   <- as written in B18  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=50
    C:D  entered values: C=60, D=60  fmt 0.0
    E  =average(B18:D18)   <- as written in E18  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=56.66666667
[19] A="Zambia"
    B  =(35+75+35+75)/4   <- as written in B19  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=55
    C:D  entered values: C=125, D=125  fmt 0.0
    E  =average(B19:D19)   <- as written in E19  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=101.6666667
[20] A="Average"
    B:E  =average(B3:B19)   <- as written in B20  fmt 0.0
        values: B=30.33137255, C=38.17708333, D=41.875, E=36.70718954
[22] A="Other sources:"
[23] A="This paper estimates an average of 74.5% beer tax in SSA: Bolnick, Bruce R., and Jonathan Haughton. Tax policy in Sub-Saharan Africa: examining the role of excise taxation. United States Agency for International Development, Bureau for Africa, Office of Sustainable Development, 1998."
```
