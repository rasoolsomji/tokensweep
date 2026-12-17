# Self-report bias

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="BCG scarring estimates from New Incentives' rapid assessments"
[3] B="Notes:" | C="We believe that self-reported vaccination coverage may overestimate vaccination coverage as a result of social desirability bias. Because BCG vaccination typically leaves a scar, we can compare the rate of BCG scars detected to the expected scar rate to estimate what we believe true BCG vaccine coverage to be. We then compare that value to the reported value to understand the extent of possible ov…" [note]
[5] B="Cohort" | C="State" | D="BCG coverage (self-reported)" | E="BCG scar rate" | F="Cohort population" | G="% of total population represented" | H="Implied adjustment due to reporting bias"
[6] C="Jigawa"
    B  entered values: B=1
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!$A$3:$A949=$B6,'Coverage by cohort'!$B$3:$B949=$C6)   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.514126278
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B6,'Coverage by cohort'!$B$3:$B949=$C6)   <- Google-only formula recovered from the export wrapper, as in E6; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.404000774
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B6,'Coverage by cohort'!$B$3:$B949=$C6)   <- Google-only formula recovered from the export wrapper, as in F6; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1149628.559
    G  =F6/SUM($F$6:$F$42)   <- as written in G6  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01879852189
    H  =(E6/$D$46)/D6   <- as written in H6  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8731118562
[7] C="Katsina"
    B  entered values: B=2
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B7,'Coverage by cohort'!B$3:B949=$C7)   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.476291889
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B7,'Coverage by cohort'!$B$3:$B949=$C7)   <- Google-only formula recovered from the export wrapper, as in E7; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.354776926
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B7,'Coverage by cohort'!$B$3:$B949=$C7)   <- Google-only formula recovered from the export wrapper, as in F7; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1341222.111
    G  =F7/SUM($F$6:$F$42)   <- as written in G7  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0219314256
    H  =(E7/$D$46)/D7   <- as written in H7  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8276365681
[8] C="Jigawa"
    B  entered values: B=3
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B8,'Coverage by cohort'!B$3:B949=$C8)   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.50827387
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B8,'Coverage by cohort'!$B$3:$B949=$C8)   <- Google-only formula recovered from the export wrapper, as in E8; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.369903286
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B8,'Coverage by cohort'!$B$3:$B949=$C8)   <- Google-only formula recovered from the export wrapper, as in F8; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=955089.3014
    G  =F8/SUM($F$6:$F$42)   <- as written in G8  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01561745052
    H  =(E8/$D$46)/D8   <- as written in H8  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8086263634
[9] C="Sokoto"
    B  entered values: B=4
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B9,'Coverage by cohort'!B$3:B949=$C9)   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.50554011
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B9,'Coverage by cohort'!$B$3:$B949=$C9)   <- Google-only formula recovered from the export wrapper, as in E9; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.502790803
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B9,'Coverage by cohort'!$B$3:$B949=$C9)   <- Google-only formula recovered from the export wrapper, as in F9; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1943201.371
    G  =F9/SUM($F$6:$F$42)   <- as written in G9  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03177488349
    H  =(E9/$D$46)/D9   <- as written in H9  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.105068494
[10] C="Katsina"
    B  entered values: B=5
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B10,'Coverage by cohort'!B$3:B949=$C10)   <- Google-only formula recovered from the export wrapper, as in D10; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.37645237
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B10,'Coverage by cohort'!$B$3:$B949=$C10)   <- Google-only formula recovered from the export wrapper, as in E10; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.339787625
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B10,'Coverage by cohort'!$B$3:$B949=$C10)   <- Google-only formula recovered from the export wrapper, as in F10; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1497048.289
    G  =F10/SUM($F$6:$F$42)   <- as written in G10  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02447946757
    H  =(E10/$D$46)/D10   <- as written in H10  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.002893953
[11] C="Sokoto"
    B  entered values: B=6
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B11,'Coverage by cohort'!B$3:B949=$C11)   <- Google-only formula recovered from the export wrapper, as in D11; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.214021317
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B11,'Coverage by cohort'!$B$3:$B949=$C11)   <- Google-only formula recovered from the export wrapper, as in E11; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.213775551
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B11,'Coverage by cohort'!$B$3:$B949=$C11)   <- Google-only formula recovered from the export wrapper, as in F11; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1418158.692
    G  =F11/SUM($F$6:$F$42)   <- as written in G11  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0231894789
    H  =(E11/$D$46)/D11   <- as written in H11  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.109835195
