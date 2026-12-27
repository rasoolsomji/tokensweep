# Iron fortification trials

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Study" | B="Meta-analysis weight (Field et al. 2021 analysis 1.1)" | C="GiveWell's meta-analysis" [note] | D="Fortification salt" | E="Extra iron in food (mg per 100g wheat flour)" | F="Fortification intake per day (mg)" | G="Fortification frequency (days/week)" | H="Fortification vehicle" | I="Duration of fortification (months)" | J="Total additional iron intake per year (mg)" [note] | K="Total additional iron intake per week (mg)" [note] | L="Absorption discount factor relative to NaFeEDTA" | M="Total additional iron intake per year adjusted for absorption difference with NaFeEDTA (mg)" | N="Total additional iron intake per week adjusted for absorption difference with NaFeEDTA (mg)" | P="Notes on absorption discount estimate" | Q="Source links for absorption discount estimate"
[2] A="Barbosa 2012" | D="Microencapsulated iron sulphate" [note] | H="Rolls (made with wheat flour)" [note] | P="According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat. Table 1, Pg 425." | Q="Bothwell and MacPhail 2004"
    B  entered values: B=0.035  fmt 0.0%
    C  =1.857253/100   <- as written in C2  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.01857253
    E:G,I  entered values: E=20, F=4, G=5, I=6
    J  =F2*G2*52   <- as written in J2  (pattern 2 of 6 in this row)  fmt #,##0
        values: J=1040
    K  =F2*G2   <- as written in K2  (pattern 3 of 6 in this row)
        values: K=20
    L  =1/2.3   <- as written in L2  (pattern 4 of 6 in this row)  fmt 0.00
        values: L=0.4347826087
    M  =J2*L2   <- as written in M2  (pattern 5 of 6 in this row)  fmt #,##0
        values: M=452.173913
    N  =K2*L2   <- as written in N2  (pattern 6 of 6 in this row)  fmt #,##0
        values: N=8.695652174
[3] A="Muthayya 2012" | D="NaFeEDTA" [note] | H="Chapatis (made with fortified wheat flour)" [note] | P:Q="N/A"
    B  entered values: B=0.204  fmt 0.0%
    C  =13.22499/100   <- as written in C3  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.1322499
    E,G,I,L  entered values: E=6, G=6, I=7, L=1
    F  =E3   <- as written in F3  (pattern 2 of 6 in this row)
        values: F=6
    J  =F3*G3*52   <- as written in J3  (pattern 3 of 6 in this row)  fmt #,##0
        values: J=1872
    K  =F3*G3   <- as written in K3  (pattern 4 of 6 in this row)
        values: K=36
    M  =J3*L3   <- as written in M3  (pattern 5 of 6 in this row)  fmt #,##0
        values: M=1872
    N  =K3*L3   <- as written in N3  (pattern 6 of 6 in this row)  fmt #,##0
        values: N=36
[4] A="Calbada 2009" | D="Hydrogen-reduced iron" [note] | H="Pandesal (made with fortified wheat flour)" [note] | P="We are least certain about the absorption of hydrogen reduced iron of all fortification compounds. There seems to be little evidence, and it seems as though absorption rates may depend on the physical characteristics of the powder. We use the RBV figure from Hurrell 2002: that RBV of hydrogen reduced iron is 18-24% of ferrous sulphate (or approx one fifth), and so assume that the absorption of hyd…" | Q="Hurrell 2002"
    B  entered values: B=0.207  fmt 0.0%
    C  =13.61858/100   <- as written in C4  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.1361858
    E:G,I  entered values: E=8, F=6.3, G=7, I=8
    J  =F4*G4*52   <- as written in J4  (pattern 2 of 6 in this row)  fmt #,##0
        values: J=2293.2
    K  =F4*G4   <- as written in K4  (pattern 3 of 6 in this row)
        values: K=44.1
    L  =1/15   <- as written in L4  (pattern 4 of 6 in this row)  fmt 0.00
        values: L=0.06666666667
    M  =J4*L4   <- as written in M4  (pattern 5 of 6 in this row)  fmt #,##0
        values: M=152.88
    N  =K4*L4   <- as written in N4  (pattern 6 of 6 in this row)  fmt #,##0
        values: N=2.94
