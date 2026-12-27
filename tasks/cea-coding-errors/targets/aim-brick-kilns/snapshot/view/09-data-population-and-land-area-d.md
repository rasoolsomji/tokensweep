# Data Population and land area d

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Rank" | B="amended name" | C="State or Union Territory" | D="Area (km2)" | I="name" | J="amended name" | K="area (km2)" | L="population" | M="source"
[2] A="1 (S1)" | C="Rajasthan" | I="Azad Kashmir" | M="https://en.wikipedia.org/wiki/Azad_Kashmir"
    B  ="IND-"&C2   <- as written in B2  (pattern 1 of 2 in this row)
        values: B=IND-Rajasthan
    D,K:L  entered values: D=342239, K=13297, L=4045366  fmt #,##0
    J  ="PAK-"&I2   <- as written in J2  (pattern 2 of 2 in this row)
        values: J=PAK-Azad Kashmir
    E:H  EMPTY (no value, no formula)
[3] A="2 (S2)" | C="Madhya Pradesh" | I="Balochistan" | M="https://en.wikipedia.org/wiki/Balochistan,_Pakistan"
    B  ="IND-"&C3   <- as written in B3  (pattern 1 of 2 in this row)
        values: B=IND-Madhya Pradesh
    D,K:L  entered values: D=308252, K=347190, L=14894402  fmt #,##0
    J  ="PAK-"&I3   <- as written in J3  (pattern 2 of 2 in this row)
        values: J=PAK-Balochistan
    E:H  EMPTY (no value, no formula)
[4] A="3 (S3)" | C="Maharashtra" | I="Gilgit-Baltistan" | M="https://en.wikipedia.org/wiki/Gilgit-Baltistan"
    B  ="IND-"&C4   <- as written in B4  (pattern 1 of 2 in this row)
        values: B=IND-Maharashtra
    D,K:L  entered values: D=307713, K=72496, L=1492924  fmt #,##0
    J  ="PAK-"&I4   <- as written in J4  (pattern 2 of 2 in this row)
        values: J=PAK-Gilgit-Baltistan
    E:H  EMPTY (no value, no formula)
[5] A="4 (S4)" | C="Uttar Pradesh" | I="Islamabad" | M="https://en.wikipedia.org/wiki/Islamabad_Capital_Territory"
    B  ="IND-"&C5   <- as written in B5  (pattern 1 of 2 in this row)
        values: B=IND-Uttar Pradesh
    D,L  entered values: D=240928, L=2363863  fmt #,##0
    J  ="PAK-"&I5   <- as written in J5  (pattern 2 of 2 in this row)
        values: J=PAK-Islamabad
    K  entered values: K=906.5
    E:H  EMPTY (no value, no formula)
[6] A="5 (S5)" | C="Gujarat" | I="Khyber Pakhtunkhwa" | M="https://en.wikipedia.org/wiki/Khyber_Pakhtunkhwa"
    B  ="IND-"&C6   <- as written in B6  (pattern 1 of 2 in this row)
        values: B=IND-Gujarat
    D,K:L  entered values: D=196024, K=101741, L=40856097  fmt #,##0
    J  ="PAK-"&I6   <- as written in J6  (pattern 2 of 2 in this row)
        values: J=PAK-Khyber Pakhtunkhwa
    E:H  EMPTY (no value, no formula)
[7] A="6 (S6)" | C="Karnataka" | I="Punjab" | M="https://en.wikipedia.org/wiki/Punjab,_Pakistan"
    B  ="IND-"&C7   <- as written in B7  (pattern 1 of 2 in this row)
        values: B=IND-Karnataka
    D,K:L  entered values: D=191791, K=205344, L=127688922  fmt #,##0
    J  ="PAK-"&I7   <- as written in J7  (pattern 2 of 2 in this row)
        values: J=PAK-Punjab
    E:H  EMPTY (no value, no formula)
[8] A="7 (S7)" | C="Andhra Pradesh" | I="Sindh" | M="https://en.wikipedia.org/wiki/Sindh"
    B  ="IND-"&C8   <- as written in B8  (pattern 1 of 2 in this row)
        values: B=IND-Andhra Pradesh
    D,K:L  entered values: D=162975, K=140914, L=55696147  fmt #,##0
    J  ="PAK-"&I8   <- as written in J8  (pattern 2 of 2 in this row)
        values: J=PAK-Sindh
    E:H  EMPTY (no value, no formula)
