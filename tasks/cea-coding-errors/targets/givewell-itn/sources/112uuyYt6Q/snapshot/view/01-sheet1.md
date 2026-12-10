# Sheet1

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1]
    A  =HYPERLINK("https://docs.google.com/spreadsheets/d/112uuyYt6QLRZuJojwz6fHv4JQ-GHNeIpiT-SauY3kmM/copy","Click here to make an editable copy of this sheet")   <- as written in A1
        values: A=Click here to make an editable copy of t…
[2] A="Input" | B="Value" | C="Note (hover cursor over)"
[3] A="Average number of wage earners per household" | C="Sheet explanation" [note]
    B  entered values: B=2
[4] A="Average number of dependents per household"
    B  entered values: B=2.5
[5] A="Average years before dependents leave household"
    B  entered values: B=18
[6] A="Discount rate"
    B  entered values: B=0.03  fmt 0%
[7] A="Expected annual increase in ln(income)"
    B  entered values: B=0.143
[8] A="Above effect in terms of a percent increase in income"
    B  =exp(B7)-1   <- as written in B8  fmt 0%
        values: B=0.1537298017
[9] A="Years deworming-related consumption benefits last"
    B  entered values: B=32
[11] A="Discounted weighted average of number of people benefiting"
    B  =sumproduct(B19:B87*D19:D87)   <- as written in B11  fmt 0.00
        values: B=3.686408265
[13] A="Proportion of household income/consumption brought in by the individual who is dewormed" | C="Why this adjustment?" [note]
    B  =(1+B8)/(B3+B8)   <- as written in B13  fmt 0%
        values: B=0.5356892033
[15] A="Suggested value for "Multiplier for resource sharing within households" parameter"
    B  =B11*B13   <- as written in B15  fmt 0.00
        values: B=1.974769107
[18] A="Year" | B="Household Size" | C="Importance Post-discount" | D="Weight"
[19]
    A  entered values: A=1
    B  =$B$3+if(A19<=$B$5,$B$4,0)   <- as written in B19  (pattern 1 of 3 in this row)
        values: B=4.5
    C  =if($B$9>=A19, 1/(1+$B$6)^(A19-1),0)   <- as written in C19  (pattern 2 of 3 in this row)  fmt 0.00
        values: C=1
    D  =C19/sum($C$19:$C$87)   <- as written in D19  (pattern 3 of 3 in this row)  fmt 0.0%
        values: D=0.047618076
[20]
    A  =1+A19   <- as written in A20  (pattern 1 of 4 in this row)
        values: A=2
    B  =$B$3+if(A20<=$B$5,$B$4,0)   <- as written in B20  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A20, 1/(1+$B$6)^(A20-1),0)   <- as written in C20  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.9708737864
    D  =C20/sum($C$19:$C$87)   <- as written in D20  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.04623114174
[21]
    A  =1+A20   <- as written in A21  (pattern 1 of 4 in this row)
        values: A=3
    B  =$B$3+if(A21<=$B$5,$B$4,0)   <- as written in B21  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A21, 1/(1+$B$6)^(A21-1),0)   <- as written in C21  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.9425959091
    D  =C21/sum($C$19:$C$87)   <- as written in D21  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.04488460363
[22]
    A  =1+A21   <- as written in A22  (pattern 1 of 4 in this row)
        values: A=4
    B  =$B$3+if(A22<=$B$5,$B$4,0)   <- as written in B22  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A22, 1/(1+$B$6)^(A22-1),0)   <- as written in C22  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.9151416594
    D  =C22/sum($C$19:$C$87)   <- as written in D22  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.04357728508
[23]
    A  =1+A22   <- as written in A23  (pattern 1 of 4 in this row)
        values: A=5
    B  =$B$3+if(A23<=$B$5,$B$4,0)   <- as written in B23  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A23, 1/(1+$B$6)^(A23-1),0)   <- as written in C23  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.8884870479
    D  =C23/sum($C$19:$C$87)   <- as written in D23  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.04230804377
