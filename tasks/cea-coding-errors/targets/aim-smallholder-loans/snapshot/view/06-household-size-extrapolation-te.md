# Household size extrapolation te

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Calculate future income sharing multiplier" | F="Exponential decay model"
[2] A="1. Fill in basic parameters and data points" | G="slope" | H="intercept"
[3] A="2. Adjust the range for the data points in cell G4." | F="coefficient"
    G  =LINEST(D18:D21, A18:A21, TRUE, FALSE)   <- as written in G3
        values: G=-0.02334883585
    H  entered values: H=1.946905128
[5] F="functional form: ln(size)=slope*timeindex+intercept"
[9] A="Basic parameters"
[10] A="Minimum household size"
    B  entered values: B=1
[11] A="Number of earners per household"
    B  entered values: B=1.5
[12] A="Data source" | B="https://globaldatalab.org/areadata/table/hhsize/KEN/"
[14] A="Enter your household size values here" | F="Your extrapolated data will show up here"
[15] A="Time index" | B="Year" | C="Average household size" | D="ln(HHsize-min)" | F="Time index" | G="Year" | H="Observed value" | I="Predicted household size under exponential decay" | J="Multiplier"
[16]
    A  =B16-$B$16   <- as written in A16  (pattern 1 of 6 in this row)
        values: A=0
    B:C,F  entered values: B=1993, C=7.01, F=0
    D  =ln(C16-B$10)   <- as written in D16  (pattern 2 of 6 in this row)
        values: D=1.793424749
    G  =F16+$B$16   <- as written in G16  (pattern 3 of 6 in this row)
        values: G=1993
    H  =VLOOKUP(G16,B$16:C1019,2,FALSE)   <- as written in H16  (pattern 4 of 6 in this row)
        values: H=7.01
    I  =exp(G$3*F16+H$3)+B$10   <- as written in I16  (pattern 5 of 6 in this row)
        values: I=8.00696832
    J  =I16*B$11   <- as written in J16  (pattern 6 of 6 in this row)
        values: J=12.01045248
    E  EMPTY (no value, no formula)
[17]
    A  =B17-$B$16   <- as written in A17  (pattern 1 of 6 in this row)
        values: A=5
    B:C,F  entered values: B=1998, C=6.13, F=1
    D  =ln(C17-B$10)   <- as written in D17  (pattern 2 of 6 in this row)
        values: D=1.635105659
    G  =F17+$B$16   <- as written in G17  (pattern 3 of 6 in this row)
        values: G=1994
    H  =VLOOKUP(G17,B$16:C1020,2,FALSE)   <- as written in H17  (pattern 4 of 6 in this row)
        values: H=#N/A
    I  =exp(G$3*F17+H$3)+B$10   <- as written in I17  (pattern 5 of 6 in this row)
        values: I=7.845258976
    J  =I17*B$11   <- as written in J17  (pattern 6 of 6 in this row)
        values: J=11.76788846
    E  EMPTY (no value, no formula)
[18]
    A  =B18-$B$16   <- as written in A18  (pattern 1 of 6 in this row)
        values: A=10
    B:C,F  entered values: B=2003, C=6.14, F=2
    D  =ln(C18-B$10)   <- as written in D18  (pattern 2 of 6 in this row)
        values: D=1.637053079
    G  =F18+$B$16   <- as written in G18  (pattern 3 of 6 in this row)
        values: G=1995
    H  =VLOOKUP(G18,B$16:C1021,2,FALSE)   <- as written in H18  (pattern 4 of 6 in this row)
        values: H=#N/A
    I  =exp(G$3*F18+H$3)+B$10   <- as written in I18  (pattern 5 of 6 in this row)
        values: I=7.687281618
    J  =I18*B$11   <- as written in J18  (pattern 6 of 6 in this row)
        values: J=11.53092243
    E  EMPTY (no value, no formula)
[19]
    A  =B19-$B$16   <- as written in A19  (pattern 1 of 6 in this row)
        values: A=15
    B:C,F  entered values: B=2008, C=6.07, F=3
    D  =ln(C19-B$10)   <- as written in D19  (pattern 2 of 6 in this row)
        values: D=1.623340818
    G  =F19+$B$16   <- as written in G19  (pattern 3 of 6 in this row)
        values: G=1996
    H  =VLOOKUP(G19,B$16:C1022,2,FALSE)   <- as written in H19  (pattern 4 of 6 in this row)
        values: H=#N/A
    I  =exp(G$3*F19+H$3)+B$10   <- as written in I19  (pattern 5 of 6 in this row)
        values: I=7.532950119
    J  =I19*B$11   <- as written in J19  (pattern 6 of 6 in this row)
        values: J=11.29942518
    E  EMPTY (no value, no formula)
