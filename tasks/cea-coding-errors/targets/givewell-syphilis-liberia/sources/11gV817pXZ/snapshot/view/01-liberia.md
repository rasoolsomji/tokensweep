# Liberia

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Maternal Syphilis: Liberia Multi-Year Budget" | B="Type of Unit" | C="Unit Cost" | D="2020 (Jul-Dec)" | I="Total" | J="Notes"
    E:H  entered values: E=2021, F=2022, G=2023, H=2024
[2] A="Personnel Costs (fringe included in unit costs)"
[3] A="Global Staff - Accelerator Senior Director" | B="FTE" | J="Assuming 0.1 FTE for first 2 years, 0.05 FTE in third year, and 0.03 FTE in fourth and fifth years."
    C  entered values: C=190000  fmt "$"#,##0.00
    D  =$C$3*0.1*0.5   <- as written in D3  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: D=9500
    E  =$C$3*0.1   <- as written in E3  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=19000
    F  =$C$3*0.05   <- as written in F3  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: F=9500
    G:H  =$C$3*0.03   <- as written in G3  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: G=5700, H=5700
    I  =sum(D3:H3)   <- as written in I3  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: I=49400
[4] A="Global Staff - Accelerator Manager, Program Implementation" | B="FTE" | J="Assuming 0.5 FTE for first 2 years, 0.25 FTE in third year, and 0.17 FTE in fourth and fifth years."
    C  entered values: C=95000  fmt "$"#,##0.00
    D  =$C$4*0.5*0.5   <- as written in D4  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: D=23750
    E  =$C$4*0.5   <- as written in E4  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=47500
    F  =$C$4*0.25   <- as written in F4  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: F=23750
    G:H  =$C$4*0.17   <- as written in G4  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: G=16150, H=16150
    I  =sum(D4:H4)   <- as written in I4  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: I=127300
[5] A="Global Staff - Accelerator Manager, Operations" | B="FTE" | J="Assuming 0.15 FTE for first 2 years, 0.075 FTE in third year, and 0.05 FTE in fourth and fifth years."
    C  entered values: C=95000  fmt "$"#,##0.00
    D  =$C$5*0.15*0.5   <- as written in D5  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: D=7125
    E  =$C$5*0.15   <- as written in E5  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=14250
    F  =$C$5*0.075   <- as written in F5  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: F=7125
    G:H  =$C$5*0.05   <- as written in G5  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: G=4750, H=4750
    I  =sum(D5:H5)   <- as written in I5  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: I=38000
[6] A="Global Staff - Senior Manager, Monitoring and Learning" | B="FTE" | J="Assuming 0.3 FTE for first 2 years, 0.15 FTE in third year, and 0.1 FTE in fourth and fifth years."
    C  entered values: C=102000  fmt "$"#,##0.00
    D  =$C$6*0.3*0.5   <- as written in D6  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: D=15300
    E  =$C$6*0.3   <- as written in E6  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=30600
    F  =$C$6*0.15   <- as written in F6  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: F=15300
    G:H  =$C$6*0.1   <- as written in G6  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: G=10200, H=10200
    I  =sum(D6:H6)   <- as written in I6  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: I=81600
[7] A="Global Staff - Senior Associate, Monitoring and Learning" | B="FTE" | J="Assuming 0.3 FTE for first 2 years, 0.15 FTE in third year, and 0.1 FTE in fourth and fifth years."
    C  entered values: C=60000  fmt "$"#,##0.00
    D  =$C$7*0.3*0.5   <- as written in D7  (pattern 1 of 5 in this row)  fmt "$"#,##0.00
        values: D=9000
    E  =$C$7*0.3   <- as written in E7  (pattern 2 of 5 in this row)  fmt "$"#,##0.00
        values: E=18000
    F  =$C$7*0.15   <- as written in F7  (pattern 3 of 5 in this row)  fmt "$"#,##0.00
        values: F=9000
    G:H  =$C$6*0.1   <- as written in G7  (pattern 4 of 5 in this row)  fmt "$"#,##0.00
        values: G=10200, H=10200
    I  =sum(D7:H7)   <- as written in I7  (pattern 5 of 5 in this row)  fmt "$"#,##0.00
        values: I=56400
