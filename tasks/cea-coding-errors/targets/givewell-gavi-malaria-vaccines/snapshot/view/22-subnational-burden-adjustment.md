# Subnational burden adjustment

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Country" | C="Has HMBAs?" [note] | D="% in HMBAs" [note] | E="Transition phase" [note] | F="Scale (according to Gavi)" [note] | G="Adjustment 1 (within-country variation) category" [note] | H="Adjustment 2 (within-country targeting) category" [note] | I="Adj 2, mortality" [note] | J="Adj 2, incidence" [note]
[2] A="AGO" | B="Angola" | C="Yes" | H="No"
    D  entered values: D=1  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B2)   <- Google-only formula recovered from the export wrapper, as in E2; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D2>50%, "No", "Yes")   <- as written in G2  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H2="ISF, at scale", -10%, IF(H2="ISF, not at scale", -20%, IF(H2="ISF, not yet introduced", -10%, 0)))   <- as written in I2  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H2="ISF, at scale", -5%, IF(H2="ISF, not at scale", -10%, IF(H2="ISF, not yet introduced", -5%, 0)))   <- as written in J2  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
    F  EMPTY (no value, no formula)
[3] A="BEN" | B="Benin" | C="Yes" | H="No"
    D,F  entered values: D=1, F=0.4  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B3)   <- Google-only formula recovered from the export wrapper, as in E3; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D3>50%, "No", "Yes")   <- as written in G3  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H3="ISF, at scale", -10%, IF(H3="ISF, not at scale", -20%, IF(H3="ISF, not yet introduced", -10%, 0)))   <- as written in I3  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H3="ISF, at scale", -5%, IF(H3="ISF, not at scale", -10%, IF(H3="ISF, not yet introduced", -5%, 0)))   <- as written in J3  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[4] A="BFA" | B="Burkina Faso" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B4)   <- Google-only formula recovered from the export wrapper, as in E4; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D4>50%, "No", "Yes")   <- as written in G4  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H4="ISF, at scale", -10%, IF(H4="ISF, not at scale", -20%, IF(H4="ISF, not yet introduced", -10%, 0)))   <- as written in I4  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H4="ISF, at scale", -5%, IF(H4="ISF, not at scale", -10%, IF(H4="ISF, not yet introduced", -5%, 0)))   <- as written in J4  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[5] A="BDI" | B="Burundi" | C="Yes" | H="ISF, not at scale"
    D,F  entered values: D=0.9304902086, F=0.6  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B5)   <- Google-only formula recovered from the export wrapper, as in E5; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D5>50%, "No", "Yes")   <- as written in G5  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H5="ISF, at scale", -10%, IF(H5="ISF, not at scale", -20%, IF(H5="ISF, not yet introduced", -10%, 0)))   <- as written in I5  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.2
    J  =IF(H5="ISF, at scale", -5%, IF(H5="ISF, not at scale", -10%, IF(H5="ISF, not yet introduced", -5%, 0)))   <- as written in J5  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.1
[6] A="CMR" | B="Cameroon" | C="Yes" | H="No"
    D,F  entered values: D=1, F=0.45  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B6)   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D6>50%, "No", "Yes")   <- as written in G6  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H6="ISF, at scale", -10%, IF(H6="ISF, not at scale", -20%, IF(H6="ISF, not yet introduced", -10%, 0)))   <- as written in I6  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H6="ISF, at scale", -5%, IF(H6="ISF, not at scale", -10%, IF(H6="ISF, not yet introduced", -5%, 0)))   <- as written in J6  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[7] A="CAF" | B="Central African Republic" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=1  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B7)   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D7>50%, "No", "Yes")   <- as written in G7  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H7="ISF, at scale", -10%, IF(H7="ISF, not at scale", -20%, IF(H7="ISF, not yet introduced", -10%, 0)))   <- as written in I7  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H7="ISF, at scale", -5%, IF(H7="ISF, not at scale", -10%, IF(H7="ISF, not yet introduced", -5%, 0)))   <- as written in J7  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[8] A="TCD" | B="Chad" | C="Yes" | H="ISF, not at scale"
    D,F  entered values: D=0.8932677673, F=0.32  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B8)   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D8>50%, "No", "Yes")   <- as written in G8  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H8="ISF, at scale", -10%, IF(H8="ISF, not at scale", -20%, IF(H8="ISF, not yet introduced", -10%, 0)))   <- as written in I8  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.2
    J  =IF(H8="ISF, at scale", -5%, IF(H8="ISF, not at scale", -10%, IF(H8="ISF, not yet introduced", -5%, 0)))   <- as written in J8  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.1
