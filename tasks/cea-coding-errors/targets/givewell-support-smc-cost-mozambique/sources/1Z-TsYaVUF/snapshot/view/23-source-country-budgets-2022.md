# Source Country budgets (2022)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | G="Notes"
    B  entered values: B=2022
[2] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[3] A="Burkina Faso" | G="incl. SPAQ for 2 health districts supported by UNICEF"
    B:C  entered values: B=1470989.25, C=636992.6  fmt #,##0
    D  =(B3*4)+(C3*5)   <- as written in D3  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=9068920
    E  =F3/D3   <- as written in E3  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9698121205
    F  ='Source 2022-25 projections (202'!E3   <- as written in F3  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=8795148.536
[4] A="Chad"
    B:C  entered values: B=1200706.425, C=0  fmt #,##0
    D  =(B4*4)+(C4*5)   <- as written in D4  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=4802825.7
    E  =F4/D4   <- as written in E4  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.110034963
    F  ='Source 2022-25 projections (202'!E4   <- as written in F4  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5331304.446
[5] A="Nigeria" | G="incl. co-funding of 2 SMC Impact LGAs in Bauchi general unit cost increase compared with previous year, driven by high inflation"
    B:C  entered values: B=4691897.323, C=6070236.439  fmt #,##0
    D  =(B5*4)+(C5*5)   <- as written in D5  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=49118771.48
    E  =F5/D5   <- as written in E5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9373214764
    F  ='Source 2022-25 projections (202'!E6   <- as written in F5  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=46040079.41
[6] A="South Sudan" | G="Small-scale pilot & high project start-up costs"
    B:C  entered values: B=0, C=17000  fmt #,##0
    D  =(B6*4)+(C6*5)   <- as written in D6  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=85000
    E  =F6/D6   <- as written in E6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=13.57034664
    F  ='Source 2022-25 projections (202'!E7   <- as written in F6  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1153479.465
[7] A="Togo" | G="Co-funding arrangements with Global Fund and UNICEF in all districts"
    B  =489388.724444866*1.025   <- as written in B7  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=501623.4426
    C  entered values: C=0  fmt #,##0
    D  =(B7*4)+(C7*5)   <- as written in D7  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=2006493.77
    E  =F7/D7   <- as written in E7  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.7015227363
    F  ='Source 2022-25 projections (202'!E8   <- as written in F7  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=1407601
[8] A="Uganda" | G="Relatively small-scale; includes cost of DP"
    B:C  entered values: B=0, C=142293.4283  fmt #,##0
    D  =(B8*4)+(C8*5)   <- as written in D8  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=711467.1417
    E  =F8/D8   <- as written in E8  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=2.226149668
    F  ='Source 2022-25 projections (202'!E9   <- as written in F8  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1583832.341
[9] A="Côte d'Ivoire" | E="n/a" | G="-"
    B:C,F  entered values: B=0, C=0, F=0  fmt #,##0
    D  =(B9*4)+(C9*5)   <- as written in D9  fmt #,##0
        values: D=0
[10] A="New country" | E="n/a" | G="-"
    B:C,F  entered values: B=0, C=0, F=0  fmt #,##0
    D  =(B10*4)+(C10*5)   <- as written in D10  fmt #,##0
        values: D=0
[12] A="Country" | G="Notes"
    B  entered values: B=2023
[13] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[14] A="Burkina Faso" | G="Target population based on 2023 planning data; 2.5% inflation incl. SPAQ for 2 health districts supported by UNICEF"
    B:C  entered values: B=1522827, C=658932.2  fmt #,##0
    D  =(B14*4)+(C14*5)   <- as written in D14  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=9385969
    E  =E3*1.025   <- as written in E14  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9940574235
    F  =D14*E14   <- as written in F14  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=9330192.162
[15] A="Chad" | G="Target population based on 2023 planning data 2.5% cost savings to bring unit cost more in line with other Sahelian countries"
    B:C  entered values: B=1243931.856, C=0  fmt #,##0
    D  =(B15*4)+(C15*5)   <- as written in D15  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=4975727.425
    E  =E4*0.975   <- as written in E15  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.082284089
    F  =D15*E15   <- as written in F15  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5385150.621
