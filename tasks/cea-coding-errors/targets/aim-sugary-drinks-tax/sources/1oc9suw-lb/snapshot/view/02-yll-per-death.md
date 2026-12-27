# YLL per death

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Life Expectancy" | D="YLL lost - discounted and age-standardized"
[2] A="Age at death" | B="Females" | C="Males" | D="Females" | E="Males" | F="Average"
[3]
    A:C  entered values: A=0, B=82.5, C=80
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A3))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B3+$A3))*(-(Discount_Rate+ Beta)*(B3+$A3)-1)-EXP(-(Discount_Rate+Beta)*$A3)*(-(Discount_Rate+Beta)*$A3-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B3))   <- as written in D3  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=29.04020134, E=28.96411737
    F  =AVERAGE(D3:E3)   <- as written in F3  (pattern 2 of 2 in this row)  fmt 0
        values: F=29.00215936
[4]
    A:C  entered values: A=5, B=77.95, C=75.38
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A4))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B4+$A4))*(-(Discount_Rate+ Beta)*(B4+$A4)-1)-EXP(-(Discount_Rate+Beta)*$A4)*(-(Discount_Rate+Beta)*$A4-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B4))   <- as written in D4  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=32.6784904, E=32.5877066
    F  =AVERAGE(D4:E4)   <- as written in F4  (pattern 2 of 2 in this row)  fmt 0
        values: F=32.6330985
[5]
    A:C  entered values: A=15, B=68.02, C=65.41
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A5))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B5+$A5))*(-(Discount_Rate+ Beta)*(B5+$A5)-1)-EXP(-(Discount_Rate+Beta)*$A5)*(-(Discount_Rate+Beta)*$A5-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B5))   <- as written in D5  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=33.66348227, E=33.53305441
    F  =AVERAGE(D5:E5)   <- as written in F5  (pattern 2 of 2 in this row)  fmt 0
        values: F=33.59826834
[6]
    A:C  entered values: A=30, B=53.27, C=50.51
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A6))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B6+$A6))*(-(Discount_Rate+ Beta)*(B6+$A6)-1)-EXP(-(Discount_Rate+Beta)*$A6)*(-(Discount_Rate+Beta)*$A6-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B6))   <- as written in D6  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=27.66935236, E=27.43871574
    F  =AVERAGE(D6:E6)   <- as written in F6  (pattern 2 of 2 in this row)  fmt 0
        values: F=27.55403405
[7]
    A:C  entered values: A=45, B=38.72, C=35.77
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A7))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B7+$A7))*(-(Discount_Rate+ Beta)*(B7+$A7)-1)-EXP(-(Discount_Rate+Beta)*$A7)*(-(Discount_Rate+Beta)*$A7-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B7))   <- as written in D7  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=19.37258497, E=18.96498231
    F  =AVERAGE(D7:E7)   <- as written in F7  (pattern 2 of 2 in this row)  fmt 0
        values: F=19.16878364
[8]
    A:C  entered values: A=60, B=24.83, C=21.81
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A8))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B8+$A8))*(-(Discount_Rate+ Beta)*(B8+$A8)-1)-EXP(-(Discount_Rate+Beta)*$A8)*(-(Discount_Rate+Beta)*$A8-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B8))   <- as written in D8  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=11.64904893, E=10.98974767
    F  =AVERAGE(D8:E8)   <- as written in F8  (pattern 2 of 2 in this row)  fmt 0
        values: F=11.3193983
[9]
    A:C  entered values: A=70, B=16.2, C=13.58
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A9))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B9+$A9))*(-(Discount_Rate+ Beta)*(B9+$A9)-1)-EXP(-(Discount_Rate+Beta)*$A9)*(-(Discount_Rate+Beta)*$A9-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B9))   <- as written in D9  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=7.232482965, E=6.49763326
    F  =AVERAGE(D9:E9)   <- as written in F9  (pattern 2 of 2 in this row)  fmt 0
        values: F=6.865058112
