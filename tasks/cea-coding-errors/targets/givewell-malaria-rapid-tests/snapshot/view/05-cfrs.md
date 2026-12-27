# CFRs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="CFR triangulation"
[3] A="Cases" | B="IHME" | C="World malaria report" [note] | D="MAP (as sense check only)" | E="Location"
[4] A="under 5" | E="Nigeria"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria", 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B4; the stored result is all the export keeps  fmt #,##0
        values: B=30236548
    D  entered values: D=69776358.36  fmt #,##0
[5] A="over 5" | E="Nigeria"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Nigeria", 'GBD 2021'!F:F="Number") -B4   <- Google-only formula recovered from the export wrapper, as in B5; the stored result is all the export keeps  fmt #,##0
        values: B=41038682
[6] A="under 5" | E="West Africa"
    C  =24700000*1239/669   <- as written in C6  fmt #,##0
        values: C=45744843.05
[7] A="over 5" | E="West Africa"
    C  =(123900000-C6)   <- as written in C7  fmt #,##0
        values: C=78155156.95
[8] A="under 5" | E="Kaduna"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna", 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B8; the stored result is all the export keeps  fmt #,##0
        values: B=1930101.1
[9] A="over 5" | E="Kaduna"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Kaduna", 'GBD 2021'!F:F="Number") -B8   <- Google-only formula recovered from the export wrapper, as in B9; the stored result is all the export keeps  fmt #,##0
        values: B=2121141.9
[10] A="under 5" | E="Katsina"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Katsina", 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B10; the stored result is all the export keeps  fmt #,##0
        values: B=1652994.9
    D  entered values: D=3578419.97  fmt #,##0
[11] A="over 5" | E="Katsina"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D="Katsina", 'GBD 2021'!F:F="Number") -B10   <- Google-only formula recovered from the export wrapper, as in B11; the stored result is all the export keeps  fmt #,##0
        values: B=1757011.3
[12] A="under 5" | E="Akwa Ibom"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E12, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  fmt #,##0
        values: B=282580.12
[13] A="over 5" | E="Akwa Ibom"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E13, 'GBD 2021'!F:F="Number") -B12   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  fmt #,##0
        values: B=487682.78
[14] A="under 5" | E="Bauchi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E14, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B14; the stored result is all the export keeps  fmt #,##0
        values: B=1297206.2
[15] A="over 5" | E="Bauchi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E15, 'GBD 2021'!F:F="Number") -B14   <- Google-only formula recovered from the export wrapper, as in B15; the stored result is all the export keeps  fmt #,##0
        values: B=1361571.3
[16] A="under 5" | E="Benue"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E16, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B16; the stored result is all the export keeps  fmt #,##0
        values: B=1049456
[17] A="over 5" | E="Benue"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E17, 'GBD 2021'!F:F="Number") -B16   <- Google-only formula recovered from the export wrapper, as in B17; the stored result is all the export keeps  fmt #,##0
        values: B=1639993.2
[18] A="under 5" | E="Cross River"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E18, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  fmt #,##0
        values: B=274684.1
[19] A="over 5" | E="Cross River"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E19, 'GBD 2021'!F:F="Number") -B18   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  fmt #,##0
        values: B=455785.15
[20] A="under 5" | E="Ebonyi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E20, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B20; the stored result is all the export keeps  fmt #,##0
        values: B=464581.38
[21] A="over 5" | E="Ebonyi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E21, 'GBD 2021'!F:F="Number") -B20   <- Google-only formula recovered from the export wrapper, as in B21; the stored result is all the export keeps  fmt #,##0
        values: B=649050.52
[22] A="under 5" | E="Kebbi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E22, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B22; the stored result is all the export keeps  fmt #,##0
        values: B=983910.6
[23] A="over 5" | E="Kebbi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E23, 'GBD 2021'!F:F="Number") -B22   <- Google-only formula recovered from the export wrapper, as in B23; the stored result is all the export keeps  fmt #,##0
        values: B=1005399.5
