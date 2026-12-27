# RFMF

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Data Source"
[2] A="Geographic area" | B="Indicator" | C="Unit multiplier" | D="Unit of measure" | E="TIME_PERIOD" | F="OBS_VALUE" | G="DATA_SOURCE" | H="Total births in countries with less than 70% DTP3 coverage:" | J="RFMF"
    I  =SUMIF(H3:H479, "<>#N/A")*1000   <- as written in I2  (pattern 1 of 2 in this row)  fmt #,##0
        values: I=37369859
    K  =I2*'CEA - Main'!B6   <- as written in K2  (pattern 2 of 2 in this row)  fmt "$"#,##0
        values: K=109119988.3
[3] A="Afghanistan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1446.699
    H  =IF(B3="Number of births", IF(INDEX($F:$F, MATCH($A3&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F3, 0), 0)   <- as written in H3
        values: H=1446.699
[4] A="Afghanistan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=66
    H  =IF(B4="Number of births", IF(INDEX($F:$F, MATCH($A4&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F4, 0), 0)   <- as written in H4
        values: H=0
[5] A="Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=71
    H  =IF(B5="Number of births", IF(INDEX($F:$F, MATCH($A5&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F5, 0), 0)   <- as written in H5
        values: H=0
[6] A="Albania" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=28.795
    H  =IF(B6="Number of births", IF(INDEX($F:$F, MATCH($A6&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F6, 0), 0)   <- as written in H6
        values: H=0
[7] A="Albania" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B7="Number of births", IF(INDEX($F:$F, MATCH($A7&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F7, 0), 0)   <- as written in H7
        values: H=0
[8] A="Algeria" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=923.648
    H  =IF(B8="Number of births", IF(INDEX($F:$F, MATCH($A8&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F8, 0), 0)   <- as written in H8
        values: H=0
[9] A="Algeria" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B9="Number of births", IF(INDEX($F:$F, MATCH($A9&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F9, 0), 0)   <- as written in H9
        values: H=0
[10] A="American Samoa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.765
    H  =IF(B10="Number of births", IF(INDEX($F:$F, MATCH($A10&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F10, 0), 0)   <- as written in H10
        values: H=#N/A
[11] A="Americas" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=80
    H  =IF(B11="Number of births", IF(INDEX($F:$F, MATCH($A11&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F11, 0), 0)   <- as written in H11
        values: H=0
[12] A="Andorra" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.575
    H  =IF(B12="Number of births", IF(INDEX($F:$F, MATCH($A12&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F12, 0), 0)   <- as written in H12
        values: H=0
[13] A="Andorra" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B13="Number of births", IF(INDEX($F:$F, MATCH($A13&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F13, 0), 0)   <- as written in H13
        values: H=0
[14] A="Angola" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1359.723
    H  =IF(B14="Number of births", IF(INDEX($F:$F, MATCH($A14&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F14, 0), 0)   <- as written in H14
        values: H=1359.723
[15] A="Angola" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=45
    H  =IF(B15="Number of births", IF(INDEX($F:$F, MATCH($A15&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F15, 0), 0)   <- as written in H15
        values: H=0
[16] A="Anguilla" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.15
    H  =IF(B16="Number of births", IF(INDEX($F:$F, MATCH($A16&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F16, 0), 0)   <- as written in H16
        values: H=#N/A
[17] A="Antigua and Barbuda" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1.124
    H  =IF(B17="Number of births", IF(INDEX($F:$F, MATCH($A17&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F17, 0), 0)   <- as written in H17
        values: H=0
[18] A="Antigua and Barbuda" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B18="Number of births", IF(INDEX($F:$F, MATCH($A18&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F18, 0), 0)   <- as written in H18
        values: H=0
[19] A="Argentina" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=627.741
    H  =IF(B19="Number of births", IF(INDEX($F:$F, MATCH($A19&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F19, 0), 0)   <- as written in H19
        values: H=0
[20] A="Argentina" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=76
    H  =IF(B20="Number of births", IF(INDEX($F:$F, MATCH($A20&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F20, 0), "")   <- as written in H20
        values: H=
[21] A="Armenia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=32.556
    H  =IF(B21="Number of births", IF(INDEX($F:$F, MATCH($A21&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F21, 0), "")   <- as written in H21
        values: H=0
[22] A="Armenia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B22="Number of births", IF(INDEX($F:$F, MATCH($A22&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F22, 0), "")   <- as written in H22
        values: H=
[23] A="Aruba" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.763
    H  =IF(B23="Number of births", IF(INDEX($F:$F, MATCH($A23&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F23, 0), "")   <- as written in H23
        values: H=#N/A
[24] A="Australia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=300.246
    H  =IF(B24="Number of births", IF(INDEX($F:$F, MATCH($A24&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F24, 0), "")   <- as written in H24
        values: H=0
[25] A="Australia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B25="Number of births", IF(INDEX($F:$F, MATCH($A25&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F25, 0), "")   <- as written in H25
        values: H=
[26] A="Austria" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=84.394
    H  =IF(B26="Number of births", IF(INDEX($F:$F, MATCH($A26&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F26, 0), "")   <- as written in H26
        values: H=0
[27] A="Austria" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B27="Number of births", IF(INDEX($F:$F, MATCH($A27&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F27, 0), "")   <- as written in H27
        values: H=
[28] A="Azerbaijan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=123.673
    H  =IF(B28="Number of births", IF(INDEX($F:$F, MATCH($A28&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F28, 0), "")   <- as written in H28
        values: H=0
[29] A="Azerbaijan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=89
    H  =IF(B29="Number of births", IF(INDEX($F:$F, MATCH($A29&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F29, 0), "")   <- as written in H29
        values: H=
[30] A="Bahamas" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4.659
    H  =IF(B30="Number of births", IF(INDEX($F:$F, MATCH($A30&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F30, 0), "")   <- as written in H30
        values: H=0
[31] A="Bahamas" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=75
    H  =IF(B31="Number of births", IF(INDEX($F:$F, MATCH($A31&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F31, 0), "")   <- as written in H31
        values: H=
[32] A="Bahrain" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=16.861
    H  =IF(B32="Number of births", IF(INDEX($F:$F, MATCH($A32&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F32, 0), "")   <- as written in H32
        values: H=0
[33] A="Bahrain" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B33="Number of births", IF(INDEX($F:$F, MATCH($A33&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F33, 0), "")   <- as written in H33
        values: H=
[34] A="Bangladesh" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2994.966
    H  =IF(B34="Number of births", IF(INDEX($F:$F, MATCH($A34&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F34, 0), "")   <- as written in H34
        values: H=0
[35] A="Bangladesh" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B35="Number of births", IF(INDEX($F:$F, MATCH($A35&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F35, 0), "")   <- as written in H35
        values: H=
[36] A="Barbados" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=3.037
    H  =IF(B36="Number of births", IF(INDEX($F:$F, MATCH($A36&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F36, 0), "")   <- as written in H36
        values: H=0
[37] A="Barbados" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=82
    H  =IF(B37="Number of births", IF(INDEX($F:$F, MATCH($A37&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F37, 0), "")   <- as written in H37
        values: H=
[38] A="Belarus" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=87.252
    H  =IF(B38="Number of births", IF(INDEX($F:$F, MATCH($A38&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F38, 0), "")   <- as written in H38
        values: H=0
[39] A="Belarus" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B39="Number of births", IF(INDEX($F:$F, MATCH($A39&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F39, 0), "")   <- as written in H39
        values: H=
[40] A="Belgium" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=117.003
    H  =IF(B40="Number of births", IF(INDEX($F:$F, MATCH($A40&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F40, 0), "")   <- as written in H40
        values: H=0
[41] A="Belgium" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B41="Number of births", IF(INDEX($F:$F, MATCH($A41&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F41, 0), "")   <- as written in H41
        values: H=
[42] A="Belize" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=7.193
    H  =IF(B42="Number of births", IF(INDEX($F:$F, MATCH($A42&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F42, 0), "")   <- as written in H42
        values: H=0
[43] A="Belize" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B43="Number of births", IF(INDEX($F:$F, MATCH($A43&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F43, 0), "")   <- as written in H43
        values: H=
[44] A="Benin" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=481.715
    H  =IF(B44="Number of births", IF(INDEX($F:$F, MATCH($A44&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F44, 0), "")   <- as written in H44
        values: H=0
[45] A="Benin" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=76
    H  =IF(B45="Number of births", IF(INDEX($F:$F, MATCH($A45&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F45, 0), "")   <- as written in H45
        values: H=
[46] A="Bermuda" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.482
    H  =IF(B46="Number of births", IF(INDEX($F:$F, MATCH($A46&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F46, 0), "")   <- as written in H46
        values: H=#N/A
[47] A="Bhutan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9.648
    H  =IF(B47="Number of births", IF(INDEX($F:$F, MATCH($A47&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F47, 0), "")   <- as written in H47
        values: H=0
[48] A="Bhutan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B48="Number of births", IF(INDEX($F:$F, MATCH($A48&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F48, 0), "")   <- as written in H48
        values: H=
[49] A="Bolivia (Plurinational State of)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=264.07
    H  =IF(B49="Number of births", IF(INDEX($F:$F, MATCH($A49&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F49, 0), "")   <- as written in H49
        values: H=0
[50] A="Bolivia (Plurinational State of)" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=70
    H  =IF(B50="Number of births", IF(INDEX($F:$F, MATCH($A50&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F50, 0), "")   <- as written in H50
        values: H=
[51] A="Bonaire, Sint Eustatius and Saba" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.287
    H  =IF(B51="Number of births", IF(INDEX($F:$F, MATCH($A51&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F51, 0), "")   <- as written in H51
        values: H=#N/A
[52] A="Bosnia and Herzegovina" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=26.764
    H  =IF(B52="Number of births", IF(INDEX($F:$F, MATCH($A52&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F52, 0), "")   <- as written in H52
        values: H=0
[53] A="Bosnia and Herzegovina" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=73
    H  =IF(B53="Number of births", IF(INDEX($F:$F, MATCH($A53&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F53, 0), "")   <- as written in H53
        values: H=
[54] A="Botswana" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=60.554
    H  =IF(B54="Number of births", IF(INDEX($F:$F, MATCH($A54&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F54, 0), "")   <- as written in H54
        values: H=0
[55] A="Botswana" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B55="Number of births", IF(INDEX($F:$F, MATCH($A55&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F55, 0), "")   <- as written in H55
        values: H=
[56] A="Brazil" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2723.266
    H  =IF(B56="Number of births", IF(INDEX($F:$F, MATCH($A56&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F56, 0), "")   <- as written in H56
        values: H=2723.266
[57] A="Brazil" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=68
    H  =IF(B57="Number of births", IF(INDEX($F:$F, MATCH($A57&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F57, 0), "")   <- as written in H57
        values: H=
[58] A="British Virgin Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.238
    H  =IF(B58="Number of births", IF(INDEX($F:$F, MATCH($A58&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F58, 0), "")   <- as written in H58
        values: H=#N/A
[59] A="Brunei Darussalam" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6.058
    H  =IF(B59="Number of births", IF(INDEX($F:$F, MATCH($A59&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F59, 0), "")   <- as written in H59
        values: H=0
[60] A="Brunei Darussalam" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B60="Number of births", IF(INDEX($F:$F, MATCH($A60&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F60, 0), "")   <- as written in H60
        values: H=
[61] A="Bulgaria" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=56.663
    H  =IF(B61="Number of births", IF(INDEX($F:$F, MATCH($A61&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F61, 0), "")   <- as written in H61
        values: H=0
[62] A="Bulgaria" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=89
    H  =IF(B62="Number of births", IF(INDEX($F:$F, MATCH($A62&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F62, 0), "")   <- as written in H62
        values: H=
[63] A="Burkina Faso" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=793.031
    H  =IF(B63="Number of births", IF(INDEX($F:$F, MATCH($A63&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F63, 0), "")   <- as written in H63
        values: H=0
[64] A="Burkina Faso" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B64="Number of births", IF(INDEX($F:$F, MATCH($A64&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F64, 0), "")   <- as written in H64
        values: H=
[65] A="Burundi" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=439.648
    H  =IF(B65="Number of births", IF(INDEX($F:$F, MATCH($A65&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F65, 0), "")   <- as written in H65
        values: H=0
[66] A="Burundi" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B66="Number of births", IF(INDEX($F:$F, MATCH($A66&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F66, 0), "")   <- as written in H66
        values: H=
[67] A="Cabo Verde" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9.908
    H  =IF(B67="Number of births", IF(INDEX($F:$F, MATCH($A67&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F67, 0), "")   <- as written in H67
        values: H=0
[68] A="Cabo Verde" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B68="Number of births", IF(INDEX($F:$F, MATCH($A68&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F68, 0), "")   <- as written in H68
        values: H=
[69] A="Cambodia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=318.335
    H  =IF(B69="Number of births", IF(INDEX($F:$F, MATCH($A69&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F69, 0), "")   <- as written in H69
        values: H=0
[70] A="Cambodia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B70="Number of births", IF(INDEX($F:$F, MATCH($A70&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F70, 0), "")   <- as written in H70
        values: H=
[71] A="Cameroon" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=959.096
    H  =IF(B71="Number of births", IF(INDEX($F:$F, MATCH($A71&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F71, 0), "")   <- as written in H71
        values: H=959.096
[72] A="Cameroon" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=69
    H  =IF(B72="Number of births", IF(INDEX($F:$F, MATCH($A72&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F72, 0), "")   <- as written in H72
        values: H=
[73] A="Canada" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=376.188
    H  =IF(B73="Number of births", IF(INDEX($F:$F, MATCH($A73&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F73, 0), "")   <- as written in H73
        values: H=0
[74] A="Canada" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B74="Number of births", IF(INDEX($F:$F, MATCH($A74&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F74, 0), "")   <- as written in H74
        values: H=
[75] A="Cayman Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.669
    H  =IF(B75="Number of births", IF(INDEX($F:$F, MATCH($A75&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F75, 0), "")   <- as written in H75
        values: H=#N/A
[76] A="Central African Republic" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=236.643
    H  =IF(B76="Number of births", IF(INDEX($F:$F, MATCH($A76&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F76, 0), "")   <- as written in H76
        values: H=236.643
[77] A="Central African Republic" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=42
    H  =IF(B77="Number of births", IF(INDEX($F:$F, MATCH($A77&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F77, 0), "")   <- as written in H77
        values: H=
[78] A="Chad" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=765.648
    H  =IF(B78="Number of births", IF(INDEX($F:$F, MATCH($A78&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F78, 0), "")   <- as written in H78
        values: H=765.648
[79] A="Chad" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=58
    H  =IF(B79="Number of births", IF(INDEX($F:$F, MATCH($A79&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F79, 0), "")   <- as written in H79
        values: H=
[80] A="Chile" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=230.824
    H  =IF(B80="Number of births", IF(INDEX($F:$F, MATCH($A80&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F80, 0), "")   <- as written in H80
        values: H=0
[81] A="Chile" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B81="Number of births", IF(INDEX($F:$F, MATCH($A81&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F81, 0), "")   <- as written in H81
        values: H=
[82] A="China" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=10757.794
    H  =IF(B82="Number of births", IF(INDEX($F:$F, MATCH($A82&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F82, 0), "")   <- as written in H82
        values: H=0
[83] A="China" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B83="Number of births", IF(INDEX($F:$F, MATCH($A83&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F83, 0), "")   <- as written in H83
        values: H=
[84] A="China, Hong Kong Special Administrative Region" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=41.923
    H  =IF(B84="Number of births", IF(INDEX($F:$F, MATCH($A84&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F84, 0), "")   <- as written in H84
        values: H=#N/A
[85] A="China, Macao Special Administrative Region" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6.957
    H  =IF(B85="Number of births", IF(INDEX($F:$F, MATCH($A85&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F85, 0), "")   <- as written in H85
        values: H=#N/A
[86] A="Colombia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=723.264
    H  =IF(B86="Number of births", IF(INDEX($F:$F, MATCH($A86&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F86, 0), "")   <- as written in H86
        values: H=0
[87] A="Colombia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B87="Number of births", IF(INDEX($F:$F, MATCH($A87&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F87, 0), "")   <- as written in H87
        values: H=
[88] A="Comoros" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=24.201
    H  =IF(B88="Number of births", IF(INDEX($F:$F, MATCH($A88&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F88, 0), "")   <- as written in H88
        values: H=0
[89] A="Comoros" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B89="Number of births", IF(INDEX($F:$F, MATCH($A89&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F89, 0), "")   <- as written in H89
        values: H=
[90] A="Congo" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=180.175
    H  =IF(B90="Number of births", IF(INDEX($F:$F, MATCH($A90&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F90, 0), "")   <- as written in H90
        values: H=0
[91] A="Congo" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=77
    H  =IF(B91="Number of births", IF(INDEX($F:$F, MATCH($A91&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F91, 0), "")   <- as written in H91
        values: H=
[92] A="Cook Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.275
    H  =IF(B92="Number of births", IF(INDEX($F:$F, MATCH($A92&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F92, 0), "")   <- as written in H92
        values: H=0
[93] A="Cook Islands" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B93="Number of births", IF(INDEX($F:$F, MATCH($A93&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F93, 0), "")   <- as written in H93
        values: H=
[94] A="Costa Rica" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=60.517
    H  =IF(B94="Number of births", IF(INDEX($F:$F, MATCH($A94&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F94, 0), "")   <- as written in H94
        values: H=0
[95] A="Costa Rica" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B95="Number of births", IF(INDEX($F:$F, MATCH($A95&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F95, 0), "")   <- as written in H95
        values: H=
[96] A="Croatia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=33.924
    H  =IF(B96="Number of births", IF(INDEX($F:$F, MATCH($A96&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F96, 0), "")   <- as written in H96
        values: H=0
[97] A="Croatia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B97="Number of births", IF(INDEX($F:$F, MATCH($A97&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F97, 0), "")   <- as written in H97
        values: H=
[98] A="Cuba" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=99.693
    H  =IF(B98="Number of births", IF(INDEX($F:$F, MATCH($A98&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F98, 0), "")   <- as written in H98
        values: H=0
[99] A="Cuba" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B99="Number of births", IF(INDEX($F:$F, MATCH($A99&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F99, 0), "")   <- as written in H99
        values: H=
[100] A="Curaçao" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2.183
    H  =IF(B100="Number of births", IF(INDEX($F:$F, MATCH($A100&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F100, 0), "")   <- as written in H100
        values: H=#N/A
[101] A="Cyprus" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=12.517
    H  =IF(B101="Number of births", IF(INDEX($F:$F, MATCH($A101&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F101, 0), "")   <- as written in H101
        values: H=0
[102] A="Cyprus" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B102="Number of births", IF(INDEX($F:$F, MATCH($A102&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F102, 0), "")   <- as written in H102
        values: H=
[103] A="Czechia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=101.555
    H  =IF(B103="Number of births", IF(INDEX($F:$F, MATCH($A103&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F103, 0), "")   <- as written in H103
        values: H=0
[104] A="Czechia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B104="Number of births", IF(INDEX($F:$F, MATCH($A104&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F104, 0), "")   <- as written in H104
        values: H=
[105] A="Côte d'Ivoire" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=943.133
    H  =IF(B105="Number of births", IF(INDEX($F:$F, MATCH($A105&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F105, 0), "")   <- as written in H105
        values: H=0
[106] A="Côte d'Ivoire" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=76
    H  =IF(B106="Number of births", IF(INDEX($F:$F, MATCH($A106&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F106, 0), "")   <- as written in H106
        values: H=
[107] A="Democratic People's Republic of Korea" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=340.407
    H  =IF(B107="Number of births", IF(INDEX($F:$F, MATCH($A107&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F107, 0), "")   <- as written in H107
        values: H=340.407
[108] A="Democratic People's Republic of Korea" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=41
    H  =IF(B108="Number of births", IF(INDEX($F:$F, MATCH($A108&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F108, 0), "")   <- as written in H108
        values: H=
[109] A="Democratic Republic of the Congo" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4133.987
    H  =IF(B109="Number of births", IF(INDEX($F:$F, MATCH($A109&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F109, 0), "")   <- as written in H109
        values: H=4133.987
[110] A="Democratic Republic of the Congo" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=65
    H  =IF(B110="Number of births", IF(INDEX($F:$F, MATCH($A110&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F110, 0), "")   <- as written in H110
        values: H=
[111] A="Denmark" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=64.107
    H  =IF(B111="Number of births", IF(INDEX($F:$F, MATCH($A111&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F111, 0), "")   <- as written in H111
        values: H=0
[112] A="Denmark" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B112="Number of births", IF(INDEX($F:$F, MATCH($A112&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F112, 0), "")   <- as written in H112
        values: H=
[113] A="Djibouti" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=24.549
    H  =IF(B113="Number of births", IF(INDEX($F:$F, MATCH($A113&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F113, 0), "")   <- as written in H113
        values: H=24.549
[114] A="Djibouti" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=59
    H  =IF(B114="Number of births", IF(INDEX($F:$F, MATCH($A114&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F114, 0), "")   <- as written in H114
        values: H=
[115] A="Dominica" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.966
    H  =IF(B115="Number of births", IF(INDEX($F:$F, MATCH($A115&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F115, 0), "")   <- as written in H115
        values: H=0
[116] A="Dominica" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B116="Number of births", IF(INDEX($F:$F, MATCH($A116&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F116, 0), "")   <- as written in H116
        values: H=
[117] A="Dominican Republic" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=203.625
    H  =IF(B117="Number of births", IF(INDEX($F:$F, MATCH($A117&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F117, 0), "")   <- as written in H117
        values: H=0
[118] A="Dominican Republic" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=84
    H  =IF(B118="Number of births", IF(INDEX($F:$F, MATCH($A118&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F118, 0), "")   <- as written in H118
        values: H=
[119] A="East Asia and Pacific" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=23970.34
    H  =IF(B119="Number of births", IF(INDEX($F:$F, MATCH($A119&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F119, 0), "")   <- as written in H119
        values: H=0
[120] A="East Asia and Pacific" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=22457.21
    H  =IF(B120="Number of births", IF(INDEX($F:$F, MATCH($A120&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F120, 0), "")   <- as written in H120
        values: H=0
[121] A="East Asia and Pacific" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B121="Number of births", IF(INDEX($F:$F, MATCH($A121&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F121, 0), "")   <- as written in H121
        values: H=
[122] A="East Asia and Pacific" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B122="Number of births", IF(INDEX($F:$F, MATCH($A122&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F122, 0), "")   <- as written in H122
        values: H=
[123] A="Eastern Europe and Central Asia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=5430.026
    H  =IF(B123="Number of births", IF(INDEX($F:$F, MATCH($A123&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F123, 0), "")   <- as written in H123
        values: H=0
[124] A="Eastern Europe and Central Asia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B124="Number of births", IF(INDEX($F:$F, MATCH($A124&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F124, 0), "")   <- as written in H124
        values: H=
[125] A="Eastern Mediterranean" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=82
    H  =IF(B125="Number of births", IF(INDEX($F:$F, MATCH($A125&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F125, 0), "")   <- as written in H125
        values: H=
[126] A="Eastern and Southern Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=19785.404
    H  =IF(B126="Number of births", IF(INDEX($F:$F, MATCH($A126&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F126, 0), "")   <- as written in H126
        values: H=0
[127] A="Eastern and Southern Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=18197.505
    H  =IF(B127="Number of births", IF(INDEX($F:$F, MATCH($A127&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F127, 0), "")   <- as written in H127
        values: H=0
[128] A="Eastern and Southern Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=75
    H  =IF(B128="Number of births", IF(INDEX($F:$F, MATCH($A128&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F128, 0), "")   <- as written in H128
        values: H=
[129] A="Eastern and Southern Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=74
    H  =IF(B129="Number of births", IF(INDEX($F:$F, MATCH($A129&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F129, 0), "")   <- as written in H129
        values: H=
[130] A="Ecuador" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=298.666
    H  =IF(B130="Number of births", IF(INDEX($F:$F, MATCH($A130&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F130, 0), "")   <- as written in H130
        values: H=0
[131] A="Ecuador" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=72
    H  =IF(B131="Number of births", IF(INDEX($F:$F, MATCH($A131&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F131, 0), "")   <- as written in H131
        values: H=
[132] A="Egypt" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2453.941
    H  =IF(B132="Number of births", IF(INDEX($F:$F, MATCH($A132&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F132, 0), "")   <- as written in H132
        values: H=0
[133] A="Egypt" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B133="Number of births", IF(INDEX($F:$F, MATCH($A133&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F133, 0), "")   <- as written in H133
        values: H=
[134] A="El Salvador" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=100.313
    H  =IF(B134="Number of births", IF(INDEX($F:$F, MATCH($A134&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F134, 0), "")   <- as written in H134
        values: H=0
[135] A="El Salvador" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=79
    H  =IF(B135="Number of births", IF(INDEX($F:$F, MATCH($A135&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F135, 0), "")   <- as written in H135
        values: H=
[136] A="Equatorial Guinea" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=49.964
    H  =IF(B136="Number of births", IF(INDEX($F:$F, MATCH($A136&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F136, 0), "")   <- as written in H136
        values: H=49.964
[137] A="Equatorial Guinea" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=53
    H  =IF(B137="Number of births", IF(INDEX($F:$F, MATCH($A137&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F137, 0), "")   <- as written in H137
        values: H=
[138] A="Eritrea" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=104.981
    H  =IF(B138="Number of births", IF(INDEX($F:$F, MATCH($A138&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F138, 0), "")   <- as written in H138
        values: H=0
[139] A="Eritrea" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B139="Number of births", IF(INDEX($F:$F, MATCH($A139&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F139, 0), "")   <- as written in H139
        values: H=
[140] A="Estonia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=13.422
    H  =IF(B140="Number of births", IF(INDEX($F:$F, MATCH($A140&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F140, 0), "")   <- as written in H140
        values: H=0
[141] A="Estonia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B141="Number of births", IF(INDEX($F:$F, MATCH($A141&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F141, 0), "")   <- as written in H141
        values: H=
[142] A="Eswatini" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=28.476
    H  =IF(B142="Number of births", IF(INDEX($F:$F, MATCH($A142&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F142, 0), "")   <- as written in H142
        values: H=0
[143] A="Eswatini" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=77
    H  =IF(B143="Number of births", IF(INDEX($F:$F, MATCH($A143&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F143, 0), "")   <- as written in H143
        values: H=
[144] A="Ethiopia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=3928.445
    H  =IF(B144="Number of births", IF(INDEX($F:$F, MATCH($A144&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F144, 0), "")   <- as written in H144
        values: H=3928.445
[145] A="Ethiopia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=65
    H  =IF(B145="Number of births", IF(INDEX($F:$F, MATCH($A145&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F145, 0), "")   <- as written in H145
        values: H=
[146] A="Europe" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B146="Number of births", IF(INDEX($F:$F, MATCH($A146&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F146, 0), "")   <- as written in H146
        values: H=
[147] A="Europe and Central Asia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9973.15
    H  =IF(B147="Number of births", IF(INDEX($F:$F, MATCH($A147&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F147, 0), "")   <- as written in H147
        values: H=0
[148] A="Europe and Central Asia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4149.754
    H  =IF(B148="Number of births", IF(INDEX($F:$F, MATCH($A148&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F148, 0), "")   <- as written in H148
        values: H=0
[149] A="Europe and Central Asia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B149="Number of births", IF(INDEX($F:$F, MATCH($A149&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F149, 0), "")   <- as written in H149
        values: H=
[150] A="Europe and Central Asia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B150="Number of births", IF(INDEX($F:$F, MATCH($A150&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F150, 0), "")   <- as written in H150
        values: H=
[151] A="Falkland Islands (Malvinas)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.042
    H  =IF(B151="Number of births", IF(INDEX($F:$F, MATCH($A151&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F151, 0), "")   <- as written in H151
        values: H=#N/A
[152] A="Faroe Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.801
    H  =IF(B152="Number of births", IF(INDEX($F:$F, MATCH($A152&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F152, 0), "")   <- as written in H152
        values: H=#N/A
[153] A="Fiji" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=17.821
    H  =IF(B153="Number of births", IF(INDEX($F:$F, MATCH($A153&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F153, 0), "")   <- as written in H153
        values: H=0
[154] A="Fiji" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B154="Number of births", IF(INDEX($F:$F, MATCH($A154&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F154, 0), "")   <- as written in H154
        values: H=
[155] A="Finland" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=47.136
    H  =IF(B155="Number of births", IF(INDEX($F:$F, MATCH($A155&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F155, 0), "")   <- as written in H155
        values: H=0
[156] A="Finland" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=89
    H  =IF(B156="Number of births", IF(INDEX($F:$F, MATCH($A156&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F156, 0), "")   <- as written in H156
        values: H=
[157] A="France" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=672.88
    H  =IF(B157="Number of births", IF(INDEX($F:$F, MATCH($A157&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F157, 0), "")   <- as written in H157
        values: H=0
[158] A="France" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B158="Number of births", IF(INDEX($F:$F, MATCH($A158&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F158, 0), "")   <- as written in H158
        values: H=
[159] A="French Guiana" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=7.573
    H  =IF(B159="Number of births", IF(INDEX($F:$F, MATCH($A159&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F159, 0), "")   <- as written in H159
        values: H=#N/A
[160] A="French Polynesia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=3.844
    H  =IF(B160="Number of births", IF(INDEX($F:$F, MATCH($A160&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F160, 0), "")   <- as written in H160
        values: H=#N/A
[161] A="Gabon" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=64.022
    H  =IF(B161="Number of births", IF(INDEX($F:$F, MATCH($A161&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F161, 0), "")   <- as written in H161
        values: H=0
[162] A="Gabon" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=75
    H  =IF(B162="Number of births", IF(INDEX($F:$F, MATCH($A162&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F162, 0), "")   <- as written in H162
        values: H=
[163] A="Gambia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=88.535
    H  =IF(B163="Number of births", IF(INDEX($F:$F, MATCH($A163&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F163, 0), "")   <- as written in H163
        values: H=0
[164] A="Gambia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=82
    H  =IF(B164="Number of births", IF(INDEX($F:$F, MATCH($A164&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F164, 0), "")   <- as written in H164
        values: H=
[165] A="Georgia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=49.106
    H  =IF(B165="Number of births", IF(INDEX($F:$F, MATCH($A165&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F165, 0), "")   <- as written in H165
        values: H=0
[166] A="Georgia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B166="Number of births", IF(INDEX($F:$F, MATCH($A166&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F166, 0), "")   <- as written in H166
        values: H=
[167] A="Germany" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=761.194
    H  =IF(B167="Number of births", IF(INDEX($F:$F, MATCH($A167&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F167, 0), "")   <- as written in H167
        values: H=0
[168] A="Germany" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B168="Number of births", IF(INDEX($F:$F, MATCH($A168&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F168, 0), "")   <- as written in H168
        values: H=
[169] A="Ghana" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=906.677
    H  =IF(B169="Number of births", IF(INDEX($F:$F, MATCH($A169&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F169, 0), "")   <- as written in H169
        values: H=0
[170] A="Ghana" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B170="Number of births", IF(INDEX($F:$F, MATCH($A170&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F170, 0), "")   <- as written in H170
        values: H=
[171] A="Gibraltar" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.345
    H  =IF(B171="Number of births", IF(INDEX($F:$F, MATCH($A171&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F171, 0), "")   <- as written in H171
        values: H=#N/A
[172] A="Greece" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=77.141
    H  =IF(B172="Number of births", IF(INDEX($F:$F, MATCH($A172&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F172, 0), "")   <- as written in H172
        values: H=0
[173] A="Greece" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B173="Number of births", IF(INDEX($F:$F, MATCH($A173&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F173, 0), "")   <- as written in H173
        values: H=
[174] A="Greenland" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.796
    H  =IF(B174="Number of births", IF(INDEX($F:$F, MATCH($A174&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F174, 0), "")   <- as written in H174
        values: H=#N/A
[175] A="Grenada" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1.96
    H  =IF(B175="Number of births", IF(INDEX($F:$F, MATCH($A175&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F175, 0), "")   <- as written in H175
        values: H=0
[176] A="Grenada" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=72
    H  =IF(B176="Number of births", IF(INDEX($F:$F, MATCH($A176&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F176, 0), "")   <- as written in H176
        values: H=
[177] A="Guadeloupe" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4.518
    H  =IF(B177="Number of births", IF(INDEX($F:$F, MATCH($A177&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F177, 0), "")   <- as written in H177
        values: H=#N/A
[178] A="Guam" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2.817
    H  =IF(B178="Number of births", IF(INDEX($F:$F, MATCH($A178&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F178, 0), "")   <- as written in H178
        values: H=#N/A
[179] A="Guatemala" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=372.335
    H  =IF(B179="Number of births", IF(INDEX($F:$F, MATCH($A179&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F179, 0), "")   <- as written in H179
        values: H=0
[180] A="Guatemala" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=79
    H  =IF(B180="Number of births", IF(INDEX($F:$F, MATCH($A180&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F180, 0), "")   <- as written in H180
        values: H=
[181] A="Guinea" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=469.311
    H  =IF(B181="Number of births", IF(INDEX($F:$F, MATCH($A181&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F181, 0), "")   <- as written in H181
        values: H=469.311
[182] A="Guinea" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=47
    H  =IF(B182="Number of births", IF(INDEX($F:$F, MATCH($A182&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F182, 0), "")   <- as written in H182
        values: H=
[183] A="Guinea-Bissau" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=64.479
    H  =IF(B183="Number of births", IF(INDEX($F:$F, MATCH($A183&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F183, 0), "")   <- as written in H183
        values: H=64.479
[184] A="Guinea-Bissau" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=67
    H  =IF(B184="Number of births", IF(INDEX($F:$F, MATCH($A184&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F184, 0), "")   <- as written in H184
        values: H=
[185] A="Guyana" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=16.129
    H  =IF(B185="Number of births", IF(INDEX($F:$F, MATCH($A185&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F185, 0), "")   <- as written in H185
        values: H=0
[186] A="Guyana" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B186="Number of births", IF(INDEX($F:$F, MATCH($A186&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F186, 0), "")   <- as written in H186
        values: H=
[187] A="Haiti" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=268.523
    H  =IF(B187="Number of births", IF(INDEX($F:$F, MATCH($A187&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F187, 0), "")   <- as written in H187
        values: H=268.523
[188] A="Haiti" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=51
    H  =IF(B188="Number of births", IF(INDEX($F:$F, MATCH($A188&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F188, 0), "")   <- as written in H188
        values: H=
[189] A="Holy See" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.002
    H  =IF(B189="Number of births", IF(INDEX($F:$F, MATCH($A189&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F189, 0), "")   <- as written in H189
        values: H=#N/A
[190] A="Honduras" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=217.59
    H  =IF(B190="Number of births", IF(INDEX($F:$F, MATCH($A190&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F190, 0), "")   <- as written in H190
        values: H=0
[191] A="Honduras" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=77
    H  =IF(B191="Number of births", IF(INDEX($F:$F, MATCH($A191&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F191, 0), "")   <- as written in H191
        values: H=
[192] A="Hungary" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=91.371
    H  =IF(B192="Number of births", IF(INDEX($F:$F, MATCH($A192&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F192, 0), "")   <- as written in H192
        values: H=0
[193] A="Hungary" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B193="Number of births", IF(INDEX($F:$F, MATCH($A193&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F193, 0), "")   <- as written in H193
        values: H=
[194] A="Iceland" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4.568
    H  =IF(B194="Number of births", IF(INDEX($F:$F, MATCH($A194&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F194, 0), "")   <- as written in H194
        values: H=0
[195] A="Iceland" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B195="Number of births", IF(INDEX($F:$F, MATCH($A195&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F195, 0), "")   <- as written in H195
        values: H=
[196] A="India" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=23056.027
    H  =IF(B196="Number of births", IF(INDEX($F:$F, MATCH($A196&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F196, 0), "")   <- as written in H196
        values: H=0
[197] A="India" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B197="Number of births", IF(INDEX($F:$F, MATCH($A197&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F197, 0), "")   <- as written in H197
        values: H=
[198] A="Indonesia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4462.212
    H  =IF(B198="Number of births", IF(INDEX($F:$F, MATCH($A198&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F198, 0), "")   <- as written in H198
        values: H=4462.212
[199] A="Indonesia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=67
    H  =IF(B199="Number of births", IF(INDEX($F:$F, MATCH($A199&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F199, 0), "")   <- as written in H199
        values: H=
[200] A="Iran (Islamic Republic of)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1172.709
    H  =IF(B200="Number of births", IF(INDEX($F:$F, MATCH($A200&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F200, 0), "")   <- as written in H200
        values: H=0
[201] A="Iran (Islamic Republic of)" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B201="Number of births", IF(INDEX($F:$F, MATCH($A201&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F201, 0), "")   <- as written in H201
        values: H=
[202] A="Iraq" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1203.188
    H  =IF(B202="Number of births", IF(INDEX($F:$F, MATCH($A202&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F202, 0), "")   <- as written in H202
        values: H=0
[203] A="Iraq" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=78
    H  =IF(B203="Number of births", IF(INDEX($F:$F, MATCH($A203&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F203, 0), "")   <- as written in H203
        values: H=
[204] A="Ireland" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=57.561
    H  =IF(B204="Number of births", IF(INDEX($F:$F, MATCH($A204&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F204, 0), "")   <- as written in H204
        values: H=0
[205] A="Ireland" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B205="Number of births", IF(INDEX($F:$F, MATCH($A205&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F205, 0), "")   <- as written in H205
        values: H=
[206] A="Isle of Man" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.724
    H  =IF(B206="Number of births", IF(INDEX($F:$F, MATCH($A206&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F206, 0), "")   <- as written in H206
        values: H=#N/A
[207] A="Israel" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=174.675
    H  =IF(B207="Number of births", IF(INDEX($F:$F, MATCH($A207&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F207, 0), "")   <- as written in H207
        values: H=0
[208] A="Israel" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B208="Number of births", IF(INDEX($F:$F, MATCH($A208&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F208, 0), "")   <- as written in H208
        values: H=
[209] A="Italy" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=407.303
    H  =IF(B209="Number of births", IF(INDEX($F:$F, MATCH($A209&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F209, 0), "")   <- as written in H209
        values: H=0
[210] A="Italy" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B210="Number of births", IF(INDEX($F:$F, MATCH($A210&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F210, 0), "")   <- as written in H210
        values: H=
[211] A="Jamaica" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=32.663
    H  =IF(B211="Number of births", IF(INDEX($F:$F, MATCH($A211&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F211, 0), "")   <- as written in H211
        values: H=0
[212] A="Jamaica" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B212="Number of births", IF(INDEX($F:$F, MATCH($A212&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F212, 0), "")   <- as written in H212
        values: H=
[213] A="Japan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=814.705
    H  =IF(B213="Number of births", IF(INDEX($F:$F, MATCH($A213&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F213, 0), "")   <- as written in H213
        values: H=0
[214] A="Japan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B214="Number of births", IF(INDEX($F:$F, MATCH($A214&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F214, 0), "")   <- as written in H214
        values: H=
[215] A="Jordan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=245.484
    H  =IF(B215="Number of births", IF(INDEX($F:$F, MATCH($A215&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F215, 0), "")   <- as written in H215
        values: H=0
[216] A="Jordan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=77
    H  =IF(B216="Number of births", IF(INDEX($F:$F, MATCH($A216&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F216, 0), "")   <- as written in H216
        values: H=
[217] A="Kazakhstan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=402.511
    H  =IF(B217="Number of births", IF(INDEX($F:$F, MATCH($A217&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F217, 0), "")   <- as written in H217
        values: H=0
[218] A="Kazakhstan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B218="Number of births", IF(INDEX($F:$F, MATCH($A218&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F218, 0), "")   <- as written in H218
        values: H=
[219] A="Kenya" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1488.394
    H  =IF(B219="Number of births", IF(INDEX($F:$F, MATCH($A219&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F219, 0), "")   <- as written in H219
        values: H=0
[220] A="Kenya" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B220="Number of births", IF(INDEX($F:$F, MATCH($A220&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F220, 0), "")   <- as written in H220
        values: H=
[221] A="Kiribati" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=3.512
    H  =IF(B221="Number of births", IF(INDEX($F:$F, MATCH($A221&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F221, 0), "")   <- as written in H221
        values: H=0
[222] A="Kiribati" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B222="Number of births", IF(INDEX($F:$F, MATCH($A222&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F222, 0), "")   <- as written in H222
        values: H=
[223] A="Kosovo" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=18.397
    H  =IF(B223="Number of births", IF(INDEX($F:$F, MATCH($A223&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F223, 0), "")   <- as written in H223
        values: H=#N/A
[224] A="Kuwait" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=41.456
    H  =IF(B224="Number of births", IF(INDEX($F:$F, MATCH($A224&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F224, 0), "")   <- as written in H224
        values: H=0
[225] A="Kuwait" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B225="Number of births", IF(INDEX($F:$F, MATCH($A225&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F225, 0), "")   <- as written in H225
        values: H=
[226] A="Kyrgyzstan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=154.761
    H  =IF(B226="Number of births", IF(INDEX($F:$F, MATCH($A226&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F226, 0), "")   <- as written in H226
        values: H=0
[227] A="Kyrgyzstan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=89
    H  =IF(B227="Number of births", IF(INDEX($F:$F, MATCH($A227&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F227, 0), "")   <- as written in H227
        values: H=
[228] A="Lao People's Democratic Republic" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=161.682
    H  =IF(B228="Number of births", IF(INDEX($F:$F, MATCH($A228&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F228, 0), "")   <- as written in H228
        values: H=0
[229] A="Lao People's Democratic Republic" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=75
    H  =IF(B229="Number of births", IF(INDEX($F:$F, MATCH($A229&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F229, 0), "")   <- as written in H229
        values: H=
[230] A="Latin America and Caribbean" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9579.106
    H  =IF(B230="Number of births", IF(INDEX($F:$F, MATCH($A230&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F230, 0), "")   <- as written in H230
        values: H=0
[231] A="Latin America and Caribbean" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9573.328
    H  =IF(B231="Number of births", IF(INDEX($F:$F, MATCH($A231&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F231, 0), "")   <- as written in H231
        values: H=0
[232] A="Latin America and Caribbean" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=75
    H  =IF(B232="Number of births", IF(INDEX($F:$F, MATCH($A232&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F232, 0), "")   <- as written in H232
        values: H=
[233] A="Latin America and Caribbean" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=75
    H  =IF(B233="Number of births", IF(INDEX($F:$F, MATCH($A233&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F233, 0), "")   <- as written in H233
        values: H=
[234] A="Latvia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=16.531
    H  =IF(B234="Number of births", IF(INDEX($F:$F, MATCH($A234&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F234, 0), "")   <- as written in H234
        values: H=0
[235] A="Latvia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B235="Number of births", IF(INDEX($F:$F, MATCH($A235&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F235, 0), "")   <- as written in H235
        values: H=
[236] A="Least developed countries" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=34844.939
    H  =IF(B236="Number of births", IF(INDEX($F:$F, MATCH($A236&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F236, 0), "")   <- as written in H236
        values: H=0
[237] A="Least developed countries" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=73
    H  =IF(B237="Number of births", IF(INDEX($F:$F, MATCH($A237&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F237, 0), "")   <- as written in H237
        values: H=
[238] A="Lebanon" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=81.179
    H  =IF(B238="Number of births", IF(INDEX($F:$F, MATCH($A238&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F238, 0), "")   <- as written in H238
        values: H=81.179
[239] A="Lebanon" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=67
    H  =IF(B239="Number of births", IF(INDEX($F:$F, MATCH($A239&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F239, 0), "")   <- as written in H239
        values: H=
[240] A="Lesotho" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=59.49
    H  =IF(B240="Number of births", IF(INDEX($F:$F, MATCH($A240&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F240, 0), "")   <- as written in H240
        values: H=0
[241] A="Lesotho" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=87
    H  =IF(B241="Number of births", IF(INDEX($F:$F, MATCH($A241&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F241, 0), "")   <- as written in H241
        values: H=
[242] A="Liberia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=164.452
    H  =IF(B242="Number of births", IF(INDEX($F:$F, MATCH($A242&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F242, 0), "")   <- as written in H242
        values: H=164.452
[243] A="Liberia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=66
    H  =IF(B243="Number of births", IF(INDEX($F:$F, MATCH($A243&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F243, 0), "")   <- as written in H243
        values: H=
[244] A="Libya" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=117.846
    H  =IF(B244="Number of births", IF(INDEX($F:$F, MATCH($A244&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F244, 0), "")   <- as written in H244
        values: H=0
[245] A="Libya" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=73
    H  =IF(B245="Number of births", IF(INDEX($F:$F, MATCH($A245&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F245, 0), "")   <- as written in H245
        values: H=
[246] A="Liechtenstein" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.361
    H  =IF(B246="Number of births", IF(INDEX($F:$F, MATCH($A246&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F246, 0), "")   <- as written in H246
        values: H=#N/A
[247] A="Lithuania" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=26.206
    H  =IF(B247="Number of births", IF(INDEX($F:$F, MATCH($A247&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F247, 0), "")   <- as written in H247
        values: H=0
[248] A="Lithuania" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B248="Number of births", IF(INDEX($F:$F, MATCH($A248&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F248, 0), "")   <- as written in H248
        values: H=
[249] A="Luxembourg" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6.675
    H  =IF(B249="Number of births", IF(INDEX($F:$F, MATCH($A249&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F249, 0), "")   <- as written in H249
        values: H=0
[250] A="Luxembourg" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B250="Number of births", IF(INDEX($F:$F, MATCH($A250&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F250, 0), "")   <- as written in H250
        values: H=
[251] A="Madagascar" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=906.13
    H  =IF(B251="Number of births", IF(INDEX($F:$F, MATCH($A251&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F251, 0), "")   <- as written in H251
        values: H=906.13
[252] A="Madagascar" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=55
    H  =IF(B252="Number of births", IF(INDEX($F:$F, MATCH($A252&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F252, 0), "")   <- as written in H252
        values: H=
[253] A="Malawi" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=665.678
    H  =IF(B253="Number of births", IF(INDEX($F:$F, MATCH($A253&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F253, 0), "")   <- as written in H253
        values: H=0
[254] A="Malawi" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B254="Number of births", IF(INDEX($F:$F, MATCH($A254&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F254, 0), "")   <- as written in H254
        values: H=
[255] A="Malaysia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=509.232
    H  =IF(B255="Number of births", IF(INDEX($F:$F, MATCH($A255&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F255, 0), "")   <- as written in H255
        values: H=0
[256] A="Malaysia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B256="Number of births", IF(INDEX($F:$F, MATCH($A256&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F256, 0), "")   <- as written in H256
        values: H=
[257] A="Maldives" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=7.197
    H  =IF(B257="Number of births", IF(INDEX($F:$F, MATCH($A257&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F257, 0), "")   <- as written in H257
        values: H=0
[258] A="Maldives" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B258="Number of births", IF(INDEX($F:$F, MATCH($A258&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F258, 0), "")   <- as written in H258
        values: H=
[259] A="Mali" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=932.317
    H  =IF(B259="Number of births", IF(INDEX($F:$F, MATCH($A259&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F259, 0), "")   <- as written in H259
        values: H=0
[260] A="Mali" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=77
    H  =IF(B260="Number of births", IF(INDEX($F:$F, MATCH($A260&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F260, 0), "")   <- as written in H260
        values: H=
[261] A="Malta" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4.857
    H  =IF(B261="Number of births", IF(INDEX($F:$F, MATCH($A261&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F261, 0), "")   <- as written in H261
        values: H=0
[262] A="Malta" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B262="Number of births", IF(INDEX($F:$F, MATCH($A262&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F262, 0), "")   <- as written in H262
        values: H=
[263] A="Marshall Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.77
    H  =IF(B263="Number of births", IF(INDEX($F:$F, MATCH($A263&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F263, 0), "")   <- as written in H263
        values: H=0
[264] A="Marshall Islands" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B264="Number of births", IF(INDEX($F:$F, MATCH($A264&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F264, 0), "")   <- as written in H264
        values: H=
[265] A="Martinique" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=3.508
    H  =IF(B265="Number of births", IF(INDEX($F:$F, MATCH($A265&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F265, 0), "")   <- as written in H265
        values: H=#N/A
[266] A="Mauritania" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=156.047
    H  =IF(B266="Number of births", IF(INDEX($F:$F, MATCH($A266&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F266, 0), "")   <- as written in H266
        values: H=156.047
[267] A="Mauritania" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=68
    H  =IF(B267="Number of births", IF(INDEX($F:$F, MATCH($A267&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F267, 0), "")   <- as written in H267
        values: H=
[268] A="Mauritius" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=13.266
    H  =IF(B268="Number of births", IF(INDEX($F:$F, MATCH($A268&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F268, 0), "")   <- as written in H268
        values: H=0
[269] A="Mauritius" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B269="Number of births", IF(INDEX($F:$F, MATCH($A269&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F269, 0), "")   <- as written in H269
        values: H=
[270] A="Mayotte" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=10.754
    H  =IF(B270="Number of births", IF(INDEX($F:$F, MATCH($A270&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F270, 0), "")   <- as written in H270
        values: H=#N/A
[271] A="Mexico" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1866.399
    H  =IF(B271="Number of births", IF(INDEX($F:$F, MATCH($A271&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F271, 0), "")   <- as written in H271
        values: H=0
[272] A="Mexico" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=78
    H  =IF(B272="Number of births", IF(INDEX($F:$F, MATCH($A272&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F272, 0), "")   <- as written in H272
        values: H=
[273] A="Micronesia (Federated States of)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2.368
    H  =IF(B273="Number of births", IF(INDEX($F:$F, MATCH($A273&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F273, 0), "")   <- as written in H273
        values: H=0
[274] A="Micronesia (Federated States of)" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=72
    H  =IF(B274="Number of births", IF(INDEX($F:$F, MATCH($A274&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F274, 0), "")   <- as written in H274
        values: H=
[275] A="Middle East and North Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9682.381
    H  =IF(B275="Number of births", IF(INDEX($F:$F, MATCH($A275&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F275, 0), "")   <- as written in H275
        values: H=0
[276] A="Middle East and North Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=11080.728
    H  =IF(B276="Number of births", IF(INDEX($F:$F, MATCH($A276&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F276, 0), "")   <- as written in H276
        values: H=0
[277] A="Middle East and North Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=88
    H  =IF(B277="Number of births", IF(INDEX($F:$F, MATCH($A277&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F277, 0), "")   <- as written in H277
        values: H=
[278] A="Middle East and North Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=88
    H  =IF(B278="Number of births", IF(INDEX($F:$F, MATCH($A278&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F278, 0), "")   <- as written in H278
        values: H=
[279] A="Monaco" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.319
    H  =IF(B279="Number of births", IF(INDEX($F:$F, MATCH($A279&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F279, 0), "")   <- as written in H279
        values: H=0
[280] A="Monaco" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B280="Number of births", IF(INDEX($F:$F, MATCH($A280&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F280, 0), "")   <- as written in H280
        values: H=
[281] A="Mongolia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=69.481
    H  =IF(B281="Number of births", IF(INDEX($F:$F, MATCH($A281&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F281, 0), "")   <- as written in H281
        values: H=0
[282] A="Mongolia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B282="Number of births", IF(INDEX($F:$F, MATCH($A282&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F282, 0), "")   <- as written in H282
        values: H=
[283] A="Montenegro" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6.859
    H  =IF(B283="Number of births", IF(INDEX($F:$F, MATCH($A283&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F283, 0), "")   <- as written in H283
        values: H=0
[284] A="Montenegro" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B284="Number of births", IF(INDEX($F:$F, MATCH($A284&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F284, 0), "")   <- as written in H284
        values: H=
[285] A="Montserrat" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.04
    H  =IF(B285="Number of births", IF(INDEX($F:$F, MATCH($A285&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F285, 0), "")   <- as written in H285
        values: H=#N/A
[286] A="Morocco" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=643.109
    H  =IF(B286="Number of births", IF(INDEX($F:$F, MATCH($A286&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F286, 0), "")   <- as written in H286
        values: H=0
[287] A="Morocco" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B287="Number of births", IF(INDEX($F:$F, MATCH($A287&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F287, 0), "")   <- as written in H287
        values: H=
[288] A="Mozambique" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1191.147
    H  =IF(B288="Number of births", IF(INDEX($F:$F, MATCH($A288&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F288, 0), "")   <- as written in H288
        values: H=1191.147
[289] A="Mozambique" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=61
    H  =IF(B289="Number of births", IF(INDEX($F:$F, MATCH($A289&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F289, 0), "")   <- as written in H289
        values: H=
[290] A="Myanmar" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=912.252
    H  =IF(B290="Number of births", IF(INDEX($F:$F, MATCH($A290&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F290, 0), "")   <- as written in H290
        values: H=912.252
[291] A="Myanmar" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=37
    H  =IF(B291="Number of births", IF(INDEX($F:$F, MATCH($A291&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F291, 0), "")   <- as written in H291
        values: H=
[292] A="Namibia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=69.157
    H  =IF(B292="Number of births", IF(INDEX($F:$F, MATCH($A292&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F292, 0), "")   <- as written in H292
        values: H=0
[293] A="Namibia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B293="Number of births", IF(INDEX($F:$F, MATCH($A293&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F293, 0), "")   <- as written in H293
        values: H=
[294] A="Nauru" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.341
    H  =IF(B294="Number of births", IF(INDEX($F:$F, MATCH($A294&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F294, 0), "")   <- as written in H294
        values: H=0
[295] A="Nauru" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B295="Number of births", IF(INDEX($F:$F, MATCH($A295&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F295, 0), "")   <- as written in H295
        values: H=
[296] A="Nepal" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=616.657
    H  =IF(B296="Number of births", IF(INDEX($F:$F, MATCH($A296&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F296, 0), "")   <- as written in H296
        values: H=0
[297] A="Nepal" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B297="Number of births", IF(INDEX($F:$F, MATCH($A297&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F297, 0), "")   <- as written in H297
        values: H=
[298] A="Netherlands (Kingdom of the)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=181.387
    H  =IF(B298="Number of births", IF(INDEX($F:$F, MATCH($A298&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F298, 0), "")   <- as written in H298
        values: H=0
[299] A="Netherlands (Kingdom of the)" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B299="Number of births", IF(INDEX($F:$F, MATCH($A299&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F299, 0), "")   <- as written in H299
        values: H=
[300] A="New Caledonia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4.095
    H  =IF(B300="Number of births", IF(INDEX($F:$F, MATCH($A300&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F300, 0), "")   <- as written in H300
        values: H=#N/A
[301] A="New Zealand" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=64.103
    H  =IF(B301="Number of births", IF(INDEX($F:$F, MATCH($A301&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F301, 0), "")   <- as written in H301
        values: H=0
[302] A="New Zealand" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B302="Number of births", IF(INDEX($F:$F, MATCH($A302&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F302, 0), "")   <- as written in H302
        values: H=
[303] A="Nicaragua" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=139.164
    H  =IF(B303="Number of births", IF(INDEX($F:$F, MATCH($A303&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F303, 0), "")   <- as written in H303
        values: H=0
[304] A="Nicaragua" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=87
    H  =IF(B304="Number of births", IF(INDEX($F:$F, MATCH($A304&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F304, 0), "")   <- as written in H304
        values: H=
[305] A="Niger" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1180.654
    H  =IF(B305="Number of births", IF(INDEX($F:$F, MATCH($A305&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F305, 0), "")   <- as written in H305
        values: H=0
[306] A="Niger" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=82
    H  =IF(B306="Number of births", IF(INDEX($F:$F, MATCH($A306&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F306, 0), "")   <- as written in H306
        values: H=
[307] A="Nigeria" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=8002.758
    H  =IF(B307="Number of births", IF(INDEX($F:$F, MATCH($A307&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F307, 0), "")   <- as written in H307
        values: H=8002.758
[308] A="Nigeria" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=56
    H  =IF(B308="Number of births", IF(INDEX($F:$F, MATCH($A308&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F308, 0), "")   <- as written in H308
        values: H=
[309] A="Niue" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.027
    H  =IF(B309="Number of births", IF(INDEX($F:$F, MATCH($A309&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F309, 0), "")   <- as written in H309
        values: H=0
[310] A="Niue" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B310="Number of births", IF(INDEX($F:$F, MATCH($A310&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F310, 0), "")   <- as written in H310
        values: H=
[311] A="North America" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4103.054
    H  =IF(B311="Number of births", IF(INDEX($F:$F, MATCH($A311&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F311, 0), "")   <- as written in H311
        values: H=0
[312] A="North America" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B312="Number of births", IF(INDEX($F:$F, MATCH($A312&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F312, 0), "")   <- as written in H312
        values: H=
[313] A="North Macedonia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=19.992
    H  =IF(B313="Number of births", IF(INDEX($F:$F, MATCH($A313&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F313, 0), "")   <- as written in H313
        values: H=0
[314] A="North Macedonia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=81
    H  =IF(B314="Number of births", IF(INDEX($F:$F, MATCH($A314&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F314, 0), "")   <- as written in H314
        values: H=
[315] A="Northern Mariana Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.604
    H  =IF(B315="Number of births", IF(INDEX($F:$F, MATCH($A315&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F315, 0), "")   <- as written in H315
        values: H=#N/A
[316] A="Norway" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=53.988
    H  =IF(B316="Number of births", IF(INDEX($F:$F, MATCH($A316&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F316, 0), "")   <- as written in H316
        values: H=0
[317] A="Norway" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B317="Number of births", IF(INDEX($F:$F, MATCH($A317&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F317, 0), "")   <- as written in H317
        values: H=
[318] A="Oman" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=81.043
    H  =IF(B318="Number of births", IF(INDEX($F:$F, MATCH($A318&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F318, 0), "")   <- as written in H318
        values: H=0
[319] A="Oman" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B319="Number of births", IF(INDEX($F:$F, MATCH($A319&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F319, 0), "")   <- as written in H319
        values: H=
[320] A="Other, non specified" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=186.241
    H  =IF(B320="Number of births", IF(INDEX($F:$F, MATCH($A320&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F320, 0), "")   <- as written in H320
        values: H=#N/A
[321] A="Pakistan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6424.944
    H  =IF(B321="Number of births", IF(INDEX($F:$F, MATCH($A321&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F321, 0), "")   <- as written in H321
        values: H=0
[322] A="Pakistan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B322="Number of births", IF(INDEX($F:$F, MATCH($A322&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F322, 0), "")   <- as written in H322
        values: H=
[323] A="Palau" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.27
    H  =IF(B323="Number of births", IF(INDEX($F:$F, MATCH($A323&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F323, 0), "")   <- as written in H323
        values: H=0
[324] A="Palau" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B324="Number of births", IF(INDEX($F:$F, MATCH($A324&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F324, 0), "")   <- as written in H324
        values: H=
[325] A="Panama" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=76.637
    H  =IF(B325="Number of births", IF(INDEX($F:$F, MATCH($A325&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F325, 0), "")   <- as written in H325
        values: H=0
[326] A="Panama" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=74
    H  =IF(B326="Number of births", IF(INDEX($F:$F, MATCH($A326&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F326, 0), "")   <- as written in H326
        values: H=
[327] A="Papua New Guinea" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=254.718
    H  =IF(B327="Number of births", IF(INDEX($F:$F, MATCH($A327&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F327, 0), "")   <- as written in H327
        values: H=254.718
[328] A="Papua New Guinea" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=31
    H  =IF(B328="Number of births", IF(INDEX($F:$F, MATCH($A328&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F328, 0), "")   <- as written in H328
        values: H=
[329] A="Paraguay" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=137.96
    H  =IF(B329="Number of births", IF(INDEX($F:$F, MATCH($A329&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F329, 0), "")   <- as written in H329
        values: H=0
[330] A="Paraguay" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=70
    H  =IF(B330="Number of births", IF(INDEX($F:$F, MATCH($A330&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F330, 0), "")   <- as written in H330
        values: H=
[331] A="Peru" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=592.156
    H  =IF(B331="Number of births", IF(INDEX($F:$F, MATCH($A331&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F331, 0), "")   <- as written in H331
        values: H=0
[332] A="Peru" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=82
    H  =IF(B332="Number of births", IF(INDEX($F:$F, MATCH($A332&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F332, 0), "")   <- as written in H332
        values: H=
[333] A="Philippines" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2499.081
    H  =IF(B333="Number of births", IF(INDEX($F:$F, MATCH($A333&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F333, 0), "")   <- as written in H333
        values: H=2499.081
[334] A="Philippines" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=57
    H  =IF(B334="Number of births", IF(INDEX($F:$F, MATCH($A334&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F334, 0), "")   <- as written in H334
        values: H=
[335] A="Poland" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=353.84
    H  =IF(B335="Number of births", IF(INDEX($F:$F, MATCH($A335&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F335, 0), "")   <- as written in H335
        values: H=0
[336] A="Poland" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B336="Number of births", IF(INDEX($F:$F, MATCH($A336&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F336, 0), "")   <- as written in H336
        values: H=
[337] A="Portugal" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=80.033
    H  =IF(B337="Number of births", IF(INDEX($F:$F, MATCH($A337&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F337, 0), "")   <- as written in H337
        values: H=0
[338] A="Portugal" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B338="Number of births", IF(INDEX($F:$F, MATCH($A338&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F338, 0), "")   <- as written in H338
        values: H=
[339] A="Puerto Rico" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=26.058
    H  =IF(B339="Number of births", IF(INDEX($F:$F, MATCH($A339&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F339, 0), "")   <- as written in H339
        values: H=#N/A
[340] A="Qatar" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=24.497
    H  =IF(B340="Number of births", IF(INDEX($F:$F, MATCH($A340&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F340, 0), "")   <- as written in H340
        values: H=0
[341] A="Qatar" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B341="Number of births", IF(INDEX($F:$F, MATCH($A341&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F341, 0), "")   <- as written in H341
        values: H=
[342] A="Republic of Korea" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=285.686
    H  =IF(B342="Number of births", IF(INDEX($F:$F, MATCH($A342&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F342, 0), "")   <- as written in H342
        values: H=0
[343] A="Republic of Korea" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B343="Number of births", IF(INDEX($F:$F, MATCH($A343&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F343, 0), "")   <- as written in H343
        values: H=
[344] A="Republic of Moldova" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=36.943
    H  =IF(B344="Number of births", IF(INDEX($F:$F, MATCH($A344&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F344, 0), "")   <- as written in H344
        values: H=0
[345] A="Republic of Moldova" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=87
    H  =IF(B345="Number of births", IF(INDEX($F:$F, MATCH($A345&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F345, 0), "")   <- as written in H345
        values: H=
[346] A="Romania" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=191.763
    H  =IF(B346="Number of births", IF(INDEX($F:$F, MATCH($A346&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F346, 0), "")   <- as written in H346
        values: H=0
[347] A="Romania" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B347="Number of births", IF(INDEX($F:$F, MATCH($A347&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F347, 0), "")   <- as written in H347
        values: H=
[348] A="Russian Federation" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1375.808
    H  =IF(B348="Number of births", IF(INDEX($F:$F, MATCH($A348&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F348, 0), "")   <- as written in H348
        values: H=0
[349] A="Russian Federation" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B349="Number of births", IF(INDEX($F:$F, MATCH($A349&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F349, 0), "")   <- as written in H349
        values: H=
[350] A="Rwanda" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=406.214
    H  =IF(B350="Number of births", IF(INDEX($F:$F, MATCH($A350&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F350, 0), "")   <- as written in H350
        values: H=0
[351] A="Rwanda" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=88
    H  =IF(B351="Number of births", IF(INDEX($F:$F, MATCH($A351&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F351, 0), "")   <- as written in H351
        values: H=
[352] A="Réunion" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=13.969
    H  =IF(B352="Number of births", IF(INDEX($F:$F, MATCH($A352&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F352, 0), "")   <- as written in H352
        values: H=#N/A
[353] A="Saint Barthélemy" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.092
    H  =IF(B353="Number of births", IF(INDEX($F:$F, MATCH($A353&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F353, 0), "")   <- as written in H353
        values: H=#N/A
[354] A="Saint Helena, Ascension and Tristan da Cunha" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.04
    H  =IF(B354="Number of births", IF(INDEX($F:$F, MATCH($A354&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F354, 0), "")   <- as written in H354
        values: H=#N/A
[355] A="Saint Kitts and Nevis" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.563
    H  =IF(B355="Number of births", IF(INDEX($F:$F, MATCH($A355&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F355, 0), "")   <- as written in H355
        values: H=0
[356] A="Saint Kitts and Nevis" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B356="Number of births", IF(INDEX($F:$F, MATCH($A356&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F356, 0), "")   <- as written in H356
        values: H=
[357] A="Saint Lucia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2.035
    H  =IF(B357="Number of births", IF(INDEX($F:$F, MATCH($A357&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F357, 0), "")   <- as written in H357
        values: H=0
[358] A="Saint Lucia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=80
    H  =IF(B358="Number of births", IF(INDEX($F:$F, MATCH($A358&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F358, 0), "")   <- as written in H358
        values: H=
[359] A="Saint Martin (French part)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.458
    H  =IF(B359="Number of births", IF(INDEX($F:$F, MATCH($A359&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F359, 0), "")   <- as written in H359
        values: H=#N/A
[360] A="Saint Pierre and Miquelon" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.044
    H  =IF(B360="Number of births", IF(INDEX($F:$F, MATCH($A360&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F360, 0), "")   <- as written in H360
        values: H=#N/A
[361] A="Saint Vincent and the Grenadines" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1.324
    H  =IF(B361="Number of births", IF(INDEX($F:$F, MATCH($A361&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F361, 0), "")   <- as written in H361
        values: H=0
[362] A="Saint Vincent and the Grenadines" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B362="Number of births", IF(INDEX($F:$F, MATCH($A362&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F362, 0), "")   <- as written in H362
        values: H=
[363] A="Samoa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6.024
    H  =IF(B363="Number of births", IF(INDEX($F:$F, MATCH($A363&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F363, 0), "")   <- as written in H363
        values: H=0
[364] A="Samoa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B364="Number of births", IF(INDEX($F:$F, MATCH($A364&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F364, 0), "")   <- as written in H364
        values: H=
[365] A="San Marino" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.2
    H  =IF(B365="Number of births", IF(INDEX($F:$F, MATCH($A365&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F365, 0), "")   <- as written in H365
        values: H=0
[366] A="San Marino" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B366="Number of births", IF(INDEX($F:$F, MATCH($A366&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F366, 0), "")   <- as written in H366
        values: H=
[367] A="Sao Tome and Principe" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=6.37
    H  =IF(B367="Number of births", IF(INDEX($F:$F, MATCH($A367&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F367, 0), "")   <- as written in H367
        values: H=0
[368] A="Sao Tome and Principe" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B368="Number of births", IF(INDEX($F:$F, MATCH($A368&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F368, 0), "")   <- as written in H368
        values: H=
[369] A="Saudi Arabia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=615.69
    H  =IF(B369="Number of births", IF(INDEX($F:$F, MATCH($A369&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F369, 0), "")   <- as written in H369
        values: H=0
[370] A="Saudi Arabia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B370="Number of births", IF(INDEX($F:$F, MATCH($A370&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F370, 0), "")   <- as written in H370
        values: H=
[371] A="Senegal" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=555.696
    H  =IF(B371="Number of births", IF(INDEX($F:$F, MATCH($A371&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F371, 0), "")   <- as written in H371
        values: H=0
[372] A="Senegal" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B372="Number of births", IF(INDEX($F:$F, MATCH($A372&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F372, 0), "")   <- as written in H372
        values: H=
[373] A="Serbia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=66.557
    H  =IF(B373="Number of births", IF(INDEX($F:$F, MATCH($A373&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F373, 0), "")   <- as written in H373
        values: H=0
[374] A="Serbia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B374="Number of births", IF(INDEX($F:$F, MATCH($A374&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F374, 0), "")   <- as written in H374
        values: H=
[375] A="Seychelles" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1.611
    H  =IF(B375="Number of births", IF(INDEX($F:$F, MATCH($A375&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F375, 0), "")   <- as written in H375
        values: H=0
[376] A="Seychelles" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B376="Number of births", IF(INDEX($F:$F, MATCH($A376&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F376, 0), "")   <- as written in H376
        values: H=
[377] A="Sierra Leone" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=265.023
    H  =IF(B377="Number of births", IF(INDEX($F:$F, MATCH($A377&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F377, 0), "")   <- as written in H377
        values: H=0
[378] A="Sierra Leone" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B378="Number of births", IF(INDEX($F:$F, MATCH($A378&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F378, 0), "")   <- as written in H378
        values: H=
[379] A="Singapore" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=42.333
    H  =IF(B379="Number of births", IF(INDEX($F:$F, MATCH($A379&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F379, 0), "")   <- as written in H379
        values: H=0
[380] A="Singapore" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B380="Number of births", IF(INDEX($F:$F, MATCH($A380&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F380, 0), "")   <- as written in H380
        values: H=
[381] A="Sint Maarten" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.36
    H  =IF(B381="Number of births", IF(INDEX($F:$F, MATCH($A381&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F381, 0), "")   <- as written in H381
        values: H=#N/A
[382] A="Slovakia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=53.357
    H  =IF(B382="Number of births", IF(INDEX($F:$F, MATCH($A382&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F382, 0), "")   <- as written in H382
        values: H=0
[383] A="Slovakia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B383="Number of births", IF(INDEX($F:$F, MATCH($A383&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F383, 0), "")   <- as written in H383
        values: H=
[384] A="Slovenia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=18.836
    H  =IF(B384="Number of births", IF(INDEX($F:$F, MATCH($A384&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F384, 0), "")   <- as written in H384
        values: H=0
[385] A="Slovenia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B385="Number of births", IF(INDEX($F:$F, MATCH($A385&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F385, 0), "")   <- as written in H385
        values: H=
[386] A="Solomon Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=21.262
    H  =IF(B386="Number of births", IF(INDEX($F:$F, MATCH($A386&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F386, 0), "")   <- as written in H386
        values: H=0
[387] A="Solomon Islands" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=87
    H  =IF(B387="Number of births", IF(INDEX($F:$F, MATCH($A387&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F387, 0), "")   <- as written in H387
        values: H=
[388] A="Somalia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=759.044
    H  =IF(B388="Number of births", IF(INDEX($F:$F, MATCH($A388&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F388, 0), "")   <- as written in H388
        values: H=759.044
[389] A="Somalia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=42
    H  =IF(B389="Number of births", IF(INDEX($F:$F, MATCH($A389&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F389, 0), "")   <- as written in H389
        values: H=
[390] A="South Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1155.858
    H  =IF(B390="Number of births", IF(INDEX($F:$F, MATCH($A390&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F390, 0), "")   <- as written in H390
        values: H=0
[391] A="South Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B391="Number of births", IF(INDEX($F:$F, MATCH($A391&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F391, 0), "")   <- as written in H391
        values: H=
[392] A="South Asia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=34857.521
    H  =IF(B392="Number of births", IF(INDEX($F:$F, MATCH($A392&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F392, 0), "")   <- as written in H392
        values: H=0
[393] A="South Asia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=34857.521
    H  =IF(B393="Number of births", IF(INDEX($F:$F, MATCH($A393&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F393, 0), "")   <- as written in H393
        values: H=0
[394] A="South Asia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B394="Number of births", IF(INDEX($F:$F, MATCH($A394&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F394, 0), "")   <- as written in H394
        values: H=
[395] A="South Asia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=85
    H  =IF(B395="Number of births", IF(INDEX($F:$F, MATCH($A395&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F395, 0), "")   <- as written in H395
        values: H=
[396] A="South Sudan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=315.39
    H  =IF(B396="Number of births", IF(INDEX($F:$F, MATCH($A396&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F396, 0), "")   <- as written in H396
        values: H=315.39
[397] A="South Sudan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=49
    H  =IF(B397="Number of births", IF(INDEX($F:$F, MATCH($A397&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F397, 0), "")   <- as written in H397
        values: H=
[398] A="Southeast Asia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=82
    H  =IF(B398="Number of births", IF(INDEX($F:$F, MATCH($A398&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F398, 0), "")   <- as written in H398
        values: H=
[399] A="Spain" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=356.359
    H  =IF(B399="Number of births", IF(INDEX($F:$F, MATCH($A399&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F399, 0), "")   <- as written in H399
        values: H=0
[400] A="Spain" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=92
    H  =IF(B400="Number of births", IF(INDEX($F:$F, MATCH($A400&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F400, 0), "")   <- as written in H400
        values: H=
[401] A="Sri Lanka" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=301.383
    H  =IF(B401="Number of births", IF(INDEX($F:$F, MATCH($A401&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F401, 0), "")   <- as written in H401
        values: H=0
[402] A="Sri Lanka" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B402="Number of births", IF(INDEX($F:$F, MATCH($A402&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F402, 0), "")   <- as written in H402
        values: H=
[403] A="State of Palestine" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=145.449
    H  =IF(B403="Number of births", IF(INDEX($F:$F, MATCH($A403&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F403, 0), "")   <- as written in H403
        values: H=0
[404] A="State of Palestine" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B404="Number of births", IF(INDEX($F:$F, MATCH($A404&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F404, 0), "")   <- as written in H404
        values: H=
[405] A="Sub-Saharan Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=41473.664
    H  =IF(B405="Number of births", IF(INDEX($F:$F, MATCH($A405&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F405, 0), "")   <- as written in H405
        values: H=0
[406] A="Sub-Saharan Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=71
    H  =IF(B406="Number of births", IF(INDEX($F:$F, MATCH($A406&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F406, 0), "")   <- as written in H406
        values: H=
[407] A="Sudan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1548.473
    H  =IF(B407="Number of births", IF(INDEX($F:$F, MATCH($A407&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F407, 0), "")   <- as written in H407
        values: H=0
[408] A="Sudan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=84
    H  =IF(B408="Number of births", IF(INDEX($F:$F, MATCH($A408&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F408, 0), "")   <- as written in H408
        values: H=
[409] A="Suriname" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=11.123
    H  =IF(B409="Number of births", IF(INDEX($F:$F, MATCH($A409&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F409, 0), "")   <- as written in H409
        values: H=0
[410] A="Suriname" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=72
    H  =IF(B410="Number of births", IF(INDEX($F:$F, MATCH($A410&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F410, 0), "")   <- as written in H410
        values: H=
[411] A="Sweden" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=114.08
    H  =IF(B411="Number of births", IF(INDEX($F:$F, MATCH($A411&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F411, 0), "")   <- as written in H411
        values: H=0
[412] A="Sweden" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B412="Number of births", IF(INDEX($F:$F, MATCH($A412&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F412, 0), "")   <- as written in H412
        values: H=
[413] A="Switzerland" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=86.479
    H  =IF(B413="Number of births", IF(INDEX($F:$F, MATCH($A413&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F413, 0), "")   <- as written in H413
        values: H=0
[414] A="Switzerland" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B414="Number of births", IF(INDEX($F:$F, MATCH($A414&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F414, 0), "")   <- as written in H414
        values: H=
[415] A="Syrian Arab Republic" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=446.859
    H  =IF(B415="Number of births", IF(INDEX($F:$F, MATCH($A415&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F415, 0), "")   <- as written in H415
        values: H=446.859
[416] A="Syrian Arab Republic" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=48
    H  =IF(B416="Number of births", IF(INDEX($F:$F, MATCH($A416&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F416, 0), "")   <- as written in H416
        values: H=
[417] A="Tajikistan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=259.276
    H  =IF(B417="Number of births", IF(INDEX($F:$F, MATCH($A417&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F417, 0), "")   <- as written in H417
        values: H=0
[418] A="Tajikistan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B418="Number of births", IF(INDEX($F:$F, MATCH($A418&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F418, 0), "")   <- as written in H418
        values: H=
[419] A="Thailand" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=631.239
    H  =IF(B419="Number of births", IF(INDEX($F:$F, MATCH($A419&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F419, 0), "")   <- as written in H419
        values: H=0
[420] A="Thailand" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B420="Number of births", IF(INDEX($F:$F, MATCH($A420&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F420, 0), "")   <- as written in H420
        values: H=
[421] A="Timor-Leste" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=33.074
    H  =IF(B421="Number of births", IF(INDEX($F:$F, MATCH($A421&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F421, 0), "")   <- as written in H421
        values: H=0
[422] A="Timor-Leste" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B422="Number of births", IF(INDEX($F:$F, MATCH($A422&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F422, 0), "")   <- as written in H422
        values: H=
[423] A="Togo" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=278.618
    H  =IF(B423="Number of births", IF(INDEX($F:$F, MATCH($A423&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F423, 0), "")   <- as written in H423
        values: H=0
[424] A="Togo" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B424="Number of births", IF(INDEX($F:$F, MATCH($A424&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F424, 0), "")   <- as written in H424
        values: H=
[425] A="Tokelau" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.035
    H  =IF(B425="Number of births", IF(INDEX($F:$F, MATCH($A425&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F425, 0), "")   <- as written in H425
        values: H=#N/A
[426] A="Tonga" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2.456
    H  =IF(B426="Number of births", IF(INDEX($F:$F, MATCH($A426&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F426, 0), "")   <- as written in H426
        values: H=0
[427] A="Tonga" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=99
    H  =IF(B427="Number of births", IF(INDEX($F:$F, MATCH($A427&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F427, 0), "")   <- as written in H427
        values: H=
[428] A="Trinidad and Tobago" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=17.429
    H  =IF(B428="Number of births", IF(INDEX($F:$F, MATCH($A428&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F428, 0), "")   <- as written in H428
        values: H=0
[429] A="Trinidad and Tobago" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B429="Number of births", IF(INDEX($F:$F, MATCH($A429&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F429, 0), "")   <- as written in H429
        values: H=
[430] A="Tunisia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=192.759
    H  =IF(B430="Number of births", IF(INDEX($F:$F, MATCH($A430&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F430, 0), "")   <- as written in H430
        values: H=0
[431] A="Tunisia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B431="Number of births", IF(INDEX($F:$F, MATCH($A431&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F431, 0), "")   <- as written in H431
        values: H=
[432] A="Turkmenistan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=133.491
    H  =IF(B432="Number of births", IF(INDEX($F:$F, MATCH($A432&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F432, 0), "")   <- as written in H432
        values: H=0
[433] A="Turkmenistan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=97
    H  =IF(B433="Number of births", IF(INDEX($F:$F, MATCH($A433&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F433, 0), "")   <- as written in H433
        values: H=
[434] A="Turks and Caicos Islands" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.56
    H  =IF(B434="Number of births", IF(INDEX($F:$F, MATCH($A434&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F434, 0), "")   <- as written in H434
        values: H=#N/A
[435] A="Tuvalu" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.265
    H  =IF(B435="Number of births", IF(INDEX($F:$F, MATCH($A435&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F435, 0), "")   <- as written in H435
        values: H=0
[436] A="Tuvalu" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B436="Number of births", IF(INDEX($F:$F, MATCH($A436&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F436, 0), "")   <- as written in H436
        values: H=
[437] A="Türkiye" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1236.9
    H  =IF(B437="Number of births", IF(INDEX($F:$F, MATCH($A437&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F437, 0), "")   <- as written in H437
        values: H=0
[438] A="Türkiye" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=95
    H  =IF(B438="Number of births", IF(INDEX($F:$F, MATCH($A438&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F438, 0), "")   <- as written in H438
        values: H=
[439] A="UNICEF Programme Regions - Global" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=81
    H  =IF(B439="Number of births", IF(INDEX($F:$F, MATCH($A439&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F439, 0), "")   <- as written in H439
        values: H=
[440] A="UNICEF reporting regions - Global" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=81
    H  =IF(B440="Number of births", IF(INDEX($F:$F, MATCH($A440&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F440, 0), "")   <- as written in H440
        values: H=
[441] A="Uganda" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1713.605
    H  =IF(B441="Number of births", IF(INDEX($F:$F, MATCH($A441&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F441, 0), "")   <- as written in H441
        values: H=0
[442] A="Uganda" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B442="Number of births", IF(INDEX($F:$F, MATCH($A442&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F442, 0), "")   <- as written in H442
        values: H=
[443] A="Ukraine" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=329.618
    H  =IF(B443="Number of births", IF(INDEX($F:$F, MATCH($A443&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F443, 0), "")   <- as written in H443
        values: H=0
[444] A="Ukraine" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=78
    H  =IF(B444="Number of births", IF(INDEX($F:$F, MATCH($A444&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F444, 0), "")   <- as written in H444
        values: H=
[445] A="United Arab Emirates" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=93.343
    H  =IF(B445="Number of births", IF(INDEX($F:$F, MATCH($A445&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F445, 0), "")   <- as written in H445
        values: H=0
[446] A="United Arab Emirates" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=96
    H  =IF(B446="Number of births", IF(INDEX($F:$F, MATCH($A446&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F446, 0), "")   <- as written in H446
        values: H=
[447] A="United Kingdom" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=676.887
    H  =IF(B447="Number of births", IF(INDEX($F:$F, MATCH($A447&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F447, 0), "")   <- as written in H447
        values: H=0
[448] A="United Kingdom" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B448="Number of births", IF(INDEX($F:$F, MATCH($A448&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F448, 0), "")   <- as written in H448
        values: H=
[449] A="United Republic of Tanzania" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=2346.821
    H  =IF(B449="Number of births", IF(INDEX($F:$F, MATCH($A449&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F449, 0), "")   <- as written in H449
        values: H=0
[450] A="United Republic of Tanzania" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=81
    H  =IF(B450="Number of births", IF(INDEX($F:$F, MATCH($A450&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F450, 0), "")   <- as written in H450
        values: H=
[451] A="United States" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=3726.867
    H  =IF(B451="Number of births", IF(INDEX($F:$F, MATCH($A451&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F451, 0), "")   <- as written in H451
        values: H=0
[452] A="United States" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=93
    H  =IF(B452="Number of births", IF(INDEX($F:$F, MATCH($A452&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F452, 0), "")   <- as written in H452
        values: H=
[453] A="Uruguay" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=35.668
    H  =IF(B453="Number of births", IF(INDEX($F:$F, MATCH($A453&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F453, 0), "")   <- as written in H453
        values: H=0
[454] A="Uruguay" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=89
    H  =IF(B454="Number of births", IF(INDEX($F:$F, MATCH($A454&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F454, 0), "")   <- as written in H454
        values: H=
[455] A="Uzbekistan" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=776.815
    H  =IF(B455="Number of births", IF(INDEX($F:$F, MATCH($A455&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F455, 0), "")   <- as written in H455
        values: H=0
[456] A="Uzbekistan" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=98
    H  =IF(B456="Number of births", IF(INDEX($F:$F, MATCH($A456&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F456, 0), "")   <- as written in H456
        values: H=
[457] A="Vanuatu" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=9.466
    H  =IF(B457="Number of births", IF(INDEX($F:$F, MATCH($A457&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F457, 0), "")   <- as written in H457
        values: H=9.466
[458] A="Vanuatu" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=62
    H  =IF(B458="Number of births", IF(INDEX($F:$F, MATCH($A458&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F458, 0), "")   <- as written in H458
        values: H=
[459] A="Venezuela (Bolivarian Republic of)" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=438.384
    H  =IF(B459="Number of births", IF(INDEX($F:$F, MATCH($A459&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F459, 0), "")   <- as written in H459
        values: H=438.384
[460] A="Venezuela (Bolivarian Republic of)" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=56
    H  =IF(B460="Number of births", IF(INDEX($F:$F, MATCH($A460&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F460, 0), "")   <- as written in H460
        values: H=
[461] A="Viet Nam" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1442.809
    H  =IF(B461="Number of births", IF(INDEX($F:$F, MATCH($A461&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F461, 0), "")   <- as written in H461
        values: H=0
[462] A="Viet Nam" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=83
    H  =IF(B462="Number of births", IF(INDEX($F:$F, MATCH($A462&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F462, 0), "")   <- as written in H462
        values: H=
[463] A="Virgin Islands U.S." | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1.118
    H  =IF(B463="Number of births", IF(INDEX($F:$F, MATCH($A463&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F463, 0), "")   <- as written in H463
        values: H=#N/A
[464] A="Wallis and Futuna" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=0.135
    H  =IF(B464="Number of births", IF(INDEX($F:$F, MATCH($A464&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F464, 0), "")   <- as written in H464
        values: H=#N/A
[465] A="West and Central Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F,H  entered values: E=2022, F=21688.26, H=0
[466] A="West and Central Africa" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F,H  entered values: E=2022, F=21688.26, H=0
[467] A="West and Central Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=67
    H  =IF(B467="Number of births", IF(INDEX($F:$F, MATCH($A467&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F467, 0), "")   <- as written in H467
        values: H=
[468] A="West and Central Africa" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=67
    H  =IF(B468="Number of births", IF(INDEX($F:$F, MATCH($A468&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F468, 0), "")   <- as written in H468
        values: H=
[469] A="Western Europe" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=4543.124
    H  =IF(B469="Number of births", IF(INDEX($F:$F, MATCH($A469&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F469, 0), "")   <- as written in H469
        values: H=0
[470] A="Western Europe" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=94
    H  =IF(B470="Number of births", IF(INDEX($F:$F, MATCH($A470&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F470, 0), "")   <- as written in H470
        values: H=
[471] A="Western Pacific" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=90
    H  =IF(B471="Number of births", IF(INDEX($F:$F, MATCH($A471&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F471, 0), "")   <- as written in H471
        values: H=
[472] A="World" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=133990.599
    H  =IF(B472="Number of births", IF(INDEX($F:$F, MATCH($A472&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F472, 0), "")   <- as written in H472
        values: H=#N/A
[473] A="World Health Organisation regions - Global" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=81
    H  =IF(B473="Number of births", IF(INDEX($F:$F, MATCH($A473&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F473, 0), "")   <- as written in H473
        values: H=
[474] A="Yemen" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=1008.643
    H  =IF(B474="Number of births", IF(INDEX($F:$F, MATCH($A474&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F474, 0), "")   <- as written in H474
        values: H=0
[475] A="Yemen" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=72
    H  =IF(B475="Number of births", IF(INDEX($F:$F, MATCH($A475&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F475, 0), "")   <- as written in H475
        values: H=
[476] A="Zambia" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=683.355
    H  =IF(B476="Number of births", IF(INDEX($F:$F, MATCH($A476&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F476, 0), "")   <- as written in H476
        values: H=0
[477] A="Zambia" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=91
    H  =IF(B477="Number of births", IF(INDEX($F:$F, MATCH($A477&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F477, 0), "")   <- as written in H477
        values: H=
[478] A="Zimbabwe" | B="Number of births" | C="Thousands" | D="Persons" | G="United Nations, Department of Economic and Social Affairs, Population Division (2022). World Population Prospects 2022, Online Edition."
    E:F  entered values: E=2022, F=491.195
    H  =IF(B478="Number of births", IF(INDEX($F:$F, MATCH($A478&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F478, 0), "")   <- as written in H478
        values: H=0
[479] A="Zimbabwe" | B="Percentage of surviving infants who received the third dose of DTP-containing vaccine" | C="Units" | D="%" | G="WHO/UNICEF estimates of national immunization coverage, 2021 revision"
    E:F  entered values: E=2021, F=86
    H  =IF(B479="Number of births", IF(INDEX($F:$F, MATCH($A479&"Percentage of surviving infants who received the third dose of DTP-containing vaccine", $A:$A&$B:$B,0))<70, F479, 0), "")   <- as written in H479
        values: H=
```