[16] A="Nigeria" | G="Target population based on 2023 planning data; no longer includes Borno and 2 SMC Impact LGAs 5% inflation"
    B:C  entered values: B=2652154.779, C=6192547.475  fmt #,##0
    D  =(B16*4)+(C16*5)   <- as written in D16  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=41571356.49
    E  =E5*1.05   <- as written in E16  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9841875502
    F  =D16*E16   <- as written in F16  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=40914011.5
[17] A="South Sudan" | G="Significant reduction of unit cost during phased scale-up"
    B:C  entered values: B=0, C=440000  fmt #,##0
    D  =(B17*4)+(C17*5)   <- as written in D17  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=2200000
    E  entered values: E=3  fmt #,##0.00
    F  =D17*E17   <- as written in F17  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=6600000
[18] A="Togo" | G="2.5% population growth; 2.5% inflation"
    B,E  =B7*1.025   <- as written in B18  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=514164.0286, E=0.7190608047
    C  entered values: C=0  fmt #,##0
    D  =(B18*4)+(C18*5)   <- as written in D18  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=2056656.114
    F  =D18*E18   <- as written in F18  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1478860.801
[19] A="Uganda" | G="25% reduction of unit cost during phased scale-up"
    B:C  entered values: B=0, C=192031.5669  fmt #,##0
    D  =(B19*4)+(C19*5)   <- as written in D19  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=960157.8345
    E  =E8*0.75   <- as written in E19  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.669612251
    F  =D19*E19   <- as written in F19  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1603091.283
[20] A="Côte d'Ivoire" | G="Small scale and some project start-up costs"
    B:C  entered values: B=0, C=500000  fmt #,##0
    D  =(B20*4)+(C20*5)   <- as written in D20  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=2500000
    E  entered values: E=1.5  fmt #,##0.00
    F  =D20*E20   <- as written in F20  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=3750000
[21] A="New country" | E="n/a" | G="-"
    B:C,F  entered values: B=0, C=0, F=0  fmt #,##0
    D  =(B21*4)+(C21*5)   <- as written in D21  fmt #,##0
        values: D=0
[23] A="Country" | G="Notes"
    B  entered values: B=2024
[24] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[25] A="Burkina Faso" | G="3.1% population growth; 2.5% inflation Target population no longer includes 2 health disticts supported by UNICEF"
    B  =1413279*1.031   <- as written in B25  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=1457090.649
    C  =C14*1.031   <- as written in C25  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=679359.0982
    D  =(B25*4)+(C25*5)   <- as written in D25  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=9225158.087
    E  =E14*1.025   <- as written in E25  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: E=1.018908859
    F  =D25*E25   <- as written in F25  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=9399595.302
[26] A="Chad" | G="3.6% population growth 2.5% cost savings to bring unit cost more in line with other Sahelian countries"
    B  =B15*1.036   <- as written in B26  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1288713.403
    C  entered values: C=0  fmt #,##0
    D  =(B26*4)+(C26*5)   <- as written in D26  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=5154853.613
    E  =E15*0.975   <- as written in E26  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.055226986
    F  =D26*E26   <- as written in F26  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=5439540.642
[27] A="Nigeria" | G="3.5% population growth; 5% inflation"
    B:C  =B16*1.035   <- as written in B27  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=2744980.196, C=6409286.636
    D  =(B27*4)+(C27*5)   <- as written in D27  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=43026353.96
    E  =E16*1.05   <- as written in E27  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.033396928
    F  =D27*E27   <- as written in F27  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=44463302
[28] A="South Sudan" | G="Further significant reduction of unit cost during phased scale-up"
    B:C  entered values: B=0, C=1000000  fmt #,##0
    D  =(B28*4)+(C28*5)   <- as written in D28  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=5000000
    E  entered values: E=2  fmt #,##0.00
    F  =D28*E28   <- as written in F28  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=10000000
[29] A="Togo" | G="2.5% population growth; 2.5% inflation 12 districts implementing 5 cycles"
    B  =189131.165345734*1.025*1.025*1.025   <- as written in B29  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=203673.5789
    C  =300257.559099132*1.025*1.025*1.025   <- as written in C29  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=323344.5505
    D  =(B29*4)+(C29*5)   <- as written in D29  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=2431417.068
    E  =E18*1.025   <- as written in E29  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: E=0.7370373248
    F  =D29*E29   <- as written in F29  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=1792045.131
