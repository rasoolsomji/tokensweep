# Consultation type BOTEC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="See cell notes for sourcing"
[2] A="Condition" | B="Total beneficiaries" [note] | C="% of beneficiaries getting treatment who have the condition (e.g. percent people getting ACTs who have malaria)" [note] | D="Mortality rate, direct + indirect deaths from condition" | E="Reduction in mortality risk from treatment" | F="Counterfactual - proportion that would receive treatment if ALIMA was not present" | G="Mortality absent treatment" | H="Averted mortality with ALIMA" [note]
[3] A="Under-5 Malaria"
    B  ='Number treated estimate'!B43   <- as written in B3  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=6327.45
    C,E:F  entered values: C=0.75, E=0.7, F=0.5  fmt 0%
    D  entered values: D=0.015  fmt 0.00%
    G  =B3*D3*C3   <- as written in G3  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=71.1838125
    H  =G3*E3*(1-F3)   <- as written in H3  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=24.91433438
[4] A="Under-5 Diarrhea"
    B  ='Number treated estimate'!B44   <- as written in B4  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=4218.3
    C,E:F  entered values: C=0.95, E=0.6, F=0.5  fmt 0%
    D  entered values: D=0.013  fmt 0.00%
    G  =B4*D4*C4   <- as written in G4  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=52.096005
    H  =G4*E4*(1-F4)   <- as written in H4  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=15.6288015
[5] A="Under-5 Respiratory tract infections"
    B  ='Number treated estimate'!B45   <- as written in B5  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=6327.45
    C,E:F  entered values: C=0.9, E=0.6, F=0.5  fmt 0%
    D  entered values: D=0.013  fmt 0.00%
    G  =B5*D5*C5   <- as written in G5  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=74.031165
    H  =G5*E5*(1-F5)   <- as written in H5  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=22.2093495
[6] A="Under-5 Other"
    B  ='Number treated estimate'!B46   <- as written in B6  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=4218.3
    C,E:F  entered values: C=0.9, E=0.6, F=0.5  fmt 0%
    D  entered values: D=0.003  fmt 0.00%
    G  =B6*D6*C6   <- as written in G6  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=11.38941
    H  =G6*E6*(1-F6)   <- as written in H6  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=3.416823
[7] A="Under-5 Severe acutre malnutrition"
    B  ='Number treated estimate'!B50+'Number treated estimate'!B51   <- as written in B7  (pattern 1 of 3 in this row)
        values: B=6254.3
    C,E:F  entered values: C=0.95, E=0.6, F=0.15  fmt 0%
    D  entered values: D=0.0888  fmt 0.00%
    G  =B7*D7*C7   <- as written in G7  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=527.612748
    H  =G7*E7*(1-F7)   <- as written in H7  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=269.0825015
[8] A="Under-5 Neonatal care"
    B  ='Number treated estimate'!B54   <- as written in B8  (pattern 1 of 3 in this row)
        values: B=1166.7
    C,E:F  entered values: C=1, E=0.2, F=0.15  fmt 0%
    D  entered values: D=0.0317  fmt 0.00%
    G  =B8*D8*C8   <- as written in G8  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=36.98439
    H  =G8*E8*(1-F8)   <- as written in H8  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=6.2873463
[9] A="Under-5 Deliveries" [note]
    B  =('Number treated estimate'!G9+'Number treated estimate'!G10+'Number treated estimate'!G11)   <- as written in B9  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1080.655875
    C,E:F  entered values: C=1, E=0.2, F=0.15  fmt 0%
    D  entered values: D=0.03  fmt 0.00%
    G  =B9*D9*C9   <- as written in G9  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=32.41967625
    H  =G9*E9*(1-F9)   <- as written in H9  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=5.511344963
[10] A="Under-5 Antenatal"
    B  ='Number treated estimate'!G8   <- as written in B10  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=3711.48375
    C,E:F  entered values: C=1, E=0.02, F=0.3  fmt 0%
    D  entered values: D=0.03  fmt 0.00%
    G  =B10*D10*C10   <- as written in G10  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=111.3445125
    H  =G10*E10*(1-F10)   <- as written in H10  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=1.558823175
[11] A="Over-5 Malaria"
    B  ='Number treated estimate'!B47   <- as written in B11  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=5254.02
    C,E:F  entered values: C=0.9, E=0.75, F=0.3  fmt 0%
    D  entered values: D=0.006  fmt 0.00%
    G  =B11*D11*C11   <- as written in G11  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=28.371708
    H  =G11*E11*(1-F11)   <- as written in H11  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=14.8951467
[12] A="Over-5 Infections"
    B  ='Number treated estimate'!B48   <- as written in B12  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=7881.03
    C,E:F  entered values: C=0.9, E=0.6, F=0.3  fmt 0%
    D  entered values: D=0.003  fmt 0.00%
    G  =B12*D12*C12   <- as written in G12  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=21.278781
    H  =G12*E12*(1-F12)   <- as written in H12  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=8.93708802
[13] A="Over-5 Other"
    B  ='Number treated estimate'!B49   <- as written in B13  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=13135.05
    C,E:F  entered values: C=0.9, E=0.6, F=0.3  fmt 0%
    D  entered values: D=0.0001  fmt 0.00%
    G  =B13*D13*C13   <- as written in G13  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=1.1821545
    H  =G13*E13*(1-F13)   <- as written in H13  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=0.49650489