[8] A="Global In-Country Staff - Country Program Lead (likely Senior Manager level)" | B="FTE" | J="Assuming position will be filled by TCN and will need GRS-level compensation."
    C  entered values: C=85800  fmt "$"#,##0.00
    D  =$C$8*0.5   <- as written in D8  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=42900
    E:H  =$C$8   <- as written in E8  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=85800, F=85800, G=85800, H=85800
    I  =sum(D8:H8)   <- as written in I8  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=386100
[9] A="Local Staff - Manager, Program Implementation, Secondee to MOH" | B="FTE" | D="-" | J="Assuming position will be filled by Liberian national during second year of program."
    C  entered values: C=45000  fmt "$"#,##0.00
    E:H  =$C$9   <- as written in E9  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=45000, F=45000, G=45000, H=45000
    I  =sum(D9:H9)   <- as written in I9  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=180000
[10] A="Local Staff - Senior Associate, Program Implementation" | B="FTE" | D="-" | J="Assuming position will be filled by Liberian national during second year of program."
    C  entered values: C=19500  fmt "$"#,##0.00
    E:H  =$C$10   <- as written in E10  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=19500, F=19500, G=19500, H=19500
    I  =sum(D10:H10)   <- as written in I10  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=78000
[11] A="Local Staff - Senior Associate, Program Implementation" | B="FTE" | D="-" | J="Assuming position will be filled by Liberian national during second year of program."
    C  entered values: C=19500  fmt "$"#,##0.00
    E:H  =$C$11   <- as written in E11  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=19500, F=19500, G=19500, H=19500
    I  =sum(D11:H11)   <- as written in I11  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=78000
[12] A="Employment contract fees (PEO)" | B="annual; per contract" | J="Assuming all four in-country positions will need to be on PEO contracts."
    C  =850*12   <- as written in C12  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: C=10200
    D  =$C$12*1*0.5   <- as written in D12  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: D=5100
    E:H  =$C$12*4   <- as written in E12  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: E=40800, F=40800, G=40800, H=40800
    I  =sum(D12:H12)   <- as written in I12  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: I=168300
[13] A="Apartment rental for expat staff" | B="per month" | J="Assuming there will be one expat in Liberia for whom housing will be a necessary expense/benefit"
    C  entered values: C=1500  fmt "$"#,##0.00
    D  =$C$13*1*6   <- as written in D13  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=9000
    E:H  =$C$13*1*12   <- as written in E13  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=18000, F=18000, G=18000, H=18000
    I  =sum(D13:H13)   <- as written in I13  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=81000
[14] A="Personnel sub-total"
    D:H  =sum(D3:D13)   <- as written in D14  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=121675, E=357950, F=293275, G=275600, H=275600
    I  =sum(D14:H14)   <- as written in I14  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=1324100
[16] A="Travel Costs"
[17] A="US-based staff trips to Liberia" | B="per trip" | J="Assuming 3 trips in first year, 5 trips in second year, followed by 3 trips in subsequent years."
    C  entered values: C=6000  fmt "$"#,##0.00
    D,F:H  =$C$17*3   <- as written in D17  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=18000, F=18000, G=18000, H=18000
    E  =$C$17*5   <- as written in E17  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=30000
    I  =sum(D17:H17)   <- as written in I17  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=102000
[18] A="Local transport" | B="per month" | J="Assuming rented vehicle will be hired for $900 per month plus fuel."
    C  entered values: C=1300  fmt "$"#,##0.00
    D  =$C$18*6   <- as written in D18  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=7800
    E:H  =$C$18*12   <- as written in E18  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=15600, F=15600, G=15600, H=15600
    I  =sum(D18:H18)   <- as written in I18  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=70200
[19] A="Travel sub-total"
    D:H  =sum(D17:D18)   <- as written in D19  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=25800, E=45600, F=33600, G=33600, H=33600
    I  =sum(D19:H19)   <- as written in I19  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=172200
[21] A="Operating Costs"
[22] A="New hire IT bundles" | B="one time" | F:H="-" | J="Assuming all new positions are filled in first and second year."
    C  entered values: C=1700  fmt "$"#,##0.00
    D  =$C$22*1   <- as written in D22  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=1700
    E  =$C$22*3   <- as written in E22  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=5100
    I  =sum(D22:H22)   <- as written in I22  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=6800
[23] A="Staff airtime" | B="per month" | J="Approximate value applied."
    C  entered values: C=60  fmt "$"#,##0.00
    D  =$C$23*6   <- as written in D23  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=360
    E:H  =$C$23*12   <- as written in E23  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=720, F=720, G=720, H=720
    I  =sum(D23:H23)   <- as written in I23  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=3240