[24] A="under 5" | E="Nasarawa"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E24, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B24; the stored result is all the export keeps  fmt #,##0
        values: B=702523.44
[25] A="over 5" | E="Nasarawa"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E25, 'GBD 2021'!F:F="Number") -B24   <- Google-only formula recovered from the export wrapper, as in B25; the stored result is all the export keeps  fmt #,##0
        values: B=988370.56
[26] A="under 5" | E="Oyo"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E26, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B26; the stored result is all the export keeps  fmt #,##0
        values: B=742872.94
[27] A="over 5" | E="Oyo"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E27, 'GBD 2021'!F:F="Number") -B26   <- Google-only formula recovered from the export wrapper, as in B27; the stored result is all the export keeps  fmt #,##0
        values: B=1109011.96
[28] A="under 5" | E="Plateau"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E28, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B28; the stored result is all the export keeps  fmt #,##0
        values: B=1507751
[29] A="over 5" | E="Plateau"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E29, 'GBD 2021'!F:F="Number") -B28   <- Google-only formula recovered from the export wrapper, as in B29; the stored result is all the export keeps  fmt #,##0
        values: B=2412242
[30] A="under 5" | E="Sokoto"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E30, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B30; the stored result is all the export keeps  fmt #,##0
        values: B=1036255.56
[31] A="over 5" | E="Sokoto"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E31, 'GBD 2021'!F:F="Number") -B30   <- Google-only formula recovered from the export wrapper, as in B31; the stored result is all the export keeps  fmt #,##0
        values: B=1164782.44
[32] A="under 5" | E="Zamfara"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E32, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B32; the stored result is all the export keeps  fmt #,##0
        values: B=579024.06
[33] A="over 5" | E="Zamfara"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Incidence", 'GBD 2021'!D:D=E33, 'GBD 2021'!F:F="Number") -B32   <- Google-only formula recovered from the export wrapper, as in B33; the stored result is all the export keeps  fmt #,##0
        values: B=665703.34
[35] A="Deaths"
[36] A="under 5" | E="Nigeria"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria", 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B36; the stored result is all the export keeps  fmt #,##0
        values: B=125988
    D  entered values: D=228313.09  fmt #,##0
[37] A="over 5" | E="Nigeria"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Nigeria", 'GBD 2021'!F:F="Number") -B36   <- Google-only formula recovered from the export wrapper, as in B37; the stored result is all the export keeps  fmt #,##0
        values: B=101372.6147
[38] A="under 5" | E="West Africa"
    C  =17100*311500/25600   <- as written in C38  fmt #,##0
        values: C=208072.2656
[39] A="over 5" | E="West Africa"
    C  =311500-C38   <- as written in C39  fmt #,##0
        values: C=103427.7344
[40] A="under 5" | E="Kaduna"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna", 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B40; the stored result is all the export keeps  fmt #,##0
        values: B=7208.871
[41] A="over 5" | E="Kaduna"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Kaduna", 'GBD 2021'!F:F="Number") -B40   <- Google-only formula recovered from the export wrapper, as in B41; the stored result is all the export keeps  fmt #,##0
        values: B=4722.069
[42] A="under 5" | E="Katsina"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Katsina", 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B42; the stored result is all the export keeps  fmt #,##0
        values: B=8099.527936
    D  entered values: D=11184.59  fmt #,##0
[43] A="over 5" | E="Katsina"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D="Katsina", 'GBD 2021'!F:F="Number") -B42   <- Google-only formula recovered from the export wrapper, as in B43; the stored result is all the export keeps  fmt #,##0
        values: B=3087.603174
[44] A="under 5" | E="Akwa Ibom"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E44, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B44; the stored result is all the export keeps  fmt #,##0
        values: B=1052.527923
[45] A="over 5" | E="Akwa Ibom"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E45, 'GBD 2021'!F:F="Number") -B44   <- Google-only formula recovered from the export wrapper, as in B45; the stored result is all the export keeps  fmt #,##0
        values: B=1619.200596