[24]
    A  =1+A23   <- as written in A24  (pattern 1 of 4 in this row)
        values: A=6
    B  =$B$3+if(A24<=$B$5,$B$4,0)   <- as written in B24  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A24, 1/(1+$B$6)^(A24-1),0)   <- as written in C24  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.8626087844
    D  =C24/sum($C$19:$C$87)   <- as written in D24  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.04107577065
[25]
    A  =1+A24   <- as written in A25  (pattern 1 of 4 in this row)
        values: A=7
    B  =$B$3+if(A25<=$B$5,$B$4,0)   <- as written in B25  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A25, 1/(1+$B$6)^(A25-1),0)   <- as written in C25  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.8374842567
    D  =C25/sum($C$19:$C$87)   <- as written in D25  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03987938898
[26]
    A  =1+A25   <- as written in A26  (pattern 1 of 4 in this row)
        values: A=8
    B  =$B$3+if(A26<=$B$5,$B$4,0)   <- as written in B26  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A26, 1/(1+$B$6)^(A26-1),0)   <- as written in C26  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.8130915113
    D  =C26/sum($C$19:$C$87)   <- as written in D26  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03871785338
[27]
    A  =1+A26   <- as written in A27  (pattern 1 of 4 in this row)
        values: A=9
    B  =$B$3+if(A27<=$B$5,$B$4,0)   <- as written in B27  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A27, 1/(1+$B$6)^(A27-1),0)   <- as written in C27  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.7894092343
    D  =C27/sum($C$19:$C$87)   <- as written in D27  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03759014891
[28]
    A  =1+A27   <- as written in A28  (pattern 1 of 4 in this row)
        values: A=10
    B  =$B$3+if(A28<=$B$5,$B$4,0)   <- as written in B28  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A28, 1/(1+$B$6)^(A28-1),0)   <- as written in C28  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.7664167323
    D  =C28/sum($C$19:$C$87)   <- as written in D28  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03649529021
[29]
    A  =1+A28   <- as written in A29  (pattern 1 of 4 in this row)
        values: A=11
    B  =$B$3+if(A29<=$B$5,$B$4,0)   <- as written in B29  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A29, 1/(1+$B$6)^(A29-1),0)   <- as written in C29  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.7440939149
    D  =C29/sum($C$19:$C$87)   <- as written in D29  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03543232059
[30]
    A  =1+A29   <- as written in A30  (pattern 1 of 4 in this row)
        values: A=12
    B  =$B$3+if(A30<=$B$5,$B$4,0)   <- as written in B30  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A30, 1/(1+$B$6)^(A30-1),0)   <- as written in C30  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.7224212766
    D  =C30/sum($C$19:$C$87)   <- as written in D30  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03440031125
[31]
    A  =1+A30   <- as written in A31  (pattern 1 of 4 in this row)
        values: A=13
    B  =$B$3+if(A31<=$B$5,$B$4,0)   <- as written in B31  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A31, 1/(1+$B$6)^(A31-1),0)   <- as written in C31  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.7013798802
    D  =C31/sum($C$19:$C$87)   <- as written in D31  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03339836044
[32]
    A  =1+A31   <- as written in A32  (pattern 1 of 4 in this row)
        values: A=14
    B  =$B$3+if(A32<=$B$5,$B$4,0)   <- as written in B32  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A32, 1/(1+$B$6)^(A32-1),0)   <- as written in C32  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.68095134
    D  =C32/sum($C$19:$C$87)   <- as written in D32  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03242559266
[33]
    A  =1+A32   <- as written in A33  (pattern 1 of 4 in this row)
        values: A=15
    B  =$B$3+if(A33<=$B$5,$B$4,0)   <- as written in B33  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A33, 1/(1+$B$6)^(A33-1),0)   <- as written in C33  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.6611178058
    D  =C33/sum($C$19:$C$87)   <- as written in D33  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03148115792