[20]
    A  =B20-$B$16   <- as written in A20  (pattern 1 of 6 in this row)
        values: A=21
    B:C,F  entered values: B=2014, C=5.91, F=4
    D  =ln(C20-B$10)   <- as written in D20  (pattern 2 of 6 in this row)
        values: D=1.591273942
    G  =F20+$B$16   <- as written in G20  (pattern 3 of 6 in this row)
        values: G=1997
    H  =VLOOKUP(G20,B$16:C1023,2,FALSE)   <- as written in H20  (pattern 4 of 6 in this row)
        values: H=#N/A
    I  =exp(G$3*F20+H$3)+B$10   <- as written in I20  (pattern 5 of 6 in this row)
        values: I=7.382180338
    J  =I20*B$11   <- as written in J20  (pattern 6 of 6 in this row)
        values: J=11.07327051
    E  EMPTY (no value, no formula)
[21]
    A  =B21-$B$16   <- as written in A21  (pattern 1 of 6 in this row)
        values: A=29
    B:C,F  entered values: B=2022, C=4.27, F=5
    D  =ln(C21-B$10)   <- as written in D21  (pattern 2 of 6 in this row)
        values: D=1.184789985
    G  =F21+$B$16   <- as written in G21  (pattern 3 of 6 in this row)
        values: G=1998
    H  =VLOOKUP(G21,B$16:C1024,2,FALSE)   <- as written in H21  (pattern 4 of 6 in this row)
        values: H=6.13
    I  =exp(G$3*F21+H$3)+B$10   <- as written in I21  (pattern 5 of 6 in this row)
        values: I=7.234890076
    J  =I21*B$11   <- as written in J21  (pattern 6 of 6 in this row)
        values: J=10.85233511
    E  EMPTY (no value, no formula)
[22]
    F  entered values: F=6
    G  =F22+$B$16   <- as written in G22  (pattern 1 of 4 in this row)
        values: G=1999
    H  =VLOOKUP(G22,B$16:C1025,2,FALSE)   <- as written in H22  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F22+H$3)+B$10   <- as written in I22  (pattern 3 of 4 in this row)
        values: I=7.090999033
    J  =I22*B$11   <- as written in J22  (pattern 4 of 4 in this row)
        values: J=10.63649855
[23]
    F  entered values: F=7
    G  =F23+$B$16   <- as written in G23  (pattern 1 of 4 in this row)
        values: G=2000
    H  =VLOOKUP(G23,B$16:C1026,2,FALSE)   <- as written in H23  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F23+H$3)+B$10   <- as written in I23  (pattern 3 of 4 in this row)
        values: I=6.950428758
    J  =I23*B$11   <- as written in J23  (pattern 4 of 4 in this row)
        values: J=10.42564314
[24]
    F  entered values: F=8
    G  =F24+$B$16   <- as written in G24  (pattern 1 of 4 in this row)
        values: G=2001
    H  =VLOOKUP(G24,B$16:C1027,2,FALSE)   <- as written in H24  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F24+H$3)+B$10   <- as written in I24  (pattern 3 of 4 in this row)
        values: I=6.813102616
    J  =I24*B$11   <- as written in J24  (pattern 4 of 4 in this row)
        values: J=10.21965392
[25]
    F  entered values: F=9
    G  =F25+$B$16   <- as written in G25  (pattern 1 of 4 in this row)
        values: G=2002
    H  =VLOOKUP(G25,B$16:C1028,2,FALSE)   <- as written in H25  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F25+H$3)+B$10   <- as written in I25  (pattern 3 of 4 in this row)
        values: I=6.678945735
    J  =I25*B$11   <- as written in J25  (pattern 4 of 4 in this row)
        values: J=10.0184186
[26]
    F  entered values: F=10
    G  =F26+$B$16   <- as written in G26  (pattern 1 of 4 in this row)
        values: G=2003
    H  =VLOOKUP(G26,B$16:C1029,2,FALSE)   <- as written in H26  (pattern 2 of 4 in this row)
        values: H=6.14
    I  =exp(G$3*F26+H$3)+B$10   <- as written in I26  (pattern 3 of 4 in this row)
        values: I=6.547884976
    J  =I26*B$11   <- as written in J26  (pattern 4 of 4 in this row)
        values: J=9.821827463
[27]
    F  entered values: F=11
    G  =F27+$B$16   <- as written in G27  (pattern 1 of 4 in this row)
        values: G=2004
    H  =VLOOKUP(G27,B$16:C1030,2,FALSE)   <- as written in H27  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F27+H$3)+B$10   <- as written in I27  (pattern 3 of 4 in this row)
        values: I=6.419848883
    J  =I27*B$11   <- as written in J27  (pattern 4 of 4 in this row)
        values: J=9.629773325