[9] A="CIV" | B="Cote d'Ivoire" | C="Yes" | H="No"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B9)   <- Google-only formula recovered from the export wrapper, as in E9; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Accelerated Transition
    G  =IF(D9>50%, "No", "Yes")   <- as written in G9  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H9="ISF, at scale", -10%, IF(H9="ISF, not at scale", -20%, IF(H9="ISF, not yet introduced", -10%, 0)))   <- as written in I9  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H9="ISF, at scale", -5%, IF(H9="ISF, not at scale", -10%, IF(H9="ISF, not yet introduced", -5%, 0)))   <- as written in J9  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[10] A="COD" | B="Democratic Republic of the Congo" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=0.7  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B10)   <- Google-only formula recovered from the export wrapper, as in E10; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D10>50%, "No", "Yes")   <- as written in G10  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H10="ISF, at scale", -10%, IF(H10="ISF, not at scale", -20%, IF(H10="ISF, not yet introduced", -10%, 0)))   <- as written in I10  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H10="ISF, at scale", -5%, IF(H10="ISF, not at scale", -10%, IF(H10="ISF, not yet introduced", -5%, 0)))   <- as written in J10  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[11] A="ETH" | B="Ethiopia" | C="0 HMBAs" | H="ISF, at scale"
    D,F  entered values: D=0, F=0.7  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B11)   <- Google-only formula recovered from the export wrapper, as in E11; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D11>50%, "No", "Yes")   <- as written in G11  (pattern 2 of 4 in this row)
        values: G=Yes
    I  =IF(H11="ISF, at scale", -10%, IF(H11="ISF, not at scale", -20%, IF(H11="ISF, not yet introduced", -10%, 0)))   <- as written in I11  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H11="ISF, at scale", -5%, IF(H11="ISF, not at scale", -10%, IF(H11="ISF, not yet introduced", -5%, 0)))   <- as written in J11  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[12] A="GMB" | B="Gambia" | C="0 HMBAs" | H="ISF, not yet introduced"
    D  entered values: D=0  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B12)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D12>50%, "No", "Yes")   <- as written in G12  (pattern 2 of 4 in this row)
        values: G=Yes
    I  =IF(H12="ISF, at scale", -10%, IF(H12="ISF, not at scale", -20%, IF(H12="ISF, not yet introduced", -10%, 0)))   <- as written in I12  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H12="ISF, at scale", -5%, IF(H12="ISF, not at scale", -10%, IF(H12="ISF, not yet introduced", -5%, 0)))   <- as written in J12  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
    F  EMPTY (no value, no formula)
[13] A="GHA" | B="Ghana" | C="Yes" | H="No"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B13)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Accelerated Transition
    G  =IF(D13>50%, "No", "Yes")   <- as written in G13  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H13="ISF, at scale", -10%, IF(H13="ISF, not at scale", -20%, IF(H13="ISF, not yet introduced", -10%, 0)))   <- as written in I13  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H13="ISF, at scale", -5%, IF(H13="ISF, not at scale", -10%, IF(H13="ISF, not yet introduced", -5%, 0)))   <- as written in J13  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[14] A="GIN" | B="Guinea" | C="Yes" | H="No"
    D,F  entered values: D=1, F=0.3  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B14)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D14>50%, "No", "Yes")   <- as written in G14  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H14="ISF, at scale", -10%, IF(H14="ISF, not at scale", -20%, IF(H14="ISF, not yet introduced", -10%, 0)))   <- as written in I14  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H14="ISF, at scale", -5%, IF(H14="ISF, not at scale", -10%, IF(H14="ISF, not yet introduced", -5%, 0)))   <- as written in J14  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[15] A="GNB" | B="Guinea-Bissau" | C="0 HMBAs" | H="ISF, not at scale"
    D,F  entered values: D=0, F=0.3  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B15)   <- Google-only formula recovered from the export wrapper, as in E15; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D15>50%, "No", "Yes")   <- as written in G15  (pattern 2 of 4 in this row)
        values: G=Yes
    I  =IF(H15="ISF, at scale", -10%, IF(H15="ISF, not at scale", -20%, IF(H15="ISF, not yet introduced", -10%, 0)))   <- as written in I15  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.2
    J  =IF(H15="ISF, at scale", -5%, IF(H15="ISF, not at scale", -10%, IF(H15="ISF, not yet introduced", -5%, 0)))   <- as written in J15  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.1