[12] C="Jigawa"
    B  entered values: B=7
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B12,'Coverage by cohort'!B$3:B949=$C12)   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.674473286
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B12,'Coverage by cohort'!$B$3:$B949=$C12)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.506764835
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B12,'Coverage by cohort'!$B$3:$B949=$C12)   <- Google-only formula recovered from the export wrapper, as in F12; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1888111.207
    G  =F12/SUM($F$6:$F$42)   <- as written in G12  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0308740589
    H  =(E12/$D$46)/D12   <- as written in H12  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8348322322
[13] C="Bauchi"
    B  entered values: B=8
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B13,'Coverage by cohort'!B$3:B949=$C13)   <- Google-only formula recovered from the export wrapper, as in D13; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.406514883
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B13,'Coverage by cohort'!$B$3:$B949=$C13)   <- Google-only formula recovered from the export wrapper, as in E13; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.325189007
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B13,'Coverage by cohort'!$B$3:$B949=$C13)   <- Google-only formula recovered from the export wrapper, as in F13; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2434220.298
    G  =F13/SUM($F$6:$F$42)   <- as written in G13  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03980393772
    H  =(E13/$D$46)/D13   <- as written in H13  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8888262989
[14] C="Sokoto"
    B  entered values: B=9
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B14,'Coverage by cohort'!B$3:B949=$C14)   <- Google-only formula recovered from the export wrapper, as in D14; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.248055748
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B14,'Coverage by cohort'!$B$3:$B949=$C14)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.194427505
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B14,'Coverage by cohort'!$B$3:$B949=$C14)   <- Google-only formula recovered from the export wrapper, as in F14; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1093111.655
    G  =F14/SUM($F$6:$F$42)   <- as written in G14  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01787436752
    H  =(E14/$D$46)/D14   <- as written in H14  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8708952034
[15] C="Bauchi"
    B  entered values: B=10
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B15,'Coverage by cohort'!B$3:B949=$C15)   <- Google-only formula recovered from the export wrapper, as in D15; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.596670221
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B15,'Coverage by cohort'!$B$3:$B949=$C15)   <- Google-only formula recovered from the export wrapper, as in E15; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.585885067
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B15,'Coverage by cohort'!$B$3:$B949=$C15)   <- Google-only formula recovered from the export wrapper, as in F15; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2500361.901
    G  =F15/SUM($F$6:$F$42)   <- as written in G15  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.04088547344
    H  =(E15/$D$46)/D15   <- as written in H15  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.091027145
[16] C="Jigawa"
    B  entered values: B=11
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B16,'Coverage by cohort'!B$3:B949=$C16)   <- Google-only formula recovered from the export wrapper, as in D16; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.693423198
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B16,'Coverage by cohort'!$B$3:$B949=$C16)   <- Google-only formula recovered from the export wrapper, as in E16; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.531424545
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B16,'Coverage by cohort'!$B$3:$B949=$C16)   <- Google-only formula recovered from the export wrapper, as in F16; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=873885.9219
    G  =F16/SUM($F$6:$F$42)   <- as written in G16  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01428962729
    H  =(E16/$D$46)/D16   <- as written in H16  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8515315299
[17] C="Gombe"
    B  entered values: B=12
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B17,'Coverage by cohort'!B$3:B949=$C17)   <- Google-only formula recovered from the export wrapper, as in D17; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.680912754
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B17,'Coverage by cohort'!$B$3:$B949=$C17)   <- Google-only formula recovered from the export wrapper, as in E17; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.62382147
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B17,'Coverage by cohort'!$B$3:$B949=$C17)   <- Google-only formula recovered from the export wrapper, as in F17; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2119882.01
    G  =F17/SUM($F$6:$F$42)   <- as written in G17  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0346639339
    H  =(E17/$D$46)/D17   <- as written in H17  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.017949748
[18] C="Bauchi"
    B  entered values: B=13
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B18,'Coverage by cohort'!B$3:B949=$C18)   <- Google-only formula recovered from the export wrapper, as in D18; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.672629857
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B18,'Coverage by cohort'!$B$3:$B949=$C18)   <- Google-only formula recovered from the export wrapper, as in E18; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.599701875
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B18,'Coverage by cohort'!$B$3:$B949=$C18)   <- Google-only formula recovered from the export wrapper, as in F18; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2014416.365
    G  =F18/SUM($F$6:$F$42)   <- as written in G18  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03293937841
    H  =(E18/$D$46)/D18   <- as written in H18  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9906420444