[28]
    F  entered values: F=12
    G  =F28+$B$16   <- as written in G28  (pattern 1 of 4 in this row)
        values: G=2005
    H  =VLOOKUP(G28,B$16:C1031,2,FALSE)   <- as written in H28  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F28+H$3)+B$10   <- as written in I28  (pattern 3 of 4 in this row)
        values: I=6.294767655
    J  =I28*B$11   <- as written in J28  (pattern 4 of 4 in this row)
        values: J=9.442151482
[29]
    F  entered values: F=13
    G  =F29+$B$16   <- as written in G29  (pattern 1 of 4 in this row)
        values: G=2006
    H  =VLOOKUP(G29,B$16:C1032,2,FALSE)   <- as written in H29  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F29+H$3)+B$10   <- as written in I29  (pattern 3 of 4 in this row)
        values: I=6.172573095
    J  =I29*B$11   <- as written in J29  (pattern 4 of 4 in this row)
        values: J=9.258859643
[30]
    F  entered values: F=14
    G  =F30+$B$16   <- as written in G30  (pattern 1 of 4 in this row)
        values: G=2007
    H  =VLOOKUP(G30,B$16:C1033,2,FALSE)   <- as written in H30  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F30+H$3)+B$10   <- as written in I30  (pattern 3 of 4 in this row)
        values: I=6.053198586
    J  =I30*B$11   <- as written in J30  (pattern 4 of 4 in this row)
        values: J=9.07979788
[31]
    F  entered values: F=15
    G  =F31+$B$16   <- as written in G31  (pattern 1 of 4 in this row)
        values: G=2008
    H  =VLOOKUP(G31,B$16:C1034,2,FALSE)   <- as written in H31  (pattern 2 of 4 in this row)
        values: H=6.07
    I  =exp(G$3*F31+H$3)+B$10   <- as written in I31  (pattern 3 of 4 in this row)
        values: I=5.936579045
    J  =I31*B$11   <- as written in J31  (pattern 4 of 4 in this row)
        values: J=8.904868568
[32]
    F  entered values: F=16
    G  =F32+$B$16   <- as written in G32  (pattern 1 of 4 in this row)
        values: G=2009
    H  =VLOOKUP(G32,B$16:C1035,2,FALSE)   <- as written in H32  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F32+H$3)+B$10   <- as written in I32  (pattern 3 of 4 in this row)
        values: I=5.822650892
    J  =I32*B$11   <- as written in J32  (pattern 4 of 4 in this row)
        values: J=8.733976338
[33]
    F  entered values: F=17
    G  =F33+$B$16   <- as written in G33  (pattern 1 of 4 in this row)
        values: G=2010
    H  =VLOOKUP(G33,B$16:C1036,2,FALSE)   <- as written in H33  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F33+H$3)+B$10   <- as written in I33  (pattern 3 of 4 in this row)
        values: I=5.711352014
    J  =I33*B$11   <- as written in J33  (pattern 4 of 4 in this row)
        values: J=8.567028021
[34]
    F  entered values: F=18
    G  =F34+$B$16   <- as written in G34  (pattern 1 of 4 in this row)
        values: G=2011
    H  =VLOOKUP(G34,B$16:C1037,2,FALSE)   <- as written in H34  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F34+H$3)+B$10   <- as written in I34  (pattern 3 of 4 in this row)
        values: I=5.602621732
    J  =I34*B$11   <- as written in J34  (pattern 4 of 4 in this row)
        values: J=8.403932598
[35]
    F  entered values: F=19
    G  =F35+$B$16   <- as written in G35  (pattern 1 of 4 in this row)
        values: G=2012
    H  =VLOOKUP(G35,B$16:C1038,2,FALSE)   <- as written in H35  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F35+H$3)+B$10   <- as written in I35  (pattern 3 of 4 in this row)
        values: I=5.496400766
    J  =I35*B$11   <- as written in J35  (pattern 4 of 4 in this row)
        values: J=8.244601149
[36]
    F  entered values: F=20
    G  =F36+$B$16   <- as written in G36  (pattern 1 of 4 in this row)
        values: G=2013
    H  =VLOOKUP(G36,B$16:C1039,2,FALSE)   <- as written in H36  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F36+H$3)+B$10   <- as written in I36  (pattern 3 of 4 in this row)
        values: I=5.392631206
    J  =I36*B$11   <- as written in J36  (pattern 4 of 4 in this row)
        values: J=8.088946809
[37]
    F  entered values: F=21
    G  =F37+$B$16   <- as written in G37  (pattern 1 of 4 in this row)
        values: G=2014
    H  =VLOOKUP(G37,B$16:C1040,2,FALSE)   <- as written in H37  (pattern 2 of 4 in this row)
        values: H=5.91
    I  =exp(G$3*F37+H$3)+B$10   <- as written in I37  (pattern 3 of 4 in this row)
        values: I=5.291256478
    J  =I37*B$11   <- as written in J37  (pattern 4 of 4 in this row)
        values: J=7.936884716