[16] A="KEN" | B="Kenya" | C="Yes" | H="No"
    D,F  entered values: D=0.03882696346, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B16)   <- Google-only formula recovered from the export wrapper, as in E16; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D16>50%, "No", "Yes")   <- as written in G16  (pattern 2 of 4 in this row)
        values: G=Yes
    I  =IF(H16="ISF, at scale", -10%, IF(H16="ISF, not at scale", -20%, IF(H16="ISF, not yet introduced", -10%, 0)))   <- as written in I16  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H16="ISF, at scale", -5%, IF(H16="ISF, not at scale", -10%, IF(H16="ISF, not yet introduced", -5%, 0)))   <- as written in J16  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[17] A="LBR" | B="Liberia" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=0.6589346436, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B17)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D17>50%, "No", "Yes")   <- as written in G17  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H17="ISF, at scale", -10%, IF(H17="ISF, not at scale", -20%, IF(H17="ISF, not yet introduced", -10%, 0)))   <- as written in I17  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H17="ISF, at scale", -5%, IF(H17="ISF, not at scale", -10%, IF(H17="ISF, not yet introduced", -5%, 0)))   <- as written in J17  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[18] A="MWI" | B="Malawi" | C="Yes" | H="ISF, not at scale"
    D,F  entered values: D=1, F=0.6  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B18)   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D18>50%, "No", "Yes")   <- as written in G18  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H18="ISF, at scale", -10%, IF(H18="ISF, not at scale", -20%, IF(H18="ISF, not yet introduced", -10%, 0)))   <- as written in I18  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.2
    J  =IF(H18="ISF, at scale", -5%, IF(H18="ISF, not at scale", -10%, IF(H18="ISF, not yet introduced", -5%, 0)))   <- as written in J18  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.1
[19] A="MLI" | B="Mali" | C="Yes" | H="ISF, not at scale"
    D,F  entered values: D=0.868015492, F=0.4  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B19)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D19>50%, "No", "Yes")   <- as written in G19  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H19="ISF, at scale", -10%, IF(H19="ISF, not at scale", -20%, IF(H19="ISF, not yet introduced", -10%, 0)))   <- as written in I19  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.2
    J  =IF(H19="ISF, at scale", -5%, IF(H19="ISF, not at scale", -10%, IF(H19="ISF, not yet introduced", -5%, 0)))   <- as written in J19  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.1
[20] A="MOZ" | B="Mozambique" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B20)   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D20>50%, "No", "Yes")   <- as written in G20  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H20="ISF, at scale", -10%, IF(H20="ISF, not at scale", -20%, IF(H20="ISF, not yet introduced", -10%, 0)))   <- as written in I20  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H20="ISF, at scale", -5%, IF(H20="ISF, not at scale", -10%, IF(H20="ISF, not yet introduced", -5%, 0)))   <- as written in J20  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[21] A="NER" | B="Niger" | C="Yes" | H="ISF, not at scale"
    D,F  entered values: D=0.9719900125, F=0.55  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B21)   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D21>50%, "No", "Yes")   <- as written in G21  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H21="ISF, at scale", -10%, IF(H21="ISF, not at scale", -20%, IF(H21="ISF, not yet introduced", -10%, 0)))   <- as written in I21  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.2
    J  =IF(H21="ISF, at scale", -5%, IF(H21="ISF, not at scale", -10%, IF(H21="ISF, not yet introduced", -5%, 0)))   <- as written in J21  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.1
[22] A="NGA" | B="Nigeria" | C="Yes" | H="No"
    D,F  entered values: D=1, F=0.1  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B22)   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D22>50%, "No", "Yes")   <- as written in G22  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H22="ISF, at scale", -10%, IF(H22="ISF, not at scale", -20%, IF(H22="ISF, not yet introduced", -10%, 0)))   <- as written in I22  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H22="ISF, at scale", -5%, IF(H22="ISF, not at scale", -10%, IF(H22="ISF, not yet introduced", -5%, 0)))   <- as written in J22  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[23] A="SEN" | B="Senegal" | C="0 HMBAs" | H="No"
    D  entered values: D=0  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B23)   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D23>50%, "No", "Yes")   <- as written in G23  (pattern 2 of 4 in this row)
        values: G=Yes
    I  =IF(H23="ISF, at scale", -10%, IF(H23="ISF, not at scale", -20%, IF(H23="ISF, not yet introduced", -10%, 0)))   <- as written in I23  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H23="ISF, at scale", -5%, IF(H23="ISF, not at scale", -10%, IF(H23="ISF, not yet introduced", -5%, 0)))   <- as written in J23  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
    F  EMPTY (no value, no formula)
