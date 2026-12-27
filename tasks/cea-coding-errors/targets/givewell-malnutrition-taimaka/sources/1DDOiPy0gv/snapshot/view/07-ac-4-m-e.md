# AC 4 - M+E

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 4 - M+E" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H19+H32+H38+H43   <- as written in C2  fmt [$₦]#,##0.00
        values: C=43477084.8
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - M+E"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=43477084.8
[6] B="Inputs (Carried over from main inputs sheet)" | C="Value" | D="Unit" | E="Notes"
[7] B="Inflation"
    C  =Inputs!B22   <- as written in C7  fmt 0.0%
        values: C=0.728
[8] B="Duration" | D="Months"
    C  =Inputs!B20   <- as written in C8
        values: C=12
[9] B="# of LGAs"
    C  =Inputs!B10   <- as written in C9
        values: C=3
[10] B="# of patients"
    C  =Inputs!B2   <- as written in C10
        values: C=20160
[12] A="4.1" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[13] B="M+E Director"
    C  entered values: C=910000  fmt [$₦]#,##0.00
    D  =C13*(1+$C$7)   <- as written in D13  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1572480
    E:F  entered values: E=1, F=1
    H  =D13*E13*F13*$C$8   <- as written in H13  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=18869760
    G  EMPTY (no value, no formula)
[14] B="M+E Supervisor"
    C  entered values: C=261000  fmt [$₦]#,##0.00
    D  =C14*(1+$C$7)   <- as written in D14  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=451008
    E:F  entered values: E=1, F=1
    H  =D14*E14*F14*$C$8   <- as written in H14  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5412096
    G  EMPTY (no value, no formula)
[15] B="M+E Program Officer"
    C  entered values: C=200000  fmt [$₦]#,##0.00
    D  =C15*(1+$C$7)   <- as written in D15  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=345600
    E:F  entered values: E=1, F=1
    H  =D15*E15*F15*$C$8   <- as written in H15  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=4147200
    G  EMPTY (no value, no formula)
[16] B="Data Entry Staffer"
    C  entered values: C=66000  fmt [$₦]#,##0.00
    D  =C16*(1+$C$7)   <- as written in D16  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=114048
    E:F  entered values: E=1.5, F=1
    H  =D16*E16*F16*$C$8   <- as written in H16  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2052864
    G  EMPTY (no value, no formula)
[17] B="Field Data Collectors"
    C  entered values: C=66000  fmt [$₦]#,##0.00
    D  =C17*(1+$C$7)   <- as written in D17  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=114048
    E  entered values: E=1
    F  =Inputs!B7   <- as written in F17  (pattern 2 of 3 in this row)
        values: F=8
    H  =D17*E17*F17*$C$8   <- as written in H17  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=10948608
    G  EMPTY (no value, no formula)
[19] B="Subtotal"
    H  =sum(H13:H16)   <- as written in H19  fmt [$₦]#,##0.00
        values: H=30481920
[21] A="4.2" | B="Triannual MUAC Screening" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity/# of people" | F="Days/qtr" | G="Annual Frequency" | H="Total Cost (NGN)" | I="Notes"
[22] B="Transportation" | I="3 days per LGA"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C22*(1+$C$7)   <- as written in D22  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E,G  entered values: E=48, G=3
    F  =3*$C$9   <- as written in F22  (pattern 2 of 3 in this row)
        values: F=9
    H  =D22*E22*F22*G22   <- as written in H22  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3359232
[23] B="Stipends"
    C  entered values: C=2500  fmt [$₦]#,##0.00
    D  =C23*(1+$C$7)   <- as written in D23  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4320
    E,G  entered values: E=40, G=3
    F  =3*$C$9   <- as written in F23  (pattern 2 of 3 in this row)
        values: F=9
    H  =D23*E23*F23*G23   <- as written in H23  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=4665600
[24] B="Chalk(ctn)"
    C  entered values: C=3000  fmt [$₦]#,##0.00
    D  =C24*(1+$C$7)   <- as written in D24  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=5184
    E  =4*C9   <- as written in E24  (pattern 2 of 3 in this row)
        values: E=12
    G  entered values: G=3
    H  =D24*E24*G24   <- as written in H24  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=186624
    F  EMPTY (no value, no formula)
