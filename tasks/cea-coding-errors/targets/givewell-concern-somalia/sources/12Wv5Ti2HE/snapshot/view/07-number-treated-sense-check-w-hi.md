# Number treated sense check w hi

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Mokolo historical data (2024)"
[2] A="MOKOLO HEALTH DISTRICT"
[3] A="Health Facility" | B="Population 2025" | C="Outpatient under-5" | D="Outpatient o5" | E="Inpatient under-5" | F="Simple Severe Acute Malnutrition" | G="Severe Acute Malnutrition with complications" | H="First Antenatal Care visit" | I="Second Antenatal Care visit" | J="Delivery" | K="Delivery with complications" | L="Cesarean section" | M="Psychosocial care" | N="Health education sessions" | O="Referrals" | P="Available Human Resources"
[4] A="Regional Annex Hospital Mokolo" | B="N/A"
    C:D,F,H,J:M,O:P  entered values: C=0, D=0, F=0, H=0, J=697, K=0, L=18, M=61, O=44, P=54
    E,G,I,N  entered values: E=4380, G=2026, I=1265, N=6340  fmt #,##0
[5] A="Gadala" | P="5 CHWs, 5 Birth Attendants, 1 Psychosocial Agent"
    B:C,N  entered values: B=9732, C=1333, N=5450  fmt #,##0
    D:M,O  entered values: D=0, E=0, F=191, G=0, H=681, I=632, J=350, K=23, L=0, M=109, O=15
[6] A="Ldamang" | P="9 CHWs, 1 Psychosocial Agent"
    B:C,N  entered values: B=19333, C=2792, N=8772  fmt #,##0
    D:M,O  entered values: D=0, E=0, F=359, G=0, H=0, I=0, J=0, K=0, L=0, M=145, O=12
[7] A="Mokolo 2" | P="13 CHWs, 2 Psychosocial Agents"
    B,N  entered values: B=12629, N=5670  fmt #,##0
    C:M,O  entered values: C=815, D=0, E=0, F=164, G=0, H=0, I=0, J=0, K=0, L=0, M=88, O=0
[8] A="Zamay-Grede" | P="8 CHWs, 6 Birth Attendants, 1 Psychosocial Agent"
    B:C,N  entered values: B=10950, C=2197, N=5600  fmt #,##0
    D:M,O  entered values: D=0, E=0, F=153, G=0, H=607, I=538, J=316, K=18, L=0, M=76, O=18
[9] A="Tourou" | P="-"
    B,N  entered values: B=9546, N=1011  fmt #,##0
    C:M,O  entered values: C=351, D=0, E=0, F=42, G=0, H=100, I=95, J=31, K=6, L=0, M=129, O=0
[10] A="Mobile Clinic Sirak" | P="-"
    B:D,N  entered values: B=14744, C=3712, D=3335, N=2134  fmt #,##0
    E:M,O  entered values: E=0, F=49, G=0, H=0, I=0, J=0, K=0, L=0, M=116, O=15
[11] A="TOTAL" | B="-" | P="-"
    C:E,G:J,N  entered values: C=11200, D=3335, E=4380, G=2026, H=1388, I=2530, J=1394, N=34977  fmt #,##0
    F,K:M,O  entered values: F=958, K=47, L=18, M=724, O=104
[13] A="Splitting up outpatient/ inpatient data into constituent conditions"
[14] A="Split of under-5 (inpatient and outpatient) that are for malaria"
    B  entered values: B=0.3  fmt 0%
[15] A="Split of under-5 (inpatient and outpatient) that are for diarrhoea"
    B  entered values: B=0.2  fmt 0%
[16] A="Split of under-5 (inpatient and outpatient) that are for resp tract infections"
    B  entered values: B=0.3  fmt 0%
[17] A="Split of under-5 ((inpatient and outpatient) for other things"
    B  entered values: B=0.2  fmt 0%
[19] A="Split of o5 (inpatient and outpatient) that are for malaria"
    B  entered values: B=0.3  fmt 0%
[20] A="Split of o5 (inpatient and outpatient) that are for diarrhoea"
    B  entered values: B=0.2  fmt 0%
[21] A="Split of o5 (inpatient and outpatient) that are for resp tract infections"
    B  entered values: B=0.3  fmt 0%
[22] A="Split of o5 (inpatient and outpatient) for other things"
    B  entered values: B=0.2  fmt 0%
