# Vouchers U5s per HH

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Estimated average # of U5 children per target HH" | C="Calc"
    B  =(1*(1-sum(B11,B16,B22))+(B11*B13)+(B16*B19)+(B22*B26))   <- as written in B1  fmt 0.0
        values: B=1.226654798
[3] A="Stats for calculations"
[4] A="U5 aged cutoff (months)"
    B  =5*12   <- as written in B4
        values: B=60
[5] A="Average age of targeted U5 child in target HH (months)" | C="Guess, assumes normal distribution"
    B  =2.5*12   <- as written in B5
        values: B=30
[6] A="Of women with 2+ children, average median birth interval (months)" | C="Calc"
    B  =average(N30:N70)   <- as written in B6
        values: B=36.1
[7] A="Women with 1 child (% of total women)" | C="Calc"
    B  =average(D30:D70)/100   <- as written in B7  fmt 0%
        values: B=0.1494634146
[8] A="Women with 2+ children (% of total women)" | C="Calc"
    B  =(average(E30:E70)+average(F30:F70)+average(G30:G70)+average(H30:H70)+average(I30:I70)+average(J30:J70)+average(K30:K70)+average(L30:L70)+average(M30:M70))/100   <- as written in B8  fmt 0%
        values: B=0.570902439
[9] A="2-child HH"
[10] A="Women with 2 children (% of total women)" | C="Calc"
    B  =(average(E$30:E$70)/100)   <- as written in B10  fmt 0%
        values: B=0.1350731707
[11] A="Women with 2 children (as a % women with 1+ children)" | C="Calc"
    B  =B10/sum(B$7,B$8)   <- as written in B11  fmt 0%
        values: B=0.1875063484
[12] A="Of women with 2 children, likelihood of second child also being U5" | C="Calc, assumes normal distribution"
    B  =NORMDIST(B$4,average(O$30:O$70),stdev(O$30:O$70),1)   <- as written in B12  fmt 0.0%
        values: B=0.2858473723
[13] A="Of women with 2 children, average # of U5 children" | C="Calc"
    B  =1+1*B12   <- as written in B13  fmt 0.00
        values: B=1.285847372
[14] A="3-child HH"
[15] A="Women with 3 children (% of total women)" | C="Calc"
    B  =(average(F$30:F$70)/100)   <- as written in B15  fmt 0%
        values: B=0.1140243902
[16] A="Women with 3 children (as a % women with 1+ children)" | C="Calc"
    B  =B15/sum(B$7,B$8)   <- as written in B16  fmt 0%
        values: B=0.1582867784
[17] A="Of women with 3 children, likelihood of second child also being U5" | C="Calc"
    B  =NORMDIST(B$4,average(O$30:O$70),stdev(O$30:O$70),1)   <- as written in B17  fmt 0.0%
        values: B=0.2858473723
[18] A="Of women with 3 children, likelihood of third child also being U5" | C="Calc, assumes normal distribution"
    B  =NORMDIST(B$4,average(P$30:P$70),stdev(P$30:P$70),1)   <- as written in B18  fmt 0.00%
        values: B=0.0001913932629
[19] A="Of women with 3 children, average # of U5 children" | C="Calc"
    B  =1+1*B17+1*B18   <- as written in B19  fmt 0.00
        values: B=1.286038766
[20] A="4+-child HH"
[21] A="Women with 4+ children (% of total women)" | C="Calc"
    B  =(average(G$30:G$70)+average(H$30:H$70)+average(I$30:I$70)+average(J$30:J$70)+average(K$30:K$70)+average(L$30:L$70)+average(M$30:M$70))/100   <- as written in B21  fmt 0%
        values: B=0.321804878
[22] A="Women with 4+ children (as a % women with 1+ children)" | C="Calc"
    B  =B21/sum(B$7,B$8)   <- as written in B22  fmt 0%
        values: B=0.4467242255
[23] A="Of women with 4 children, likelihood of second child also being U5" | C="Calc"
    B  =NORMDIST(B$4,average(O$30:O$70),stdev(O$30:O$70),1)   <- as written in B23  fmt 0.0%
        values: B=0.2858473723
[24] A="Of women with 4 children, likelihood of third child also being U5" | C="Calc"
    B  =NORMDIST(B$4,average(P$30:P$70),stdev(P$30:P$70),1)   <- as written in B24  fmt 0.00%
        values: B=0.0001913932629
[25] A="Of women with 4 children, likelihood of fourth+ child also being U5" | C="Estimated zero value"
    B  entered values: B=0  fmt 0%