[46] A="under 5" | E="Bauchi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E46, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B46; the stored result is all the export keeps  fmt #,##0
        values: B=6310.369098
[47] A="over 5" | E="Bauchi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E47, 'GBD 2021'!F:F="Number") -B46   <- Google-only formula recovered from the export wrapper, as in B47; the stored result is all the export keeps  fmt #,##0
        values: B=1930.979909
[48] A="under 5" | E="Benue"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E48, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B48; the stored result is all the export keeps  fmt #,##0
        values: B=3842.440097
[49] A="over 5" | E="Benue"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E49, 'GBD 2021'!F:F="Number") -B48   <- Google-only formula recovered from the export wrapper, as in B49; the stored result is all the export keeps  fmt #,##0
        values: B=3855.132875
[50] A="under 5" | E="Cross River"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E50, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B50; the stored result is all the export keeps  fmt #,##0
        values: B=882.6211636
[51] A="over 5" | E="Cross River"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E51, 'GBD 2021'!F:F="Number") -B50   <- Google-only formula recovered from the export wrapper, as in B51; the stored result is all the export keeps  fmt #,##0
        values: B=1249.871505
[52] A="under 5" | E="Ebonyi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E52, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B52; the stored result is all the export keeps  fmt #,##0
        values: B=1739.340733
[53] A="over 5" | E="Ebonyi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E53, 'GBD 2021'!F:F="Number") -B52   <- Google-only formula recovered from the export wrapper, as in B53; the stored result is all the export keeps  fmt #,##0
        values: B=1756.797042
[54] A="under 5" | E="Kebbi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E54, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B54; the stored result is all the export keeps  fmt #,##0
        values: B=3863.160124
[55] A="over 5" | E="Kebbi"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E55, 'GBD 2021'!F:F="Number") -B54   <- Google-only formula recovered from the export wrapper, as in B55; the stored result is all the export keeps  fmt #,##0
        values: B=2197.483135
[56] A="under 5" | E="Nasarawa"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E56, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B56; the stored result is all the export keeps  fmt #,##0
        values: B=2235.297195
[57] A="over 5" | E="Nasarawa"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E57, 'GBD 2021'!F:F="Number") -B56   <- Google-only formula recovered from the export wrapper, as in B57; the stored result is all the export keeps  fmt #,##0
        values: B=2168.325463
[58] A="under 5" | E="Oyo"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E58, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B58; the stored result is all the export keeps  fmt #,##0
        values: B=2153.286251
[59] A="over 5" | E="Oyo"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E59, 'GBD 2021'!F:F="Number") -B58   <- Google-only formula recovered from the export wrapper, as in B59; the stored result is all the export keeps  fmt #,##0
        values: B=4342.08736
[60] A="under 5" | E="Plateau"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E60, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B60; the stored result is all the export keeps  fmt #,##0
        values: B=4770.056621
[61] A="over 5" | E="Plateau"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E61, 'GBD 2021'!F:F="Number") -B60   <- Google-only formula recovered from the export wrapper, as in B61; the stored result is all the export keeps  fmt #,##0
        values: B=5119.705581
[62] A="under 5" | E="Sokoto"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E62, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B62; the stored result is all the export keeps  fmt #,##0
        values: B=5952.332882
[63] A="over 5" | E="Sokoto"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E63, 'GBD 2021'!F:F="Number") -B62   <- Google-only formula recovered from the export wrapper, as in B63; the stored result is all the export keeps  fmt #,##0
        values: B=2126.53402
[64] A="under 5" | E="Zamfara"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="Under 5", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E64, 'GBD 2021'!F:F="Number")   <- Google-only formula recovered from the export wrapper, as in B64; the stored result is all the export keeps  fmt #,##0
        values: B=2904.764329