[24] A="Office rent" | B="per month per desk" | J="Approximate value applied."
    C  entered values: C=200  fmt "$"#,##0.00
    D  =$C$24*6*1   <- as written in D24  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=1200
    E:H  =$C$24*12*4   <- as written in E24  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: E=9600, F=9600, G=9600, H=9600
    I  =sum(D24:H24)   <- as written in I24  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=39600
[25] A="Operations sub-total"
    D:H  =sum(D22:D24)   <- as written in D25  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=3260, E=15420, F=10320, G=10320, H=10320
    I  =sum(D25:H25)   <- as written in I25  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=49640
[27] A="Direct Program Costs"
[28] A="Benzathine penicillin procurement" | B="annual" | C="calculated" | J="Back-of-the-envelope calculation using CEA assumptions and facility data. Added 30% for PSM."
    D  =11220/3*1.3   <- as written in D28  (pattern 1 of 4 in this row)  fmt "$"#,##0.00
        values: D=4862
    E  =11220/3*2*1.3   <- as written in E28  (pattern 2 of 4 in this row)  fmt "$"#,##0.00
        values: E=9724
    F:H  =11220*1.3   <- as written in F28  (pattern 3 of 4 in this row)  fmt "$"#,##0.00
        values: F=14586, G=14586, H=14586
    I  =sum(D28:H28)   <- as written in I28  (pattern 4 of 4 in this row)  fmt "$"#,##0.00
        values: I=58344
[29] A="Dual test procurement" | B="annual" | C="calculated" | E:H="-" | J="Back-of-the-envelope calculation using facility data. Added 30% for PSM."
    D  =57075*1.3   <- as written in D29  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=74197.5
    I  =sum(D29:H29)   <- as written in I29  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=74197.5
[30] A="Printing (training materials, job aides, reporting tools)" | B="annual" | J="Approximate value applied."
    C  entered values: C=10000  fmt "$"#,##0.00
    D:F  =$C$30   <- as written in D30  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: D=10000, E=10000, F=10000
    G:H  =$C$30*0.2   <- as written in G30  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: G=2000, H=2000
    I  =sum(D30:H30)   <- as written in I30  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: I=34000
[31] A="Health provider training and mentorship" | B="annual" | C="calculated" | H="-" | J="Estimated based on likely scale-up plan."
    D:G  entered values: D=50000, E=130000, F=130000, G=50000  fmt "$"#,##0.00
    I  =sum(D31:H31)   <- as written in I31  fmt "$"#,##0.00
        values: I=360000
[32] A="Monitoring and evaluation" | B="annual" | D="-" | J="Using upper end of M&E costs across DtW sites (range is 55K-80K)"
    C  entered values: C=90000  fmt "$"#,##0.00
    E:H  =$C$32   <- as written in E32  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: E=90000, F=90000, G=90000, H=90000
    I  =sum(D32:H32)   <- as written in I32  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=360000
[33] A="Stakeholder meetings" | B="annual" | J="Approximate value applied."
    C  entered values: C=5000  fmt "$"#,##0.00
    D:H  =$C$33   <- as written in D33  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=5000, E=5000, F=5000, G=5000, H=5000
    I  =sum(D33:H33)   <- as written in I33  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=25000
[34] A="Direct program costs sub-total"
    D:H  =sum(D28:D33)   <- as written in D34  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: D=144059.5, E=244724, F=249586, G=161586, H=111586
    I  =sum(D34:H34)   <- as written in I34  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: I=911541.5
[36] A="Regional F&A support @ 12%" | J="Approximate value applied."
    D:I  =(D19-D17/C17*2000+D25+D34)*12%   <- as written in D36  fmt "$"#,##0.00
        values: D=20054.34, E=36289.28, F=35076.72, G=24420.72, H=18420.72, I=134645.78
[37] A="IDC @ 18%"
    D:I  =(D14+D19+D25+D34+D36)*0.18   <- as written in D37  fmt "$"#,##0
        values: D=56672.7912, E=125996.9904, F=111934.3896, G=90994.8096, H=80914.8096, I=466582.9104
[38] A="TOTAL"
    D:I  =D14+D19+D25+D34+D36+D37   <- as written in D38  fmt "$"#,##0.00
        values: D=371521.6312, E=825980.2704, F=733792.1096, G=596521.5296, H=530441.5296, I=3058710.19
```