[5] D="Electrolytic iron" [note] | H="Pandesal (made with fortified wheat flour)" [note] | P="The literature suggests that electrolyte iron is approximately half as well absorbed as ferrous sulphate. I am not sure what class of fortification vehicle "biscuit" comes under but according to Table 1 in Bothwell and MacPhail 2004, NaFeEDTA is on average between 2.1-3.9 times as well absorbed as ferrous sulphate in cereals depending on the fortification vehicle, and I assume that biscuits are a …" | Q="Hurrell 2002"
    E:G,I  entered values: E=8, F=6.5, G=7, I=8
    J  =F5*G5*52   <- as written in J5  (pattern 1 of 5 in this row)  fmt #,##0
        values: J=2366
    K  =F5*G5   <- as written in K5  (pattern 2 of 5 in this row)
        values: K=45.5
    L  =L7/2   <- as written in L5  (pattern 3 of 5 in this row)  fmt 0.0
        values: L=0.2173913043
    M  =J5*L5   <- as written in M5  (pattern 4 of 5 in this row)  fmt #,##0
        values: M=514.3478261
    N  =K5*L5   <- as written in N5  (pattern 5 of 5 in this row)  fmt #,##0
        values: N=9.891304348
[6] D="Ferrous fumarate" [note] | H="Pandesal (made with fortified wheat flour)" [note] | P="The literature seems to suggest that absorption of ferrous fumarate occurs at the same rate as ferrous sulphate. According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat." | Q="Bothwell and MacPhail 2004"
    E:G,I  entered values: E=4, F=4.1, G=7, I=8
    J  =F6*G6*52   <- as written in J6  (pattern 1 of 5 in this row)  fmt #,##0
        values: J=1492.4
    K  =F6*G6   <- as written in K6  (pattern 2 of 5 in this row)  fmt 0
        values: K=28.7
    L  =1/2.3   <- as written in L6  (pattern 3 of 5 in this row)  fmt 0.00
        values: L=0.4347826087
    M  =J6*L6   <- as written in M6  (pattern 4 of 5 in this row)  fmt #,##0
        values: M=648.8695652
    N  =K6*L6   <- as written in N6  (pattern 5 of 5 in this row)  fmt #,##0
        values: N=12.47826087
[7] A="Dad 2017" | D="Ferrous sulphate" [note] | H="Wheat flour" [note] | P="According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat. Table 1, Pg 425." | Q="Bothwell and MacPhail 2004"
    B  entered values: B=0.249  fmt 0.0%
    C  =17.07081/100   <- as written in C7  (pattern 1 of 7 in this row)  fmt 0%
        values: C=0.1707081
    E,G,I  entered values: E=2, G=7, I=3
    F  ='Additional calcs for iron absor'!B22   <- as written in F7  (pattern 2 of 7 in this row)  fmt 0.0
        values: F=2.86
    J  =F7*G7*52   <- as written in J7  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=1041.04
    K  =F7*G7   <- as written in K7  (pattern 4 of 7 in this row)  fmt 0
        values: K=20.02
    L  =1/2.3   <- as written in L7  (pattern 5 of 7 in this row)  fmt 0.00
        values: L=0.4347826087
    M  =J7*L7   <- as written in M7  (pattern 6 of 7 in this row)  fmt #,##0
        values: M=452.626087
    N  =K7*L7   <- as written in N7  (pattern 7 of 7 in this row)  fmt #,##0
        values: N=8.704347826