[26] A="Of women with 4 children, average # of U5 children" | C="Calc"
    B  =1+1*B23+1*B24+1*B25   <- as written in B26  fmt 0.00
        values: B=1.286038766
[28] A="Source: Data are from DHS' STAT Compiler. There is no direct URL to this data pull. Data were compiled by selecting indicators (1) "median birth interval (months)" and (2) "women with [x] children ever born" for all countries in Sub-Saharan Africa, filtered by most recent survey only."
[29] A="Country" | B="Survey" | C="Women with no children ever born" | D="Women with 1 child ever born" | E="Women with 2 children ever born" | F="Women with 3 children ever born" | G="Women with 4 children ever born" | H="Women with 5 children ever born" | I="Women with 6 children ever born" | J="Women with 7 children ever born" | K="Women with 8 children ever born" | L="Women with 9 children ever born" | M="Women with 10+ children ever born" | N="Median birth interval (months)" | O="Estimated aged of 2nd child (months)" | P="Estimated aged of 3rd child (months)"
[30] A="Angola" | B="2015-16 DHS"
    C:N  entered values: C=24.9, D=15.1, E=13.5, F=11.7, G=9.4, H=7.6, I=6.4, J=4.4, K=3.1, L=1.9, M=2.1, N=30.8
    O  =N30+B$5   <- as written in O30  (pattern 1 of 2 in this row)
        values: O=60.8
    P  =O30+$N30   <- as written in P30  (pattern 2 of 2 in this row)
        values: P=91.6
[31] A="Benin" | B="2017-18 DHS"
    C:N  entered values: C=26, D=13, E=12.3, F=11.6, G=10.7, H=8.6, I=6.6, J=4.9, K=3.2, L=1.6, M=1.5, N=34.1
    O  =N31+B$5   <- as written in O31  (pattern 1 of 2 in this row)
        values: O=64.1
    P  =O31+$N31   <- as written in P31  (pattern 2 of 2 in this row)
        values: P=98.2
[32] A="Botswana" | B="1988 DHS"
    C:N  entered values: C=24.4, D=19.2, E=14.4, F=11.8, G=9.2, H=6.9, I=5.3, J=3.4, K=2.4, L=1.7, M=1.3, N=36
    O  =N32+B$5   <- as written in O32  (pattern 1 of 2 in this row)
        values: O=66
    P  =O32+$N32   <- as written in P32  (pattern 2 of 2 in this row)
        values: P=102
[33] A="Burkina Faso" | B="2017-18 MIS"
    C:M  entered values: C=21.9, D=12.2, E=12.5, F=11.8, G=11.4, H=9.7, I=7.5, J=5.8, K=3.4, L=2.1, M=1.7
[34] A="Burundi" | B="2016-17 DHS"
    C:N  entered values: C=34.2, D=10.2, E=10.5, F=10.3, G=8.6, H=8, I=6.4, J=4.8, K=3.4, L=1.9, M=1.8, N=33.8
    O  =N34+B$5   <- as written in O34  (pattern 1 of 2 in this row)
        values: O=63.8
    P  =O34+$N34   <- as written in P34  (pattern 2 of 2 in this row)
        values: P=97.6
[35] A="Cameroon" | B="2018 DHS"
    C:N  entered values: C=30.4, D=14.8, E=12.5, F=11, G=9.3, H=7.1, I=5.3, J=3.8, K=2.3, L=1.7, M=1.8, N=31.2
    O  =N35+B$5   <- as written in O35  (pattern 1 of 2 in this row)
        values: O=61.2
    P  =O35+$N35   <- as written in P35  (pattern 2 of 2 in this row)
        values: P=92.4
[36] A="Central African Republic" | B="1994-95 DHS"
    C:N  entered values: C=25.1, D=16.3, E=13.4, F=10.8, G=8.5, H=7.3, I=5.6, J=4.6, K=2.9, L=2.4, M=2.9, N=30.6
    O  =N36+B$5   <- as written in O36  (pattern 1 of 2 in this row)
        values: O=60.6
    P  =O36+$N36   <- as written in P36  (pattern 2 of 2 in this row)
        values: P=91.2
[37] A="Chad" | B="2014-15 DHS"
    C:N  entered values: C=20.2, D=10.1, E=9.8, F=10.2, G=9.5, H=8.5, I=8.4, J=6.7, K=6.6, L=4.1, M=5.8, N=29.3
    O  =N37+B$5   <- as written in O37  (pattern 1 of 2 in this row)
        values: O=59.3
    P  =O37+$N37   <- as written in P37  (pattern 2 of 2 in this row)
        values: P=88.6