[30] A="Uganda" | G="Further 25% reduction of unit cost during phased scale-up"
    B:C  entered values: B=0, C=750000  fmt #,##0
    D  =(B30*4)+(C30*5)   <- as written in D30  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=3750000
    E  =E19*0.75   <- as written in E30  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.252209188
    F  =D30*E30   <- as written in F30  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=4695784.456
[31] A="Côte d'Ivoire" | G="25% reduction of unit cost during phased scale-up"
    B:C  entered values: B=0, C=1000000  fmt #,##0
    D  =(B31*4)+(C31*5)   <- as written in D31  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=5000000
    E  =E20*0.75   <- as written in E31  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.125
    F  =D31*E31   <- as written in F31  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=5625000
[32] A="New country" | G="Small scale and some project start-up costs"
    B:C  entered values: B=0, C=250000  fmt #,##0
    D  =(B32*4)+(C32*5)   <- as written in D32  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=1250000
    E  entered values: E=2  fmt #,##0.00
    F  =D32*E32   <- as written in F32  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=2500000
[34] A="Country" | G="Notes"
    B  entered values: B=2025
[35] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[36] A="Burkina Faso" | G="3.1% population growth; 2.5% inflation"
    B:C  =B25*1.031   <- as written in B36  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1502260.459, C=700419.2302
    D  =(B36*4)+(C36*5)   <- as written in D36  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=9511137.988
    E  =E25*1.025   <- as written in E36  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.044381581
    F  =D36*E36   <- as written in F36  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=9933257.325
[37] A="Chad" | G="3.6% population growth; 2.5% inflation"
    B  =B26*1.036   <- as written in B37  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1335107.086
    C  entered values: C=0  fmt #,##0
    D  =(B37*4)+(C37*5)   <- as written in D37  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=5340428.343
    E  =E26*1.025   <- as written in E37  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.081607661
    F  =D37*E37   <- as written in F37  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=5776248.208
[38] A="Nigeria" | G="3.5% population growth; 5% inflation Target population includes 2 LGAs in Bauchi previously covered by SMC Impact project"
    B  =B27*1.035   <- as written in B38  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=2841054.503
    C  =(C27*1.035)+(290709*1.034*1.034)   <- as written in C38  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=6944424.94
    D  =(B38*4)+(C38*5)   <- as written in D38  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=46086342.71
    E  =E27*1.05   <- as written in E38  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: E=1.085066774
    F  =D38*E38   <- as written in F38  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=50006759.22
[39] A="South Sudan" | G="Further 25% reduction of unit cost during final phase of scale-up"
    B:C  entered values: B=0, C=1500000  fmt #,##0
    D  =(B39*4)+(C39*5)   <- as written in D39  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=7500000
    E  =E28*0.75   <- as written in E39  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.5
    F  =D39*E39   <- as written in F39  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=11250000
[40] A="Togo" | G="2.5% population growth; 2.5% inflation"
    B:C,E  =B29*1.025   <- as written in B40  (pattern 1 of 3 in this row)  fmt #,##0
        values: B=208765.4183, C=331428.1642, E=0.7554632579
    D  =(B40*4)+(C40*5)   <- as written in D40  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=2492202.495
    F  =D40*E40   <- as written in F40  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1882767.416
[41] A="Uganda" | G="Further 5% reduction of unit cost during final phase of scale-up"
    B  entered values: B=0  fmt #,##0
    C  =C30*1.035   <- as written in C41  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=776250
    D  =(B41*4)+(C41*5)   <- as written in D41  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=3881250
    E  =E30*0.95   <- as written in E41  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.189598729
    F  =D41*E41   <- as written in F41  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=4617130.067
[42] A="Côte d'Ivoire" | G="2.5% inflation"
    B:C  entered values: B=0, C=1500000  fmt #,##0
    D  =(B42*4)+(C42*5)   <- as written in D42  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=7500000
    E  =E31*1.025   <- as written in E42  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.153125
    F  =D42*E42   <- as written in F42  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=8648437.5
[43] A="New country" | G="25% reduction of unit cost during phased scale-up"
    B:C  entered values: B=1000000, C=0  fmt #,##0
    D  =(B43*4)+(C43*5)   <- as written in D43  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=4000000
    E  =E32*0.75   <- as written in E43  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.5
    F  =D43*E43   <- as written in F43  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=6000000
```
