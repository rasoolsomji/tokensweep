# Source Country budgets (2023)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source: Malaria Consortium, Room for more funding analysis, 2023"
[2] A="Country" | G="Notes"
    B  entered values: B=2023
[3] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[4] A="Burkina Faso" | G="excl. $175,000 relating to 2022"
    B:C  entered values: B=1522827, C=658932.2  fmt #,##0
    D  =(B4*4)+(C4*5)   <- as written in D4  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=9385969
    E  =F4/D4   <- as written in E4  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9052363939
    F  ='Source 2023-26 projections (202'!E4-175000   <- as written in F4  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=8496520.731
[5] A="Chad" | G="excl. $55,000 relating to 2022"
    B:C  entered values: B=1243931.856, C=0  fmt #,##0
    D  =(B5*4)+(C5*5)   <- as written in D5  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=4975727.425
    E  =F5/D5   <- as written in E5  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9249520708
    F  ='Source 2023-26 projections (202'!E5-55000   <- as written in F5  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=4602309.386
[6] A="Nigeria (excl. SMC Impact)" | G="excl. $40,000 contribution to SMC Impact"
    B:C  entered values: B=4781772.403, C=6115208.223  fmt #,##0
    D  =(B6*4)+(C6*5)   <- as written in D6  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=49703130.73
    E  =F6/D6   <- as written in E6  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.7065953288
    F  ='Source 2023-26 projections (202'!E7-40000   <- as written in F6  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=35120000
[7] A="Nigeria (SMC Impact)" | G="SMC Impact contribution only"
    B:C,F  entered values: B=0, C=300475.9435, F=40000  fmt #,##0
    D  =(B7*4)+(C7*5)   <- as written in D7  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=1502379.717
    E  =F7/D7   <- as written in E7  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: E=0.02662442759
[8] A="South Sudan" | G="excl. $210,000 relating to 2022"
    B:C  entered values: B=0, C=63987.7572  fmt #,##0
    D  =(B8*4)+(C8*5)   <- as written in D8  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=319938.786
    E  =F8/D8   <- as written in E8  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=2.995097536
    F  ='Source 2023-26 projections (202'!E8-210000   <- as written in F8  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=958247.8695
[9] A="Togo" | G="-"
    B:C  entered values: B=515906.075, C=0  fmt #,##0
    D  =(B9*4)+(C9*5)   <- as written in D9  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=2063624.3
    E  =F9/D9   <- as written in E9  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.6562718514
    F  ='Source 2023-26 projections (202'!E9   <- as written in F9  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1354298.54
[10] A="Uganda" | G="-"
    B:C  entered values: B=0, C=153995  fmt #,##0
    D  =(B10*4)+(C10*5)   <- as written in D10  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=769975
    E  =F10/D10   <- as written in E10  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=2.342175405
    F  ='Source 2023-26 projections (202'!E10   <- as written in F10  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=1803416.507
[12] A="Country" | G="Notes"
    B  entered values: B=2024
[13] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[14] A="Burkina Faso" | G="2.7% population growth; 5% inflation"
    B:C  =B4*1.027   <- as written in B14  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1563943.329, C=676723.3694
    D  =(B14*4)+(C14*5)   <- as written in D14  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=9639390.163
    E  =E4*1.05   <- as written in E14  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.9504982136
    F  =D14*E14   <- as written in F14  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=9162223.13
[15] A="Nigeria (excl. SMC Impact)" | G="3.2% population growth; 7% inflation"
    B  =(B6-2041866.7357)*1.032   <- as written in B15  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=2827582.648
    C  =C6*1.032   <- as written in C15  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=6310894.886
    D  =(B15*4)+(C15*5)   <- as written in D15  (pattern 3 of 4 in this row)  fmt #,##0
        values: D=42864805.02
    E  entered values: E=0.8  fmt #,##0.00
    F  =D15*E15   <- as written in F15  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=34291844.02
[16] A="Nigeria (SMC Impact)" | G="3.2% population growth; 7% inflation"
    B  entered values: B=0  fmt #,##0
    C  =C7*1.032   <- as written in C16  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=310091.1737
    D  =(B16*4)+(C16*5)   <- as written in D16  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=1550455.868
    E  =E7*1.07   <- as written in E16  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.02848813752
    F  =D16*E16   <- as written in F16  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=44169.6