[38]
    F  entered values: F=22
    G  =F38+$B$16   <- as written in G38  (pattern 1 of 4 in this row)
        values: G=2015
    H  =VLOOKUP(G38,B$16:C1041,2,FALSE)   <- as written in H38  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F38+H$3)+B$10   <- as written in I38  (pattern 3 of 4 in this row)
        values: I=5.192221312
    J  =I38*B$11   <- as written in J38  (pattern 4 of 4 in this row)
        values: J=7.788331967
[39]
    F  entered values: F=23
    G  =F39+$B$16   <- as written in G39  (pattern 1 of 4 in this row)
        values: G=2016
    H  =VLOOKUP(G39,B$16:C1042,2,FALSE)   <- as written in H39  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F39+H$3)+B$10   <- as written in I39  (pattern 3 of 4 in this row)
        values: I=5.095471715
    J  =I39*B$11   <- as written in J39  (pattern 4 of 4 in this row)
        values: J=7.643207572
[40]
    F  entered values: F=24
    G  =F40+$B$16   <- as written in G40  (pattern 1 of 4 in this row)
        values: G=2017
    H  =VLOOKUP(G40,B$16:C1043,2,FALSE)   <- as written in H40  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F40+H$3)+B$10   <- as written in I40  (pattern 3 of 4 in this row)
        values: I=5.00095494
    J  =I40*B$11   <- as written in J40  (pattern 4 of 4 in this row)
        values: J=7.501432411
[41]
    F  entered values: F=25
    G  =F41+$B$16   <- as written in G41  (pattern 1 of 4 in this row)
        values: G=2018
    H  =VLOOKUP(G41,B$16:C1044,2,FALSE)   <- as written in H41  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F41+H$3)+B$10   <- as written in I41  (pattern 3 of 4 in this row)
        values: I=4.908619458
    J  =I41*B$11   <- as written in J41  (pattern 4 of 4 in this row)
        values: J=7.362929187
[42]
    F  entered values: F=26
    G  =F42+$B$16   <- as written in G42  (pattern 1 of 4 in this row)
        values: G=2019
    H  =VLOOKUP(G42,B$16:C1045,2,FALSE)   <- as written in H42  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F42+H$3)+B$10   <- as written in I42  (pattern 3 of 4 in this row)
        values: I=4.818414927
    J  =I42*B$11   <- as written in J42  (pattern 4 of 4 in this row)
        values: J=7.227622391
[43]
    F  entered values: F=27
    G  =F43+$B$16   <- as written in G43  (pattern 1 of 4 in this row)
        values: G=2020
    H  =VLOOKUP(G43,B$16:C1046,2,FALSE)   <- as written in H43  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F43+H$3)+B$10   <- as written in I43  (pattern 3 of 4 in this row)
        values: I=4.730292169
    J  =I43*B$11   <- as written in J43  (pattern 4 of 4 in this row)
        values: J=7.095438254
[44]
    F  entered values: F=28
    G  =F44+$B$16   <- as written in G44  (pattern 1 of 4 in this row)
        values: G=2021
    H  =VLOOKUP(G44,B$16:C1047,2,FALSE)   <- as written in H44  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F44+H$3)+B$10   <- as written in I44  (pattern 3 of 4 in this row)
        values: I=4.64420314
    J  =I44*B$11   <- as written in J44  (pattern 4 of 4 in this row)
        values: J=6.96630471
[45]
    F  entered values: F=29
    G  =F45+$B$16   <- as written in G45  (pattern 1 of 4 in this row)
        values: G=2022
    H  =VLOOKUP(G45,B$16:C1048,2,FALSE)   <- as written in H45  (pattern 2 of 4 in this row)
        values: H=4.27
    I  =exp(G$3*F45+H$3)+B$10   <- as written in I45  (pattern 3 of 4 in this row)
        values: I=4.560100905
    J  =I45*B$11   <- as written in J45  (pattern 4 of 4 in this row)
        values: J=6.840151357
[46]
    F  entered values: F=30
    G  =F46+$B$16   <- as written in G46  (pattern 1 of 4 in this row)
        values: G=2023
    H  =VLOOKUP(G46,B$16:C1049,2,FALSE)   <- as written in H46  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F46+H$3)+B$10   <- as written in I46  (pattern 3 of 4 in this row)
        values: I=4.477939611
    J  =I46*B$11   <- as written in J46  (pattern 4 of 4 in this row)
        values: J=6.716909416
