# Number treated estimate

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Number of consultations"
[2] A="Consultation type" | B="No. consultations" [note] | C="Estimated no. beneficiaries (Accounting for how ANC/ deliveries have impacts to both mother and child)" [note] | D="% Direct beneficiaries who are under-5" | E="Number of under-5 direct beneficiaries (before adjusting for double counting)" | F="% of under-5 beneficiaries who are unique (not counted in another category, or counted >1x in same category)" | G="Number unique under-5 beneficiaries" | H="% direct beneficaries who are over 5 (not counted in another category, or counted >1x in same category)" | I="Number of over-5 unique beneficiaries" | J="% over-5 beneficaires who are unique (not counted in another category, or counted >1x in same category)" | K="Number unique over-5 beneficiaries"
[3] A="Outpatient pediatric" | J="NA"
    B  =Data!B4   <- as written in B3  (pattern 1 of 5 in this row)
        values: B=30949
    C  =B3   <- as written in C3  (pattern 2 of 5 in this row)
        values: C=30949
    D,F  entered values: D=1, F=0.5  fmt 0%
    E,G  =D3*C3   <- as written in E3  (pattern 3 of 5 in this row)
        values: E=30949, G=15474.5
    H  =(100%-D3)   <- as written in H3  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0
    I  =H3*C3   <- as written in I3  (pattern 5 of 5 in this row)
        values: I=0
[4] A="Outpatient non-pediatric"
    B  =Data!B5   <- as written in B4  (pattern 1 of 5 in this row)
        values: B=30906
    C  =B4   <- as written in C4  (pattern 2 of 5 in this row)
        values: C=30906
    D,F,J  entered values: D=0, F=0, J=0.85  fmt 0%
    E,G,K  =D4*C4   <- as written in E4  (pattern 3 of 5 in this row)
        values: E=0, G=0, K=26270.1
    H  =(100%-D4)   <- as written in H4  (pattern 4 of 5 in this row)  fmt 0%
        values: H=1
    I  =H4*C4   <- as written in I4  (pattern 5 of 5 in this row)
        values: I=30906
[5] A="Inpatient pediatric" | J="NA"
    B  =Data!B6   <- as written in B5  (pattern 1 of 5 in this row)
        values: B=5617
    C  =B5   <- as written in C5  (pattern 2 of 5 in this row)
        values: C=5617
    D,F  entered values: D=1, F=1  fmt 0%
    E,G  =D5*C5   <- as written in E5  (pattern 3 of 5 in this row)
        values: E=5617, G=5617
    H  =(100%-D5)   <- as written in H5  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0
    I  =H5*C5   <- as written in I5  (pattern 5 of 5 in this row)
        values: I=0
[6] A="Uncomplicated SAM" | J="NA"
    B  =Data!B7   <- as written in B6  (pattern 1 of 5 in this row)
        values: B=5136
    C  =B6   <- as written in C6  (pattern 2 of 5 in this row)
        values: C=5136
    D,F  entered values: D=1, F=0.85  fmt 0%
    E,G  =D6*C6   <- as written in E6  (pattern 3 of 5 in this row)
        values: E=5136, G=4365.6
    H  =(100%-D6)   <- as written in H6  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0
    I  =H6*C6   <- as written in I6  (pattern 5 of 5 in this row)
        values: I=0
[7] A="Complicated SAM" | J="NA"
    B  =Data!B8   <- as written in B7  (pattern 1 of 5 in this row)
        values: B=2222
    C  =B7   <- as written in C7  (pattern 2 of 5 in this row)
        values: C=2222
    D,F  entered values: D=1, F=0.85  fmt 0%
    E,G  =D7*C7   <- as written in E7  (pattern 3 of 5 in this row)
        values: E=2222, G=1888.7
    H  =(100%-D7)   <- as written in H7  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0
    I  =H7*C7   <- as written in I7  (pattern 5 of 5 in this row)
        values: I=0
[8] A="Antenatal"
    B  =Data!B9   <- as written in B8  (pattern 1 of 5 in this row)
        values: B=8014
    C  =B8*1.95   <- as written in C8  (pattern 2 of 5 in this row)
        values: C=15627.3
    D,F,J  entered values: D=0.475, F=0.5, J=0.5  fmt 0%
    E,G,K  =D8*C8   <- as written in E8  (pattern 3 of 5 in this row)
        values: E=7422.9675, G=3711.48375, K=4102.16625
    H  =(100%-D8)   <- as written in H8  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.525
    I  =H8*C8   <- as written in I8  (pattern 5 of 5 in this row)
        values: I=8204.3325