[25] B="Marker(pck)"
    C  entered values: C=1500  fmt [$₦]#,##0.00
    D  =C25*(1+$C$7)   <- as written in D25  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2592
    E  =4*C9   <- as written in E25  (pattern 2 of 3 in this row)
        values: E=12
    G  entered values: G=3
    H  =D25*E25*G25   <- as written in H25  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=93312
    F  EMPTY (no value, no formula)
[26] B="Muac Tape(psc)"
    C  entered values: C=1200  fmt [$₦]#,##0.00
    D  =C26*(1+$C$7)   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=2073.6
    E  =45*C9   <- as written in E26  (pattern 2 of 3 in this row)
        values: E=135
    G  entered values: G=3
    H  =D26*E26*G26   <- as written in H26  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=839808
    F  EMPTY (no value, no formula)
[27] B="File Jacket(psc)"
    C  entered values: C=150  fmt [$₦]#,##0.00
    D  =C27*(1+$C$7)   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259.2
    E  =45*C9   <- as written in E27  (pattern 2 of 3 in this row)
        values: E=135
    G  entered values: G=3
    H  =D27*E27*G27   <- as written in H27  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=104976
    F  EMPTY (no value, no formula)
[28] B="Tally Sheet(psc)"
    C  entered values: C=150  fmt [$₦]#,##0.00
    D  =C28*(1+$C$7)   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259.2
    E  =250*C9   <- as written in E28  (pattern 2 of 3 in this row)
        values: E=750
    G  entered values: G=3
    H  =D28*E28*G28   <- as written in H28  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=583200
    F  EMPTY (no value, no formula)
[29] B="Pen(pck)"
    C  entered values: C=3500  fmt [$₦]#,##0.00
    D  =C29*(1+$C$7)   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6048
    E  =1*C9   <- as written in E29  (pattern 2 of 3 in this row)
        values: E=3
    G  entered values: G=3
    H  =D29*E29*G29   <- as written in H29  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=54432
    F  EMPTY (no value, no formula)
[30] B="Water(bag)"
    C  entered values: C=350  fmt [$₦]#,##0.00
    D  =C30*(1+$C$7)   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=604.8
    E  =8*C9   <- as written in E30  (pattern 2 of 3 in this row)
        values: E=24
    G  entered values: G=3
    H  =D30*E30*G30   <- as written in H30  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=43545.6
    F  EMPTY (no value, no formula)
[32] B="Subtotal"
    H  =sum(H22:H30)   <- as written in H32  fmt [$₦]#,##0.00
        values: H=9930729.6
[34] A="4.3" | B="M+E Equipment" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | H="Total Cost (NGN)" | I="Notes"
[35] B="Backup Android phones"
    C  entered values: C=100000  fmt [$₦]#,##0.00
    D  =C35*(1+$C$7)   <- as written in D35  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=172800
    E  =1*Inputs!B7   <- as written in E35  (pattern 2 of 3 in this row)
        values: E=8
    H  =D35*E35   <- as written in H35  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1382400
    F:G  EMPTY (no value, no formula)
[36] B="Backup Power Banks"
    C  entered values: C=40000  fmt [$₦]#,##0.00
    D  =C36*(1+$C$7)   <- as written in D36  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=69120
    E  =E35   <- as written in E36  (pattern 2 of 3 in this row)
        values: E=8
    H  =D36*E36   <- as written in H36  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=552960
    F:G  EMPTY (no value, no formula)
[38] B="Subtotal"
    H  =sum(H35:H36)   <- as written in H38  fmt [$₦]#,##0.00
        values: H=1935360
[40] A="4.4" | B="Patient Cards" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | H="Total Cost (NGN)" | I="Notes"
[41] B="A4 Cardstock for Admission/Ration Cards (carton of 100 sheets)"
    C  entered values: C=2700  fmt [$₦]#,##0.00
    D  =C41*(1+$C$7)   <- as written in D41  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=4665.6
    E  =ceiling(1.2*C10/100,1)   <- as written in E41  (pattern 2 of 3 in this row)
        values: E=242
    H  =D41*E41   <- as written in H41  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1129075.2
    F:G  EMPTY (no value, no formula)
[43] B="Subtotal"
    H  =H41   <- as written in H43  fmt [$₦]#,##0.00
        values: H=1129075.2
```
