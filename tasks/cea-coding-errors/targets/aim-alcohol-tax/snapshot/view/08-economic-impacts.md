# Economic impacts

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Impact of alcohol consumption (% of GDP)"
[2] A="Country" | B="Baumberg (2009)" | C="Thavorncharoensap et al. (2009)" | D="Matzopoulos (2014)" | E="Average"
[3] A="Australia"
    B:C  entered values: B=0.95, C=1.45  fmt 0.0
    E  =average(B3:D3)   <- as written in E3  fmt 0.0
        values: E=1.2
    D  EMPTY (no value, no formula)
[4] A="Belgium"
    B  entered values: B=2.4  fmt 0.0
    E  =average(B4:D4)   <- as written in E4  fmt 0.0
        values: E=2.4
[5] A="Canada"
    B:C  entered values: B=1.2, C=1.9  fmt 0.0
    E  =average(B5:D5)   <- as written in E5  fmt 0.0
        values: E=1.55
    D  EMPTY (no value, no formula)
[6] A="Denmark"
    B  entered values: B=0.9  fmt 0.0
    E  =average(B6:D6)   <- as written in E6  fmt 0.0
        values: E=0.9
[7] A="England and Wales"
    B  entered values: B=1.6  fmt 0.0
    E  =average(B7:D7)   <- as written in E7  fmt 0.0
        values: E=1.6
[8] A="Finland"
    B  entered values: B=1.55  fmt 0.0
    E  =average(B8:D8)   <- as written in E8  fmt 0.0
        values: E=1.55
[9] A="France"
    B:C  entered values: B=1.3, C=1.42  fmt 0.0
    E  =average(B9:D9)   <- as written in E9  fmt 0.0
        values: E=1.36
    D  EMPTY (no value, no formula)
[10] A="Germany"
    B:C  entered values: B=1.1, C=1.045  fmt 0.0
    E  =average(B10:D10)   <- as written in E10  fmt 0.0
        values: E=1.0725
    D  EMPTY (no value, no formula)
[11] A="Ireland"
    B  entered values: B=1.6  fmt 0.0
    E  =average(B11:D11)   <- as written in E11  fmt 0.0
        values: E=1.6
[12] A="Italy"
    B  entered values: B=0.75  fmt 0.0
    E  =average(B12:D12)   <- as written in E12  fmt 0.0
        values: E=0.75
[13] A="Japan"
    B:C  entered values: B=1.9, C=1.9  fmt 0.0
    E  =average(B13:D13)   <- as written in E13  fmt 0.0
        values: E=1.9
    D  EMPTY (no value, no formula)
[14] A="Latvia"
    B  entered values: B=1.8  fmt 0.0
    E  =average(B14:D14)   <- as written in E14  fmt 0.0
        values: E=1.8
[15] A="Netherlands"
    B  entered values: B=0.7  fmt 0.0
    E  =average(B15:D15)   <- as written in E15  fmt 0.0
        values: E=0.7
[16] A="New Zealand"
    B:C  entered values: B=1.9, C=3.6  fmt 0.0
    E  =average(B16:D16)   <- as written in E16  fmt 0.0
        values: E=2.75
    D  EMPTY (no value, no formula)
[17] A="Norway"
    B  entered values: B=1.65  fmt 0.0
    E  =average(B17:D17)   <- as written in E17  fmt 0.0
        values: E=1.65
[18] A="Portugal"
    B:C  entered values: B=0.5, C=0.6  fmt 0.0
    E  =average(B18:D18)   <- as written in E18  fmt 0.0
        values: E=0.55
    D  EMPTY (no value, no formula)
[19] A="Scotland"
    B  entered values: B=0.7  fmt 0.0
    E  =average(B19:D19)   <- as written in E19  fmt 0.0
        values: E=0.7
[20] A="Slovakia"
    B  entered values: B=3.1  fmt 0.0
    E  =average(B20:D20)   <- as written in E20  fmt 0.0
        values: E=3.1
[21] A="Slovenia"
    B  entered values: B=0.3  fmt 0.0
    E  =average(B21:D21)   <- as written in E21  fmt 0.0
        values: E=0.3
[22] A="Spain"
    B  entered values: B=0.7  fmt 0.0
    E  =average(B22:D22)   <- as written in E22  fmt 0.0
        values: E=0.7
[23] A="Sweden"
    B:C  entered values: B=5.5, C=1.1  fmt 0.0
    E  =average(B23:D23)   <- as written in E23  fmt 0.0
        values: E=3.3
    D  EMPTY (no value, no formula)