[19] C="Kano"
    B  entered values: B=14
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B19,'Coverage by cohort'!B$3:B949=$C19)   <- Google-only formula recovered from the export wrapper, as in D19; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.593106567
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B19,'Coverage by cohort'!$B$3:$B949=$C19)   <- Google-only formula recovered from the export wrapper, as in E19; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.493294681
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B19,'Coverage by cohort'!$B$3:$B949=$C19)   <- Google-only formula recovered from the export wrapper, as in F19; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2288479.886
    G  =F19/SUM($F$6:$F$42)   <- as written in G19  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0374208164
    H  =(E19/$D$46)/D19   <- as written in H19  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.924126003
[20] C="Gombe"
    B  entered values: B=15
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B20,'Coverage by cohort'!B$3:B949=$C20)   <- Google-only formula recovered from the export wrapper, as in D20; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.817477091
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B20,'Coverage by cohort'!$B$3:$B949=$C20)   <- Google-only formula recovered from the export wrapper, as in E20; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.749523474
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B20,'Coverage by cohort'!$B$3:$B949=$C20)   <- Google-only formula recovered from the export wrapper, as in F20; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1129073.991
    G  =F20/SUM($F$6:$F$42)   <- as written in G20  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01846241724
    H  =(E20/$D$46)/D20   <- as written in H20  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.018748867
[21] C="Kano"
    B  entered values: B=16
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B21,'Coverage by cohort'!B$3:B949=$C21)   <- Google-only formula recovered from the export wrapper, as in D21; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.603285494
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B21,'Coverage by cohort'!$B$3:$B949=$C21)   <- Google-only formula recovered from the export wrapper, as in E21; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.511686558
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B21,'Coverage by cohort'!$B$3:$B949=$C21)   <- Google-only formula recovered from the export wrapper, as in F21; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1791740.203
    G  =F21/SUM($F$6:$F$42)   <- as written in G21  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02929821738
    H  =(E21/$D$46)/D21   <- as written in H21  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9424072444
[22] C="Kaduna"
    B  entered values: B=17
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B22,'Coverage by cohort'!B$3:B949=$C22)   <- Google-only formula recovered from the export wrapper, as in D22; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.637738971
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B22,'Coverage by cohort'!$B$3:$B949=$C22)   <- Google-only formula recovered from the export wrapper, as in E22; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.579400764
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B22,'Coverage by cohort'!$B$3:$B949=$C22)   <- Google-only formula recovered from the export wrapper, as in F22; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2194458.434
    G  =F22/SUM($F$6:$F$42)   <- as written in G22  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03588339432
    H  =(E22/$D$46)/D22   <- as written in H22  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.00947042
[23] C="Adamawa"
    B  entered values: B=18
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B23,'Coverage by cohort'!B$3:B949=$C23)   <- Google-only formula recovered from the export wrapper, as in D23; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.804892417
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B23,'Coverage by cohort'!$B$3:$B949=$C23)   <- Google-only formula recovered from the export wrapper, as in E23; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.779048505
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B23,'Coverage by cohort'!$B$3:$B949=$C23)   <- Google-only formula recovered from the export wrapper, as in F23; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1322205.819
    G  =F23/SUM($F$6:$F$42)   <- as written in G23  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02162047458
    H  =(E23/$D$46)/D23   <- as written in H23  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.075434967
[24] C="Kano"
    B  entered values: B=19
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B24,'Coverage by cohort'!B$3:B949=$C24)   <- Google-only formula recovered from the export wrapper, as in D24; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.531364652
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B24,'Coverage by cohort'!$B$3:$B949=$C24)   <- Google-only formula recovered from the export wrapper, as in E24; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.470462048
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B24,'Coverage by cohort'!$B$3:$B949=$C24)   <- Google-only formula recovered from the export wrapper, as in F24; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1924705.009
    G  =F24/SUM($F$6:$F$42)   <- as written in G24  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03147243426
    H  =(E24/$D$46)/D24   <- as written in H24  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9837606