[65] A="over 5" | E="Zamfara"
    B  =FILTER('GBD 2021'!I:I, 'GBD 2021'!C:C="All ages", 'GBD 2021'!E:E="Deaths", 'GBD 2021'!D:D=E65, 'GBD 2021'!F:F="Number") -B64   <- Google-only formula recovered from the export wrapper, as in B65; the stored result is all the export keeps  fmt #,##0
        values: B=1003.216837
[67] A="% of cases due to under 5 infections"
[68] A="IHME Nigeria"
    B  =B4/sum(B4:B5)   <- as written in B68  fmt 0%
        values: B=0.4242223841
[69] A="WHO West Africa"
    B  =C6/sum(C6:C7)   <- as written in B69  fmt 0%
        values: B=0.3692077728
[70] A="IHME Kaduna"
    B  =B8/sum(B8:B9)   <- as written in B70  fmt 0%
        values: B=0.4764219525
[71] A="IHME Katsina"
    B  =B10/sum(B10:B11)   <- as written in B71  fmt 0%
        values: B=0.4847483562
[72] A="% of deaths due to under 5 deaths"
[73] A="IHME Nigeria"
    B  =B36/sum(B36:B37)   <- as written in B73  fmt 0%
        values: B=0.5541329142
[74] A="WHO West Africa"
    B  =C38/sum(C38:C39)   <- as written in B74  fmt 0%
        values: B=0.66796875
[75] A="IHME Kaduna"
    B  =B40/sum(B40:B41)   <- as written in B75  fmt 0%
        values: B=0.604216516
[76] A="IHME Katsina"
    B  =B42/sum(B42:B43)   <- as written in B76  fmt 0%
        values: B=0.7240040236
[77] A="Empirical CFRs"
[78] A="under 5"
[79] A="IHME Nigeria"
    B  =B36/B4   <- as written in B79  fmt 0.00%
        values: B=0.00416674549
[80] A="WHO West Africa"
    B  =C38/C6   <- as written in B80  fmt 0.00%
        values: B=0.004548540376
[81] A="IHME Kaduna"
    B  =B40/B8   <- as written in B81  fmt 0.00%
        values: B=0.003734970671
[82] A="IHME Katsina"
    B  =B42/B10   <- as written in B82  fmt 0.00%
        values: B=0.004899911026
[83] A="Akwa Ibom"
    B  =B44/B12   <- as written in B83  fmt 0.00%
        values: B=0.003724706194
[84] A="Bauchi"
    B  =B46/B14   <- as written in B84  fmt 0.00%
        values: B=0.004864584442
[85] A="Benue"
    B  =B48/B16   <- as written in B85  fmt 0.00%
        values: B=0.003661363694
[86] A="Cross River"
    B  =B50/B18   <- as written in B86  fmt 0.00%
        values: B=0.00321322262
[87] A="Ebonyi"
    B  =B52/B20   <- as written in B87  fmt 0.00%
        values: B=0.003743888172
[88] A="Kebbi"
    B  =B54/B22   <- as written in B88  fmt 0.00%
        values: B=0.003926332457
[89] A="Nasarawa"
    B  =B56/B24   <- as written in B89  fmt 0.00%
        values: B=0.003181811549
[90] A="Oyo"
    B  =B58/B26   <- as written in B90  fmt 0.00%
        values: B=0.002898592929
[91] A="Plateau"
    B  =B60/B28   <- as written in B91  fmt 0.00%
        values: B=0.003163689907
[92] A="Sokoto"
    B  =B62/B30   <- as written in B92  fmt 0.00%
        values: B=0.005744078114
[93] A="Zamfara"
    B  =B64/B32   <- as written in B93  fmt 0.00%
        values: B=0.005016655663
[94] A="PMI average"
    B  =average(B83:B93)   <- as written in B94  fmt 0.00%
        values: B=0.003921720522
[95] A="Kaduna (if using WHO age distribution for deaths)" | C="math logic: divide all deaths by under 5 cases (from IHME) and multiply with % of deaths that are under 5 (from WHO)"
    B  =sum(B40:B41)*B74/B8   <- as written in B95  fmt 0.00%
        values: B=0.004129055767