[10]
    A:C  entered values: A=80, B=8.9, C=7.45
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A10))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B10+$A10))*(-(Discount_Rate+ Beta)*(B10+$A10)-1)-EXP(-(Discount_Rate+Beta)*$A10)*(-(Discount_Rate+Beta)*$A10-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B10))   <- as written in D10  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=3.684549118, E=3.21635266
    F  =AVERAGE(D10:E10)   <- as written in F10  (pattern 2 of 2 in this row)  fmt 0
        values: F=3.450450889
[11]
    A:C  entered values: A=90, B=4.25, C=3.54
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A11))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B11+$A11))*(-(Discount_Rate+ Beta)*(B11+$A11)-1)-EXP(-(Discount_Rate+Beta)*$A11)*(-(Discount_Rate+Beta)*$A11-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B11))   <- as written in D11  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=1.516982298, E=1.291457829
    F  =AVERAGE(D11:E11)   <- as written in F11  (pattern 2 of 2 in this row)  fmt 0
        values: F=1.404220063
[12]
    A:C  entered values: A=100, B=2, C=1.46
    D:E  =((Constant_K*Constant_C*EXP(Discount_Rate*$A12))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(B12+$A12))*(-(Discount_Rate+ Beta)*(B12+$A12)-1)-EXP(-(Discount_Rate+Beta)*$A12)*(-(Discount_Rate+Beta)*$A12-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*B12))   <- as written in D12  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: D=0.5694891904, E=0.4229608622
    F  =AVERAGE(D12:E12)   <- as written in F12  (pattern 2 of 2 in this row)  fmt 0.0
        values: F=0.4962250263