[34]
    A  =1+A33   <- as written in A34  (pattern 1 of 4 in this row)
        values: A=16
    B  =$B$3+if(A34<=$B$5,$B$4,0)   <- as written in B34  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A34, 1/(1+$B$6)^(A34-1),0)   <- as written in C34  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.6418619474
    D  =C34/sum($C$19:$C$87)   <- as written in D34  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.03056423099
[35]
    A  =1+A34   <- as written in A35  (pattern 1 of 4 in this row)
        values: A=17
    B  =$B$3+if(A35<=$B$5,$B$4,0)   <- as written in B35  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A35, 1/(1+$B$6)^(A35-1),0)   <- as written in C35  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.6231669392
    D  =C35/sum($C$19:$C$87)   <- as written in D35  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02967401067
[36]
    A  =1+A35   <- as written in A36  (pattern 1 of 4 in this row)
        values: A=18
    B  =$B$3+if(A36<=$B$5,$B$4,0)   <- as written in B36  (pattern 2 of 4 in this row)
        values: B=4.5
    C  =if($B$9>=A36, 1/(1+$B$6)^(A36-1),0)   <- as written in C36  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.6050164458
    D  =C36/sum($C$19:$C$87)   <- as written in D36  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.0288097191
[37]
    A  =1+A36   <- as written in A37  (pattern 1 of 4 in this row)
        values: A=19
    B  =$B$3+if(A37<=$B$5,$B$4,0)   <- as written in B37  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A37, 1/(1+$B$6)^(A37-1),0)   <- as written in C37  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.5873946076
    D  =C37/sum($C$19:$C$87)   <- as written in D37  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02797060106
[38]
    A  =1+A37   <- as written in A38  (pattern 1 of 4 in this row)
        values: A=20
    B  =$B$3+if(A38<=$B$5,$B$4,0)   <- as written in B38  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A38, 1/(1+$B$6)^(A38-1),0)   <- as written in C38  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.5702860268
    D  =C38/sum($C$19:$C$87)   <- as written in D38  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02715592336
[39]
    A  =1+A38   <- as written in A39  (pattern 1 of 4 in this row)
        values: A=21
    B  =$B$3+if(A39<=$B$5,$B$4,0)   <- as written in B39  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A39, 1/(1+$B$6)^(A39-1),0)   <- as written in C39  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.5536757542
    D  =C39/sum($C$19:$C$87)   <- as written in D39  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02636497414
[40]
    A  =1+A39   <- as written in A40  (pattern 1 of 4 in this row)
        values: A=22
    B  =$B$3+if(A40<=$B$5,$B$4,0)   <- as written in B40  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A40, 1/(1+$B$6)^(A40-1),0)   <- as written in C40  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.5375492759
    D  =C40/sum($C$19:$C$87)   <- as written in D40  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02559706227
[41]
    A  =1+A40   <- as written in A41  (pattern 1 of 4 in this row)
        values: A=23
    B  =$B$3+if(A41<=$B$5,$B$4,0)   <- as written in B41  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A41, 1/(1+$B$6)^(A41-1),0)   <- as written in C41  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.5218925009
    D  =C41/sum($C$19:$C$87)   <- as written in D41  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02485151677
[42]
    A  =1+A41   <- as written in A42  (pattern 1 of 4 in this row)
        values: A=24
    B  =$B$3+if(A42<=$B$5,$B$4,0)   <- as written in B42  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A42, 1/(1+$B$6)^(A42-1),0)   <- as written in C42  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.5066917484
    D  =C42/sum($C$19:$C$87)   <- as written in D42  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02412768618
[43]
    A  =1+A42   <- as written in A43  (pattern 1 of 4 in this row)
        values: A=25
    B  =$B$3+if(A43<=$B$5,$B$4,0)   <- as written in B43  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A43, 1/(1+$B$6)^(A43-1),0)   <- as written in C43  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4919337363
    D  =C43/sum($C$19:$C$87)   <- as written in D43  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02342493804
