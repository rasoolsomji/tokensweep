# Moral weights

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Active" | C="Staff aggregate" | D="Amar" | E="Andrew" | F="Caitlin" | G="Dan" | H="Elie" | I="Holden" | J="Isabel" | K="James" | L="Josh" | M="Natalie" | N="Nicole" | O="Olivia" | P="Stephan" | Q="Anyone" | R="Conventional" | S="Notes"
    A  =importrange(Notes!A9,"'Moral weights'!A1:S13")   <- Google-only formula recovered from the export wrapper, as in A1; the stored result is all the export keeps
        values: A=Moral Weights
[2] A="Consumption Increases"
[3] A="Value assigned to doubling consumption for one person for one year" [note]
    B:D,F,J,M,O  entered values: B=1, C=1, D=1, F=1, J=1, M=1, O=1  fmt 0.0
    E,G,I,K:L,N,P,R  entered values: E=0.2666666667, G=0.5, I=0.3333333333, K=0.58, L=0.25, N=0.56, P=1, R=0.4  fmt 0.00
    H  entered values: H=0.015333333  fmt 0.000
    Q  EMPTY (no value, no formula)
[5] A="AMF"
[6] A="Value assigned to averting the death of an individual under 5 — AMF" [note] | S="Chart from Carneiro et al. 2010 showing malaria deaths by age"
    B:G,I:P,R  entered values: B=47.22104173, C=47.22104173, D=43, E=8, F=80, G=20, I=14.72, J=50, K=42.7, L=10, M=50, N=40, O=68.25, P=20, R=36.53  fmt 0
    H  entered values: H=1  fmt 0.0
    Q  EMPTY (no value, no formula)
[7] A="Value assigned to averting the death of an individual 5 or older" | S="Malaria deaths by age based on 2015 Global Burden of Disease estimates"
    B:G,I:P,R  entered values: B=85.33605342, C=85.33605342, D=30, E=32, F=80, G=37, I=46, J=80, K=46, L=20, M=100, N=40, O=159.65, P=40, R=29.77  fmt 0
    H  entered values: H=1.920163205  fmt 0.0
    Q  EMPTY (no value, no formula)
[9] A="Malaria Consortium"
[10] A="Value assigned to averting the death of a 3- to 59-month old child— SMC" [note] | S="Chart from Carneiro et al. 2010 showing malaria deaths by age"
    B:G,I:P,R  entered values: B=48, C=48, D=43, E=9, F=80, G=20, I=15.01052632, J=50, K=42.7, L=11, M=50, N=40, O=68.25, P=21, R=36.53  fmt 0
    H  entered values: H=1.198389096  fmt 0.0
    Q  EMPTY (no value, no formula)
[12] A="Helen Keller International (HKI)"
[13] A="Value assigned to averting the death of a 6- to 59-month old child — HKI"
    B:G,I:P,R  entered values: B=48.66666667, C=48.66666667, D=43, E=9, F=80, G=20, I=15.33333333, J=50, K=42.7, L=11, M=50, N=40, O=68.25, P=23, R=36.53  fmt 0
    H  entered values: H=1.313772552  fmt 0.0
    Q  EMPTY (no value, no formula)
[17] A="YLDs"
[18] A="Value assigned to 1 YLD averted" [note]
    B:R  =IF(B7>0,B7/30,"")   <- as written in B18  fmt 0.0
        values: B=2.844535114, C=2.844535114, D=1, E=1.066666667, F=2.666666667, G=1.233333333, H=0.06400544017, I=1.533333333, J=2.666666667, K=1.533333333, L=0.6666666667, M=3.333333333, N=1.333333333, O=5.321666667, P=1.333333333, Q=, R=0.9923333333
[21] A="Derived value assignments"
[22] A="Value assigned to increasing ln(consumption) by one unit for one person for one year" [note]
    B:R  =B3/LN(2)   <- as written in B22  fmt 0.0
        values: B=1.442695041, C=1.442695041, D=1.442695041, E=0.3847186776, F=1.442695041, G=0.7213475204, H=0.02212132348, I=0.480898347, J=1.442695041, K=0.8367631237, L=0.3606737602, M=1.442695041, N=0.8079092229, O=1.442695041, P=1.442695041, Q=0, R=0.5770780164
```
