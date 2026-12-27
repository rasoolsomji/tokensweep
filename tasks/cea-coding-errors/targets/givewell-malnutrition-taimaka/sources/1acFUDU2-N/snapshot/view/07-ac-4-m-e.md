# AC 4 - M+E

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 4 - M+E" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H18+H31+H37+H42   <- as written in C2  fmt [$₦]#,##0.00
        values: C=13745160
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - M+E"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=13745160
[6] B="Inputs (Carried over from main inputs sheet)" | C="Value" | D="Unit" | E="Notes"
[7] B="Inflation"
    C  =Inputs!B22   <- as written in C7  fmt 0%
        values: C=0.2
[8] B="Duration" | D="Months"
    C  =Inputs!B20   <- as written in C8
        values: C=12
[9] B="# of LGAs"
    C  =Inputs!B10   <- as written in C9
        values: C=2
[10] B="# of patients"
    C  =Inputs!B2   <- as written in C10
        values: C=14120
[12] A="4.1" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[13] B="M+E Supervisor"
    C  entered values: C=261000  fmt [$₦]#,##0.00
    D  =C13*(1+$C$7)   <- as written in D13  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=313200
    E:F  entered values: E=1, F=1
    H  =D13*E13*F13*$C$8   <- as written in H13  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=3758400
    G  EMPTY (no value, no formula)
[14] B="M+E Program Officer"
    C  entered values: C=200000  fmt [$₦]#,##0.00
    D  =C14*(1+$C$7)   <- as written in D14  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=240000
    E:F  entered values: E=1, F=1
    H  =D14*E14*F14*$C$8   <- as written in H14  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2880000
    G  EMPTY (no value, no formula)
[15] B="Data Entry Staffer"
    C  entered values: C=66000  fmt [$₦]#,##0.00
    D  =C15*(1+$C$7)   <- as written in D15  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=79200
    E:F  entered values: E=1, F=1
    H  =D15*E15*F15*$C$8   <- as written in H15  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=950400
    G  EMPTY (no value, no formula)
[16] B="Field Data Collectors"
    C  entered values: C=66000  fmt [$₦]#,##0.00
    D  =C16*(1+$C$7)   <- as written in D16  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=79200
    E  entered values: E=1
    F  =Inputs!B7   <- as written in F16  (pattern 2 of 3 in this row)
        values: F=6
    H  =D16*E16*F16*$C$8   <- as written in H16  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=5702400
    G  EMPTY (no value, no formula)
[18] B="Subtotal"
    H  =sum(H13:H15)   <- as written in H18  fmt [$₦]#,##0.00
        values: H=7588800
[20] A="4.2" | B="Triannual MUAC Screening" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity/# of people" | F="Days/qtr" | G="Annual Frequency" | H="Total Cost (NGN)" | I="Notes"
[21] B="Transportation" | I="3 days per LGA"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C21*(1+$C$7)   <- as written in D21  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1800
    E,G  entered values: E=48, G=3
    F  =3*$C$9   <- as written in F21  (pattern 2 of 3 in this row)
        values: F=6
    H  =D21*E21*F21*G21   <- as written in H21  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1555200
[22] B="Stipends"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C22*(1+$C$7)   <- as written in D22  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3000
    E,G  entered values: E=40, G=3
    F  =3*$C$9   <- as written in F22  (pattern 2 of 3 in this row)
        values: F=6
    H  =D22*E22*F22*G22   <- as written in H22  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2160000
[23] B="Chalk(ctn)"
    C  entered values: C=3000  fmt [$₦]#,##0.00
    D  =C23*(1+$C$7)   <- as written in D23  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3600
    E  =4*C9   <- as written in E23  (pattern 2 of 3 in this row)
        values: E=8
    G  entered values: G=3
    H  =D23*E23*G23   <- as written in H23  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=86400
    F  EMPTY (no value, no formula)