[24] A="Proportion of total visits, exc psychosocial and health education"
[25] A="under-5 malaria"
    B  =((sum(C4:C10))*B14)+((sum(E4:E10))*B14)   <- as written in B25  (pattern 1 of 2 in this row)
        values: B=4674
    C  =B25/B40   <- as written in C25  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1669285714
[26] A="under-5 diarrhoea"
    B  =((sum(C4:C10))*B15)+((sum(E4:E10))*B15)   <- as written in B26  (pattern 1 of 2 in this row)
        values: B=3116
    C  =B26/B40   <- as written in C26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1112857143
[27] A="under-5 resp tract"
    B  =((sum(C4:C10))*B16)+((sum(E4:E10))*B16)   <- as written in B27  (pattern 1 of 2 in this row)
        values: B=4674
    C  =B27/B40   <- as written in C27  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1669285714
[28] A="under-5 other"
    B  =((sum(C4:C10))*B17)+((sum(E4:E10))*B17)   <- as written in B28  (pattern 1 of 2 in this row)
        values: B=3116
    C  =B28/B40   <- as written in C28  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1112857143
[29] A="o5 malaria"
    B  =(sum(D4:D10))*B19   <- as written in B29  (pattern 1 of 2 in this row)
        values: B=1000.5
    C  =B29/B40   <- as written in C29  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03573214286
[30] A="o5 diarrhoea"
    B  =(sum(D4:D10))*B20   <- as written in B30  (pattern 1 of 2 in this row)
        values: B=667
    C  =B30/B40   <- as written in C30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.02382142857
[31] A="o5 resp tract"
    B  =(sum(D4:D10))*B21   <- as written in B31  (pattern 1 of 2 in this row)
        values: B=1000.5
    C  =B31/B40   <- as written in C31  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03573214286
[32] A="o5 other"
    B  =(sum(D4:D10))*B22   <- as written in B32  (pattern 1 of 2 in this row)
        values: B=667
    C  =B32/B40   <- as written in C32  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.02382142857
[33] A="Simple SAM"
    B  =SUM(F4:F10)   <- as written in B33  (pattern 1 of 2 in this row)
        values: B=958
    C  =B33/B40   <- as written in C33  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03421428571
[34] A="Complex SAM"
    B  =SUM(G4:G10)   <- as written in B34  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=2026
    C  =B34/B40   <- as written in C34  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.07235714286
[35] A="ANC appt"
    B  =sum(I4:I10)+sum(H4:H10)   <- as written in B35  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=3918
    C  =B35/B40   <- as written in C35  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1399285714
[36] A="Deliveries"
    B  =sum(J4:J10)+sum(K4:K10)   <- as written in B36  (pattern 1 of 2 in this row)
        values: B=1441
    C  =B36/B40   <- as written in C36  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.05146428571
[37] A="Caesarean"
    B  =sum(L4:L10)   <- as written in B37  (pattern 1 of 2 in this row)
        values: B=18
    C  =B37/B40   <- as written in C37  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.0006428571429
[38] A="Psychosocial care"
    B  =sum(M4:M10)   <- as written in B38  (pattern 1 of 2 in this row)
        values: B=724
    C  =B38/B40   <- as written in C38  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.02585714286
[39] A="Health education"
    B  =sum(N4:N10)   <- as written in B39  fmt #,##0
        values: B=34977
[40] A="Total number consultations, exc psycosocial and health education"
    B  =sum(B25:B38)   <- as written in B40
        values: B=28000
[41] A="Discount for double counting"
    B  =(100%-'Number treated estimate'!B16)   <- as written in B41  fmt 0%
        values: B=0.2841548962
[42] A="Estimated unique patients"
    B  =B40*(100%+B41)   <- as written in B42
        values: B=35956.33709
[44] A="Costs"
[45] A="Cost per hospital"
    B  entered values: B=152000
[46] A="Cost per IHC"
    B  entered values: B=76000
[47] A="Total number hospials Mokolo"
    B  entered values: B=2
[48] A="Total number IHC's Mokolo"
    B  entered values: B=6
[49] A="Total cost"
    B  =(B47*B45)+(B48*B46)   <- as written in B49
        values: B=760000
[51] A="Cost per person from historical data Mokolo (exc psychosocial and health education)"
    B  =B49/B42   <- as written in B51  fmt 0.00
        values: B=21.136747
[52] A="Cost per person from lifeboat data"
    B  ='Number treated estimate'!B61   <- as written in B52  fmt 0.00
        values: B=36.61094276
```