[9] A="8 (S8)" | C="Odisha"
    B  ="IND-"&C9   <- as written in B9
        values: B=IND-Odisha
    D  entered values: D=155707  fmt #,##0
[10] A="9 (S9)" | C="Chhattisgarh" | I:J="Bangladesh" | M="https://en.wikipedia.org/wiki/Bangladesh"
    B  ="IND-"&C10   <- as written in B10
        values: B=IND-Chhattisgarh
    D,K:L  entered values: D=135192, K=148460, L=171466990  fmt #,##0
    E:H  EMPTY (no value, no formula)
[11] A="10 (S10)" | C="Tamil Nadu" | I:J="Nepal" | M="https://en.wikipedia.org/wiki/Nepal"
    B  ="IND-"&C11   <- as written in B11
        values: B=IND-Tamil Nadu
    D,K:L  entered values: D=130058, K=147516, L=31122387  fmt #,##0
    E:H  EMPTY (no value, no formula)
[12] A="11 (S11)" | C="Telangana"
    B  ="IND-"&C12   <- as written in B12
        values: B=IND-Telangana
    D  entered values: D=112077  fmt #,##0
[13] A="12 (S12)" | C="Bihar"
    B  ="IND-"&C13   <- as written in B13
        values: B=IND-Bihar
    D  entered values: D=94163  fmt #,##0
[14] A="13 (S13)" | B="IND-West Bengal" | C="West Bengal"
    D  entered values: D=88752  fmt #,##0
[15] A="14 (S14)" | C="Arunachal Pradesh"
    B  ="IND-"&C15   <- as written in B15
        values: B=IND-Arunachal Pradesh
    D  entered values: D=83743  fmt #,##0
[16] A="15 (S15)" | C="Jharkhand"
    B  ="IND-"&C16   <- as written in B16
        values: B=IND-Jharkhand
    D  entered values: D=79716  fmt #,##0
[17] A="16 (S16)" | C="Assam"
    B  ="IND-"&C17   <- as written in B17
        values: B=IND-Assam
    D  entered values: D=78438  fmt #,##0
[18] A="17 (UT1)" | C="Ladakh" | D="59,146 (166,698)"
    B  ="IND-"&C18   <- as written in B18
        values: B=IND-Ladakh
[19] A="18 (S17)" | C="Himachal Pradesh"
    B  ="IND-"&C19   <- as written in B19
        values: B=IND-Himachal Pradesh
    D  entered values: D=55673  fmt #,##0
[20] A="19 (S18)" | C="Uttarakhand"
    B  ="IND-"&C20   <- as written in B20
        values: B=IND-Uttarakhand
    D  entered values: D=53483  fmt #,##0
[21] A="20 (S19)" | C="Punjab"
    B  ="IND-"&C21   <- as written in B21
        values: B=IND-Punjab
    D  entered values: D=50362  fmt #,##0
[22] A="21 (S20)" | C="Haryana"
    B  ="IND-"&C22   <- as written in B22
        values: B=IND-Haryana
    D  entered values: D=44212  fmt #,##0
[23] A="22 (UT2)" | C="Jammu and Kashmir" | D="42,241 (55,538)"
    B  ="IND-"&C23   <- as written in B23
        values: B=IND-Jammu and Kashmir
[24] A="23 (S21)" | C="Kerala"
    B  ="IND-"&C24   <- as written in B24
        values: B=IND-Kerala
    D  entered values: D=38863  fmt #,##0
[25] A="24 (S22)" | C="Meghalaya"
    B  ="IND-"&C25   <- as written in B25
        values: B=IND-Meghalaya
    D  entered values: D=22429  fmt #,##0
[26] A="25 (S23)" | C="Manipur"
    B  ="IND-"&C26   <- as written in B26
        values: B=IND-Manipur
    D  entered values: D=22327  fmt #,##0