[24] B="Marker(pck)"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C24*(1+$C$7)   <- as written in D24  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1800
    E  =4*C9   <- as written in E24  (pattern 2 of 3 in this row)
        values: E=8
    G  entered values: G=3
    H  =D24*E24*G24   <- as written in H24  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=43200
    F  EMPTY (no value, no formula)
[25] B="Muac Tape(psc)"
    C  entered values: C=1200  fmt [$₦]#,##0.00
    D  =C25*(1+$C$7)   <- as written in D25  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=1440
    E  =45*C9   <- as written in E25  (pattern 2 of 3 in this row)
        values: E=90
    G  entered values: G=3
    H  =D25*E25*G25   <- as written in H25  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=388800
    F  EMPTY (no value, no formula)
[26] B="File Jacket(psc)"
    C  entered values: C=150  fmt [$₦]#,##0.00
    D  =C26*(1+$C$7)   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=180
    E  =45*C9   <- as written in E26  (pattern 2 of 3 in this row)
        values: E=90
    G  entered values: G=3
    H  =D26*E26*G26   <- as written in H26  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=48600
    F  EMPTY (no value, no formula)
[27] B="Tally Sheet(psc)"
    C  entered values: C=150  fmt [$₦]#,##0.00
    D  =C27*(1+$C$7)   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=180
    E  =250*C9   <- as written in E27  (pattern 2 of 3 in this row)
        values: E=500
    G  entered values: G=3
    H  =D27*E27*G27   <- as written in H27  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=270000
    F  EMPTY (no value, no formula)
[28] B="Pen(pck)"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C28*(1+$C$7)   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4200
    E  =1*C9   <- as written in E28  (pattern 2 of 3 in this row)
        values: E=2
    G  entered values: G=3
    H  =D28*E28*G28   <- as written in H28  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=25200
    F  EMPTY (no value, no formula)
[29] B="Water(bag)"
    C  entered values: C=350  fmt [$₦]#,##0.00
    D  =C29*(1+$C$7)   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=420
    E  =8*C9   <- as written in E29  (pattern 2 of 3 in this row)
        values: E=16
    G  entered values: G=3
    H  =D29*E29*G29   <- as written in H29  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=20160
    F  EMPTY (no value, no formula)
[31] B="Subtotal"
    H  =sum(H21:H29)   <- as written in H31  fmt [$₦]#,##0.00
        values: H=4597560
[33] A="4.3" | B="M+E Equipment" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | H="Total Cost (NGN)" | I="Notes"
[34] B="Backup Android phones"
    C  entered values: C=100000  fmt [$₦]#,##0.00
    D  =C34*(1+$C$7)   <- as written in D34  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=120000
    E  =1*Inputs!B7   <- as written in E34  (pattern 2 of 3 in this row)
        values: E=6
    H  =D34*E34   <- as written in H34  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=720000
    F:G  EMPTY (no value, no formula)
[35] B="Backup Power Banks"
    C  entered values: C=40000  fmt [$₦]#,##0.00
    D  =C35*(1+$C$7)   <- as written in D35  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=48000
    E  =E34   <- as written in E35  (pattern 2 of 3 in this row)
        values: E=6
    H  =D35*E35   <- as written in H35  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=288000
    F:G  EMPTY (no value, no formula)
[37] B="Subtotal"
    H  =sum(H34:H35)   <- as written in H37  fmt [$₦]#,##0.00
        values: H=1008000
[39] A="4.4" | B="Patient Cards" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | H="Total Cost (NGN)" | I="Notes"
[40] B="A4 Cardstock for Admission/Ration Cards (carton of 100 sheets)"
    C  entered values: C=2700  fmt [$₦]#,##0.00
    D  =C40*(1+$C$7)   <- as written in D40  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=3240
    E  =ceiling(1.2*C10/100,1)   <- as written in E40  (pattern 2 of 3 in this row)
        values: E=170
    H  =D40*E40   <- as written in H40  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=550800
    F:G  EMPTY (no value, no formula)
[42] B="Subtotal"
    H  =H40   <- as written in H42  fmt [$₦]#,##0.00
        values: H=550800
```
