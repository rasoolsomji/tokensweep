# AC 5 - Project and Office Suppo

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 5 - Project and Office Support" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H17+H38+H44+H57+H63+H68+H73   <- as written in C2  fmt [$₦]#,##0.00
        values: C=31372876.8
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - Project and Office Support"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=31372876.8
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
[12] A="5.1" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[13] B="Admin Officer"
    C  entered values: C=128000  fmt [$₦]#,##0.00
    D  =C13*(1+$C$7)   <- as written in D13  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=221184
    E:F  entered values: E=1, F=1
    H  =D13*E13*F13*$C$8   <- as written in H13  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2654208
    G  EMPTY (no value, no formula)
[14] B="Cleaner"
    C  entered values: C=24600  fmt [$₦]#,##0.00
    D  =C14*(1+$C$7)   <- as written in D14  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=42508.8
    E:F  entered values: E=1, F=1
    H  =D14*E14*F14*$C$8   <- as written in H14  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=510105.6
    G  EMPTY (no value, no formula)
[15] B="Security"
    C  entered values: C=105000  fmt [$₦]#,##0.00
    D  =C15*(1+$C$7)   <- as written in D15  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=181440
    E:F  entered values: E=1, F=1
    H  =D15*E15*F15*$C$8   <- as written in H15  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2177280
    G  EMPTY (no value, no formula)
[17] B="Subtotal"
    H  =sum(H13:H14)   <- as written in H17  fmt [$₦]#,##0.00
        values: H=3164313.6
[19] A="5.2" | B="Office Maintenance + Running Costs" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="# of times per year" | H="Total Cost (NGN)" | I="Notes"
[20] B="Power bill"
    C  entered values: C=150000  fmt [$₦]#,##0.00
    D  =C20*(1+$C$7)   <- as written in D20  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259200
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F20  (pattern 2 of 3 in this row)
        values: F=12
    H  =D20*E20*F20   <- as written in H20  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3110400
    G  EMPTY (no value, no formula)
[21] B="Generator servicing"
    C  entered values: C=4200  fmt [$₦]#,##0.00
    D  =C21*(1+$C$7)   <- as written in D21  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7257.6
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F21  (pattern 2 of 3 in this row)
        values: F=12
    H  =D21*E21*F21   <- as written in H21  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=87091.2
    G  EMPTY (no value, no formula)
[22] B="Gen fuel"
    C  entered values: C=150000  fmt [$₦]#,##0.00
    D  =C22*(1+$C$7)   <- as written in D22  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=259200
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F22  (pattern 2 of 3 in this row)
        values: F=12
    H  =D22*E22*F22   <- as written in H22  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3110400
    G  EMPTY (no value, no formula)
[23] B="Starlink subscription"
    C  entered values: C=38000  fmt [$₦]#,##0.00
    D  =C23*(1+$C$7)   <- as written in D23  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=65664
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F23  (pattern 2 of 3 in this row)
        values: F=12
    H  =D23*E23*F23   <- as written in H23  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=787968
    G  EMPTY (no value, no formula)
[24] B="A4 Paper (carton of 500 sheets)"
    C  entered values: C=25000  fmt [$₦]#,##0.00
    D  =C24*(1+$C$7)   <- as written in D24  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=43200
    E  entered values: E=6  fmt #,##0
    F  =C$8   <- as written in F24  (pattern 2 of 3 in this row)
        values: F=12
    H  =D24*E24*F24   <- as written in H24  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=3110400
    G  EMPTY (no value, no formula)
[25] B="Printer maintenance"
    C  entered values: C=16000  fmt [$₦]#,##0.00
    D  =C25*(1+$C$7)   <- as written in D25  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=27648
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F25  (pattern 2 of 3 in this row)
        values: F=12
    H  =D25*E25*F25   <- as written in H25  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=331776
    G  EMPTY (no value, no formula)
[26] B="Cleaning materials"
    C  entered values: C=6000  fmt [$₦]#,##0.00
    D  =C26*(1+$C$7)   <- as written in D26  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F26  (pattern 2 of 3 in this row)
        values: F=12
    H  =D26*E26*F26   <- as written in H26  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=124416
    G  EMPTY (no value, no formula)
[27] B="Office space maintenance"
    C  entered values: C=50000  fmt [$₦-468]\ #,##0.00
    D  =C27*(1+$C$7)   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=86400
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F27  (pattern 2 of 3 in this row)
        values: F=12
    H  =D27*E27*F27   <- as written in H27  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1036800
    G  EMPTY (no value, no formula)