[44]
    A  =1+A43   <- as written in A44  (pattern 1 of 4 in this row)
        values: A=26
    B  =$B$3+if(A44<=$B$5,$B$4,0)   <- as written in B44  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A44, 1/(1+$B$6)^(A44-1),0)   <- as written in C44  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4776055693
    D  =C44/sum($C$19:$C$87)   <- as written in D44  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02274265829
[45]
    A  =1+A44   <- as written in A45  (pattern 1 of 4 in this row)
        values: A=27
    B  =$B$3+if(A45<=$B$5,$B$4,0)   <- as written in B45  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A45, 1/(1+$B$6)^(A45-1),0)   <- as written in C45  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4636947274
    D  =C45/sum($C$19:$C$87)   <- as written in D45  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02208025077
[46]
    A  =1+A45   <- as written in A46  (pattern 1 of 4 in this row)
        values: A=28
    B  =$B$3+if(A46<=$B$5,$B$4,0)   <- as written in B46  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A46, 1/(1+$B$6)^(A46-1),0)   <- as written in C46  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4501890558
    D  =C46/sum($C$19:$C$87)   <- as written in D46  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02143713667
[47]
    A  =1+A46   <- as written in A47  (pattern 1 of 4 in this row)
        values: A=29
    B  =$B$3+if(A47<=$B$5,$B$4,0)   <- as written in B47  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A47, 1/(1+$B$6)^(A47-1),0)   <- as written in C47  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4370767532
    D  =C47/sum($C$19:$C$87)   <- as written in D47  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02081275405
[48]
    A  =1+A47   <- as written in A48  (pattern 1 of 4 in this row)
        values: A=30
    B  =$B$3+if(A48<=$B$5,$B$4,0)   <- as written in B48  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A48, 1/(1+$B$6)^(A48-1),0)   <- as written in C48  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4243463623
    D  =C48/sum($C$19:$C$87)   <- as written in D48  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.02020655733
[49]
    A  =1+A48   <- as written in A49  (pattern 1 of 4 in this row)
        values: A=31
    B  =$B$3+if(A49<=$B$5,$B$4,0)   <- as written in B49  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A49, 1/(1+$B$6)^(A49-1),0)   <- as written in C49  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.4119867595
    D  =C49/sum($C$19:$C$87)   <- as written in D49  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.01961801682
[50]
    A  =1+A49   <- as written in A50  (pattern 1 of 4 in this row)
        values: A=32
    B  =$B$3+if(A50<=$B$5,$B$4,0)   <- as written in B50  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A50, 1/(1+$B$6)^(A50-1),0)   <- as written in C50  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0.3999871452
    D  =C50/sum($C$19:$C$87)   <- as written in D50  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0.01904661828
