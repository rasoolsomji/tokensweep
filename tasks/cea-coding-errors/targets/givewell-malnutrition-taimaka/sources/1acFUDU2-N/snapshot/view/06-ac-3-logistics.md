# AC 3 - Logistics

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="AC 3 - Logistics" | B="Outputs" | C="NGN"
[2] B="All sub-AC costs"
    C  =H13+H18+H24+H30+H39   <- as written in C2  fmt [$₦]#,##0.00
        values: C=56432644.8
[3] B="Contingency"
    C  =C2*Inputs!B21   <- as written in C3  fmt [$₦]#,##0.00
        values: C=0
[4] B="Total Cost - Logistics"
    C  =C2+C3   <- as written in C4  fmt [$₦]#,##0.00
        values: C=56432644.8
[6] B="Inputs (Carried over from main inputs sheet)" | C="Value" | D="Unit" | E="Notes"
[7] B="Inflation"
    C  =Inputs!B22   <- as written in C7  fmt 0%
        values: C=0.2
[8] B="Duration" | D="Months"
    C  =Inputs!B20   <- as written in C8
        values: C=12
[10] B="ITP Expansion" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | H="Total Cost (NGN)" | I="Notes"
    A  entered values: A=3.1
[11] B="Physical structure"
    C  entered values: C=15000000  fmt [$₦]#,##0.00
    D  =C11*(1+$C$7)   <- as written in D11  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=18000000
    E  entered values: E=2
    H  =D11*E11   <- as written in H11  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=36000000
    F:G  EMPTY (no value, no formula)
[13] B="Subtotal"
    H  =H11   <- as written in H13  fmt [$₦]#,##0.00
        values: H=36000000
[15] B="Transportation of Commodities to Facilities" | C="Monthly Cost" | D="IA Monthly Cost" | H="Total Cost (NGN)" | I="Notes"
    A  entered values: A=3.3
[16] B="Transportation to facilities"
    C  entered values: C=300000  fmt [$₦]#,##0.00
    D  =C16*(1+$C$7)   <- as written in D16  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=360000
    H  =D16*C$8   <- as written in H16  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=4320000
    E:G  EMPTY (no value, no formula)
[18] B="Subtotal"
    H  =H16   <- as written in H18  fmt [$₦]#,##0.00
        values: H=4320000
[20] A="3.4" | B="Staffing" | C="Monthly Salary" | D="IA Monthly Salary" | E="# of persons" | F="# of locations" | H="Total Cost (NGN)" | I="Notes"
[21] B="Logistics Officer"
    C  entered values: C=166400  fmt [$₦]#,##0.00
    D  =C21*(1+$C$7)   <- as written in D21  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=199680
    E:F  entered values: E=1, F=1
    H  =D21*E21*F21*$C$8   <- as written in H21  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=2396160
    G  EMPTY (no value, no formula)
[22] B="Assitant Logistics Officer"
    C  entered values: C=117000  fmt [$₦]#,##0.00
    D  =C22*(1+$C$7)   <- as written in D22  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=140400
    E:F  entered values: E=1, F=1
    H  =D22*E22*F22*$C$8   <- as written in H22  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=1684800
    G  EMPTY (no value, no formula)
[24] B="Subtotal"
    H  =sum(H21:H22)   <- as written in H24  fmt [$₦]#,##0.00
        values: H=4080960
[26] A="3.5" | B="Transport Cost for Supervision" | C="Unit Cost/month" | D="IA Unit Cost" | H="Total Cost (NGN)" | I="Notes"
[27] B="Average TRR for Logistics Officer"
    C  entered values: C=5800  fmt [$₦]#,##0.00
    D  =C27*(1+$C$7)   <- as written in D27  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=6960
    E  =C$17   <- as written in E27  (pattern 2 of 3 in this row)  fmt [$₦]#,##0.00
        values: E=
    H  =D27*$C$8   <- as written in H27  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=83520
    F:G  EMPTY (no value, no formula)
[28] B="Average TRR for Log assistant"
    C  entered values: C=5900  fmt [$₦]#,##0.00
    D  =C28*(1+$C$7)   <- as written in D28  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=7080
    E  =C$17   <- as written in E28  (pattern 2 of 3 in this row)  fmt [$₦]#,##0.00
        values: E=
    H  =D28*$C$8   <- as written in H28  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=84960
    F:G  EMPTY (no value, no formula)
[30] B="Subtotal"
    H  =sum(H27:H28)   <- as written in H30  fmt [$₦]#,##0.00
        values: H=168480
[32] A="3.6" | B="Vehicle Expenses" | C="Unit Cost" | D="IA Unit Cost" | E="Quantity" | F="# of times per year" | H="Total Cost (NGN)" | I="Notes"
[33] B="Repairs/Maintenance (Office Car)"
    C  entered values: C=40000  fmt [$₦]#,##0.00
    D  =C33*(1+$C$7)   <- as written in D33  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=48000
    E  entered values: E=4
    F  =C$8   <- as written in F33  (pattern 2 of 3 in this row)
        values: F=12
    H  =D33*E33*F33   <- as written in H33  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=2304000
    G  EMPTY (no value, no formula)
[34] B="Office Car Servicing"
    C  entered values: C=32500  fmt [$₦]#,##0.00
    D  =C34*(1+$C$7)   <- as written in D34  (pattern 1 of 3 in this row)  fmt [$₦]#,##0.00
        values: D=39000
    E  entered values: E=4
    F  =C$8   <- as written in F34  (pattern 2 of 3 in this row)
        values: F=12
    H  =D34*E34*F34   <- as written in H34  (pattern 3 of 3 in this row)  fmt [$₦]#,##0.00
        values: H=1872000
    G  EMPTY (no value, no formula)
[35] B="Fuel (ltrs)"
    C  entered values: C=700  fmt [$₦-468]\ #,##0.00
    D  =C35*(1+$C$7)   <- as written in D35  (pattern 1 of 4 in this row)  fmt [$₦]#,##0.00
        values: D=840
    E  =502.54*1.5   <- as written in E35  (pattern 2 of 4 in this row)
        values: E=753.81
    F  =C$8   <- as written in F35  (pattern 3 of 4 in this row)
        values: F=12
    H  =D35*E35*F35   <- as written in H35  (pattern 4 of 4 in this row)  fmt [$₦]#,##0.00
        values: H=7598404.8
    G  EMPTY (no value, no formula)
[36] B="Car Papers"
    C  entered values: C=20000  fmt [$₦-468]\ #,##0.00
    D  =C36*(1+$C$7)   <- as written in D36  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=24000
    E:F  entered values: E=2, F=1
    H  =D36*E36*F36   <- as written in H36  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=48000
    G  EMPTY (no value, no formula)
[37] B="Car Sticker Licence Permit"
    C  entered values: C=17000  fmt [$₦-468]\ #,##0.00
    D  =C37*(1+$C$7)   <- as written in D37  (pattern 1 of 2 in this row)  fmt [$₦]#,##0.00
        values: D=20400
    E:F  entered values: E=2, F=1
    H  =D37*E37*F37   <- as written in H37  (pattern 2 of 2 in this row)  fmt [$₦]#,##0.00
        values: H=40800
    G  EMPTY (no value, no formula)
[39] B="Subtotal"
    H  =sum(H33:H37)   <- as written in H39  fmt [$₦]#,##0.00
        values: H=11863204.8
```