[8] A="Nestel 2004" | D="Hydrogen-reduced iron" [note] | H="Wheat flour" [note] | P="We are least certain about the absorption of hydrogen reduced iron of all fortification compounds. There seems to be little evidence, and it seems as though absorption rates may depend on the physical characteristics of the powder. We use the RBV figure from Hurrell 2002: that RBV of hydrogen reduced iron is 18-24% of ferrous sulphate (or approx one fifth), and so assume that the absorption of hyd…" | Q="Hurrell 2002"
    B  entered values: B=0.305  fmt 0.0%
    C  =23.42726/100   <- as written in C8  (pattern 1 of 7 in this row)  fmt 0%
        values: C=0.2342726
    E,G,I  entered values: E=6.6, G=7, I=24
    F  ='Additional calcs for iron absor'!$B$18   <- as written in F8  (pattern 2 of 7 in this row)  fmt 0.0
        values: F=10.735758
    J  =F8*G8*52   <- as written in J8  (pattern 3 of 7 in this row)  fmt #,##0
        values: J=3907.815912
    K  =F8*G8   <- as written in K8  (pattern 4 of 7 in this row)  fmt 0
        values: K=75.150306
    L  =1/15   <- as written in L8  (pattern 5 of 7 in this row)  fmt 0.00
        values: L=0.06666666667
    M  =J8*L8   <- as written in M8  (pattern 6 of 7 in this row)  fmt #,##0
        values: M=260.5210608
    N  =K8*L8   <- as written in N8  (pattern 7 of 7 in this row)  fmt #,##0
        values: N=5.0100204
[9] D="A131-electrolytic iron" [note] | H="Wheat flour" [note] | P="According to Bothwell and MacPhail 2004, NaFeEDTA is absorbed 2.3 times as well as ferrous sulphate in wheat. Table 1, Pg 425." | Q="Hurrell 2002"
    E,G,I  entered values: E=6.6, G=7, I=24
    F  ='Additional calcs for iron absor'!$B$18   <- as written in F9  (pattern 1 of 6 in this row)  fmt 0.0
        values: F=10.735758
    J  =F9*G9*52   <- as written in J9  (pattern 2 of 6 in this row)  fmt #,##0
        values: J=3907.815912
    K  =F9*G9   <- as written in K9  (pattern 3 of 6 in this row)  fmt 0
        values: K=75.150306
    L  =1/4.6   <- as written in L9  (pattern 4 of 6 in this row)  fmt 0.0
        values: L=0.2173913043
    M  =J9*L9   <- as written in M9  (pattern 5 of 6 in this row)  fmt #,##0
        values: M=849.5251983
    N  =K9*L9   <- as written in N9  (pattern 6 of 6 in this row)  fmt #,##0
        values: N=16.33702304
[11] A="Weighted average"
    J:K,M:N  =J2*$B$2+J3*$B$3+average(J4:J6)*$B$4+J7*$B$7+average(J8:J9)*$B$8   <- as written in J11  fmt 0
        values: J=2293.851213, K=44.11252333, M=770.5107571, N=14.81751456
    L  EMPTY (no value, no formula)
[13] A="Page numbers in cell notes refer to Field et al. 2021 unless otherwise specified."
    L  =L6*0.7   <- as written in L13  fmt 0.00
        values: L=0.3043478261
    M  entered values: M=0.3043478261  fmt 0.00
[15] A="Additional trials included in GiveWell's meta-analysis"
[16] A="Rahman et al. 2015" | B="N/A" | D="Hydrogen-reduced elemental iron" [note] | H="Wheat flour" [note] | P="We are least certain about the absorption of hydrogen reduced iron of all fortification compounds. There seems to be little evidence, and it seems as though absorption rates may depend on the physical characteristics of the powder. We use the RBV figure from Hurrell 2002: that RBV of hydrogen reduced iron is 18-24% of ferrous sulphate (or approx one fifth), and so assume that the absorption of hyd…" | Q="Hurrell 2002"
    C  =11.67977/100   <- as written in C16  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.1167977
    E:G,I  entered values: E=6.6, F=6.6, G=7, I=6
    J  =F16*G16*52   <- as written in J16  (pattern 2 of 6 in this row)  fmt #,##0
        values: J=2402.4
    K  =F16*G16   <- as written in K16  (pattern 3 of 6 in this row)  fmt 0
        values: K=46.2
    L  =1/15   <- as written in L16  (pattern 4 of 6 in this row)  fmt 0.00
        values: L=0.06666666667
    M  =J16*L16   <- as written in M16  (pattern 5 of 6 in this row)  fmt #,##0
        values: M=160.16
    N  =K16*L16   <- as written in N16  (pattern 6 of 6 in this row)  fmt #,##0
        values: N=3.08
