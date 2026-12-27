# 2023 data Program_calcs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Number of people reached (2021 estimates)" | G="Number of people reached (2023 estimates)"
[2] A="Indicator" | B="Kenya" | C="Uganda" | D="Malawi" | E="Total" | F="Source" | G="Kenya" | H="Uganda" | I="Malawi" | J="Total" | K="Source"
[3] A="Number of Dispensers Present, 2019 (average) (indicator #1)" | F=""The average number of dispensers present in 2019 is 18,003 dispensers in Kenya, 5,302 dispensers in Uganda, and 3,728 dispensers in Malawi. These figures vary slightly from the figures we previously reported because they provide a monthly average of the number of dispensers present in 2019 rather than a snapshot of the number of dispensers present in December 2019" Brett Sedgewick, email to GiveW…" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=18003, C=5302, D=3728, G=18910, H=17903, I=15945  fmt #,##0
    E,J  =SUM(B3:D3)   <- as written in E3  fmt #,##0
        values: E=27033, J=52758
[4] A="Avg. No. of Housholds per water point, 2019 (indicator #2)" [note] | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916682" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=23.06, C=44.85, D=39.43, G=21.1, H=37.79, I=34.97  fmt 0.0
    E  EMPTY (no value, no formula)
[5] A="Avg. No. of PEOPLE per Household (indicator #3) (including <5 children), 2019" | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916680" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B,G:I  entered values: B=5.18, G=4.96, H=6.53, I=4.71  fmt 0.0
    C:D  entered values: C=5.8, D=4.6
    E  EMPTY (no value, no formula)
[6] A="Avg. No. of Children <5 per Household, 2019 (indicator #4)" | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916681" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D  entered values: B=0.65, C=0.79, D=0.63
    G:I  entered values: G=0.59, H=0.95, I=0.57  fmt 0.00
    E  EMPTY (no value, no formula)
[7] A="Chlorination rates (indicator #5)" [note] | F="https://docs.google.com/spreadsheets/d/1s9DJcFwFHiyjkvR2UMmrYDH5ZPOfMoDFtHYeUFwpaVY/edit#gid=1639916682" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=0.45, C=0.56, D=0.6, G=0.517, H=0.564, I=0.597  fmt 0%
    E  EMPTY (no value, no formula)
[8] A="% of population chlorinating water that uses dispenser (indicator #6)" | F="Water quality CEA (ILC and DSW) (public)" | K="GiveWell analysis of DSW monitoring, 2023" [note]
    B:D,G:I  entered values: B=0.44, C=0.55, D=0.6, G=0.501, H=0.554, I=0.534  fmt 0%
    E  EMPTY (no value, no formula)
[9] A="No. People using water points with a DSW dispenser in 2019" | F="Calc" | K="Calc"
    B:D,G:I  =B5*B7*B8   <- as written in B9  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1.02564, C=1.7864, D=1.656, G=1.28472432, H=2.04033768, I=1.50153858
    E,J  =sum(B9:D9)   <- as written in E9  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=4.46804, J=4.82660058
[10] A="No. U5 using water points with a DSW dispenser in 2019" | K="Calc"
    B:D,G:I  =B6*B7*B8   <- as written in B10  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=0.1287, C=0.24332, D=0.2268, G=0.15282003, H=0.2968332, I=0.18171486
    E,J  =sum(B10:D10)   <- as written in E10  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=0.59882, J=0.63136809
    F  EMPTY (no value, no formula)
[11] A="No. People drinking water chlorinated by DSW" | F="Calc" | K="Calc"
    B:D,G:I  =B5*B7*B8*#REF!   <- as written in B11  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#REF!, C=#REF!, D=#REF!, G=#REF!, H=#REF!, I=#REF!
    E,J  =sum(B11:D11)   <- as written in E11  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=#REF!, J=#REF!
[12] A="No. U5 drinking water chlorinated by DSW" | F="Calc" | K="Calc"
    B:D,G:I  =B6*B7*B8*#REF!   <- as written in B12  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=#REF!, C=#REF!, D=#REF!, G=#REF!, H=#REF!, I=#REF!
    E,J  =sum(B12:D12)   <- as written in E12  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=#REF!, J=#REF!
[13] A="U5 population as a % of total" | F="Calc" | K="Calc"
    B:D,G:I  =B6/B5   <- as written in B13  fmt 0.00%
        values: B=0.1254826255, C=0.1362068966, D=0.1369565217, G=0.1189516129, H=0.145482389, I=0.1210191083
    E  EMPTY (no value, no formula)
[15] A="Reach - expansion (future expectations for grant)"
[16] B="Kenya" | C="Uganda" | D="Malawi" | E="Total"
[17] A="New dispensers per country" | F="https://docs.google.com/spreadsheets/d/1cCwtsgnz-Va6YXiq3YfCBS0tXhPCGwXft9-I3VIi2_I/edit#gid=1998201915&range=B3:D3"
    C:D  entered values: C=12000, D=12000  fmt #,##0
    E  =SUM(B17:D17)   <- as written in E17  fmt #,##0
        values: E=24000
[18] A="No. People using water points with a DSW dispenser" | F="Assumes same demographics as current footprint, 2019"
    C:D  =C17*C5*C7   <- as written in C18  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=38976, D=33120
    E  =SUM(B18:D18)   <- as written in E18  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=72096
[19] A="No. U5 using water points with a DSW dispenser" | F="Assumes same demographics as current footprint, 2020"
    C:D  =C17*C6*C7   <- as written in C19  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=5308.8, D=4536
    E  =SUM(B19:D19)   <- as written in E19  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=9844.8
[20] A="No. People drinking water chlorinated by DSW" | F="Assumes same demographics as current footprint, 2021"
    C:D  =C18*C7   <- as written in C20  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=21826.56, D=19872
    E  =SUM(B20:D20)   <- as written in E20  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=41698.56
[21] A="No. U5 drinking water chlorinated by DSW" | F="Assumes same demographics as current footprint, 2022"
    C:D  =C19*C7   <- as written in C21  (pattern 1 of 2 in this row)  fmt #,##0
        values: C=2972.928, D=2721.6
    E  =SUM(B21:D21)   <- as written in E21  (pattern 2 of 2 in this row)  fmt #,##0
        values: E=5694.528
```