[27] A="26 (S24)" | C="Mizoram"
    B  ="IND-"&C27   <- as written in B27
        values: B=IND-Mizoram
    D  entered values: D=21081  fmt #,##0
[28] A="27 (S25)" | C="Nagaland"
    B  ="IND-"&C28   <- as written in B28
        values: B=IND-Nagaland
    D  entered values: D=16579  fmt #,##0
[29] A="28 (S26)" | C="Tripura"
    B  ="IND-"&C29   <- as written in B29
        values: B=IND-Tripura
    D  entered values: D=10491  fmt #,##0
[30] A="29 (UT3)" | C="Andaman and Nicobar Islands"
    B  ="IND-"&C30   <- as written in B30
        values: B=IND-Andaman and Nicobar Islands
    D  entered values: D=8249  fmt #,##0
[31] A="30 (S27)" | C="Sikkim"
    B  ="IND-"&C31   <- as written in B31
        values: B=IND-Sikkim
    D  entered values: D=7096  fmt #,##0
[32] A="31 (S28)" | C="Goa"
    B  ="IND-"&C32   <- as written in B32
        values: B=IND-Goa
    D  entered values: D=3702  fmt #,##0
[33] A="32 (UT4)" | C="National Capital Territory–Delhi"
    B  ="IND-"&C33   <- as written in B33
        values: B=IND-National Capital Territory–Delhi
    D  entered values: D=1484  fmt #,##0
[34] A="33 (UT5)" | C="Dadra and Nagar Haveli and Daman and Diu"
    B  ="IND-"&C34   <- as written in B34
        values: B=IND-Dadra and Nagar Haveli and Daman and…
    D  entered values: D=603
[35] A="34 (UT6)" | C="Puducherry"
    B  ="IND-"&C35   <- as written in B35
        values: B=IND-Puducherry
    D  entered values: D=479
[36] A="35 (UT7)" | C="Chandigarh"
    B  ="IND-"&C36   <- as written in B36
        values: B=IND-Chandigarh
    D  entered values: D=114
[37] A="36 (UT8)" | C="Lakshadweep"
    B  ="IND-"&C37   <- as written in B37
        values: B=IND-Lakshadweep
    D  entered values: D=3
[38] B="PAK-Azad Kashmir" | E="https://en.wikipedia.org/wiki/Azad_Kashmir"
    D  entered values: D=13297  fmt #,##0
[39] B="PAK-Balochistan" | E="https://en.wikipedia.org/wiki/Balochistan,_Pakistan"
    D  entered values: D=347190  fmt #,##0
[40] B="PAK-Gilgit-Baltistan" | E="https://en.wikipedia.org/wiki/Gilgit-Baltistan"
    D  entered values: D=72496  fmt #,##0
[41] B="PAK-Islamabad" | E="https://en.wikipedia.org/wiki/Islamabad_Capital_Territory"
    D  entered values: D=906.5
[42] B="PAK-Khyber-Pakhtunkhwa" | E="https://en.wikipedia.org/wiki/Khyber_Pakhtunkhwa"
    D  entered values: D=101741  fmt #,##0
[43] B="PAK-Punjab" | E="https://en.wikipedia.org/wiki/Punjab,_Pakistan"
    D  entered values: D=205344  fmt #,##0
[44] B="PAK-Sindh" | E="https://en.wikipedia.org/wiki/Sindh"
    D  entered values: D=140914  fmt #,##0
[46] B="Bangladesh" | E="https://en.wikipedia.org/wiki/Bangladesh"
    D  entered values: D=148460  fmt #,##0
[47] B="Nepal" | E="https://en.wikipedia.org/wiki/Nepal"
    D  entered values: D=147516  fmt #,##0
[48] B="India"
    D  entered values: D=3287263  fmt #,##0
[49] B="Pakistan"
    D  entered values: D=881913  fmt #,##0
[52] A="ank" | C="State or Union Territory" | D="Population"
[53] B="Amended name"
[54] A="1 (S1)" | C="Uttar Pradesh"
    B  ="IND-"&C54   <- as written in B54
        values: B=IND-Uttar Pradesh
    D  entered values: D=199812341  fmt #,##0
