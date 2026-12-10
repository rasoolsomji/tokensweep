# State-level bed net information

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="https://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_Net_target_project_report_Nigeria_2020_Redacted.pdf"
[2] J="Summary by funder"
[3] A="Region" | B="State" | C="Campaign ITNs required (Ms)" | D="Year of last campaign" | E="Planned year of campaign" | F="Source of funding" | G="Donor support available for 2021 campaign" | H="Gap (millions of ITNs)" | L="# LLINs (Ms)" | M="%"
[4] A="North Central" | B="FCT" | F="IsDB" | J="Global Fund" | K="GF"
    C:E  entered values: C=2.71, D=2011, E=2021
    L  =sumif(F4:F40,K4,C4:C40)   <- as written in L4  (pattern 1 of 2 in this row)  fmt 0.0
        values: L=53.49
    M  =L4/C$41   <- as written in M4  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.3893296455
    G:I  EMPTY (no value, no formula)
[5] B="Benue" | F="PMI" | J:K="PMI"
    C:E  entered values: C=4.26, D=2020, E=2024
    L  =sumif(F4:F40,K5,C4:C40)   <- as written in L5  (pattern 1 of 2 in this row)  fmt 0.0
        values: L=39.4
    M  =L5/C$41   <- as written in M5  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.2867748744
    G:I  EMPTY (no value, no formula)
[6] B="Kogi" | F="IsDB" | J="World Bank" | K="WB"
    C:E  entered values: C=2.88, D=2017, E=2021
    L  =sumif(F4:F40,K6,C4:C40)   <- as written in L6  (pattern 1 of 2 in this row)  fmt 0.0
        values: L=25.7
    M  =L6/C$41   <- as written in M6  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.1870587379
    G:I  EMPTY (no value, no formula)
[7] B="Kwara" | F="GF" | J="Islamic Development Bank" | K="IsDB"
    C:E  entered values: C=2.39, D=2020, E=2023
    L  =sumif(F4:F40,K7,C4:C40)   <- as written in L7  (pattern 1 of 2 in this row)  fmt 0.0
        values: L=12.47
    M  =L7/C$41   <- as written in M7  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.09076351991
    G:I  EMPTY (no value, no formula)
[8] B="Nasarawa" | F="PMI" | J="Originally expected to be funded by the African Development Bank" | K="ADB"
    C:E  entered values: C=1.83, D=2018, E=2022
    L  =sumif(F4:F40,K8,C4:C40)   <- as written in L8  (pattern 1 of 2 in this row)  fmt 0.0
        values: L=6.33
    M  =L8/C$41   <- as written in M8  (pattern 2 of 2 in this row)  fmt 0%
        values: M=0.04607322221
    G:I  EMPTY (no value, no formula)
[9] B="Niger" | F="GF"
    C:E  entered values: C=4.12, D=2019, E=2022
[10] B="Plateau" | F="PMI"
    C:E  entered values: C=3.1, D=2020, E=2024
[11] A="North East" | B="Adamawa" | F="GF"
    C:E  entered values: C=3.15, D=2020, E=2023
[12] B="Bauchi" | F="PMI"
    C:E  entered values: C=5.05, D=2019, E=2023
[13] B="Borno" | F="WB"
    C:E  entered values: C=3.75, D=2011, E=2021
[14] B="Gombe" | F="GF"
    C:E  entered values: C=2.31, D=2018, E=2021
[15] B="Taraba" | F="GF"
    C:E  entered values: C=2.16, D=2018, E=2021
[16] B="Yobe" | F="GF"
    C:E  entered values: C=2.46, D=2019, E=2022
[17] A="North West" | B="Jigawa" | F="GF"
    C:E  entered values: C=4.08, D=2018, E=2021
[18] B="Kaduna" | F="GF"
    C:E  entered values: C=5.95, D=2019, E=2022
[19] B="Kano" | F="GF"
    C:E  entered values: C=9.64, D=2019, E=2022
[20] B="Katsina" | F="GF"
    C:E  entered values: C=5.68, D=2019, E=2022
[21] B="Kebbi" | F="PMI"
    C:E  entered values: C=3.13, D=2018, E=2021
[22] B="Sokoto" | F="PMI"
    C:E  entered values: C=3.52, D=2017, E=2021
[23] B="Zamfara" | F="PMI"
    C:E  entered values: C=3.4, D=2020, E=2024
[24] A="South East" | B="Abia" | F="WB"
    C:E  entered values: C=2.32, D=2015, E=2021
[25] B="Anambra" | F="ADB"
    C:E  entered values: C=3.42, D=2014, E=2021
    H  entered values: H=3.41994  fmt 0.00
    G  EMPTY (no value, no formula)
[26] B="Ebonyi" | F="PMI"
    C:E  entered values: C=2.12, D=2019, E=2023
[27] B="Enugu" | F="IsDB"
    C:E  entered values: C=2.75, D=2011, E=2021
[28] B="Imo" | F="WB"
    C:E  entered values: C=3.39, D=2017, E=2021
[29] A="South South" | B="Akwa Ibom" | F="PMI"
    C:E  entered values: C=4.09, D=2018, E=2022
[30] B="Bayelsa" | F="IsDB"
    C:E  entered values: C=1.42, D=2011, E=2021
[31] B="Cross River" | F="PMI"
    C:E  entered values: C=2.87, D=2019, E=2023
[32] B="Delta" | F="GF"
    C:E  entered values: C=4.15, D=2019, E=2022
[33] B="Edo" | F="IsDB"
    C:E  entered values: C=2.71, D=2017, E=2021
[34] B="Rivers" | F="WB"
    C:E  entered values: C=4.78, D=2014, E=2021
[35] A="South West" | B="Ekiti" | F="WB"
    C:E  entered values: C=2.05, D=2014, E=2021
[36] B="Lagos" | F="WB"
    C:E  entered values: C=9.41, D=2011, E=2021
[37] B="Ogun" | F="GF"
    C:E  entered values: C=3.83, D=2018, E=2021
[38] B="Ondo" | F="ADB"
    C:E  entered values: C=2.91, D=2017, E=2021
    H  entered values: H=2.912226  fmt 0.00
    G  EMPTY (no value, no formula)
[39] B="Osun" | F="GF"
    C:E  entered values: C=3.57, D=2020, E=2023
[40] B="Oyo" | F="PMI"
    C:E  entered values: C=6.03, D=2017, E=2021
[41] A="Total ITN gap"
    C,H  =sum(C4:C40)   <- as written in C41
        values: C=137.39, H=6.332166
```