[38] A="Comoros" | B="2012 DHS"
    C:N  entered values: C=44.8, D=10.3, E=9.1, F=8.8, G=7.6, H=5.7, I=4.5, J=3.4, K=2.7, L=1.4, M=1.7, N=31
    O  =N38+B$5   <- as written in O38  (pattern 1 of 2 in this row)
        values: O=61
    P  =O38+$N38   <- as written in P38  (pattern 2 of 2 in this row)
        values: P=92
[39] A="Congo" | B="2011-12 DHS"
    C:N  entered values: C=23.4, D=18.1, E=16.2, F=13.6, G=10.2, H=7.2, I=4.9, J=2.8, K=1.7, L=0.9, M=0.8, N=38.8
    O  =N39+B$5   <- as written in O39  (pattern 1 of 2 in this row)
        values: O=68.8
    P  =O39+$N39   <- as written in P39  (pattern 2 of 2 in this row)
        values: P=107.6
[40] A="Congo Democratic Republic" | B="2013-14 DHS"
    C:N  entered values: C=26.2, D=13.6, E=12.1, F=10.1, G=9.4, H=7.6, I=6.3, J=5.4, K=3.8, L=2.6, M=3.1, N=30.4
    O  =N40+B$5   <- as written in O40  (pattern 1 of 2 in this row)
        values: O=60.4
    P  =O40+$N40   <- as written in P40  (pattern 2 of 2 in this row)
        values: P=90.8
[41] A="Cote d'Ivoire" | B="2011-12 DHS"
    C:N  entered values: C=26.7, D=16, E=14.2, F=10.9, G=8.9, H=7.6, I=5.7, J=3.5, K=2.7, L=2, M=1.8, N=36.8
    O  =N41+B$5   <- as written in O41  (pattern 1 of 2 in this row)
        values: O=66.8
    P  =O41+$N41   <- as written in P41  (pattern 2 of 2 in this row)
        values: P=103.6
[42] A="Eritrea" | B="2002 DHS"
    C:N  entered values: C=33.2, D=12.4, E=11.5, F=10.2, G=8.4, H=6.4, I=6, J=4.2, K=3.3, L=2.2, M=2.1, N=33.6
    O  =N42+B$5   <- as written in O42  (pattern 1 of 2 in this row)
        values: O=63.6
    P  =O42+$N42   <- as written in P42  (pattern 2 of 2 in this row)
        values: P=97.2
[43] A="Eswatini" | B="2006-07 DHS"
    C:N  entered values: C=30.1, D=19.3, E=15.2, F=10.7, G=7.3, H=5.5, I=4.4, J=2.8, K=2.2, L=1.3, M=1.4, N=37.9
    O  =N43+B$5   <- as written in O43  (pattern 1 of 2 in this row)
        values: O=67.9
    P  =O43+$N43   <- as written in P43  (pattern 2 of 2 in this row)
        values: P=105.8
[44] A="Ethiopia" | B="2016 DHS"
    C:N  entered values: C=32.5, D=11.6, E=10.2, F=9.6, G=8.2, H=7.8, I=5.9, J=5.6, K=4.1, L=2.4, M=2.2, N=34.5
    O  =N44+B$5   <- as written in O44  (pattern 1 of 2 in this row)
        values: O=64.5
    P  =O44+$N44   <- as written in P44  (pattern 2 of 2 in this row)
        values: P=99
[45] A="Gabon" | B="2012 DHS"
    C:N  entered values: C=29.1, D=19.6, E=15.5, F=10.9, G=8.7, H=5.5, I=3.9, J=2.5, K=1.8, L=1, M=1.3, N=37.6
    O  =N45+B$5   <- as written in O45  (pattern 1 of 2 in this row)
        values: O=67.6
    P  =O45+$N45   <- as written in P45  (pattern 2 of 2 in this row)
        values: P=105.2
[46] A="Gambia" | B="2013 DHS"
    C:N  entered values: C=33.7, D=13.3, E=11.5, F=9.9, G=8.1, H=7.3, I=5.9, J=4.3, K=2.9, L=1.7, M=1.3, N=34.2
    O  =N46+B$5   <- as written in O46  (pattern 1 of 2 in this row)
        values: O=64.2
    P  =O46+$N46   <- as written in P46  (pattern 2 of 2 in this row)
        values: P=98.4
