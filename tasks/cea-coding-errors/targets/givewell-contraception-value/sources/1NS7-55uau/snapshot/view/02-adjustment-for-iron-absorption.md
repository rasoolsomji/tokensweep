# Adjustment for iron absorption

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | B="Meta-analysis weight" | C="Fortification salt" | D="Extra iron in food (mg per 100g wheat flour)" | E="Fortification intake per day (mg)" | F="Fortification frequency (days/week)" | G="Fortification vehicle" | H="Duration of fortification (months)" | I="Total additional iron intake per year (mg)" [note] | J="Total additional iron intake per week (mg)" [note] | K="Absorption discount factor relative to NaFeEDTA" | L="Total additional iron intake per year adjusted for absorption difference with NaFeEDTA (mg)" | M="Total additional iron intake per week adjusted for absorption difference with NaFeEDTA (mg)" | O="Notes on absorption discount estimate" | P="Source links for absorption discount estimate"
[2] A="Barbosa 2012" | C="Microencapsulated iron sulphate" [note] | G="Rolls (made with wheat flour)" [note] | O="According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat. Table 1, Pg 425." | P="Bothwell and MacPhail 2004"
    B  entered values: B=0.035  fmt 0.0%
    D:F,H  entered values: D=20, E=4, F=5, H=6
    I  =E2*F2*52   <- as written in I2  (pattern 1 of 5 in this row)  fmt #,##0
        values: I=1040
    J  =E2*F2   <- as written in J2  (pattern 2 of 5 in this row)
        values: J=20
    K  =1/2.3   <- as written in K2  (pattern 3 of 5 in this row)  fmt 0.00
        values: K=0.4347826087
    L  =I2*K2   <- as written in L2  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=452.173913
    M  =J2*K2   <- as written in M2  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=8.695652174
[3] A="Muthayya 2012" | C="NaFeEDTA" [note] | G="Chapatis (made with fortified wheat flour)" [note] | O:P="N/A"
    B  entered values: B=0.204  fmt 0.0%
    D,F,H,K  entered values: D=6, F=6, H=7, K=1
    E  =D3   <- as written in E3  (pattern 1 of 5 in this row)
        values: E=6
    I  =E3*F3*52   <- as written in I3  (pattern 2 of 5 in this row)  fmt #,##0
        values: I=1872
    J  =E3*F3   <- as written in J3  (pattern 3 of 5 in this row)
        values: J=36
    L  =I3*K3   <- as written in L3  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=1872
    M  =J3*K3   <- as written in M3  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=36
[4] A="Calbada 2009" | C="Hydrogen-reduced iron" [note] | G="Pandesal (made with fortified wheat flour)" [note] | O="I am least certain about the absorption of hydrogen reduced iron of all fortification compounds. There seems to be little evidence, and it seems as though absorption rates may depend on the physical characteristics of the powder. I use the RBV figure from Hurrell 2002: that RBV of hydrogen reduced iron is 18-24% of ferrous sulphate (or approx one fifth), and so assume that the absorption of hydrog…" | P="Hurrell 2002"
    B  entered values: B=0.207  fmt 0.0%
    D:F,H  entered values: D=8, E=6.3, F=7, H=8
    I  =E4*F4*52   <- as written in I4  (pattern 1 of 5 in this row)  fmt #,##0
        values: I=2293.2
    J  =E4*F4   <- as written in J4  (pattern 2 of 5 in this row)
        values: J=44.1
    K  =1/15   <- as written in K4  (pattern 3 of 5 in this row)  fmt 0.00
        values: K=0.06666666667
    L  =I4*K4   <- as written in L4  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=152.88
    M  =J4*K4   <- as written in M4  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=2.94
[5] C="Electrolytic iron" [note] | G="Pandesal (made with fortified wheat flour)" [note] | O="The literature suggests that electrolyte iron is approximately half as well absorbed as ferrous sulphate. I am not sure what class of fortification vehicle "biscuit" comes under but according to Table 1 in Bothwell and MacPhail 2004, NaFeEDTA is on average between 2.1-3.9 times as well absorbed as ferrous sulphate in cereals depending on the fortification vehicle, and I assume that biscuits are a …" | P="Hurrell 2002"
    D:F,H  entered values: D=8, E=6.5, F=7, H=8
    I  =E5*F5*52   <- as written in I5  (pattern 1 of 5 in this row)  fmt #,##0
        values: I=2366
    J  =E5*F5   <- as written in J5  (pattern 2 of 5 in this row)
        values: J=45.5
    K  =K7/2   <- as written in K5  (pattern 3 of 5 in this row)  fmt 0.0
        values: K=0.2173913043
    L  =I5*K5   <- as written in L5  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=514.3478261
    M  =J5*K5   <- as written in M5  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=9.891304348
[6] C="Ferrous fumarate" [note] | G="Pandesal (made with fortified wheat flour)" [note] | O="The literature seems to suggest that absorption of ferrous fumarate occurs at the same rate as ferrous sulphate. According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat." | P="Bothwell and MacPhail 2004"
    D:F,H  entered values: D=4, E=4.1, F=7, H=8
    I  =E6*F6*52   <- as written in I6  (pattern 1 of 5 in this row)  fmt #,##0
        values: I=1492.4
    J  =E6*F6   <- as written in J6  (pattern 2 of 5 in this row)  fmt 0
        values: J=28.7
    K  =1/2.3   <- as written in K6  (pattern 3 of 5 in this row)  fmt 0.00
        values: K=0.4347826087
    L  =I6*K6   <- as written in L6  (pattern 4 of 5 in this row)  fmt #,##0
        values: L=648.8695652
    M  =J6*K6   <- as written in M6  (pattern 5 of 5 in this row)  fmt #,##0
        values: M=12.47826087