[14] A="Toggle ->" | B="Northern America"
[15] A="Age Start" | B="Age End" | C="Mid point" | D="Life Expectancy" | E="YLLs"
[16]
    A:B  entered values: A=0, B=1  fmt #,##0
    C  =MEDIAN(A16:B16)   <- as written in C16  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=0.5
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B16)   <- Google-only formula recovered from the export wrapper, as in D16; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=79.9474
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C16))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D16+C16))*(-(Discount_Rate+ Beta)*(D16+C16)-1)-EXP(-(Discount_Rate+Beta)*C16)*(-(Discount_Rate+Beta)*C16-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D16))   <- as written in E16  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=29.46964154
[17]
    A:B  entered values: A=1, B=4  fmt #,##0
    C  =MEDIAN(A17:B17)   <- as written in C17  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=2.5
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B17)   <- Google-only formula recovered from the export wrapper, as in D17; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=79.3259
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C17))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D17+C17))*(-(Discount_Rate+ Beta)*(D17+C17)-1)-EXP(-(Discount_Rate+Beta)*C17)*(-(Discount_Rate+Beta)*C17-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D17))   <- as written in E17  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=31.17503132
[18]
    A:B  entered values: A=5, B=9  fmt #,##0
    C  =MEDIAN(A18:B18)   <- as written in C18  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=7
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B18)   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=75.3965
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C18))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D18+C18))*(-(Discount_Rate+ Beta)*(D18+C18)-1)-EXP(-(Discount_Rate+Beta)*C18)*(-(Discount_Rate+Beta)*C18-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D18))   <- as written in E18  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=33.41270026
[19]
    A:B  entered values: A=10, B=14  fmt #,##0
    C  =MEDIAN(A19:B19)   <- as written in C19  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=12
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B19)   <- Google-only formula recovered from the export wrapper, as in D19; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=70.4313
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C19))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D19+C19))*(-(Discount_Rate+ Beta)*(D19+C19)-1)-EXP(-(Discount_Rate+Beta)*C19)*(-(Discount_Rate+Beta)*C19-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D19))   <- as written in E19  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=33.98853231
[20]
    A:B  entered values: A=15, B=19  fmt #,##0
    C  =MEDIAN(A20:B20)   <- as written in C20  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=17
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B20)   <- Google-only formula recovered from the export wrapper, as in D20; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=65.4746
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C20))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D20+C20))*(-(Discount_Rate+ Beta)*(D20+C20)-1)-EXP(-(Discount_Rate+Beta)*C20)*(-(Discount_Rate+Beta)*C20-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D20))   <- as written in E20  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=33.18155324
[21]
    A:B  entered values: A=20, B=24  fmt #,##0
    C  =MEDIAN(A21:B21)   <- as written in C21  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=22
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B21)   <- Google-only formula recovered from the export wrapper, as in D21; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=60.6118
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C21))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D21+C21))*(-(Discount_Rate+ Beta)*(D21+C21)-1)-EXP(-(Discount_Rate+Beta)*C21)*(-(Discount_Rate+Beta)*C21-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D21))   <- as written in E21  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=31.46528546
[22]
    A:B  entered values: A=25, B=29  fmt #,##0
    C  =MEDIAN(A22:B22)   <- as written in C22  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=27
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B22)   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=55.8583
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C22))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D22+C22))*(-(Discount_Rate+ Beta)*(D22+C22)-1)-EXP(-(Discount_Rate+Beta)*C22)*(-(Discount_Rate+Beta)*C22-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D22))   <- as written in E22  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=29.18508132
[23]
    A:B  entered values: A=30, B=34  fmt #,##0
    C  =MEDIAN(A23:B23)   <- as written in C23  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=32
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B23)   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=51.147
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C23))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D23+C23))*(-(Discount_Rate+ Beta)*(D23+C23)-1)-EXP(-(Discount_Rate+Beta)*C23)*(-(Discount_Rate+Beta)*C23-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D23))   <- as written in E23  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=26.58435546
[24]
    A:B  entered values: A=35, B=39  fmt #,##0
    C  =MEDIAN(A24:B24)   <- as written in C24  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=37
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B24)   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=46.4651
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C24))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D24+C24))*(-(Discount_Rate+ Beta)*(D24+C24)-1)-EXP(-(Discount_Rate+Beta)*C24)*(-(Discount_Rate+Beta)*C24-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D24))   <- as written in E24  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=23.83591553
[25]
    A:B  entered values: A=40, B=44  fmt #,##0
    C  =MEDIAN(A25:B25)   <- as written in C25  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=42
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B25)   <- Google-only formula recovered from the export wrapper, as in D25; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=41.8096
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C25))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D25+C25))*(-(Discount_Rate+ Beta)*(D25+C25)-1)-EXP(-(Discount_Rate+Beta)*C25)*(-(Discount_Rate+Beta)*C25-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D25))   <- as written in E25  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=21.05814934
[26]
    A:B  entered values: A=45, B=49  fmt #,##0
    C  =MEDIAN(A26:B26)   <- as written in C26  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=47
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B26)   <- Google-only formula recovered from the export wrapper, as in D26; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=37.1922
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C26))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D26+C26))*(-(Discount_Rate+ Beta)*(D26+C26)-1)-EXP(-(Discount_Rate+Beta)*C26)*(-(Discount_Rate+Beta)*C26-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D26))   <- as written in E26  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=18.33018317
[27]
    A:B  entered values: A=50, B=54  fmt #,##0
    C  =MEDIAN(A27:B27)   <- as written in C27  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=52
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B27)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=32.6773
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C27))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D27+C27))*(-(Discount_Rate+ Beta)*(D27+C27)-1)-EXP(-(Discount_Rate+Beta)*C27)*(-(Discount_Rate+Beta)*C27-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D27))   <- as written in E27  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=15.70972382
[28]
    A:B  entered values: A=55, B=59  fmt #,##0
    C  =MEDIAN(A28:B28)   <- as written in C28  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=57
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B28)   <- Google-only formula recovered from the export wrapper, as in D28; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=28.3342
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C28))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D28+C28))*(-(Discount_Rate+ Beta)*(D28+C28)-1)-EXP(-(Discount_Rate+Beta)*C28)*(-(Discount_Rate+Beta)*C28-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D28))   <- as written in E28  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=13.23909565
[29]
    A:B  entered values: A=60, B=64  fmt #,##0
    C  =MEDIAN(A29:B29)   <- as written in C29  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=62
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B29)   <- Google-only formula recovered from the export wrapper, as in D29; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=24.1971
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C29))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D29+C29))*(-(Discount_Rate+ Beta)*(D29+C29)-1)-EXP(-(Discount_Rate+Beta)*C29)*(-(Discount_Rate+Beta)*C29-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D29))   <- as written in E29  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=10.94524766
[30]
    A:B  entered values: A=65, B=69  fmt #,##0
    C  =MEDIAN(A30:B30)   <- as written in C30  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=67
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B30)   <- Google-only formula recovered from the export wrapper, as in D30; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=20.2414
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C30))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D30+C30))*(-(Discount_Rate+ Beta)*(D30+C30)-1)-EXP(-(Discount_Rate+Beta)*C30)*(-(Discount_Rate+Beta)*C30-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D30))   <- as written in E30  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=8.835747001
[31]
    A:B  entered values: A=70, B=74  fmt #,##0
    C  =MEDIAN(A31:B31)   <- as written in C31  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=72
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B31)   <- Google-only formula recovered from the export wrapper, as in D31; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=16.4429
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C31))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D31+C31))*(-(Discount_Rate+ Beta)*(D31+C31)-1)-EXP(-(Discount_Rate+Beta)*C31)*(-(Discount_Rate+Beta)*C31-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D31))   <- as written in E31  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=6.909680243
[32]
    A:B  entered values: A=75, B=79  fmt #,##0
    C  =MEDIAN(A32:B32)   <- as written in C32  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=77
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B32)   <- Google-only formula recovered from the export wrapper, as in D32; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=12.8998
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C32))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D32+C32))*(-(Discount_Rate+ Beta)*(D32+C32)-1)-EXP(-(Discount_Rate+Beta)*C32)*(-(Discount_Rate+Beta)*C32-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D32))   <- as written in E32  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=5.191877646
[33]
    A:B  entered values: A=80, B=84  fmt #,##0
    C  =MEDIAN(A33:B33)   <- as written in C33  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=82
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B33)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=9.688
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C33))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D33+C33))*(-(Discount_Rate+ Beta)*(D33+C33)-1)-EXP(-(Discount_Rate+Beta)*C33)*(-(Discount_Rate+Beta)*C33-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D33))   <- as written in E33  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=3.705846305
[34]
    A:B  entered values: A=85, B=89  fmt #,##0
    C  =MEDIAN(A34:B34)   <- as written in C34  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=87
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B34)   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=6.8995
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C34))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D34+C34))*(-(Discount_Rate+ Beta)*(D34+C34)-1)-EXP(-(Discount_Rate+Beta)*C34)*(-(Discount_Rate+Beta)*C34-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D34))   <- as written in E34  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=2.480328901
[35]
    A:B  entered values: A=90, B=94  fmt #,##0
    C  =MEDIAN(A35:B35)   <- as written in C35  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=92
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B35)   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=4.7161
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C35))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D35+C35))*(-(Discount_Rate+ Beta)*(D35+C35)-1)-EXP(-(Discount_Rate+Beta)*C35)*(-(Discount_Rate+Beta)*C35-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D35))   <- as written in E35  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=1.565160231
[36]
    A:B  entered values: A=95, B=99  fmt #,##0
    C  =MEDIAN(A36:B36)   <- as written in C36  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=97
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B36)   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=3.2017
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C36))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D36+C36))*(-(Discount_Rate+ Beta)*(D36+C36)-1)-EXP(-(Discount_Rate+Beta)*C36)*(-(Discount_Rate+Beta)*C36-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D36))   <- as written in E36  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=0.9602871289
[37] B="null"
    A  entered values: A=100  fmt #,##0
    C  =MEDIAN(A37:B37)   <- as written in C37  (pattern 1 of 3 in this row)  fmt #,##0
        values: C=100
    D  =FILTER('UN Population Prospects E(x)'!$J:$J,'UN Population Prospects E(x)'!$E:$E=$B$14,'UN Population Prospects E(x)'!$H:$H=B37)   <- Google-only formula recovered from the export wrapper, as in D37; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt #,##0
        values: D=2.2374
    E  =((Constant_K*Constant_C*EXP(Discount_Rate*C37))/((Discount_Rate+Beta)^2))*(EXP(-(Discount_Rate+Beta)*(D37+C37))*(-(Discount_Rate+ Beta)*(D37+C37)-1)-EXP(-(Discount_Rate+Beta)*C37)*(-(Discount_Rate+Beta)*C37-1))+((1-Constant_K)/Discount_Rate)*(1-EXP(-Discount_Rate*D37))   <- as written in E37  (pattern 3 of 3 in this row)  fmt #,##0
        values: E=0.6322930523
```