[24] A="Switzerland"
    B  entered values: B=0.6  fmt 0.0
    E  =average(B24:D24)   <- as written in E24  fmt 0.0
        values: E=0.6
[25] A="USA"
    B  entered values: B=2.3  fmt 0.0
    E  =average(B25:D25)   <- as written in E25  fmt 0.0
        values: E=2.3
[26] A="South Africa"
    D  =B40   <- as written in D26  (pattern 1 of 2 in this row)  fmt 0.0
        values: D=1.6
    E  =average(B26:D26)   <- as written in E26  (pattern 2 of 2 in this row)  fmt 0.0
        values: E=1.6
[27] A="Average"
    B  =average(B3:B25)   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0.0
        values: B=1.52173913
    E  =average(E3:E26)   <- as written in E27  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=1.4971875
[29] A="Sources and calculations"
[31] A="Baumberg (2009): https://onlinelibrary.wiley.com/doi/abs/10.1080/09595230600944479"
[32] A="*The estimates included in the table are the mid-point of the most recent study in a country. They include only the tangible costs; intangible costs are accounted for in the health impacts"
[34] A="Thavorncharoensap et al. (2009): https://link.springer.com/article/10.1186/1747-597X-4-20"
[35] A="*The estimates included in the table are the mid-point of the most recent study in a country. They include only the tangible costs; intangible costs are accounted for in the health impacts"
[36] A="*We exclude Finland, because its GDP in 1990 was very different to its GNP."
[37] A="*We keep New Zealand and Japan, because its GDP and GNP were approximately equal (GNP slightly higher for NZ, slightly lower for Japan)"
[39] A="Matzopoulos (2014): https://pubmed.ncbi.nlm.nih.gov/24893544/"
[40] A="Direct and indirect tangible costs (% of GDP)" [note]
    B  entered values: B=1.6
[42] A="Baumberg (2009) impacts breakdown"
[43] A="Impacts" | B="Lower" | C="Upper" | D="Midpoint" | E="Percent" | F="Proportion now vs later" [note]
[44] A="Health care costs"
    B:C,F  entered values: B=40, C=105, F=0.2
    D  =(C44+B44)/2   <- as written in D44  (pattern 1 of 2 in this row)
        values: D=72.5
    E  =D44/$D$50   <- as written in E44  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1895424837
[45] A="Premature mortality"
    B:C  entered values: B=55, C=210
    D  =(C45+B45)/2   <- as written in D45  (pattern 1 of 2 in this row)
        values: D=132.5
    E  =D45/$D$50   <- as written in E45  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.3464052288
[46] A="Absenteeism"
    B:C,F  entered values: B=30, C=65, F=0.5
    D  =(C46+B46)/2   <- as written in D46  (pattern 1 of 2 in this row)
        values: D=47.5
    E  =D46/$D$50   <- as written in E46  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1241830065
[47] A="Unemployment"
    B:C,F  entered values: B=0, C=80, F=0.5
    D  =(C47+B47)/2   <- as written in D47  (pattern 1 of 2 in this row)
        values: D=40
    E  =D47/$D$50   <- as written in E47  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1045751634
[48] A="Criminal justice systems"
    B:C,F  entered values: B=30, C=85, F=1
    D  =(C48+B48)/2   <- as written in D48  (pattern 1 of 2 in this row)
        values: D=57.5
    E  =D48/$D$50   <- as written in E48  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.1503267974
[49] A="Criminal damage"
    B:C,F  entered values: B=15, C=50, F=1
    D  =(C49+B49)/2   <- as written in D49  (pattern 1 of 2 in this row)
        values: D=32.5
    E  =D49/$D$50   <- as written in E49  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=0.08496732026
[50] A="Total"
    B:D  =sum(B44:B49)   <- as written in B50  (pattern 1 of 2 in this row)
        values: B=170, C=595, D=382.5
    E  =D50/$D$50   <- as written in E50  (pattern 2 of 2 in this row)  fmt 0.0%
        values: E=1
[52] A="Economic impacts"
    B  =E27*(E50-E45)/100   <- as written in B52  fmt 0.00%
        values: B=0.009785539216
[53] A="Proportion present"
    B  =sumproduct(E44:E49,F44:F49)   <- as written in B53  fmt 0%
        values: B=0.3875816993
[54] A="Proportion delayed"
    B  =1-B53   <- as written in B54  fmt 0%
        values: B=0.6124183007
```
