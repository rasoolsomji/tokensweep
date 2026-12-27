# Impacts at the country level

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Value" | C="Notes"
[2] A="Impact of one pp increase in GDP taking midpoint of Easterlin regressions"
    B  =average('Easterlin Regressions'!B4:C4)   <- as written in B2
        values: B=0.0017
[3] A="Impact of income doubling on LS taking midpoint of Easterlin regressions"
    B  =average('Easterlin Regressions'!B5:C5)   <- as written in B3  fmt 0.00
        values: B=0.1207799382
[4] A="Impact of Givedirectly"
    B  ='HLI Guesstimate'!B7   <- as written in B4  fmt 0.00
        values: B=0.1413953488
[5] A="Approximate Impact of StrongMinds and AMF as multiple of Givedirectly" | C="https://www.happierlivesinstitute.org/report/strongminds-cost-effectiveness-analysis/"
    B  entered values: B=10
[6] A="Cost of GiveDirectly per income doubling" | C="1/"Units of Value Generated per dollar spent" in Givewell GiveDirectly CEA sheet"
    B  =1/0.0034   <- as written in B6  fmt "$"#,##0.00
        values: B=294.1176471
[7] A="Cost of Strongminds per benefit equivalent to income doubling" | C="Calculation"
    B  =B6/B5   <- as written in B7  fmt "$"#,##0.00
        values: B=29.41176471
[9] A="Scaling up Easterlin results to the country level"
[10] A="population" | C="Population of Ethiopia"
    B  entered values: B=115000000  fmt #,##0
[11] A="Discount rate" | C="GiveWell CEA sheet"
    B  entered values: B=0.04
[12] A="Average number of years between growth intervention and the beginning of long-term benefits" [note] | C="GiveWell CEA sheet"
    B  entered values: B=8  fmt #,##0
[13] A="Duration of long-term benefits of growth (in years)" [note] | C="GiveWell CEA sheet"
    B  entered values: B=40  fmt #,##0
[15] A="Year"
[16]
    A  entered values: A=1
    B  =ln(1+(((1.03/1.02)^A16-1)/((1+B$11)^(B$12+A16))))   <- as written in B16
        values: B=0.006864490632
[17]
    A  =A16+1   <- as written in A17  (pattern 1 of 2 in this row)
        values: A=2
    B  =ln(1+(((1.03/1.02)^A17-1)/((1+B$11)^(B$12+A17))))   <- as written in B17  (pattern 2 of 2 in this row)
        values: B=0.0132234726
[18]
    A  =A17+1   <- as written in A18  (pattern 1 of 2 in this row)
        values: A=3
    B  =ln(1+(((1.03/1.02)^A18-1)/((1+B$11)^(B$12+A18))))   <- as written in B18  (pattern 2 of 2 in this row)
        values: B=0.01910948586
[19]
    A  =A18+1   <- as written in A19  (pattern 1 of 2 in this row)
        values: A=4
    B  =ln(1+(((1.03/1.02)^A19-1)/((1+B$11)^(B$12+A19))))   <- as written in B19  (pattern 2 of 2 in this row)
        values: B=0.02455266905
[20]
    A  =A19+1   <- as written in A20  (pattern 1 of 2 in this row)
        values: A=5
    B  =ln(1+(((1.03/1.02)^A20-1)/((1+B$11)^(B$12+A20))))   <- as written in B20  (pattern 2 of 2 in this row)
        values: B=0.02958098295
[21]
    A  =A20+1   <- as written in A21  (pattern 1 of 2 in this row)
        values: A=6
    B  =ln(1+(((1.03/1.02)^A21-1)/((1+B$11)^(B$12+A21))))   <- as written in B21  (pattern 2 of 2 in this row)
        values: B=0.03422040815
[22]
    A  =A21+1   <- as written in A22  (pattern 1 of 2 in this row)
        values: A=7
    B  =ln(1+(((1.03/1.02)^A22-1)/((1+B$11)^(B$12+A22))))   <- as written in B22  (pattern 2 of 2 in this row)
        values: B=0.03849512063
[23]
    A  =A22+1   <- as written in A23  (pattern 1 of 2 in this row)
        values: A=8
    B  =ln(1+(((1.03/1.02)^A23-1)/((1+B$11)^(B$12+A23))))   <- as written in B23  (pattern 2 of 2 in this row)
        values: B=0.04242764796
[24]
    A  =A23+1   <- as written in A24  (pattern 1 of 2 in this row)
        values: A=9
    B  =ln(1+(((1.03/1.02)^A24-1)/((1+B$11)^(B$12+A24))))   <- as written in B24  (pattern 2 of 2 in this row)
        values: B=0.04603900887
[25]
    A  =A24+1   <- as written in A25  (pattern 1 of 2 in this row)
        values: A=10
    B  =ln(1+(((1.03/1.02)^A25-1)/((1+B$11)^(B$12+A25))))   <- as written in B25  (pattern 2 of 2 in this row)
        values: B=0.04934883799