[47]
    F  entered values: F=31
    G  =F47+$B$16   <- as written in G47  (pattern 1 of 4 in this row)
        values: G=2024
    H  =VLOOKUP(G47,B$16:C1050,2,FALSE)   <- as written in H47  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F47+H$3)+B$10   <- as written in I47  (pattern 3 of 4 in this row)
        values: I=4.397674465
    J  =I47*B$11   <- as written in J47  (pattern 4 of 4 in this row)
        values: J=6.596511698
[48]
    F  entered values: F=32
    G  =F48+$B$16   <- as written in G48  (pattern 1 of 4 in this row)
        values: G=2025
    H  =VLOOKUP(G48,B$16:C1051,2,FALSE)   <- as written in H48  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F48+H$3)+B$10   <- as written in I48  (pattern 3 of 4 in this row)
        values: I=4.319261707
    J  =I48*B$11   <- as written in J48  (pattern 4 of 4 in this row)
        values: J=6.478892561
[49]
    F  entered values: F=33
    G  =F49+$B$16   <- as written in G49  (pattern 1 of 4 in this row)
        values: G=2026
    H  =VLOOKUP(G49,B$16:C1052,2,FALSE)   <- as written in H49  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F49+H$3)+B$10   <- as written in I49  (pattern 3 of 4 in this row)
        values: I=4.242658588
    J  =I49*B$11   <- as written in J49  (pattern 4 of 4 in this row)
        values: J=6.363987881
[50]
    F  entered values: F=34
    G  =F50+$B$16   <- as written in G50  (pattern 1 of 4 in this row)
        values: G=2027
    H  =VLOOKUP(G50,B$16:C1053,2,FALSE)   <- as written in H50  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F50+H$3)+B$10   <- as written in I50  (pattern 3 of 4 in this row)
        values: I=4.167823342
    J  =I50*B$11   <- as written in J50  (pattern 4 of 4 in this row)
        values: J=6.251735013
[51]
    F  entered values: F=35
    G  =F51+$B$16   <- as written in G51  (pattern 1 of 4 in this row)
        values: G=2028
    H  =VLOOKUP(G51,B$16:C1054,2,FALSE)   <- as written in H51  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F51+H$3)+B$10   <- as written in I51  (pattern 3 of 4 in this row)
        values: I=4.094715172
    J  =I51*B$11   <- as written in J51  (pattern 4 of 4 in this row)
        values: J=6.142072758
[52]
    F  entered values: F=36
    G  =F52+$B$16   <- as written in G52  (pattern 1 of 4 in this row)
        values: G=2029
    H  =VLOOKUP(G52,B$16:C1055,2,FALSE)   <- as written in H52  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F52+H$3)+B$10   <- as written in I52  (pattern 3 of 4 in this row)
        values: I=4.023294218
    J  =I52*B$11   <- as written in J52  (pattern 4 of 4 in this row)
        values: J=6.034941327
[53]
    F  entered values: F=37
    G  =F53+$B$16   <- as written in G53  (pattern 1 of 4 in this row)
        values: G=2030
    H  =VLOOKUP(G53,B$16:C1056,2,FALSE)   <- as written in H53  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F53+H$3)+B$10   <- as written in I53  (pattern 3 of 4 in this row)
        values: I=3.953521543
    J  =I53*B$11   <- as written in J53  (pattern 4 of 4 in this row)
        values: J=5.930282314
[54]
    F  entered values: F=38
    G  =F54+$B$16   <- as written in G54  (pattern 1 of 4 in this row)
        values: G=2031
    H  =VLOOKUP(G54,B$16:C1057,2,FALSE)   <- as written in H54  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F54+H$3)+B$10   <- as written in I54  (pattern 3 of 4 in this row)
        values: I=3.885359106
    J  =I54*B$11   <- as written in J54  (pattern 4 of 4 in this row)
        values: J=5.82803866
[55]
    F  entered values: F=39
    G  =F55+$B$16   <- as written in G55  (pattern 1 of 4 in this row)
        values: G=2032
    H  =VLOOKUP(G55,B$16:C1058,2,FALSE)   <- as written in H55  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F55+H$3)+B$10   <- as written in I55  (pattern 3 of 4 in this row)
        values: I=3.818769747
    J  =I55*B$11   <- as written in J55  (pattern 4 of 4 in this row)
        values: J=5.728154621
[56]
    F  entered values: F=40
    G  =F56+$B$16   <- as written in G56  (pattern 1 of 4 in this row)
        values: G=2033
    H  =VLOOKUP(G56,B$16:C1059,2,FALSE)   <- as written in H56  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F56+H$3)+B$10   <- as written in I56  (pattern 3 of 4 in this row)
        values: I=3.753717162
    J  =I56*B$11   <- as written in J56  (pattern 4 of 4 in this row)
        values: J=5.630575743