[9] A="Assisted deliveries"
    B  =Data!B10   <- as written in B9  (pattern 1 of 5 in this row)
        values: B=3318
    C  =B9*1.95   <- as written in C9  (pattern 2 of 5 in this row)
        values: C=6470.1
    D,F,J  entered values: D=0.475, F=0.3, J=0.3  fmt 0%
    E,G,K  =D9*C9   <- as written in E9  (pattern 3 of 5 in this row)
        values: E=3073.2975, G=921.98925, K=1019.04075
    H  =(100%-D9)   <- as written in H9  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.525
    I  =H9*C9   <- as written in I9  (pattern 5 of 5 in this row)
        values: I=3396.8025
[10] A="Complicated deliveries"
    B  =Data!B11   <- as written in B10  (pattern 1 of 5 in this row)
        values: B=501
    C  =B10*1.95   <- as written in C10  (pattern 2 of 5 in this row)
        values: C=976.95
    D,F,J  entered values: D=0.475, F=0.3, J=0.3  fmt 0%
    E,G,K  =D10*C10   <- as written in E10  (pattern 3 of 5 in this row)
        values: E=464.05125, G=139.215375, K=153.869625
    H  =(100%-D10)   <- as written in H10  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.525
    I  =H10*C10   <- as written in I10  (pattern 5 of 5 in this row)
        values: I=512.89875
[11] A="C-sections"
    B  =Data!B12   <- as written in B11  (pattern 1 of 5 in this row)
        values: B=70
    C  =B11*1.95   <- as written in C11  (pattern 2 of 5 in this row)
        values: C=136.5
    D,F,J  entered values: D=0.475, F=0.3, J=0.3  fmt 0%
    E,G,K  =D11*C11   <- as written in E11  (pattern 3 of 5 in this row)
        values: E=64.8375, G=19.45125, K=21.49875
    H  =(100%-D11)   <- as written in H11  (pattern 4 of 5 in this row)  fmt 0%
        values: H=0.525
    I  =H11*C11   <- as written in I11  (pattern 5 of 5 in this row)
        values: I=71.6625
[12] A="Neonatal care" | J:K="NA"
    B  =Data!B13   <- as written in B12  (pattern 1 of 6 in this row)
        values: B=3889
    C  =B12   <- as written in C12  (pattern 2 of 6 in this row)
        values: C=3889
    D,F  entered values: D=1, F=0.3  fmt 0%
    E  =D12*C12   <- as written in E12  (pattern 3 of 6 in this row)
        values: E=3889
    G  =E12*F12   <- as written in G12  (pattern 4 of 6 in this row)
        values: G=1166.7
    H  =(100%-D12)   <- as written in H12  (pattern 5 of 6 in this row)  fmt 0%
        values: H=0
    I  =H12*C12   <- as written in I12  (pattern 6 of 6 in this row)
        values: I=0
[14] A="Total number consultations"
    B  =sum(B3:B12)   <- as written in B14
        values: B=90622
[15] A="Total number unique beneficiaries"
    B  =sum(G3:G12)+sum(K3:K11)   <- as written in B15  fmt #,##0.00
        values: B=64871.315
[16] A="Percent consutlations that represent unique beneficiaries"
    B  =B15/B14   <- as written in B16  fmt 0.00%
        values: B=0.7158451038
[17] A="Total number unique under-5s"
    B  =sum(G3:G12)   <- as written in B17
        values: B=33304.63963
[18] A="Total number unique o5s"
    B  =sum(K3:K11)   <- as written in B18
        values: B=31566.67538
[20] A="Estimated consultations, split by condition"
[21] A="Consultation type" | B="Best guess" | C="Total number consultations, split by consultation type"
[22] A="Total number outpatient pediatic beneficaries"
    B  =G3   <- as written in B22
        values: B=15474.5
[23] A="Of which..."
[24] A="Malaria"
    B  entered values: B=0.3  fmt 0%
    C  =B24*B22   <- as written in C24  fmt #,##0.00
        values: C=4642.35
[25] A="Diarrhea"
    B  entered values: B=0.2  fmt 0%
    C  =B25*B22   <- as written in C25  fmt #,##0.00
        values: C=3094.9
[26] A="Repspiratory tract infections"
    B  entered values: B=0.3  fmt 0%
    C  =B26*B22   <- as written in C26  fmt #,##0.00
        values: C=4642.35
[27] A="Other"
    B  =100%-sum(B24:B26)   <- as written in B27  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2
    C  =B27*B22   <- as written in C27  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: C=3094.9
[29] A="Total number inpatient pediatric consultations"
    B  =G5   <- as written in B29
        values: B=5617