[28] B="Rental fees for office space"
    C  entered values: C=3000000  fmt [$₦-468]\ #,##0.00
    D  =C28*(1+$C$7)   <- as written in D28  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=5184000
    E  entered values: E=1  fmt #,##0
    F  entered values: F=1
    H  =D28*E28*F28   <- as written in H28  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5184000
    G  EMPTY (no value, no formula)
[29] B="Water"
    C  entered values: C=36000  fmt [$₦-468]\ #,##0.00
    D  =C29*(1+$C$7)   <- as written in D29  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=62208
    E  entered values: E=1  fmt #,##0
    F  =C$8   <- as written in F29  (pattern 2 of 3 in this row)
        values: F=12
    H  =D29*E29*F29   <- as written in H29  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=746496
    G  EMPTY (no value, no formula)
[30] B="Drinking water"
    C  entered values: C=300  fmt [$₦-468]\ #,##0.00
    D  =C30*(1+$C$7)   <- as written in D30  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=518.4
    E  entered values: E=40  fmt #,##0
    F  =C$8   <- as written in F30  (pattern 2 of 3 in this row)
        values: F=12
    H  =D30*E30*F30   <- as written in H30  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=248832
    G  EMPTY (no value, no formula)
[31] B="Pens (Pck of 50 Pcs)"
    C  entered values: C=6000  fmt [$₦-468]\ #,##0.00
    D  =C31*(1+$C$7)   <- as written in D31  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  entered values: E=6  fmt #,##0
    F  entered values: F=1
    H  =D31*E31*F31   <- as written in H31  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=62208
    G  EMPTY (no value, no formula)
[32] B="Note pads (Pck of 5 Pcs)"
    C  entered values: C=5000  fmt [$₦-468]\ #,##0.00
    D  =C32*(1+$C$7)   <- as written in D32  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=8640
    E  entered values: E=20  fmt #,##0
    F  entered values: F=1
    H  =D32*E32*F32   <- as written in H32  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=172800
    G  EMPTY (no value, no formula)
[33] B="Flip Charts board papers (25 sheets)"
    C  entered values: C=6000  fmt [$₦-468]\ #,##0.00
    D  =C33*(1+$C$7)   <- as written in D33  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  entered values: E=2  fmt #,##0
    F  entered values: F=1
    H  =D33*E33*F33   <- as written in H33  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=20736
    G  EMPTY (no value, no formula)
[34] B="Sticky Notes (3x3 inch, 500 sheets)"
    C  entered values: C=4000  fmt [$₦-468]\ #,##0.00
    D  =C34*(1+$C$7)   <- as written in D34  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=6912
    E  entered values: E=5  fmt #,##0
    F  entered values: F=1
    H  =D34*E34*F34   <- as written in H34  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=34560
    G  EMPTY (no value, no formula)
[35] B="Heater (Hot Plate)"
    C  entered values: C=12000  fmt [$₦-468]\ #,##0.00
    D  =C35*(1+$C$7)   <- as written in D35  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=20736
    E  entered values: E=1  fmt #,##0
    F  entered values: F=1
    H  =D35*E35*F35   <- as written in H35  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=20736
    G  EMPTY (no value, no formula)
[36] B="Fire Service Inspection"
    C  entered values: C=50000  fmt [$₦-468]\ #,##0.00
    D  =C36*(1+$C$7)   <- as written in D36  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=86400
    E  entered values: E=1  fmt #,##0
    F  entered values: F=1
    H  =D36*E36*F36   <- as written in H36  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=86400
    G  EMPTY (no value, no formula)
[38] B="Subtotal"
    H  =sum(H20:H36)   <- as written in H38  fmt [$₦]#,##0.00
        values: H=18276019.2
[40] A="5.3" | B="Staff Cohesion" | C="Unit Cost" | D="IA Unit Cost" | E="# of times per year" | H="Total Cost (NGN)" | I="Notes"
[41] B="Annual All-hands"
    C  entered values: C=1000000  fmt [$₦]#,##0.00
    D  =C41*(1+$C$7)   <- as written in D41  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1728000
    E  entered values: E=1
    H  =D41*E41   <- as written in H41  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=1728000
    F:G  EMPTY (no value, no formula)
[42] B="Sporting Days"
    C  entered values: C=30000  fmt [$₦]#,##0.00
    D  =C42*(1+$C$7)   <- as written in D42  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=51840
    E  entered values: E=2
    H  =D42*E42   <- as written in H42  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=103680
    F:G  EMPTY (no value, no formula)
[44] B="Subtotal"
    H  =H41   <- as written in H44  fmt [$₦]#,##0.00
        values: H=1728000