[57]
    F  entered values: F=41
    G  =F57+$B$16   <- as written in G57  (pattern 1 of 4 in this row)
        values: G=2034
    H  =VLOOKUP(G57,B$16:C1060,2,FALSE)   <- as written in H57  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F57+H$3)+B$10   <- as written in I57  (pattern 3 of 4 in this row)
        values: I=3.690165883
    J  =I57*B$11   <- as written in J57  (pattern 4 of 4 in this row)
        values: J=5.535248825
[58]
    F  entered values: F=42
    G  =F58+$B$16   <- as written in G58  (pattern 1 of 4 in this row)
        values: G=2035
    H  =VLOOKUP(G58,B$16:C1061,2,FALSE)   <- as written in H58  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F58+H$3)+B$10   <- as written in I58  (pattern 3 of 4 in this row)
        values: I=3.628081264
    J  =I58*B$11   <- as written in J58  (pattern 4 of 4 in this row)
        values: J=5.442121896
[59]
    F  entered values: F=43
    G  =F59+$B$16   <- as written in G59  (pattern 1 of 4 in this row)
        values: G=2036
    H  =VLOOKUP(G59,B$16:C1062,2,FALSE)   <- as written in H59  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F59+H$3)+B$10   <- as written in I59  (pattern 3 of 4 in this row)
        values: I=3.567429456
    J  =I59*B$11   <- as written in J59  (pattern 4 of 4 in this row)
        values: J=5.351144184
[60]
    F  entered values: F=44
    G  =F60+$B$16   <- as written in G60  (pattern 1 of 4 in this row)
        values: G=2037
    H  =VLOOKUP(G60,B$16:C1063,2,FALSE)   <- as written in H60  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F60+H$3)+B$10   <- as written in I60  (pattern 3 of 4 in this row)
        values: I=3.508177392
    J  =I60*B$11   <- as written in J60  (pattern 4 of 4 in this row)
        values: J=5.262266088
[61]
    F  entered values: F=45
    G  =F61+$B$16   <- as written in G61  (pattern 1 of 4 in this row)
        values: G=2038
    H  =VLOOKUP(G61,B$16:C1064,2,FALSE)   <- as written in H61  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F61+H$3)+B$10   <- as written in I61  (pattern 3 of 4 in this row)
        values: I=3.450292769
    J  =I61*B$11   <- as written in J61  (pattern 4 of 4 in this row)
        values: J=5.175439153
[62]
    F  entered values: F=46
    G  =F62+$B$16   <- as written in G62  (pattern 1 of 4 in this row)
        values: G=2039
    H  =VLOOKUP(G62,B$16:C1065,2,FALSE)   <- as written in H62  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F62+H$3)+B$10   <- as written in I62  (pattern 3 of 4 in this row)
        values: I=3.393744028
    J  =I62*B$11   <- as written in J62  (pattern 4 of 4 in this row)
        values: J=5.090616042
[63]
    F  entered values: F=47
    G  =F63+$B$16   <- as written in G63  (pattern 1 of 4 in this row)
        values: G=2040
    H  =VLOOKUP(G63,B$16:C1066,2,FALSE)   <- as written in H63  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F63+H$3)+B$10   <- as written in I63  (pattern 3 of 4 in this row)
        values: I=3.338500339
    J  =I63*B$11   <- as written in J63  (pattern 4 of 4 in this row)
        values: J=5.007750509
[64]
    F  entered values: F=48
    G  =F64+$B$16   <- as written in G64  (pattern 1 of 4 in this row)
        values: G=2041
    H  =VLOOKUP(G64,B$16:C1067,2,FALSE)   <- as written in H64  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F64+H$3)+B$10   <- as written in I64  (pattern 3 of 4 in this row)
        values: I=3.284531584
    J  =I64*B$11   <- as written in J64  (pattern 4 of 4 in this row)
        values: J=4.926797376
[65]
    F  entered values: F=49
    G  =F65+$B$16   <- as written in G65  (pattern 1 of 4 in this row)
        values: G=2042
    H  =VLOOKUP(G65,B$16:C1068,2,FALSE)   <- as written in H65  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F65+H$3)+B$10   <- as written in I65  (pattern 3 of 4 in this row)
        values: I=3.23180834
    J  =I65*B$11   <- as written in J65  (pattern 4 of 4 in this row)
        values: J=4.847712509
[66]
    F  entered values: F=50
    G  =F66+$B$16   <- as written in G66  (pattern 1 of 4 in this row)
        values: G=2043
    H  =VLOOKUP(G66,B$16:C1069,2,FALSE)   <- as written in H66  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F66+H$3)+B$10   <- as written in I66  (pattern 3 of 4 in this row)
        values: I=3.180301861
    J  =I66*B$11   <- as written in J66  (pattern 4 of 4 in this row)
        values: J=4.770452792