[30] A="Of which..."
[31] A="Malaria"
    B  entered values: B=0.3  fmt 0%
    C  =B31*B29   <- as written in C31  fmt #,##0.00
        values: C=1685.1
[32] A="Diarrhea"
    B  entered values: B=0.2  fmt 0%
    C  =B32*B29   <- as written in C32  fmt #,##0.00
        values: C=1123.4
[33] A="Repspiratory tract infections"
    B  entered values: B=0.3  fmt 0%
    C  =B33*B29   <- as written in C33  fmt #,##0.00
        values: C=1685.1
[34] A="Other"
    B  entered values: B=0.2  fmt 0%
    C  =B34*B29   <- as written in C34  fmt #,##0.00
        values: C=1123.4
[36] A="Total number outpatient non-pediatric consultations"
    B  =K4   <- as written in B36
        values: B=26270.1
[37] A="Of which..."
[38] A="Malaria"
    B  entered values: B=0.2  fmt 0%
    C  =B36*B38   <- as written in C38  fmt #,##0.00
        values: C=5254.02
[39] A="Infections"
    B  entered values: B=0.3  fmt 0%
    C  =B36*B39   <- as written in C39  fmt #,##0.00
        values: C=7881.03
[40] A="Other"
    B  entered values: B=0.5  fmt 0%
    C  =B36*B40   <- as written in C40  fmt #,##0.00
        values: C=13135.05
[42] A="Total consultations, split by condition" | B="Total beneficiaries" | C="% of all consultations"
[43] A="Under-5 Malaria"
    B  =C24+C31   <- as written in B43  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=6327.45
    C  =B43/B55   <- as written in C43  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.09753848831
[44] A="Under-5 Diarrhoea"
    B  =C25+C32   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4218.3
    C  =B44/B55   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.06502565888
[45] A="Under-5 Resp. tract"
    B  =C26+C33   <- as written in B45  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=6327.45
    C  =B45/B55   <- as written in C45  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.09753848831
[46] A="Under-5 Other"
    B  =C27+C34   <- as written in B46  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=4218.3
    C  =B46/B55   <- as written in C46  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.06502565888
[47] A="Over-5 Malaria"
    B  =C38   <- as written in B47  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=5254.02
    C  =B47/B55   <- as written in C47  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.08099142125
[48] A="Over-5 Infections"
    B  =C39   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=7881.03
    C  =B48/B55   <- as written in C48  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1214871319
[49] A="Over-5 Other"
    B  =C40   <- as written in B49  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: B=13135.05
    C  =B49/B55   <- as written in C49  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.2024785531
[50] A="Uncomplicated SAM"
    B  =G6   <- as written in B50  (pattern 1 of 2 in this row)
        values: B=4365.6
    C  =B50/B55   <- as written in C50  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.06729630808
[51] A="Complicated SAM"
    B  =G7   <- as written in B51  (pattern 1 of 2 in this row)
        values: B=1888.7
    C  =B51/B55   <- as written in C51  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.02911456319
[52] A="Antenatal"
    B  =G8+K8   <- as written in B52  (pattern 1 of 2 in this row)
        values: B=7813.65
    C  =B52/B55   <- as written in C52  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.1204484602
[53] A="Deliveries"
    B  =(G9+G10+G11)+(K9+K10+K11)   <- as written in B53  (pattern 1 of 2 in this row)
        values: B=2275.065
    C  =B53/B55   <- as written in C53  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.03507043136
[54] A="Neonatal care"
    B  =G12   <- as written in B54  (pattern 1 of 2 in this row)
        values: B=1166.7
    C  =B54/B55   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=0.0179848366
[55] A="Total"
    B  =SUM(B43:B54)   <- as written in B55  fmt #,##0.00
        values: B=64871.315
[56] D="Total malaria"
    E  =B43+B47   <- as written in E56  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: E=11581.47
    F  =E56/B55   <- as written in F56  (pattern 2 of 2 in this row)
        values: F=0.1785299096
[57] A="Cost per person reached"
[58] A="Grant size"
    B  entered values: B=1900000
[59] A="Implied cost per person reached"
    B  =B58/B15   <- as written in B59  fmt 0.00
        values: B=29.28875421
[60] A="Discount: implementation issues"
    B  entered values: B=-0.25  fmt 0%
[61] A="Adjusted cost per person reached"
    B  =B59*(100%-B60)   <- as written in B61  fmt 0.00
        values: B=36.61094276
[63] A="Outpatient/ inpatient split"
[64] A="Outpatient paeds (inc uncomplicated SAM and neonatal care) as a proportion of all paeds care"
    B  =(B3+B6+B12)/(B3+B5+B6+B7+B12)   <- as written in B64  fmt 0.00%
        values: B=0.8360487733
```