[26]
    A  =A25+1   <- as written in A26  (pattern 1 of 2 in this row)
        values: A=11
    B  =ln(1+(((1.03/1.02)^A26-1)/((1+B$11)^(B$12+A26))))   <- as written in B26  (pattern 2 of 2 in this row)
        values: B=0.05237549797
[27]
    A  =A26+1   <- as written in A27  (pattern 1 of 2 in this row)
        values: A=12
    B  =ln(1+(((1.03/1.02)^A27-1)/((1+B$11)^(B$12+A27))))   <- as written in B27  (pattern 2 of 2 in this row)
        values: B=0.05513618015
[28]
    A  =A27+1   <- as written in A28  (pattern 1 of 2 in this row)
        values: A=13
    B  =ln(1+(((1.03/1.02)^A28-1)/((1+B$11)^(B$12+A28))))   <- as written in B28  (pattern 2 of 2 in this row)
        values: B=0.05764699543
[29]
    A  =A28+1   <- as written in A29  (pattern 1 of 2 in this row)
        values: A=14
    B  =ln(1+(((1.03/1.02)^A29-1)/((1+B$11)^(B$12+A29))))   <- as written in B29  (pattern 2 of 2 in this row)
        values: B=0.05992305632
[30]
    A  =A29+1   <- as written in A30  (pattern 1 of 2 in this row)
        values: A=15
    B  =ln(1+(((1.03/1.02)^A30-1)/((1+B$11)^(B$12+A30))))   <- as written in B30  (pattern 2 of 2 in this row)
        values: B=0.06197855124
[31]
    A  =A30+1   <- as written in A31  (pattern 1 of 2 in this row)
        values: A=16
    B  =ln(1+(((1.03/1.02)^A31-1)/((1+B$11)^(B$12+A31))))   <- as written in B31  (pattern 2 of 2 in this row)
        values: B=0.06382681199
[32]
    A  =A31+1   <- as written in A32  (pattern 1 of 2 in this row)
        values: A=17
    B  =ln(1+(((1.03/1.02)^A32-1)/((1+B$11)^(B$12+A32))))   <- as written in B32  (pattern 2 of 2 in this row)
        values: B=0.06548037496
[33]
    A  =A32+1   <- as written in A33  (pattern 1 of 2 in this row)
        values: A=18
    B  =ln(1+(((1.03/1.02)^A33-1)/((1+B$11)^(B$12+A33))))   <- as written in B33  (pattern 2 of 2 in this row)
        values: B=0.06695103709
[34]
    A  =A33+1   <- as written in A34  (pattern 1 of 2 in this row)
        values: A=19
    B  =ln(1+(((1.03/1.02)^A34-1)/((1+B$11)^(B$12+A34))))   <- as written in B34  (pattern 2 of 2 in this row)
        values: B=0.06824990673
[35]
    A  =A34+1   <- as written in A35  (pattern 1 of 2 in this row)
        values: A=20
    B  =ln(1+(((1.03/1.02)^A35-1)/((1+B$11)^(B$12+A35))))   <- as written in B35  (pattern 2 of 2 in this row)
        values: B=0.06938745033
[36]
    A  =A35+1   <- as written in A36  (pattern 1 of 2 in this row)
        values: A=21
    B  =ln(1+(((1.03/1.02)^A36-1)/((1+B$11)^(B$12+A36))))   <- as written in B36  (pattern 2 of 2 in this row)
        values: B=0.07037353508
[37]
    A  =A36+1   <- as written in A37  (pattern 1 of 2 in this row)
        values: A=22
    B  =ln(1+(((1.03/1.02)^A37-1)/((1+B$11)^(B$12+A37))))   <- as written in B37  (pattern 2 of 2 in this row)
        values: B=0.07121746807
[38]
    A  =A37+1   <- as written in A38  (pattern 1 of 2 in this row)
        values: A=23
    B  =ln(1+(((1.03/1.02)^A38-1)/((1+B$11)^(B$12+A38))))   <- as written in B38  (pattern 2 of 2 in this row)
        values: B=0.07192803234
[39]
    A  =A38+1   <- as written in A39  (pattern 1 of 2 in this row)
        values: A=24
    B  =ln(1+(((1.03/1.02)^A39-1)/((1+B$11)^(B$12+A39))))   <- as written in B39  (pattern 2 of 2 in this row)
        values: B=0.07251351995
[40]
    A  =A39+1   <- as written in A40  (pattern 1 of 2 in this row)
        values: A=25
    B  =ln(1+(((1.03/1.02)^A40-1)/((1+B$11)^(B$12+A40))))   <- as written in B40  (pattern 2 of 2 in this row)
        values: B=0.07298176261
[41]
    A  =A40+1   <- as written in A41  (pattern 1 of 2 in this row)
        values: A=26
    B  =ln(1+(((1.03/1.02)^A41-1)/((1+B$11)^(B$12+A41))))   <- as written in B41  (pattern 2 of 2 in this row)
        values: B=0.07334015984
