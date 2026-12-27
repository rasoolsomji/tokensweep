# Development effects estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Total consultations, split by condition" | B="Total beneficiaries" | C="Proportion, all under-5 conditions"
[2] A="Under-5 Malaria"
    B  ='Number treated estimate'!B43   <- as written in B2  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=6327.45
    C  =B2/B11   <- as written in C2  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1885590747
[3] A="Under-5 Diarrhoea"
    B  ='Number treated estimate'!B44   <- as written in B3  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4218.3
    C  =B3/B11   <- as written in C3  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1257060498
[4] A="Under-5 Resp tract"
    B  ='Number treated estimate'!B45   <- as written in B4  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=6327.45
    C  =B4/B11   <- as written in C4  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1885590747
[5] A="Under-5 other"
    B  ='Number treated estimate'!B46   <- as written in B5  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4218.3
    C  =B5/B11   <- as written in C5  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1257060498
[6] A="Uncomplicated SAM"
    B  ='Number treated estimate'!B50   <- as written in B6  (pattern 1 of 2 in this row)
        values: B=4365.6
    C  =B6/B11   <- as written in C6  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1300956146
[7] A="Complicated SAM"
    B  ='Number treated estimate'!B51   <- as written in B7  (pattern 1 of 2 in this row)
        values: B=1888.7
    C  =B7/B11   <- as written in C7  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.05628357781
[8] A="Antenatal" | D="Split in two since original value includes mother and child"
    B  ='Number treated estimate'!B52/2   <- as written in B8  (pattern 1 of 2 in this row)
        values: B=3906.825
    C  =B8/B11   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1164240424
[9] A="Deliveries" | D="Split in two since original value includes mother and child"
    B  ='Number treated estimate'!B53/2   <- as written in B9  (pattern 1 of 2 in this row)
        values: B=1137.5325
    C  =B9/B11   <- as written in C9  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03389865991
[10] A="Neonatal care"
    B  ='Number treated estimate'!B54   <- as written in B10  (pattern 1 of 2 in this row)
        values: B=1166.7
    C  =B10/B11   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03476785632
[11] A="Total"
    B:C  =sum(B2:B10)   <- as written in B11  fmt #,##0.00
        values: B=33556.8575, C=1
[13] A="Suggested development impact"
[14] A="We calculate estimated development effects based on similiar conditions that we've modeled. SMC is assumed to be representative of impact though treating malaria, ORS/Z for dirrhoea, Azithro for infections, CMAM for malnutrition, ANC (KMC) to cover antenatal or birth care"
[16] B="SMC" [note] | C="ORS/Z" [note] | D="Azithromycin" [note] | E="ANC" [note] | F="CMAM" [note]
[17] A="% coming through under-5 mortality"
    B:F  entered values: B=0.71, C=0.84, D=0.79, E=0.8, F=0.92  fmt 0%
[18] A="% coming through o5 mortality"
    B:F  entered values: B=0.05, C=0.06, D=0, E=0, F=0  fmt 0%
[19] A="% coming through income increases"
    B:F  entered values: B=0.24, C=0.1, D=0.21, E=0.12, F=0.01  fmt 0%
[20] A="Development benefits as a proportion of under-5 mortality benefit"
    B:D,F  =B19/B17   <- as written in B20  fmt 0%
        values: B=0.338028169, C=0.119047619, D=0.2658227848, F=0.01086956522
    E  entered values: E=0.15  fmt 0%
[21] A="Proportion of all under-5's"
    B  =C2   <- as written in B21  (pattern 1 of 5 in this row)  fmt 0.00%
        values: B=0.1885590747
    C  =C3   <- as written in C21  (pattern 2 of 5 in this row)  fmt 0.00%
        values: C=0.1257060498
    D  =C4   <- as written in D21  (pattern 3 of 5 in this row)  fmt 0.00%
        values: D=0.1885590747
    E  =C8+C9+C10   <- as written in E21  (pattern 4 of 5 in this row)  fmt 0.00%
        values: E=0.1850905586
    F  =C6+C7   <- as written in F21  (pattern 5 of 5 in this row)  fmt 0.00%
        values: F=0.1863791924
[22] A="Weight"
    B  =B21/(sum(B21:F21))   <- as written in B22  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.2156701126
    C  =C21/SUM(B21:F21)   <- as written in C22  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.1437800751
    D  =D21/SUM(B21:F21)   <- as written in D22  (pattern 3 of 5 in this row)  fmt 0%
        values: D=0.2156701126
    E  =E21/SUM(B21:F21)   <- as written in E22  (pattern 4 of 5 in this row)  fmt 0.00%
        values: E=0.211702893
    F  =F21/SUM(B21:F21)   <- as written in F22  (pattern 5 of 5 in this row)  fmt 0%
        values: F=0.2131768067
[23] A="Weighted development benefits (as a proportion of under-5 mortality benefit)"
    B:D,F  =B22*B20   <- as written in B23  fmt 0%
        values: B=0.07290257328, C=0.0171166756, D=0.05733002994, F=0.002317139203
    E  entered values: E=0.04  fmt 0%
[24] A="Total development benefits (as a proportion of under-5 mortality benefit)"
    B  =B23+C23+D23+E23+F2+F23   <- as written in B24  fmt 0%
        values: B=0.189666418
[52] E="CMAM" [note] | F="ANC" [note]
[53]
    E:F  entered values: E=0.92, F=0.8  fmt 0%
[54]
    E:F  entered values: E=0, F=0  fmt 0%
[55]
    E:F  entered values: E=0.01, F=0.12  fmt 0%
[56]
    E:F  =E55/E53   <- as written in E56  fmt 0%
        values: E=0.01086956522, F=0.15
[57]
    E  =#REF!   <- as written in E57  (pattern 1 of 2 in this row)
        values: E=#REF!
    F  =#REF!+#REF!+#REF!+#REF!+#REF!   <- as written in F57  (pattern 2 of 2 in this row)
        values: F=#REF!
[58]
    E  =E57*E56   <- as written in E58  (pattern 1 of 2 in this row)
        values: E=#REF!
    F  =F56*F57   <- as written in F58  (pattern 2 of 2 in this row)
        values: F=#REF!
```