[67]
    F  entered values: F=51
    G  =F67+$B$16   <- as written in G67  (pattern 1 of 4 in this row)
        values: G=2044
    H  =VLOOKUP(G67,B$16:C1070,2,FALSE)   <- as written in H67  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F67+H$3)+B$10   <- as written in I67  (pattern 3 of 4 in this row)
        values: I=3.129984068
    J  =I67*B$11   <- as written in J67  (pattern 4 of 4 in this row)
        values: J=4.694976102
[68]
    F  entered values: F=52
    G  =F68+$B$16   <- as written in G68  (pattern 1 of 4 in this row)
        values: G=2045
    H  =VLOOKUP(G68,B$16:C1071,2,FALSE)   <- as written in H68  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F68+H$3)+B$10   <- as written in I68  (pattern 3 of 4 in this row)
        values: I=3.080827527
    J  =I68*B$11   <- as written in J68  (pattern 4 of 4 in this row)
        values: J=4.62124129
[69]
    F  entered values: F=53
    G  =F69+$B$16   <- as written in G69  (pattern 1 of 4 in this row)
        values: G=2046
    H  =VLOOKUP(G69,B$16:C1072,2,FALSE)   <- as written in H69  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F69+H$3)+B$10   <- as written in I69  (pattern 3 of 4 in this row)
        values: I=3.032805438
    J  =I69*B$11   <- as written in J69  (pattern 4 of 4 in this row)
        values: J=4.549208157
[70]
    F  entered values: F=54
    G  =F70+$B$16   <- as written in G70  (pattern 1 of 4 in this row)
        values: G=2047
    H  =VLOOKUP(G70,B$16:C1073,2,FALSE)   <- as written in H70  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F70+H$3)+B$10   <- as written in I70  (pattern 3 of 4 in this row)
        values: I=2.98589162
    J  =I70*B$11   <- as written in J70  (pattern 4 of 4 in this row)
        values: J=4.47883743
[71]
    F  entered values: F=55
    G  =F71+$B$16   <- as written in G71  (pattern 1 of 4 in this row)
        values: G=2048
    H  =VLOOKUP(G71,B$16:C1074,2,FALSE)   <- as written in H71  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F71+H$3)+B$10   <- as written in I71  (pattern 3 of 4 in this row)
        values: I=2.940060497
    J  =I71*B$11   <- as written in J71  (pattern 4 of 4 in this row)
        values: J=4.410090745
[72]
    F  entered values: F=56
    G  =F72+$B$16   <- as written in G72  (pattern 1 of 4 in this row)
        values: G=2049
    H  =VLOOKUP(G72,B$16:C1075,2,FALSE)   <- as written in H72  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F72+H$3)+B$10   <- as written in I72  (pattern 3 of 4 in this row)
        values: I=2.89528708
    J  =I72*B$11   <- as written in J72  (pattern 4 of 4 in this row)
        values: J=4.34293062
[73]
    F  entered values: F=57
    G  =F73+$B$16   <- as written in G73  (pattern 1 of 4 in this row)
        values: G=2050
    H  =VLOOKUP(G73,B$16:C1076,2,FALSE)   <- as written in H73  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F73+H$3)+B$10   <- as written in I73  (pattern 3 of 4 in this row)
        values: I=2.851546961
    J  =I73*B$11   <- as written in J73  (pattern 4 of 4 in this row)
        values: J=4.277320441
[74]
    F  entered values: F=58
    G  =F74+$B$16   <- as written in G74  (pattern 1 of 4 in this row)
        values: G=2051
    H  =VLOOKUP(G74,B$16:C1077,2,FALSE)   <- as written in H74  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F74+H$3)+B$10   <- as written in I74  (pattern 3 of 4 in this row)
        values: I=2.808816292
    J  =I74*B$11   <- as written in J74  (pattern 4 of 4 in this row)
        values: J=4.213224437
[75]
    F  entered values: F=59
    G  =F75+$B$16   <- as written in G75  (pattern 1 of 4 in this row)
        values: G=2052
    H  =VLOOKUP(G75,B$16:C1078,2,FALSE)   <- as written in H75  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F75+H$3)+B$10   <- as written in I75  (pattern 3 of 4 in this row)
        values: I=2.767071776
    J  =I75*B$11   <- as written in J75  (pattern 4 of 4 in this row)
        values: J=4.150607665
[76]
    F  entered values: F=60
    G  =F76+$B$16   <- as written in G76  (pattern 1 of 4 in this row)
        values: G=2053
    H  =VLOOKUP(G76,B$16:C1079,2,FALSE)   <- as written in H76  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F76+H$3)+B$10   <- as written in I76  (pattern 3 of 4 in this row)
        values: I=2.726290656
    J  =I76*B$11   <- as written in J76  (pattern 4 of 4 in this row)
        values: J=4.089435984