[25] C="Kebbi"
    B  entered values: B=20
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B25,'Coverage by cohort'!B$3:B949=$C25)   <- Google-only formula recovered from the export wrapper, as in D25; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.28114904
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B25,'Coverage by cohort'!$B$3:$B949=$C25)   <- Google-only formula recovered from the export wrapper, as in E25; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.268082722
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B25,'Coverage by cohort'!$B$3:$B949=$C25)   <- Google-only formula recovered from the export wrapper, as in F25; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=991975.8425
    G  =F25/SUM($F$6:$F$42)   <- as written in G25  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01622061269
    H  =(E25/$D$46)/D25   <- as written in H25  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.059472553
[26] C="Taraba"
    B  entered values: B=21
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B26,'Coverage by cohort'!B$3:B949=$C26)   <- Google-only formula recovered from the export wrapper, as in D26; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.713408779
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B26,'Coverage by cohort'!$B$3:$B949=$C26)   <- Google-only formula recovered from the export wrapper, as in E26; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.757036918
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B26,'Coverage by cohort'!$B$3:$B949=$C26)   <- Google-only formula recovered from the export wrapper, as in F26; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=937714.5093
    G  =F26/SUM($F$6:$F$42)   <- as written in G26  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01533334101
    H  =(E26/$D$46)/D26   <- as written in H26  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.179060527
[27] C="Kaduna"
    B  entered values: B=22
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B27,'Coverage by cohort'!B$3:B949=$C27)   <- Google-only formula recovered from the export wrapper, as in D27; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.912646748
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B27,'Coverage by cohort'!$B$3:$B949=$C27)   <- Google-only formula recovered from the export wrapper, as in E27; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.849744247
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B27,'Coverage by cohort'!$B$3:$B949=$C27)   <- Google-only formula recovered from the export wrapper, as in F27; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1869964.459
    G  =F27/SUM($F$6:$F$42)   <- as written in G27  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.03057732651
    H  =(E27/$D$46)/D27   <- as written in H27  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.034529818
[28] C="Adamawa"
    B  entered values: B=23
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B28,'Coverage by cohort'!B$3:B949=$C28)   <- Google-only formula recovered from the export wrapper, as in D28; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.926263073
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B28,'Coverage by cohort'!$B$3:$B949=$C28)   <- Google-only formula recovered from the export wrapper, as in E28; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.870271149
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B28,'Coverage by cohort'!$B$3:$B949=$C28)   <- Google-only formula recovered from the export wrapper, as in F28; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1761649.132
    G  =F28/SUM($F$6:$F$42)   <- as written in G28  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02880617353
    H  =(E28/$D$46)/D28   <- as written in H28  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.043945259
[29] C="Kebbi"
    B  entered values: B=24
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B29,'Coverage by cohort'!B$3:B949=$C29)   <- Google-only formula recovered from the export wrapper, as in D29; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.438237878
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B29,'Coverage by cohort'!$B$3:$B949=$C29)   <- Google-only formula recovered from the export wrapper, as in E29; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.418638263
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B29,'Coverage by cohort'!$B$3:$B949=$C29)   <- Google-only formula recovered from the export wrapper, as in F29; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2521439.396
    G  =F29/SUM($F$6:$F$42)   <- as written in G29  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0412301289
    H  =(E29/$D$46)/D29   <- as written in H29  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.061418122
[30] C="Kebbi"
    B  entered values: B=25
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B30,'Coverage by cohort'!B$3:B949=$C30)   <- Google-only formula recovered from the export wrapper, as in D30; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.421807591
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B30,'Coverage by cohort'!$B$3:$B949=$C30)   <- Google-only formula recovered from the export wrapper, as in E30; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.343432998
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B30,'Coverage by cohort'!$B$3:$B949=$C30)   <- Google-only formula recovered from the export wrapper, as in F30; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1079052.009
    G  =F30/SUM($F$6:$F$42)   <- as written in G30  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01764446669
    H  =(E30/$D$46)/D30   <- as written in H30  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9046594422
[31] C="Kano"
    B  entered values: B=26
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B31,'Coverage by cohort'!B$3:B949=$C31)   <- Google-only formula recovered from the export wrapper, as in D31; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.791889688
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B31,'Coverage by cohort'!$B$3:$B949=$C31)   <- Google-only formula recovered from the export wrapper, as in E31; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.729078577
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B31,'Coverage by cohort'!$B$3:$B949=$C31)   <- Google-only formula recovered from the export wrapper, as in F31; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=4538190.18
    G  =F31/SUM($F$6:$F$42)   <- as written in G31  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.07420767932
    H  =(E31/$D$46)/D31   <- as written in H31  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.022979993