[14] A="Over-5 Antenatal"
    B  ='Number treated estimate'!K8   <- as written in B14  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=4102.16625
    C,E:F  entered values: C=1, E=0.15, F=0.3  fmt 0%
    D  entered values: D=0.0001  fmt 0.00%
    G  =B14*D14*C14   <- as written in G14  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=0.410216625
    H  =G14*E14*(1-F14)   <- as written in H14  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=0.04307274563
[15] A="Over-5 Deliveries"
    B  ='Number treated estimate'!K9+'Number treated estimate'!K10+'Number treated estimate'!K11   <- as written in B15  (pattern 1 of 3 in this row)  fmt 0.00
        values: B=1194.409125
    C,E:F  entered values: C=1, E=0.4, F=0.3  fmt 0%
    D  entered values: D=0.008  fmt 0.00%
    G  =B15*D15*C15   <- as written in G15  (pattern 2 of 3 in this row)  fmt 0.00
        values: G=9.555273
    H  =G15*E15*(1-F15)   <- as written in H15  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=2.67547644
[16] A="Total" | G="Malaria as % total benefit"
    B  =sum(B3:B15)   <- as written in B16  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: B=64871.315
    F  =AVERAGE(F3:F15)   <- as written in F16  (pattern 2 of 3 in this row)  fmt 0%
        values: F=0.3269230769
    H  =H3/sum(H3:H15)   <- as written in H16  (pattern 3 of 3 in this row)  fmt 0.00%
        values: H=0.06632209711
    C:E  EMPTY (no value, no formula)
[17] G="CMAM as a % of total benefits"
    H  =sum(H7)/sum(H3:H15)   <- as written in H17  fmt 0.00%
        values: H=0.7162991203
[18] A="Total deaths averted by ALIMAs program, including all conditions" | B="Best guess" | C="Source"
[19] A="Neonatal deaths averted" | C="Calc"
    B  =H8+H9+H10   <- as written in B19  fmt 0.00
        values: B=13.35751444
[20] A="Under-5 deaths averted" | C="Calc"
    B  =H3+H4+H5+H6+H7   <- as written in B20  fmt 0.00
        values: B=335.2518099
[21] A="Over-5 deaths averted" | C="Calc"
    B  =sum(H11:H15)   <- as written in B21  fmt 0.00
        values: B=27.0472888
[22] A="Units of value from averting a neonatal death" | C="GiveWell's moral weights"
    B  entered values: B=84
[23] A="Units of value from averting the death of a child under 5" | C="GiveWell's moral weights"
    B  entered values: B=119
[24] A="Units of value from averting the death of a person over 5" | C="GiveWell's moral weights"
    B  entered values: B=73
[26] A="Applying discounts"
[27] A="Total units of value from the program, before adjustments" | C="Calc"
    B  =(B19*B22)+(B20*B23)+(B21*B24)   <- as written in B27  fmt 0.00
        values: B=42991.44867
[28] A="Discount: saving same lives each year" | C="GiveWell guesstimate"
    B  entered values: B=-0.1  fmt 0.00%
[29] A="Discount: implentation issues" | C="GiveWell guesstimate"
    B  entered values: B=-0.2  fmt 0.00%
[30] A="Discount: some consultations won't get treatment" | C="GiveWell guesstimate"
    B  entered values: B=-0.05  fmt 0.00%
[31] A="Adjustment: some children benefit from multiple treatment" | C="GiveWell guesstimate"
    B  =0.25   <- as written in B31  fmt 0.00%
        values: B=0.25
[32] A="Adjustment: additional impact through dev effects" | C="GiveWell guesstimate"
    B  ='Development effects estimate'!B24   <- as written in B32  fmt 0%
        values: B=0.189666418
[33] A="Adjustment: health sensitisation, vaccine catch up" | C="GiveWell guesstimate"
    B  entered values: B=0.1  fmt 0%
[35] A="Neonatal deaths averted, after discounts + adjustments" | C="Calc"
    B  =B19*(100%+B28)*(100%+B29)*(100%+B30)*(100%+B31)*(100%+B32)*(100%+B33)   <- as written in B35  fmt 0.00
        values: B=14.94547267
[36] A="Under-5 deaths averted, after discounts + adjustments" | C="Calc"
    B  =B20*(100%+B28)*(100%+B29)*(100%+B30)*(100%+B31)*(100%+B32)*(100%+B33)   <- as written in B36  fmt 0.00
        values: B=375.1069695
[37] A="Over-5 deaths averted, after discounts + adjustments" | C="Calc"
    B  =B21*(100%+B28)*(100%+B29)*(100%+B30)*(100%+B31)*(100%+B32)*(100%+B33)   <- as written in B37  fmt 0.00
        values: B=30.26270473
[39] A="Total adjusted units of value from ALIMA's program" | C="Calc"
    B  =(B35*B22)+(B36*B23)+(B37*B24)   <- as written in B39  fmt 0.00
        values: B=48102.32652
[41] A="Cost-effectiveness"
[42] A="Size of the grant" | C="Conversations with ALIMA (unpublished)"
    B  entered values: B=1900000  fmt 0.00
[43] A="Units of value per dollar spent on ALIMA's program, from reductions in over-5 mortality" | C="Calc"
    B  =B39/B42   <- as written in B43  fmt 0.00
        values: B=0.02531701396
[44] A="Units of value per dollar donated to GiveWell's benchmark" | C="GiveWell's cost-effectiveness benchmark"
    B  entered values: B=0.003  fmt 0.000
[45] A="Cost-effectiveness of ALIMA's program in multiples of GiveWell's benchmark" | C="Calc"
    B  =B43/B44   <- as written in B45  fmt 0.0
        values: B=8.439004652
```