[77]
    F  entered values: F=61
    G  =F77+$B$16   <- as written in G77  (pattern 1 of 4 in this row)
        values: G=2054
    H  =VLOOKUP(G77,B$16:C1080,2,FALSE)   <- as written in H77  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F77+H$3)+B$10   <- as written in I77  (pattern 3 of 4 in this row)
        values: I=2.686450697
    J  =I77*B$11   <- as written in J77  (pattern 4 of 4 in this row)
        values: J=4.029676046
[78]
    F  entered values: F=62
    G  =F78+$B$16   <- as written in G78  (pattern 1 of 4 in this row)
        values: G=2055
    H  =VLOOKUP(G78,B$16:C1081,2,FALSE)   <- as written in H78  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F78+H$3)+B$10   <- as written in I78  (pattern 3 of 4 in this row)
        values: I=2.647530179
    J  =I78*B$11   <- as written in J78  (pattern 4 of 4 in this row)
        values: J=3.971295269
[79]
    F  entered values: F=63
    G  =F79+$B$16   <- as written in G79  (pattern 1 of 4 in this row)
        values: G=2056
    H  =VLOOKUP(G79,B$16:C1082,2,FALSE)   <- as written in H79  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F79+H$3)+B$10   <- as written in I79  (pattern 3 of 4 in this row)
        values: I=2.609507883
    J  =I79*B$11   <- as written in J79  (pattern 4 of 4 in this row)
        values: J=3.914261825
[80]
    F  entered values: F=64
    G  =F80+$B$16   <- as written in G80  (pattern 1 of 4 in this row)
        values: G=2057
    H  =VLOOKUP(G80,B$16:C1083,2,FALSE)   <- as written in H80  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F80+H$3)+B$10   <- as written in I80  (pattern 3 of 4 in this row)
        values: I=2.572363079
    J  =I80*B$11   <- as written in J80  (pattern 4 of 4 in this row)
        values: J=3.858544619
[81]
    F  entered values: F=65
    G  =F81+$B$16   <- as written in G81  (pattern 1 of 4 in this row)
        values: G=2058
    H  =VLOOKUP(G81,B$16:C1084,2,FALSE)   <- as written in H81  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F81+H$3)+B$10   <- as written in I81  (pattern 3 of 4 in this row)
        values: I=2.536075516
    J  =I81*B$11   <- as written in J81  (pattern 4 of 4 in this row)
        values: J=3.804113275
[82]
    F  entered values: F=66
    G  =F82+$B$16   <- as written in G82  (pattern 1 of 4 in this row)
        values: G=2059
    H  =VLOOKUP(G82,B$16:C1085,2,FALSE)   <- as written in H82  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F82+H$3)+B$10   <- as written in I82  (pattern 3 of 4 in this row)
        values: I=2.500625411
    J  =I82*B$11   <- as written in J82  (pattern 4 of 4 in this row)
        values: J=3.750938117
[83]
    F  entered values: F=67
    G  =F83+$B$16   <- as written in G83  (pattern 1 of 4 in this row)
        values: G=2060
    H  =VLOOKUP(G83,B$16:C1086,2,FALSE)   <- as written in H83  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F83+H$3)+B$10   <- as written in I83  (pattern 3 of 4 in this row)
        values: I=2.465993436
    J  =I83*B$11   <- as written in J83  (pattern 4 of 4 in this row)
        values: J=3.698990154
[84]
    F  entered values: F=68
    G  =F84+$B$16   <- as written in G84  (pattern 1 of 4 in this row)
        values: G=2061
    H  =VLOOKUP(G84,B$16:C1087,2,FALSE)   <- as written in H84  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F84+H$3)+B$10   <- as written in I84  (pattern 3 of 4 in this row)
        values: I=2.432160711
    J  =I84*B$11   <- as written in J84  (pattern 4 of 4 in this row)
        values: J=3.648241066
[85]
    F  entered values: F=69
    G  =F85+$B$16   <- as written in G85  (pattern 1 of 4 in this row)
        values: G=2062
    H  =VLOOKUP(G85,B$16:C1088,2,FALSE)   <- as written in H85  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F85+H$3)+B$10   <- as written in I85  (pattern 3 of 4 in this row)
        values: I=2.399108789
    J  =I85*B$11   <- as written in J85  (pattern 4 of 4 in this row)
        values: J=3.598663183
[86]
    F  entered values: F=70
    G  =F86+$B$16   <- as written in G86  (pattern 1 of 4 in this row)
        values: G=2063
    H  =VLOOKUP(G86,B$16:C1089,2,FALSE)   <- as written in H86  (pattern 2 of 4 in this row)
        values: H=#N/A
    I  =exp(G$3*F86+H$3)+B$10   <- as written in I86  (pattern 3 of 4 in this row)
        values: I=2.366819651
    J  =I86*B$11   <- as written in J86  (pattern 4 of 4 in this row)
        values: J=3.550229477
```