[7] A="Dad 2017" | C="Ferrous sulphate" [note] | G="Wheat flour" [note] | O="According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat. Table 1, Pg 425." | P="Bothwell and MacPhail 2004"
    B  entered values: B=0.249  fmt 0.0%
    D,F,H  entered values: D=2, F=7, H=3
    E  ='Additional calcs for iron absor'!B22   <- as written in E7  (pattern 1 of 6 in this row)  fmt 0.0
        values: E=2.86
    I  =E7*F7*52   <- as written in I7  (pattern 2 of 6 in this row)  fmt #,##0
        values: I=1041.04
    J  =E7*F7   <- as written in J7  (pattern 3 of 6 in this row)  fmt 0
        values: J=20.02
    K  =1/2.3   <- as written in K7  (pattern 4 of 6 in this row)  fmt 0.00
        values: K=0.4347826087
    L  =I7*K7   <- as written in L7  (pattern 5 of 6 in this row)  fmt #,##0
        values: L=452.626087
    M  =J7*K7   <- as written in M7  (pattern 6 of 6 in this row)  fmt #,##0
        values: M=8.704347826
[8] A="Nestel 2004" | C="Hydrogen-reduced iron" [note] | G="Wheat flour" [note] | O="I am least certain about the absorption of hydrogen reduced iron of all fortification compounds. There seems to be little evidence, and it seems as though absorption rates may depend on the physical characteristics of the powder. I use the RBV figure from Hurrell 2002: that RBV of hydrogen reduced iron is 18-24% of ferrous sulphate (or approx one fifth), and so assume that the absorption of hydrog…" | P="Hurrell 2002"
    B  entered values: B=0.305  fmt 0.0%
    D,F,H  entered values: D=6.6, F=7, H=24
    E  ='Additional calcs for iron absor'!$B$18   <- as written in E8  (pattern 1 of 6 in this row)  fmt 0.0
        values: E=10.735758
    I  =E8*F8*52   <- as written in I8  (pattern 2 of 6 in this row)  fmt #,##0
        values: I=3907.815912
    J  =E8*F8   <- as written in J8  (pattern 3 of 6 in this row)  fmt 0
        values: J=75.150306
    K  =1/15   <- as written in K8  (pattern 4 of 6 in this row)  fmt 0.00
        values: K=0.06666666667
    L  =I8*K8   <- as written in L8  (pattern 5 of 6 in this row)  fmt #,##0
        values: L=260.5210608
    M  =J8*K8   <- as written in M8  (pattern 6 of 6 in this row)  fmt #,##0
        values: M=5.0100204
[9] C="A131-electrolytic iron" [note] | G="Wheat flour" [note] | O="The literature suggests that electrolyte iron is approximately half as well absorbed as ferrous sulphate. I am not sure what class of fortification vehicle "biscuit" comes under but according to Table 1 in Bothwell and MacPhail 2004, NaFeEDTA is on average between 2.1-3.9 times as well absorbed as ferrous sulphate in cereals depending on the fortification vehicle, and I assume that biscuits are a …" | P="Hurrell 2002"
    D,F,H  entered values: D=6.6, F=7, H=24
    E  ='Additional calcs for iron absor'!$B$18   <- as written in E9  (pattern 1 of 6 in this row)  fmt 0.0
        values: E=10.735758
    I  =E9*F9*52   <- as written in I9  (pattern 2 of 6 in this row)  fmt #,##0
        values: I=3907.815912
    J  =E9*F9   <- as written in J9  (pattern 3 of 6 in this row)  fmt 0
        values: J=75.150306
    K  =K7/2   <- as written in K9  (pattern 4 of 6 in this row)  fmt 0.0
        values: K=0.2173913043
    L  =I9*K9   <- as written in L9  (pattern 5 of 6 in this row)  fmt #,##0
        values: L=849.5251983
    M  =J9*K9   <- as written in M9  (pattern 6 of 6 in this row)  fmt #,##0
        values: M=16.33702304
[11] A="Weighted average"
    I:J,L:M  =I2*$B$2+I3*$B$3+average(I4:I6)*$B$4+I7*$B$7+average(I8:I9)*$B$8   <- as written in I11  fmt 0
        values: I=2293.851213, J=44.11252333, L=770.5107571, M=14.81751456
    K  EMPTY (no value, no formula)
[13] A="Page numbers in cell notes refer to Field et al. 2021 unless otherwise specified."
[17] A="Fortification compound" | B="Extra Fe in food (mg per 100g)" | C="Quantity of atta consumed per day (g)" | D="Iron intake per day (mg)" | E="Fortification frequency" | F="Duration of fortification (months)" | G="Total additional iron intake per year (mg)" [note] | H="Total additional iron intake per week (mg)"
[18] A="NaFeEDTA"
    B,E:F  entered values: B=2.125, E=7, F=12
    C  entered values: C=164.38  fmt 0
    D  =(C18/100)*B18   <- as written in D18  (pattern 1 of 3 in this row)  fmt 0.000
        values: D=3.493075
    G  =D18*E18*52   <- as written in G18  (pattern 2 of 3 in this row)  fmt 0.0
        values: G=1271.4793
    H  =D18*E18   <- as written in H18  (pattern 3 of 3 in this row)  fmt 0.00
        values: H=24.451525
[20] B="Aggregating annually" | C="Aggregating weekly"
[21] A="Proportion of iron intake provided by FH compared to academic studies"
    B:C  =G18/I11   <- as written in B21  fmt 0.00%
        values: B=0.5542989418, C=0.5542989418
[22] A="Proportion of iron intake provided by FH compared to academic studies (adjusted for differences in absorption)"
    B:C  =G18/L11   <- as written in B22  fmt 0.00%
        values: B=1.650177221, C=1.650177221
```