[32] C="Taraba"
    B  entered values: B=27
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B32,'Coverage by cohort'!B$3:B949=$C32)   <- Google-only formula recovered from the export wrapper, as in D32; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.798276644
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B32,'Coverage by cohort'!$B$3:$B949=$C32)   <- Google-only formula recovered from the export wrapper, as in E32; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.798479631
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B32,'Coverage by cohort'!$B$3:$B949=$C32)   <- Google-only formula recovered from the export wrapper, as in F32; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1359014.99
    G  =F32/SUM($F$6:$F$42)   <- as written in G32  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0222223716
    H  =(E32/$D$46)/D32   <- as written in H32  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.111393646
[33] C="Kaduna"
    B  entered values: B=28
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B33,'Coverage by cohort'!B$3:B949=$C33)   <- Google-only formula recovered from the export wrapper, as in D33; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.786765356
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B33,'Coverage by cohort'!$B$3:$B949=$C33)   <- Google-only formula recovered from the export wrapper, as in E33; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.790258835
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B33,'Coverage by cohort'!$B$3:$B949=$C33)   <- Google-only formula recovered from the export wrapper, as in F33; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2992404.638
    G  =F33/SUM($F$6:$F$42)   <- as written in G33  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.04893126884
    H  =(E33/$D$46)/D33   <- as written in H33  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.116044785
[34] C="Adamawa"
    B  entered values: B=29
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B34,'Coverage by cohort'!B$3:B949=$C34)   <- Google-only formula recovered from the export wrapper, as in D34; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.934942107
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B34,'Coverage by cohort'!$B$3:$B949=$C34)   <- Google-only formula recovered from the export wrapper, as in E34; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.864004225
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B34,'Coverage by cohort'!$B$3:$B949=$C34)   <- Google-only formula recovered from the export wrapper, as in F34; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1105668.76
    G  =F34/SUM($F$6:$F$42)   <- as written in G34  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01807969907
    H  =(E34/$D$46)/D34   <- as written in H34  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.026806566
[35] C="Kano"
    B  entered values: B=30
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B35,'Coverage by cohort'!B$3:B949=$C35)   <- Google-only formula recovered from the export wrapper, as in D35; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.470277378
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B35,'Coverage by cohort'!$B$3:$B949=$C35)   <- Google-only formula recovered from the export wrapper, as in E35; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.395931613
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B35,'Coverage by cohort'!$B$3:$B949=$C35)   <- Google-only formula recovered from the export wrapper, as in F35; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=2246543.539
    G  =F35/SUM($F$6:$F$42)   <- as written in G35  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.0367350807
    H  =(E35/$D$46)/D35   <- as written in H35  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9354564668
[36] C="Kano"
    B  entered values: B=31
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B36,'Coverage by cohort'!B$3:B949=$C36)   <- Google-only formula recovered from the export wrapper, as in D36; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.410462128
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B36,'Coverage by cohort'!$B$3:$B949=$C36)   <- Google-only formula recovered from the export wrapper, as in E36; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.325322923
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B36,'Coverage by cohort'!$B$3:$B949=$C36)   <- Google-only formula recovered from the export wrapper, as in F36; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1209731.064
    G  =F36/SUM($F$6:$F$42)   <- as written in G36  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01978130737
    H  =(E36/$D$46)/D36   <- as written in H36  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8806413303
[37] C="Niger"
    B  entered values: B=32
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B37,'Coverage by cohort'!B$3:B949=$C37)   <- Google-only formula recovered from the export wrapper, as in D37; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.5692570731
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B37,'Coverage by cohort'!$B$3:$B949=$C37)   <- Google-only formula recovered from the export wrapper, as in E37; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.4519765434
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B37,'Coverage by cohort'!$B$3:$B949=$C37)   <- Google-only formula recovered from the export wrapper, as in F37; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1320452
    G  =F37/SUM($F$6:$F$42)   <- as written in G37  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02159179644
    H  =(E37/$D$46)/D37   <- as written in H37  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8821957303