[47] A="Ghana" | B="2019 MIS"
    C:M  entered values: C=31, D=14.7, E=14.7, F=11.9, G=10.6, H=6.6, I=4, J=2.6, K=1.7, L=1.2, M=0.9
[48] A="Guinea" | B="2018 DHS"
    C:N  entered values: C=29.3, D=13.5, E=12.4, F=12.4, G=10.1, H=8.2, I=5.6, J=3.7, K=2.5, L=1.2, M=1.1, N=35.7
    O  =N48+B$5   <- as written in O48  (pattern 1 of 2 in this row)
        values: O=65.7
    P  =O48+$N48   <- as written in P48  (pattern 2 of 2 in this row)
        values: P=101.4
[49] A="Kenya" | B="2015 MIS"
    C:M  entered values: C=25.7, D=17, E=15.7, F=13.8, G=9.9, H=6.8, I=4.8, J=2.4, K=1.7, L=1, M=1.1
[50] A="Lesotho" | B="2014 DHS"
    C:N  entered values: C=31.4, D=21.8, E=19.3, F=12.4, G=6.8, H=3.9, I=2.1, J=1.1, K=0.6, L=0.3, M=0.3, N=45.8
    O  =N50+B$5   <- as written in O50  (pattern 1 of 2 in this row)
        values: O=75.8
    P  =O50+$N50   <- as written in P50  (pattern 2 of 2 in this row)
        values: P=121.6
[51] A="Liberia" | B="2016 MIS"
    C:M  entered values: C=21.3, D=18, E=14.5, F=11.9, G=8.6, H=7.9, I=5.1, J=4.5, K=2.9, L=1.9, M=3.3
[52] A="Madagascar" | B="2016 MIS"
    C:M  entered values: C=21.7, D=19.3, E=16.3, F=13, G=10.1, H=6.9, I=4.3, J=3, K=2.1, L=1.3, M=1.8
[53] A="Malawi" | B="2017 MIS"
    C:M  entered values: C=21.9, D=16.3, E=14.4, F=12.9, G=10.6, H=8.4, I=5.7, J=4.1, K=3.2, L=1.3, M=1.3
[54] A="Mali" | B="2018 DHS"
    C:N  entered values: C=20.5, D=13.3, E=12.1, F=11.1, G=10.6, H=9, I=7.4, J=5.5, K=4.1, L=3, M=3.3, N=32.1
    O  =N54+B$5   <- as written in O54  (pattern 1 of 2 in this row)
        values: O=62.1
    P  =O54+$N54   <- as written in P54  (pattern 2 of 2 in this row)
        values: P=94.2
[55] A="Mauritania" | B="2000-01 DHS"
    C:N  entered values: C=38.2, D=10.6, E=10, F=8.6, G=7.9, H=6.5, I=5.3, J=4.8, K=3.4, L=1.9, M=2.7, N=35
    O  =N55+B$5   <- as written in O55  (pattern 1 of 2 in this row)
        values: O=65
    P  =O55+$N55   <- as written in P55  (pattern 2 of 2 in this row)
        values: P=100
[56] A="Mozambique" | B="2018 MIS"
    C:M  entered values: C=19.5, D=16, E=14.3, F=13.3, G=9.8, H=8.6, I=5.9, J=4.5, K=2.8, L=2.5, M=2.9
[57] A="Namibia" | B="2013 DHS"
    C:N  entered values: C=32.2, D=20.4, E=17.5, F=12.4, G=7.3, H=4.3, I=2.7, J=1.5, K=1.1, L=0.3, M=0.4, N=45.1
    O  =N57+B$5   <- as written in O57  (pattern 1 of 2 in this row)
        values: O=75.1
    P  =O57+$N57   <- as written in P57  (pattern 2 of 2 in this row)
        values: P=120.2
[58] A="Niger" | B="2012 DHS"
    C:N  entered values: C=15.2, D=10.1, E=10.9, F=10.6, G=10.2, H=9.7, I=8.8, J=7.6, K=5.8, L=4.6, M=6.6, N=30.9
    O  =N58+B$5   <- as written in O58  (pattern 1 of 2 in this row)
        values: O=60.9
    P  =O58+$N58   <- as written in P58  (pattern 2 of 2 in this row)
        values: P=91.8
[59] A="Nigeria" | B="2018 DHS"
    C:N  entered values: C=28.4, D=11.3, E=11.8, F=10.7, G=9.4, H=8.2, I=6.4, J=4.7, K=3.4, L=2.3, M=3.5, N=30.9
    O  =N59+B$5   <- as written in O59  (pattern 1 of 2 in this row)
        values: O=60.9
    P  =O59+$N59   <- as written in P59  (pattern 2 of 2 in this row)
        values: P=91.8