[46] A="5.5" | B="Government Coordination" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity/# of participants" | F="# of times per year" | H="Total Cost (NGN)" | I="Notes"
[47] A="5.5.1" | B="Annual Program Review"
[48] B="Hall"
    C  entered values: C=200000  fmt [$₦]#,##0.00
    D  =C48*(1+$C$7)   <- as written in D48  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=345600
    E  entered values: E=1  fmt #,##0
    F  entered values: F=1
    H  =D48*E48*F48   <- as written in H48  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=345600
    G  EMPTY (no value, no formula)
[49] B="Meal"
    C  entered values: C=6000  fmt [$₦]#,##0.00
    D  =C49*(1+$C$7)   <- as written in D49  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=10368
    E  entered values: E=45  fmt #,##0
    F  entered values: F=1
    H  =D49*E49*F49   <- as written in H49  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=466560
    G  EMPTY (no value, no formula)
[50] B="Transport"
    C  entered values: C=5000  fmt [$₦]#,##0.00
    D  =C50*(1+$C$7)   <- as written in D50  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=8640
    E  entered values: E=25  fmt #,##0
    F  entered values: F=1
    H  =D50*E50*F50   <- as written in H50  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=216000
    G  EMPTY (no value, no formula)
[51] B="DSA"
    C  entered values: C=12500  fmt [$₦]#,##0.00
    D  =C51*(1+$C$7)   <- as written in D51  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=21600
    E  entered values: E=14  fmt #,##0
    F  entered values: F=1
    H  =D51*E51*F51   <- as written in H51  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=302400
    G  EMPTY (no value, no formula)
[53] A="5.5.2" | B="Field Joint Supportive Supervision"
[54] B="Transport for government staff (3 from PHCDA and 2 from HSMB)"
    C  entered values: C=10000  fmt [$₦-468]\ #,##0.00
    D  =C54*(1+$C$7)   <- as written in D54  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E:F  entered values: E=5, F=2
    H  =D54*E54*F54   <- as written in H54  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=172800
    G  EMPTY (no value, no formula)
[55] B="Per Diem (for state level officials)"
    C  entered values: C=10000  fmt [$₦-468]\ #,##0.00
    D  =C55*(1+$C$7)   <- as written in D55  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E:F  entered values: E=5, F=2
    H  =D55*E55*F55   <- as written in H55  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=172800
    G  EMPTY (no value, no formula)
[57] B="Subtotal"
    H  =sum(H47:H56)   <- as written in H57  fmt [$₦]#,##0.00
        values: H=1676160
[59] A="5.6" | B="Performance Awards" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="# of times per year" | H="Total Cost (NGN)" | I="Notes"
[60] B="Staff of the month"
    C  entered values: C=10000  fmt [$₦-46A]#,##0.00
    D  =C60*(1+$C$7)   <- as written in D60  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=17280
    E  entered values: E=1
    F  =C8   <- as written in F60  (pattern 2 of 3 in this row)
        values: F=12
    H  =D60*E60*F60   <- as written in H60  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=207360
    G  EMPTY (no value, no formula)
[61] B="Facility award" | I="Quarterly"
    C  entered values: C=50000  fmt [$₦-46A]#,##0.00
    D  =C61*(1+$C$7)   <- as written in D61  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=86400
    E  entered values: E=2
    F  =C8/4   <- as written in F61  (pattern 2 of 3 in this row)
        values: F=3
    H  =D61*E61*F61   <- as written in H61  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=518400
    G  EMPTY (no value, no formula)
[63] B="Subtotal"
    H  =sum(H60:H61)   <- as written in H63  fmt [$₦]#,##0.00
        values: H=725760
[65] A="5.7" | B="Bookkeeping/Accounting" | C="Unit Cost" | D="IA Unit Cost" | E="# of times per year" | H="Total Cost (NGN)" | I="Notes"
[66] B="Contract Bookkeeping" | I="Paid quarterly"
    C  entered values: C=784000  fmt [$₦]#,##0.00
    D  =C66*(1+$C$7)   <- as written in D66  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=1354752
    E  entered values: E=4
    H  =D66*E66   <- as written in H66  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=5419008
    F:G  EMPTY (no value, no formula)
[68] B="Subtotal"
    H  =H66   <- as written in H68  fmt [$₦]#,##0.00
        values: H=5419008
[70] A="5.8" | B="Office Equipment" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | H="Total Cost (NGN)" | I="Notes"
[71] B="Chairs"
    C  entered values: C=37000  fmt [$₦]#,##0.00
    D  =C71*(1+$C$7)   <- as written in D71  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=63936
    E  entered values: E=6
    H  =D71*E71   <- as written in H71  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=383616
    F:G  EMPTY (no value, no formula)
[73] B="Subtotal"
    H  =H71   <- as written in H73  fmt [$₦]#,##0.00
        values: H=383616
```