[17] A="South Sudan" | G="3% population growth; cost savings will be found to keep unit cost stable despite inflation"
    B  entered values: B=0  fmt #,##0
    C  =C8*1.03   <- as written in C17  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=65907.38992
    D  =(B17*4)+(C17*5)   <- as written in D17  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=329536.9496
    E  =E8   <- as written in E17  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=2.995097536
    F  =D17*E17   <- as written in F17  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=986995.3056
[18] A="Togo" | G="2.5% population growth; 2% inflation"
    B  =B9*1.025   <- as written in B18  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=528803.7269
    C  entered values: C=0  fmt #,##0
    D  =(B18*4)+(C18*5)   <- as written in D18  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=2115214.908
    E  =E9*1.02   <- as written in E18  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.6693972885
    F  =D18*E18   <- as written in F18  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=1415919.124
[19] A="Uganda" | G="25% reduction in unit cost as programme matures"
    B  entered values: B=0  fmt #,##0
    C  =(C10+103176)*1.032   <- as written in C19  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=265400.472
    D  =(B19*4)+(C19*5)   <- as written in D19  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=1327002.36
    E  =E10*0.75   <- as written in E19  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.756631554
    F  =D19*E19   <- as written in F19  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=2331054.217
[20] A="New country 1" | G="Same unit cost as Burkina Faso"
    B:C  entered values: B=500000, C=500000  fmt #,##0
    D  =(B20*4)+(C20*5)   <- as written in D20  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=4500000
    E  =E14   <- as written in E20  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=0.9504982136
    F  =D20*E20   <- as written in F20  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=4277241.961
[22] A="Country" | G="Notes"
    B  entered values: B=2025
[23] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[24] A="Burkina Faso" | G="2.7% population growth; 5% inflation"
    B  =1413279*1.027   <- as written in B24  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=1451437.533
    C  =C14*1.027   <- as written in C24  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=694994.9004
    D  =(B24*4)+(C24*5)   <- as written in D24  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=9280724.634
    E  =E14*1.05   <- as written in E24  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: E=0.9980231243
    F  =D24*E24   <- as written in F24  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=9262377.795
[25] A="Nigeria" | G="3.2% population growth; 7% inflation"
    B  =B15*1.032   <- as written in B25  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=2918065.293
    C  =(C15+C16)*1.032   <- as written in C25  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=6832857.614
    D  =(B25*4)+(C25*5)   <- as written in D25  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=45836549.24
    E  =E15*1.07   <- as written in E25  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: E=0.856
    F  =D25*E25   <- as written in F25  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=39236086.15
[26] A="South Sudan" | G="40% reduction in unit cost due to economies of scale"
    B:C  entered values: B=0, C=500000  fmt #,##0
    D  =(B26*4)+(C26*5)   <- as written in D26  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=2500000
    E  =E17*0.6   <- as written in E26  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.797058521
    F  =D26*E26   <- as written in F26  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=4492646.304
[27] A="Togo" | G="2.5% population growth; 2% inflation"
    B  =B18*1.025*0.4   <- as written in B27  (pattern 1 of 5 in this row)  fmt #,##0
        values: B=216809.528
    C  =B18*1.025*0.6   <- as written in C27  (pattern 2 of 5 in this row)  fmt #,##0
        values: C=325214.292
    D  =(B27*4)+(C27*5)   <- as written in D27  (pattern 3 of 5 in this row)  fmt #,##0
        values: D=2493309.572
    E  =E18*1.02   <- as written in E27  (pattern 4 of 5 in this row)  fmt #,##0.00
        values: E=0.6827852342
    F  =D27*E27   <- as written in F27  (pattern 5 of 5 in this row)  fmt #,##0
        values: F=1702394.96
[28] A="Uganda" | G="3.2% population growth; further 25% reduction in unit cost"
    B:C  entered values: B=0, C=750000  fmt #,##0
    D  =(B28*4)+(C28*5)   <- as written in D28  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=3750000
    E  =E19*0.75   <- as written in E28  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.317473665
    F  =D28*E28   <- as written in F28  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=4940526.245