[60] A="Rwanda" | B="2017 MIS"
    C:M  entered values: C=32.6, D=14.5, E=13.9, F=11.2, G=9, H=6.5, I=5.1, J=3.2, K=2, L=1.1, M=0.9
    O  =N60+B$5   <- as written in O60
        values: O=30
    N  EMPTY (no value, no formula)
[61] A="Sao Tome and Principe" | B="2008-09 DHS"
    C:N  entered values: C=25.5, D=13.2, E=14.6, F=13.5, G=11.7, H=7.4, I=4.8, J=3.8, K=2.3, L=1.4, M=1.8, N=44.2
    O  =N61+B$5   <- as written in O61  (pattern 1 of 2 in this row)
        values: O=74.2
    P  =O61+$N61   <- as written in P61  (pattern 2 of 2 in this row)
        values: P=118.4
[62] A="Senegal" | B="2019 DHS"
    C:N  entered values: C=36.7, D=13.9, E=11.5, F=9.2, G=8.4, H=6.4, I=5.2, J=3.8, K=2.4, L=1.4, M=1.2, N=36.6
    O  =N62+B$5   <- as written in O62  (pattern 1 of 2 in this row)
        values: O=66.6
    P  =O62+$N62   <- as written in P62  (pattern 2 of 2 in this row)
        values: P=103.2
[63] A="Sierra Leone" | B="2019 DHS"
    C:N  entered values: C=26.4, D=15.9, E=14.2, F=12.3, G=10, H=7.9, I=5.5, J=3.7, K=2, L=1.2, M=0.9, N=39.5
    O  =N63+B$5   <- as written in O63  (pattern 1 of 2 in this row)
        values: O=69.5
    P  =O63+$N63   <- as written in P63  (pattern 2 of 2 in this row)
        values: P=109
[64] A="South Africa" | B="2016 DHS"
    C:N  entered values: C=27.7, D=24.3, E=23.2, F=14.1, G=6.2, H=2.7, I=1, J=0.4, K=0.3, L=0.1, M=0.1, N=55.3
    O  =N64+B$5   <- as written in O64  (pattern 1 of 2 in this row)
        values: O=85.3
    P  =O64+$N64   <- as written in P64  (pattern 2 of 2 in this row)
        values: P=140.6
[65] A="Sudan" | B="1989-90 DHS"
    C:N  entered values: C=45.8, D=8.1, E=6.9, F=6.7, G=6.1, H=5.7, I=4.6, J=4.2, K=3.8, L=3.2, M=5, N=29.3
    O  =N65+B$5   <- as written in O65  (pattern 1 of 2 in this row)
        values: O=59.3
    P  =O65+$N65   <- as written in P65  (pattern 2 of 2 in this row)
        values: P=88.6
[66] A="Tanzania" | B="2017 MIS"
    C:M  entered values: C=24.5, D=15.6, E=14.3, F=11.5, G=10.2, H=7.7, I=5.3, J=4, K=2.9, L=1.8, M=2.1
[67] A="Togo" | B="2017 MIS"
    C:M  entered values: C=25.3, D=15.2, E=13.2, F=11.7, G=11.1, H=8.1, I=5.8, J=4.4, K=2.6, L=1.4, M=1.2
[68] A="Uganda" | B="2018-19 MIS"
    C:M  entered values: C=27.4, D=12.2, E=11.8, F=10.5, G=9.3, H=7.8, I=6.3, J=4.7, K=3.9, L=2.4, M=3.7
[69] A="Zambia" | B="2018 DHS"
    C:N  entered values: C=24.6, D=16.8, E=13.8, F=11.5, G=9.5, H=7.4, I=6, J=4.4, K=2.8, L=1.4, M=1.8, N=38.3
    O  =N69+B$5   <- as written in O69  (pattern 1 of 2 in this row)
        values: O=68.3
    P  =O69+$N69   <- as written in P69  (pattern 2 of 2 in this row)
        values: P=106.6
[70] A="Zimbabwe" | B="2015 DHS"
    C:N  entered values: C=26.6, D=15.7, E=18.1, F=16.4, G=11.1, H=5.9, I=3.3, J=1.4, K=0.7, L=0.3, M=0.4, N=43.7
    O  =N70+B$5   <- as written in O70  (pattern 1 of 2 in this row)
        values: O=73.7
    P  =O70+$N70   <- as written in P70  (pattern 2 of 2 in this row)
        values: P=117.4
```