[24] A="SLE" | B="Sierra Leone" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=1  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B24)   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D24>50%, "No", "Yes")   <- as written in G24  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H24="ISF, at scale", -10%, IF(H24="ISF, not at scale", -20%, IF(H24="ISF, not yet introduced", -10%, 0)))   <- as written in I24  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H24="ISF, at scale", -5%, IF(H24="ISF, not at scale", -10%, IF(H24="ISF, not yet introduced", -5%, 0)))   <- as written in J24  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[25] A="SSD" | B="South Sudan" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B25)   <- Google-only formula recovered from the export wrapper, as in E25; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D25>50%, "No", "Yes")   <- as written in G25  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H25="ISF, at scale", -10%, IF(H25="ISF, not at scale", -20%, IF(H25="ISF, not yet introduced", -10%, 0)))   <- as written in I25  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H25="ISF, at scale", -5%, IF(H25="ISF, not at scale", -10%, IF(H25="ISF, not yet introduced", -5%, 0)))   <- as written in J25  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[26] A="SDN" | B="Sudan" | C="0 HMBAs" | H="No"
    D,F  entered values: D=0, F=0.5  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B26)   <- Google-only formula recovered from the export wrapper, as in E26; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D26>50%, "No", "Yes")   <- as written in G26  (pattern 2 of 4 in this row)
        values: G=Yes
    I  =IF(H26="ISF, at scale", -10%, IF(H26="ISF, not at scale", -20%, IF(H26="ISF, not yet introduced", -10%, 0)))   <- as written in I26  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H26="ISF, at scale", -5%, IF(H26="ISF, not at scale", -10%, IF(H26="ISF, not yet introduced", -5%, 0)))   <- as written in J26  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
[27] A="TGO" | B="Togo" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B27)   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D27>50%, "No", "Yes")   <- as written in G27  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H27="ISF, at scale", -10%, IF(H27="ISF, not at scale", -20%, IF(H27="ISF, not yet introduced", -10%, 0)))   <- as written in I27  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H27="ISF, at scale", -5%, IF(H27="ISF, not at scale", -10%, IF(H27="ISF, not yet introduced", -5%, 0)))   <- as written in J27  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[28] A="UGA" | B="Uganda" | C="Yes" | H="ISF, at scale"
    D,F  entered values: D=1, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B28)   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Initial Self-Financing
    G  =IF(D28>50%, "No", "Yes")   <- as written in G28  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H28="ISF, at scale", -10%, IF(H28="ISF, not at scale", -20%, IF(H28="ISF, not yet introduced", -10%, 0)))   <- as written in I28  (pattern 3 of 4 in this row)  fmt 0%
        values: I=-0.1
    J  =IF(H28="ISF, at scale", -5%, IF(H28="ISF, not at scale", -10%, IF(H28="ISF, not yet introduced", -5%, 0)))   <- as written in J28  (pattern 4 of 4 in this row)  fmt 0%
        values: J=-0.05
[29] A="ZMB" | B="Zambia" | C="Yes" | H="No"
    D,F  entered values: D=0.8930337188, F=0.85  fmt 0%
    E  =FILTER(Inputs!$46:$46, Inputs!$2:$2=B29)   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  (pattern 1 of 4 in this row)
        values: E=Preparatory Transition
    G  =IF(D29>50%, "No", "Yes")   <- as written in G29  (pattern 2 of 4 in this row)
        values: G=No
    I  =IF(H29="ISF, at scale", -10%, IF(H29="ISF, not at scale", -20%, IF(H29="ISF, not yet introduced", -10%, 0)))   <- as written in I29  (pattern 3 of 4 in this row)  fmt 0%
        values: I=0
    J  =IF(H29="ISF, at scale", -5%, IF(H29="ISF, not at scale", -10%, IF(H29="ISF, not yet introduced", -5%, 0)))   <- as written in J29  (pattern 4 of 4 in this row)  fmt 0%
        values: J=0
```