[29] A="New country 1" | G="3% population growth; 2% inflation"
    B:C  =B20*1.03   <- as written in B29  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=515000, C=515000
    D  =(B29*4)+(C29*5)   <- as written in D29  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=4635000
    E  =E20*1.02   <- as written in E29  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.9695081779
    F  =D29*E29   <- as written in F29  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=4493670.405
[30] A="New country 2" | G="Relatively high unit cost due to small scale and project start up costs"
    B:C  entered values: B=50000, C=50000  fmt #,##0
    D  =(B30*4)+(C30*5)   <- as written in D30  (pattern 1 of 2 in this row)  fmt #,##0
        values: D=450000
    E  entered values: E=2  fmt #,##0.00
    F  =D30*E30   <- as written in F30  (pattern 2 of 2 in this row)  fmt #,##0
        values: F=900000
[32] A="Country" | G="Notes"
    B  entered values: B=2026
[33] B="Target population 4 cycles" | C="Target population 5 cycles" | D="Number of treatments" | E="Cost per child and cycle" | F="Total budget"
[34] A="Burkina Faso" | G="2.7% population growth; 5% inflation"
    B:C  =B24*1.027   <- as written in B34  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=1490626.346, C=713759.7627
    D  =(B34*4)+(C34*5)   <- as written in D34  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=9531304.199
    E  =E24*1.05   <- as written in E34  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.047924281
    F  =D34*E34   <- as written in F34  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=9988085.095
[35] A="Nigeria" | G="3.2% population growth; 7% inflation"
    B:C  =B25*1.032   <- as written in B35  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=3011443.383, C=7051509.058
    D  =(B35*4)+(C35*5)   <- as written in D35  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=47303318.82
    E  =E25*1.07   <- as written in E35  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.91592
    F  =D35*E35   <- as written in F35  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=43326055.77
[36] A="South Sudan" | G="3% population growth; further 25% reduction of unit cost"
    B:C  entered values: B=0, C=1000000  fmt #,##0
    D  =(B36*4)+(C36*5)   <- as written in D36  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=5000000
    E  =E26*0.75   <- as written in E36  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.347793891
    F  =D36*E36   <- as written in F36  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=6738969.455
[37] A="Togo" | G="2.5% population growth; 2.5% inflation"
    B:C  =B27*1.025   <- as written in B37  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=222229.7662, C=333344.6493
    D  =(B37*4)+(C37*5)   <- as written in D37  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=2555642.312
    E  =E27*1.02   <- as written in E37  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.6964409389
    F  =D37*E37   <- as written in F37  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=1779853.931
[38] A="Uganda" | G="3.2% population growth; 5% inflation"
    B  entered values: B=0  fmt #,##0
    C  =C28*1.035   <- as written in C38  (pattern 1 of 4 in this row)  fmt #,##0
        values: C=776250
    D  =(B38*4)+(C38*5)   <- as written in D38  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=3881250
    E  =E28*1.05   <- as written in E38  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=1.383347349
    F  =D38*E38   <- as written in F38  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=5369116.896
[39] A="New country 1" | G="3% population growth; 2% inflation"
    B:C  =B29*1.03   <- as written in B39  (pattern 1 of 4 in this row)  fmt #,##0
        values: B=530450, C=530450
    D  =(B39*4)+(C39*5)   <- as written in D39  (pattern 2 of 4 in this row)  fmt #,##0
        values: D=4774050
    E  =E29*1.02   <- as written in E39  (pattern 3 of 4 in this row)  fmt #,##0.00
        values: E=0.9888983414
    F  =D39*E39   <- as written in F39  (pattern 4 of 4 in this row)  fmt #,##0
        values: F=4721050.127
[40] A="New country 2" | G="40% reduction in unit cost due to economies of scale"
    B:C  entered values: B=250000, C=250000  fmt #,##0
    D  =(B40*4)+(C40*5)   <- as written in D40  (pattern 1 of 3 in this row)  fmt #,##0
        values: D=2250000
    E  =E30*0.6   <- as written in E40  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: E=1.2
    F  =D40*E40   <- as written in F40  (pattern 3 of 3 in this row)  fmt #,##0
        values: F=2700000
```