[17] A="Tetanye et al. 2020" | B="N/A" | D="Ferrous fumarate" [note] | H="Wheat-based infant cereal" [note]
    C  =19.12134/100   <- as written in C17  (pattern 1 of 8 in this row)  fmt 0%
        values: C=0.1912134
    E  =3.75*2   <- as written in E17  (pattern 2 of 8 in this row)
        values: E=7.5
    F  =E17   <- as written in F17  (pattern 3 of 8 in this row)
        values: F=7.5
    G,I  entered values: G=7, I=6
    J  =F17*G17*52   <- as written in J17  (pattern 4 of 8 in this row)  fmt #,##0
        values: J=2730
    K  =F17*G17   <- as written in K17  (pattern 5 of 8 in this row)  fmt 0
        values: K=52.5
    L  =1/2.3   <- as written in L17  (pattern 6 of 8 in this row)  fmt 0.00
        values: L=0.4347826087
    M  =J17*L17   <- as written in M17  (pattern 7 of 8 in this row)  fmt #,##0
        values: M=1186.956522
    N  =K17*L17   <- as written in N17  (pattern 8 of 8 in this row)  fmt #,##0
        values: N=22.82608696
[19] A="Weighted average"
    I:K,M:N  =AVERAGE.WEIGHTED({I2:I3;average(I4:I6);I7;average(I8:I9);I16:I17},{$C$2;$C$3;$C$4;$C$7;$C$8;$C$16:$C$17})   <- Google-only formula recovered from the export wrapper, as in I19; the stored result is all the export keeps  fmt 0
        values: I=10.10940388, J=2441.956224, K=46.96069662, M=768.6763581, N=14.78223766
    L  EMPTY (no value, no formula)
[25] A="Fortification compound and concentration for modeled wheat flour fortification program (based on Fortify Health)"
[26] A="Fortification compound" | B="Extra Fe in food (mg per 100g)" | D="Quantity of atta consumed per day (g)" | E="Iron intake per day (mg)" | F="Fortification frequency" | G="Duration of fortification (months)" | H="Total additional iron intake per year (mg)" [note] | I="Total additional iron intake per week (mg)"
[27] A="NaFeEDTA"
    B,F:G  entered values: B=1.8, F=7, G=12
    D  entered values: D=164.38  fmt 0
    E  =(D27/100)*B27   <- as written in E27  (pattern 1 of 3 in this row)  fmt 0.000
        values: E=2.95884
    H  =E27*F27*52   <- as written in H27  (pattern 2 of 3 in this row)  fmt 0.0
        values: H=1077.01776
    I  =E27*F27   <- as written in I27  (pattern 3 of 3 in this row)  fmt 0.00
        values: I=20.71188
    C  EMPTY (no value, no formula)
[29] B="Aggregating annually" | D="Aggregating weekly"
[30] A="Proportion of iron intake provided by FH compared to academic studies"
    B  =H27/J11   <- as written in B30  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=0.4695238095
    D  =I27/K11   <- as written in D30  (pattern 2 of 2 in this row)  fmt 0.00%
        values: D=0.4695238095
[31] A="Proportion of iron intake provided by FH compared to academic studies (adjusted for differences in absorption)"
    B  =H27/M11   <- as written in B31  (pattern 1 of 2 in this row)  fmt 0.00%
        values: B=1.397797176
    D  =I27/N11   <- as written in D31  (pattern 2 of 2 in this row)  fmt 0.0000%
        values: D=1.397797176
[34] A="Fortification compound and concentration for Niemesh 2015 study setting"
[36] A="Fortification compound" | B="Absorption discount factor relative to NaFeEDTA" | C="Additional iron consumed per day (mg)" | D="Total additional iron intake per day adjusted for absorption difference with NaFeEDTA (mg)" | E="Total additional iron intake per week adjusted for absorption difference with NaFeEDTA (mg)"
[37] A="Hydrogen-reduced elemental iron"
    B  =L8   <- as written in B37  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=0.06666666667
    C  entered values: C=2.5
    D  =C37*B37   <- as written in D37  (pattern 2 of 2 in this row)  fmt 0.00
        values: D=0.1666666667
```