[51]
    A  =1+A50   <- as written in A51  (pattern 1 of 4 in this row)
        values: A=33
    B  =$B$3+if(A51<=$B$5,$B$4,0)   <- as written in B51  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A51, 1/(1+$B$6)^(A51-1),0)   <- as written in C51  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C51/sum($C$19:$C$87)   <- as written in D51  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[52]
    A  =1+A51   <- as written in A52  (pattern 1 of 4 in this row)
        values: A=34
    B  =$B$3+if(A52<=$B$5,$B$4,0)   <- as written in B52  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A52, 1/(1+$B$6)^(A52-1),0)   <- as written in C52  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C52/sum($C$19:$C$87)   <- as written in D52  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[53]
    A  =1+A52   <- as written in A53  (pattern 1 of 4 in this row)
        values: A=35
    B  =$B$3+if(A53<=$B$5,$B$4,0)   <- as written in B53  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A53, 1/(1+$B$6)^(A53-1),0)   <- as written in C53  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C53/sum($C$19:$C$87)   <- as written in D53  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[54]
    A  =1+A53   <- as written in A54  (pattern 1 of 4 in this row)
        values: A=36
    B  =$B$3+if(A54<=$B$5,$B$4,0)   <- as written in B54  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A54, 1/(1+$B$6)^(A54-1),0)   <- as written in C54  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C54/sum($C$19:$C$87)   <- as written in D54  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[55]
    A  =1+A54   <- as written in A55  (pattern 1 of 4 in this row)
        values: A=37
    B  =$B$3+if(A55<=$B$5,$B$4,0)   <- as written in B55  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A55, 1/(1+$B$6)^(A55-1),0)   <- as written in C55  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C55/sum($C$19:$C$87)   <- as written in D55  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[56]
    A  =1+A55   <- as written in A56  (pattern 1 of 4 in this row)
        values: A=38
    B  =$B$3+if(A56<=$B$5,$B$4,0)   <- as written in B56  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A56, 1/(1+$B$6)^(A56-1),0)   <- as written in C56  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C56/sum($C$19:$C$87)   <- as written in D56  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[57]
    A  =1+A56   <- as written in A57  (pattern 1 of 4 in this row)
        values: A=39
    B  =$B$3+if(A57<=$B$5,$B$4,0)   <- as written in B57  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A57, 1/(1+$B$6)^(A57-1),0)   <- as written in C57  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C57/sum($C$19:$C$87)   <- as written in D57  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[58]
    A  =1+A57   <- as written in A58  (pattern 1 of 4 in this row)
        values: A=40
    B  =$B$3+if(A58<=$B$5,$B$4,0)   <- as written in B58  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A58, 1/(1+$B$6)^(A58-1),0)   <- as written in C58  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C58/sum($C$19:$C$87)   <- as written in D58  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[59]
    A  =1+A58   <- as written in A59  (pattern 1 of 4 in this row)
        values: A=41
    B  =$B$3+if(A59<=$B$5,$B$4,0)   <- as written in B59  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A59, 1/(1+$B$6)^(A59-1),0)   <- as written in C59  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C59/sum($C$19:$C$87)   <- as written in D59  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[60]
    A  =1+A59   <- as written in A60  (pattern 1 of 4 in this row)
        values: A=42
    B  =$B$3+if(A60<=$B$5,$B$4,0)   <- as written in B60  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A60, 1/(1+$B$6)^(A60-1),0)   <- as written in C60  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C60/sum($C$19:$C$87)   <- as written in D60  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[61]
    A  =1+A60   <- as written in A61  (pattern 1 of 4 in this row)
        values: A=43
    B  =$B$3+if(A61<=$B$5,$B$4,0)   <- as written in B61  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A61, 1/(1+$B$6)^(A61-1),0)   <- as written in C61  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C61/sum($C$19:$C$87)   <- as written in D61  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[62]
    A  =1+A61   <- as written in A62  (pattern 1 of 4 in this row)
        values: A=44
    B  =$B$3+if(A62<=$B$5,$B$4,0)   <- as written in B62  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A62, 1/(1+$B$6)^(A62-1),0)   <- as written in C62  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C62/sum($C$19:$C$87)   <- as written in D62  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[63]
    A  =1+A62   <- as written in A63  (pattern 1 of 4 in this row)
        values: A=45
    B  =$B$3+if(A63<=$B$5,$B$4,0)   <- as written in B63  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A63, 1/(1+$B$6)^(A63-1),0)   <- as written in C63  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C63/sum($C$19:$C$87)   <- as written in D63  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[64]
    A  =1+A63   <- as written in A64  (pattern 1 of 4 in this row)
        values: A=46
    B  =$B$3+if(A64<=$B$5,$B$4,0)   <- as written in B64  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A64, 1/(1+$B$6)^(A64-1),0)   <- as written in C64  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C64/sum($C$19:$C$87)   <- as written in D64  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[65]
    A  =1+A64   <- as written in A65  (pattern 1 of 4 in this row)
        values: A=47
    B  =$B$3+if(A65<=$B$5,$B$4,0)   <- as written in B65  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A65, 1/(1+$B$6)^(A65-1),0)   <- as written in C65  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C65/sum($C$19:$C$87)   <- as written in D65  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[66]
    A  =1+A65   <- as written in A66  (pattern 1 of 4 in this row)
        values: A=48
    B  =$B$3+if(A66<=$B$5,$B$4,0)   <- as written in B66  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A66, 1/(1+$B$6)^(A66-1),0)   <- as written in C66  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C66/sum($C$19:$C$87)   <- as written in D66  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[67]
    A  =1+A66   <- as written in A67  (pattern 1 of 4 in this row)
        values: A=49
    B  =$B$3+if(A67<=$B$5,$B$4,0)   <- as written in B67  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A67, 1/(1+$B$6)^(A67-1),0)   <- as written in C67  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C67/sum($C$19:$C$87)   <- as written in D67  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[68]
    A  =1+A67   <- as written in A68  (pattern 1 of 4 in this row)
        values: A=50
    B  =$B$3+if(A68<=$B$5,$B$4,0)   <- as written in B68  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A68, 1/(1+$B$6)^(A68-1),0)   <- as written in C68  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C68/sum($C$19:$C$87)   <- as written in D68  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[69]
    A  =1+A68   <- as written in A69  (pattern 1 of 4 in this row)
        values: A=51
    B  =$B$3+if(A69<=$B$5,$B$4,0)   <- as written in B69  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A69, 1/(1+$B$6)^(A69-1),0)   <- as written in C69  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C69/sum($C$19:$C$87)   <- as written in D69  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[70]
    A  =1+A69   <- as written in A70  (pattern 1 of 4 in this row)
        values: A=52
    B  =$B$3+if(A70<=$B$5,$B$4,0)   <- as written in B70  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A70, 1/(1+$B$6)^(A70-1),0)   <- as written in C70  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C70/sum($C$19:$C$87)   <- as written in D70  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[71]
    A  =1+A70   <- as written in A71  (pattern 1 of 4 in this row)
        values: A=53
    B  =$B$3+if(A71<=$B$5,$B$4,0)   <- as written in B71  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A71, 1/(1+$B$6)^(A71-1),0)   <- as written in C71  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C71/sum($C$19:$C$87)   <- as written in D71  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[72]
    A  =1+A71   <- as written in A72  (pattern 1 of 4 in this row)
        values: A=54
    B  =$B$3+if(A72<=$B$5,$B$4,0)   <- as written in B72  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A72, 1/(1+$B$6)^(A72-1),0)   <- as written in C72  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C72/sum($C$19:$C$87)   <- as written in D72  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[73]
    A  =1+A72   <- as written in A73  (pattern 1 of 4 in this row)
        values: A=55
    B  =$B$3+if(A73<=$B$5,$B$4,0)   <- as written in B73  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A73, 1/(1+$B$6)^(A73-1),0)   <- as written in C73  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C73/sum($C$19:$C$87)   <- as written in D73  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[74]
    A  =1+A73   <- as written in A74  (pattern 1 of 4 in this row)
        values: A=56
    B  =$B$3+if(A74<=$B$5,$B$4,0)   <- as written in B74  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A74, 1/(1+$B$6)^(A74-1),0)   <- as written in C74  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C74/sum($C$19:$C$87)   <- as written in D74  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[75]
    A  =1+A74   <- as written in A75  (pattern 1 of 4 in this row)
        values: A=57
    B  =$B$3+if(A75<=$B$5,$B$4,0)   <- as written in B75  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A75, 1/(1+$B$6)^(A75-1),0)   <- as written in C75  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C75/sum($C$19:$C$87)   <- as written in D75  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[76]
    A  =1+A75   <- as written in A76  (pattern 1 of 4 in this row)
        values: A=58
    B  =$B$3+if(A76<=$B$5,$B$4,0)   <- as written in B76  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A76, 1/(1+$B$6)^(A76-1),0)   <- as written in C76  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C76/sum($C$19:$C$87)   <- as written in D76  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[77]
    A  =1+A76   <- as written in A77  (pattern 1 of 4 in this row)
        values: A=59
    B  =$B$3+if(A77<=$B$5,$B$4,0)   <- as written in B77  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A77, 1/(1+$B$6)^(A77-1),0)   <- as written in C77  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C77/sum($C$19:$C$87)   <- as written in D77  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[78]
    A  =1+A77   <- as written in A78  (pattern 1 of 4 in this row)
        values: A=60
    B  =$B$3+if(A78<=$B$5,$B$4,0)   <- as written in B78  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A78, 1/(1+$B$6)^(A78-1),0)   <- as written in C78  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C78/sum($C$19:$C$87)   <- as written in D78  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[79]
    A  =1+A78   <- as written in A79  (pattern 1 of 4 in this row)
        values: A=61
    B  =$B$3+if(A79<=$B$5,$B$4,0)   <- as written in B79  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A79, 1/(1+$B$6)^(A79-1),0)   <- as written in C79  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C79/sum($C$19:$C$87)   <- as written in D79  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[80]
    A  =1+A79   <- as written in A80  (pattern 1 of 4 in this row)
        values: A=62
    B  =$B$3+if(A80<=$B$5,$B$4,0)   <- as written in B80  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A80, 1/(1+$B$6)^(A80-1),0)   <- as written in C80  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C80/sum($C$19:$C$87)   <- as written in D80  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[81]
    A  =1+A80   <- as written in A81  (pattern 1 of 4 in this row)
        values: A=63
    B  =$B$3+if(A81<=$B$5,$B$4,0)   <- as written in B81  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A81, 1/(1+$B$6)^(A81-1),0)   <- as written in C81  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C81/sum($C$19:$C$87)   <- as written in D81  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[82]
    A  =1+A81   <- as written in A82  (pattern 1 of 4 in this row)
        values: A=64
    B  =$B$3+if(A82<=$B$5,$B$4,0)   <- as written in B82  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A82, 1/(1+$B$6)^(A82-1),0)   <- as written in C82  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C82/sum($C$19:$C$87)   <- as written in D82  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[83]
    A  =1+A82   <- as written in A83  (pattern 1 of 4 in this row)
        values: A=65
    B  =$B$3+if(A83<=$B$5,$B$4,0)   <- as written in B83  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A83, 1/(1+$B$6)^(A83-1),0)   <- as written in C83  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C83/sum($C$19:$C$87)   <- as written in D83  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[84]
    A  =1+A83   <- as written in A84  (pattern 1 of 4 in this row)
        values: A=66
    B  =$B$3+if(A84<=$B$5,$B$4,0)   <- as written in B84  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A84, 1/(1+$B$6)^(A84-1),0)   <- as written in C84  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C84/sum($C$19:$C$87)   <- as written in D84  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[85]
    A  =1+A84   <- as written in A85  (pattern 1 of 4 in this row)
        values: A=67
    B  =$B$3+if(A85<=$B$5,$B$4,0)   <- as written in B85  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A85, 1/(1+$B$6)^(A85-1),0)   <- as written in C85  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C85/sum($C$19:$C$87)   <- as written in D85  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[86]
    A  =1+A85   <- as written in A86  (pattern 1 of 4 in this row)
        values: A=68
    B  =$B$3+if(A86<=$B$5,$B$4,0)   <- as written in B86  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A86, 1/(1+$B$6)^(A86-1),0)   <- as written in C86  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C86/sum($C$19:$C$87)   <- as written in D86  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
[87]
    A  =1+A86   <- as written in A87  (pattern 1 of 4 in this row)
        values: A=69
    B  =$B$3+if(A87<=$B$5,$B$4,0)   <- as written in B87  (pattern 2 of 4 in this row)
        values: B=2
    C  =if($B$9>=A87, 1/(1+$B$6)^(A87-1),0)   <- as written in C87  (pattern 3 of 4 in this row)  fmt 0.00
        values: C=0
    D  =C87/sum($C$19:$C$87)   <- as written in D87  (pattern 4 of 4 in this row)  fmt 0.0%
        values: D=0
```