[55] A="3 (S3)" | C="Maharashtra"
    B  ="IND-"&C55   <- as written in B55
        values: B=IND-Maharashtra
    D  entered values: D=112374333  fmt #,##0
[56] A="2 (S2)" | C="Bihar"
    B  ="IND-"&C56   <- as written in B56
        values: B=IND-Bihar
    D  entered values: D=104099452  fmt #,##0
[57] A="4 (S4)" | C="West Bengal"
    B  ="IND-"&C57   <- as written in B57
        values: B=IND-West Bengal
    D  entered values: D=91276115  fmt #,##0
[58] A="5 (S5)" | C="Madhya Pradesh"
    B  ="IND-"&C58   <- as written in B58
        values: B=IND-Madhya Pradesh
    D  entered values: D=72626809  fmt #,##0
[59] A="6 (S6)" | C="Tamil Nadu"
    B  ="IND-"&C59   <- as written in B59
        values: B=IND-Tamil Nadu
    D  entered values: D=72147030  fmt #,##0
[60] A="7 (S7)" | C="Rajasthan"
    B  ="IND-"&C60   <- as written in B60
        values: B=IND-Rajasthan
    D  entered values: D=68548437  fmt #,##0
[61] A="8 (S8)" | C="Karnataka"
    B  ="IND-"&C61   <- as written in B61
        values: B=IND-Karnataka
    D  entered values: D=61095297  fmt #,##0
[62] A="9 (S9)" | C="Gujarat"
    B  ="IND-"&C62   <- as written in B62
        values: B=IND-Gujarat
    D  entered values: D=60439692  fmt #,##0
[63] A="10 (S10)" | C="Andhra Pradesh"
    B  ="IND-"&C63   <- as written in B63
        values: B=IND-Andhra Pradesh
    D  entered values: D=49577103  fmt #,##0
[64] A="11 (S11)" | C="Odisha"
    B  ="IND-"&C64   <- as written in B64
        values: B=IND-Odisha
    D  entered values: D=41974219  fmt #,##0
[65] A="12 (S12)" | C="Telangana"
    B  ="IND-"&C65   <- as written in B65
        values: B=IND-Telangana
    D  entered values: D=35003674  fmt #,##0
[66] A="13 (S13)" | C="Kerala"
    B  ="IND-"&C66   <- as written in B66
        values: B=IND-Kerala
    D  entered values: D=33406061  fmt #,##0
[67] A="14 (S14)" | C="Jharkhand"
    B  ="IND-"&C67   <- as written in B67
        values: B=IND-Jharkhand
    D  entered values: D=32988134  fmt #,##0
[68] A="15 (S15)" | C="Assam"
    B  ="IND-"&C68   <- as written in B68
        values: B=IND-Assam
    D  entered values: D=31205576  fmt #,##0
[69] A="16 (S16)" | C="Punjab"
    B  ="IND-"&C69   <- as written in B69
        values: B=IND-Punjab
    D  entered values: D=27743338  fmt #,##0
[70] A="17 (S17)" | C="Chhattisgarh"
    B  ="IND-"&C70   <- as written in B70
        values: B=IND-Chhattisgarh
    D  entered values: D=25545198  fmt #,##0
[71] A="18 (S18)" | C="Haryana"
    B  ="IND-"&C71   <- as written in B71
        values: B=IND-Haryana
    D  entered values: D=25351462  fmt #,##0
[72] A="19 (UT1)" | C="NCT of Delhi"
    B  ="IND-"&C72   <- as written in B72
        values: B=IND-NCT of Delhi
    D  entered values: D=16787941  fmt #,##0
[73] A="20 (UT2)" | C="Jammu and Kashmir"
    B  ="IND-"&C73   <- as written in B73
        values: B=IND-Jammu and Kashmir
    D  entered values: D=12267032  fmt #,##0
[74] A="21 (S19)" | C="Uttarakhand"
    B  ="IND-"&C74   <- as written in B74
        values: B=IND-Uttarakhand
    D  entered values: D=10086292  fmt #,##0
[75] A="22 (S20)" | C="Himachal Pradesh"
    B  ="IND-"&C75   <- as written in B75
        values: B=IND-Himachal Pradesh
    D  entered values: D=6864602  fmt #,##0