[96] A="Katsina (if using WHO age distribution for deaths)"
    B  =sum(B42:B43)*B74/B10   <- as written in B96  fmt 0.00%
        values: B=0.004520675765
[97] A="Nigeria (if using WHO)"
    B  =sum(B36:B37)*B74/B4   <- as written in B97  fmt 0.00%
        values: B=0.005022722356
[98] A="over 5"
[99] A="IHME Nigeria"
    B  =B37/B5   <- as written in B99  fmt 0.00%
        values: B=0.00247017228
[100] A="WHO West Africa"
    B  =C39/C7   <- as written in B100  fmt 0.00%
        values: B=0.00132336417
[101] A="IHME Kaduna"
    B  =B41/B9   <- as written in B101  fmt 0.00%
        values: B=0.002226191939
[102] A="IHME Katsina"
    B  =B43/B11   <- as written in B102  fmt 0.00%
        values: B=0.001757304107
[103] A="Akwa Ibom"
    B  =B45/B13   <- as written in B103  fmt 0.00%
        values: B=0.003320192268
[104] A="Bauchi"
    B  =B47/B15   <- as written in B104  fmt 0.00%
        values: B=0.001418199626
[105] A="Benue"
    B  =B49/B17   <- as written in B105  fmt 0.00%
        values: B=0.002350700524
[106] A="Cross River"
    B  =B51/B19   <- as written in B106  fmt 0.00%
        values: B=0.002742238323
[107] A="Ebonyi"
    B  =B53/B21   <- as written in B107  fmt 0.00%
        values: B=0.002706718487
[108] A="Kebbi"
    B  =B55/B23   <- as written in B108  fmt 0.00%
        values: B=0.002185681548
[109] A="Nasarawa"
    B  =B57/B25   <- as written in B109  fmt 0.00%
        values: B=0.002193838577
[110] A="Oyo"
    B  =B59/B27   <- as written in B110  fmt 0.00%
        values: B=0.003915275504
[111] A="Plateau"
    B  =B61/B29   <- as written in B111  fmt 0.00%
        values: B=0.002122384728
[112] A="Sokoto"
    B  =B63/B31   <- as written in B112  fmt 0.00%
        values: B=0.001825692032
[113] A="Zamfara"
    B  =B65/B33   <- as written in B113  fmt 0.00%
        values: B=0.00150700286
[114] A="PMI average"
    B  =average(B103:B113)   <- as written in B114  fmt 0.00%
        values: B=0.002389811316
[115] A="Kaduna (if using WHO age distribution for deaths)" | C="math logic: divide all deaths by over 5 cases (from IHME) and multiply with % of deaths that are over 5 (from WHO)"
    B  =sum(B40:B41)*(1-B74)/B9   <- as written in B115  fmt 0.00%
        values: B=0.001867600146
[116] A="Katsina (if using WHO age distribution for deaths)"
    B  =sum(B42:B43)*(1-B74)/B11   <- as written in B116  fmt 0.00%
        values: B=0.002114088354
[117] A="Nigeria (if using WHO)"
    B  =sum(B36:B37)*(1-B74)/B5   <- as written in B117  fmt 0.00%
        values: B=0.001839504229
[118] A="overall"
[119] A="IHME Nigeria"
    B  =sum(B36:B37)/sum(B4:B5)   <- as written in B119  fmt 0.00%
        values: B=0.003189896612
[120] A="WHO West Africa"
    B  =sum(C38:C39)/sum(C6:C7)   <- as written in B120  fmt 0.00%
        values: B=0.002514124294
[121] A="IHME Kaduna"
    B  =sum(B40:B41)/sum(B8:B9)   <- as written in B121  fmt 0.00%
        values: B=0.002945007248
[122] A="IHME Katsina"
    B  =sum(B42:B43)/sum(B10:B11)   <- as written in B122  fmt 0.00%
        values: B=0.003280677645
```