[38] C="Yobe"
    B  entered values: B=33
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B38,'Coverage by cohort'!B$3:B949=$C38)   <- Google-only formula recovered from the export wrapper, as in D38; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.6471620224
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B38,'Coverage by cohort'!$B$3:$B949=$C38)   <- Google-only formula recovered from the export wrapper, as in E38; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.5976778211
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B38,'Coverage by cohort'!$B$3:$B949=$C38)   <- Google-only formula recovered from the export wrapper, as in F38; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1385872.29
    G  =F38/SUM($F$6:$F$42)   <- as written in G38  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02266153739
    H  =(E38/$D$46)/D38   <- as written in H38  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.02615179
[39] C="Niger"
    B  entered values: B=34
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B39,'Coverage by cohort'!B$3:B949=$C39)   <- Google-only formula recovered from the export wrapper, as in D39; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.7582340827
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B39,'Coverage by cohort'!$B$3:$B949=$C39)   <- Google-only formula recovered from the export wrapper, as in E39; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.710078346
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B39,'Coverage by cohort'!$B$3:$B949=$C39)   <- Google-only formula recovered from the export wrapper, as in F39; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1456497.02
    G  =F39/SUM($F$6:$F$42)   <- as written in G39  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02381638043
    H  =(E39/$D$46)/D39   <- as written in H39  (pattern 5 of 5 in this row)  fmt 0%
        values: H=1.040544019
[40] C="Yobe"
    B  entered values: B=35
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B40,'Coverage by cohort'!B$3:B949=$C40)   <- Google-only formula recovered from the export wrapper, as in D40; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.6010297849
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B40,'Coverage by cohort'!$B$3:$B949=$C40)   <- Google-only formula recovered from the export wrapper, as in E40; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.5265565712
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B40,'Coverage by cohort'!$B$3:$B949=$C40)   <- Google-only formula recovered from the export wrapper, as in F40; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1005640.618
    G  =F40/SUM($F$6:$F$42)   <- as written in G40  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.01644405666
    H  =(E40/$D$46)/D40   <- as written in H40  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.9734340487
[41] C="Niger"
    B  entered values: B=36
    D  =FILTER('Coverage by cohort'!Q$3:Q949,'Coverage by cohort'!A$3:A949=$B41,'Coverage by cohort'!B$3:B949=$C41)   <- Google-only formula recovered from the export wrapper, as in D41; the stored result is all the export keeps  (pattern 1 of 5 in this row)  fmt 0.0%
        values: D=0.657324983
    E  =FILTER('Coverage by cohort'!V$3:V949,'Coverage by cohort'!$A$3:$A949=$B41,'Coverage by cohort'!$B$3:$B949=$C41)   <- Google-only formula recovered from the export wrapper, as in E41; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0.0%
        values: E=0.5297712543
    F  =FILTER('Coverage by cohort'!X$3:X949,'Coverage by cohort'!$A$3:$A949=$B41,'Coverage by cohort'!$B$3:$B949=$C41)   <- Google-only formula recovered from the export wrapper, as in F41; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt #,##0
        values: F=1494452
    G  =F41/SUM($F$6:$F$42)   <- as written in G41  (pattern 4 of 5 in this row)  fmt 0.0%
        values: G=0.02443701352
    H  =(E41/$D$46)/D41   <- as written in H41  (pattern 5 of 5 in this row)  fmt 0%
        values: H=0.8955003115
[43] B="Calculation of average over-reporting based on BCG scar rates"
[44] B="Proportion of children reported to be vaccinated against BCG"
    D  =SUMPRODUCT(D6:D41,G6:G41)   <- as written in D44  fmt 0.0%
        values: D=0.6156245923
[45] B="Proportion of children with BCG scars detected"
    D  =SUMPRODUCT(E6:E41,G6:G41)   <- as written in D45  fmt 0.0%
        values: D=0.5543891206
[46] B="Proportion of children who receive BCG vaccine who are expected to scar" [note]
    D  entered values: D=0.9  fmt 0%
[47] B="Proportion of children we think were vaccinated based on scarring"
    D  =D45/D46   <- as written in D47  fmt 0.0%
        values: D=0.6159879118
[48] B="Implied adjustment due to reporting bias"
    D  =(D47/D44)-1   <- as written in D48  fmt 0.000%
        values: D=0.0005901640419
```