[42]
    A  =A41+1   <- as written in A42  (pattern 1 of 2 in this row)
        values: A=27
    B  =ln(1+(((1.03/1.02)^A42-1)/((1+B$11)^(B$12+A42))))   <- as written in B42  (pattern 2 of 2 in this row)
        values: B=0.07359570508
[43]
    A  =A42+1   <- as written in A43  (pattern 1 of 2 in this row)
        values: A=28
    B  =ln(1+(((1.03/1.02)^A43-1)/((1+B$11)^(B$12+A43))))   <- as written in B43  (pattern 2 of 2 in this row)
        values: B=0.07375500988
[44]
    A  =A43+1   <- as written in A44  (pattern 1 of 2 in this row)
        values: A=29
    B  =ln(1+(((1.03/1.02)^A44-1)/((1+B$11)^(B$12+A44))))   <- as written in B44  (pattern 2 of 2 in this row)
        values: B=0.0738243263
[45]
    A  =A44+1   <- as written in A45  (pattern 1 of 2 in this row)
        values: A=30
    B  =ln(1+(((1.03/1.02)^A45-1)/((1+B$11)^(B$12+A45))))   <- as written in B45  (pattern 2 of 2 in this row)
        values: B=0.0738095677
[46]
    A  =A45+1   <- as written in A46  (pattern 1 of 2 in this row)
        values: A=31
    B  =ln(1+(((1.03/1.02)^A46-1)/((1+B$11)^(B$12+A46))))   <- as written in B46  (pattern 2 of 2 in this row)
        values: B=0.07371632818
[47]
    A  =A46+1   <- as written in A47  (pattern 1 of 2 in this row)
        values: A=32
    B  =ln(1+(((1.03/1.02)^A47-1)/((1+B$11)^(B$12+A47))))   <- as written in B47  (pattern 2 of 2 in this row)
        values: B=0.0735499005
[48]
    A  =A47+1   <- as written in A48  (pattern 1 of 2 in this row)
        values: A=33
    B  =ln(1+(((1.03/1.02)^A48-1)/((1+B$11)^(B$12+A48))))   <- as written in B48  (pattern 2 of 2 in this row)
        values: B=0.07331529298
[49]
    A  =A48+1   <- as written in A49  (pattern 1 of 2 in this row)
        values: A=34
    B  =ln(1+(((1.03/1.02)^A49-1)/((1+B$11)^(B$12+A49))))   <- as written in B49  (pattern 2 of 2 in this row)
        values: B=0.07301724515
[50]
    A  =A49+1   <- as written in A50  (pattern 1 of 2 in this row)
        values: A=35
    B  =ln(1+(((1.03/1.02)^A50-1)/((1+B$11)^(B$12+A50))))   <- as written in B50  (pattern 2 of 2 in this row)
        values: B=0.07266024241
[51]
    A  =A50+1   <- as written in A51  (pattern 1 of 2 in this row)
        values: A=36
    B  =ln(1+(((1.03/1.02)^A51-1)/((1+B$11)^(B$12+A51))))   <- as written in B51  (pattern 2 of 2 in this row)
        values: B=0.07224852978
[52]
    A  =A51+1   <- as written in A52  (pattern 1 of 2 in this row)
        values: A=37
    B  =ln(1+(((1.03/1.02)^A52-1)/((1+B$11)^(B$12+A52))))   <- as written in B52  (pattern 2 of 2 in this row)
        values: B=0.07178612472
[53]
    A  =A52+1   <- as written in A53  (pattern 1 of 2 in this row)
        values: A=38
    B  =ln(1+(((1.03/1.02)^A53-1)/((1+B$11)^(B$12+A53))))   <- as written in B53  (pattern 2 of 2 in this row)
        values: B=0.07127682919
[54]
    A  =A53+1   <- as written in A54  (pattern 1 of 2 in this row)
        values: A=39
    B  =ln(1+(((1.03/1.02)^A54-1)/((1+B$11)^(B$12+A54))))   <- as written in B54  (pattern 2 of 2 in this row)
        values: B=0.07072424098
[55]
    A  =A54+1   <- as written in A55  (pattern 1 of 2 in this row)
        values: A=40
    B  =ln(1+(((1.03/1.02)^A55-1)/((1+B$11)^(B$12+A55))))   <- as written in B55  (pattern 2 of 2 in this row)
        values: B=0.07013176434
[57] A="Present value of total gdp increase in ln units per person"
    B  =sum(B16:B55)   <- as written in B57
        values: B=2.374583572
[58] A="Income Doublings for total popluation" | C="calculation"
    B  =B10*B57/ln(2)   <- as written in B58  fmt #,##0
        values: B=393966993.5
[59] A="Spending to get equivalent value from Strongminds" | C="calculation"
    B  =B7*B58*B3/B4   <- as written in B59  fmt "$"#,##0.00
        values: B=9897843907
```