[76] A="23 (S21)" | C="Tripura"
    B  ="IND-"&C76   <- as written in B76
        values: B=IND-Tripura
    D  entered values: D=3673917  fmt #,##0
[77] A="24 (S22)" | C="Meghalaya"
    B  ="IND-"&C77   <- as written in B77
        values: B=IND-Meghalaya
    D  entered values: D=2966889  fmt #,##0
[78] A="25 (S23)" | C="Manipur[d]"
    B  ="IND-"&C78   <- as written in B78
        values: B=IND-Manipur[d]
    D  entered values: D=2570390  fmt #,##0
[79] A="26 (S24)" | C="Nagaland"
    B  ="IND-"&C79   <- as written in B79
        values: B=IND-Nagaland
    D  entered values: D=1978502  fmt #,##0
[80] A="27 (S25)" | C="Goa"
    B  ="IND-"&C80   <- as written in B80
        values: B=IND-Goa
    D  entered values: D=1458545  fmt #,##0
[81] A="28 (S26)" | C="Arunachal Pradesh"
    B  ="IND-"&C81   <- as written in B81
        values: B=IND-Arunachal Pradesh
    D  entered values: D=1383727  fmt #,##0
[82] A="29 (UT3)" | C="Puducherry"
    B  ="IND-"&C82   <- as written in B82
        values: B=IND-Puducherry
    D  entered values: D=1247953  fmt #,##0
[83] A="30 (S27)" | C="Mizoram"
    B  ="IND-"&C83   <- as written in B83
        values: B=IND-Mizoram
    D  entered values: D=1097206  fmt #,##0
[84] A="31 (UT4)" | C="Chandigarh"
    B  ="IND-"&C84   <- as written in B84
        values: B=IND-Chandigarh
    D  entered values: D=1055450  fmt #,##0
[85] A="32 (S28)" | C="Sikkim"
    B  ="IND-"&C85   <- as written in B85
        values: B=IND-Sikkim
    D  entered values: D=610577  fmt #,##0
[86] A="33 (UT5)" | C="Dadra and Nagar Haveli and Daman and Diu"
    B  ="IND-"&C86   <- as written in B86
        values: B=IND-Dadra and Nagar Haveli and Daman and…
    D  entered values: D=585764  fmt #,##0
[87] A="34 (UT6)" | C="Andaman and Nicobar Islands"
    B  ="IND-"&C87   <- as written in B87
        values: B=IND-Andaman and Nicobar Islands
    D  entered values: D=380581  fmt #,##0
[88] A="35 (UT7)" | C="Ladakh"
    B  ="IND-"&C88   <- as written in B88
        values: B=IND-Ladakh
    D  entered values: D=274000  fmt #,##0
[89] A="36 (UT8)" | C="Lakshadweep"
    B  ="IND-"&C89   <- as written in B89
        values: B=IND-Lakshadweep
    D  entered values: D=64473  fmt #,##0
[90] B="PAK-Azad Kashmir" | E="https://en.wikipedia.org/wiki/Azad_Kashmir"
    D  entered values: D=4045366  fmt #,##0
[91] B="PAK-Balochistan" | E="https://en.wikipedia.org/wiki/Balochistan,_Pakistan"
    D  entered values: D=14894402  fmt #,##0
[92] B="PAK-Gilgit-Baltistan" | E="https://en.wikipedia.org/wiki/Gilgit-Baltistan"
    D  entered values: D=1492924  fmt #,##0
[93] B="PAK-Islamabad" | E="https://en.wikipedia.org/wiki/Islamabad_Capital_Territory"
    D  entered values: D=2363863  fmt #,##0
[94] B="PAK-Khyber Pakhtunkhwa" | E="https://en.wikipedia.org/wiki/Khyber_Pakhtunkhwa"
    D  entered values: D=40856097  fmt #,##0
[95] B="PAK-Punjab" | E="https://en.wikipedia.org/wiki/Punjab,_Pakistan"
    D  entered values: D=127688922  fmt #,##0
[96] B="PAK-Sindh" | E="https://en.wikipedia.org/wiki/Sindh"
    D  entered values: D=55696147  fmt #,##0
```
