# Coverage by State

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] H="Coverage data by Cohort" | I="Raw 3/15" | S="Aggregated Coverage for State by Total Population of Cohort LGAs Survey count is also averaged, along with the Vaccine numbers" | AC="Aggregated Coverage for State by Population Selected for Survey"
[2] E="Survey" | F="Start Date" | G="End Date" | I="Surveys" | J="BCG" | K="PENTA1" | L="PENTA2" | M="PENTA3" | N="MEASLES" | O="Vitamin A" | P="% Surveys with Scar Reports" [note] | Q="BCG Scar Presence" | S="Surveys" | T="BCG" | U="PENTA1" | V="PENTA2" | W="PENTA3" | X="MEASLES" | Y="Vitamin A" | Z="% Surveys with Scar Reports" [note] | AA="BCG Scar Presence" | AC="Surveys" | AD="BCG" | AE="PENTA1" | AF="PENTA2" | AG="PENTA3" | AH="MEASLES" | AI="Vitamin A" | AJ="% Surveys with Scar Reports" [note] | AK="BCG Scar Presence"
[3]
    E  =_xlfn.XLOOKUP(B3,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E3  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44910, G=45117  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B3&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I3  (pattern 2 of 4 in this row)  fmt #
        values: I=424
    J:Q  entered values: J=0.7900943396, K=0.7641509434, L=0.6580188679, M=0.5566037736, N=0.4637681159, O=0.6462264151, P=0.875, Q=0.7574123989  fmt 0.00%
    S:Y,AA  =AVERAGE.WEIGHTED(I3,$C3)   <- Google-only formula recovered from the export wrapper, as in S3; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=424, T=0.7900943396, U=0.7641509434, V=0.6580188679, W=0.5566037736, X=0.4637681159, Y=0.6462264151, AA=0.7574123989
    AC:AI,AK  =AVERAGE.WEIGHTED(I3,$D3)   <- Google-only formula recovered from the export wrapper, as in AC3; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=424, AD=0.7900943396, AE=0.7641509434, AF=0.6580188679, AG=0.5566037736, AH=0.4637681159, AI=0.6462264151, AK=0.7574123989
    H,R,Z,AB,AJ  EMPTY (no value, no formula)
[4]
    E  =_xlfn.XLOOKUP(B4,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E4  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44687, G=44755  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B4&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I4  (pattern 2 of 4 in this row)  fmt #
        values: I=418
    J:Q  entered values: J=0.4258373206, K=0.3301435407, L=0.2822966507, M=0.2081339713, N=0.201754386, O=0.4210526316, P=0.7727272727, Q=0.3374613003  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I4:I6,$C4:$C6)   <- Google-only formula recovered from the export wrapper, as in S4; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=382.224509, T=0.537963102, U=0.4824031888, V=0.4354797708, W=0.3388507979, X=0.3358788732, Y=0.4997015655, Z=0.8009828507, AA=0.4804185991
    AC:AK  =AVERAGE.WEIGHTED(I4:I6,$D4:$D6)   <- Google-only formula recovered from the export wrapper, as in AC4; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=381.8850064, AD=0.5385703655, AE=0.4831400099, AF=0.4361902654, AG=0.3393499351, AH=0.3364705111, AI=0.5001270333, AJ=0.8011944468, AK=0.4810545766
    H,R,AB  EMPTY (no value, no formula)
[5]
    E  =_xlfn.XLOOKUP(B5,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E5  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44749, G=44846  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B5&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I5  (pattern 2 of 2 in this row)  fmt #
        values: I=408
    J:Q  entered values: J=0.5661764706, K=0.5416666667, L=0.5024509804, M=0.4215686275, N=0.4017857143, O=0.5196078431, P=0.7941176471, Q=0.549382716  fmt 0.00%
    H  EMPTY (no value, no formula)
[6]
    E  =_xlfn.XLOOKUP(B6,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E6  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44819, G=44905  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B6&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I6  (pattern 2 of 2 in this row)  fmt #
        values: I=307
    J:Q  entered values: J=0.6384364821, K=0.5928338762, L=0.5374592834, M=0.3941368078, N=0.4161490683, O=0.5700325733, P=0.8436482085, Q=0.5675675676  fmt 0.00%
    H  EMPTY (no value, no formula)
[7]
    E  =_xlfn.XLOOKUP(B7,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E7  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44788, G=44841  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B7&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I7  (pattern 2 of 4 in this row)  fmt #
        values: I=323
    J:Q  entered values: J=0.6656346749, K=0.600619195, L=0.5665634675, M=0.4458204334, N=0.4171428571, O=0.427244582, P=0.8359133127, Q=0.6074074074  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I7:I8,$C7:$C8)   <- Google-only formula recovered from the export wrapper, as in S7; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=305.9715682, T=0.7006606587, U=0.6493610714, V=0.605578958, W=0.4760637212, X=0.4471193273, Y=0.5108710817, Z=0.8104959144, AA=0.6407490333
    AC:AK  =AVERAGE.WEIGHTED(I7:I8,$D7:$D8)   <- Google-only formula recovered from the export wrapper, as in AC7; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=305.9715682, AD=0.7006606587, AE=0.6493610714, AF=0.605578958, AG=0.4760637212, AH=0.4471193273, AI=0.5108710817, AJ=0.8104959144, AK=0.6407490333
    H,R,AB  EMPTY (no value, no formula)
[8]
    E  =_xlfn.XLOOKUP(B8,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E8  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44889, G=44942  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B8&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I8  (pattern 2 of 2 in this row)  fmt #
        values: I=274
    J:Q  entered values: J=0.7664233577, K=0.7408759124, L=0.6788321168, M=0.5328467153, N=0.5034013605, O=0.6678832117, P=0.7627737226, Q=0.7033492823  fmt 0.00%
    H  EMPTY (no value, no formula)
[9]
    E  =_xlfn.XLOOKUP(B9,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E9  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44462, G=44539  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B9&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I9  (pattern 2 of 4 in this row)  fmt #
        values: I=440
    J:Q  entered values: J=0.5068181818, K=0.4431818182, L=0.4113636364, M=0.2977272727, N=0.2876712329, O=0.5431818182, P=0.8409090909, Q=0.3972972973  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I9:I12,$C9:$C12)   <- Google-only formula recovered from the export wrapper, as in S9; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=434.9552145, T=0.5983508345, U=0.5701825163, V=0.514958994, W=0.3947624216, X=0.3675421912, Y=0.5431232362, Z=0.8258241284, AA=0.4549102032
    AC:AK  =AVERAGE.WEIGHTED(I9:I12,$D9:$D12)   <- Google-only formula recovered from the export wrapper, as in AC9; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=434.339755, AD=0.5991231246, AE=0.5709374052, AF=0.5151087074, AG=0.395135456, AH=0.3688754776, AI=0.5430407353, AJ=0.8251759461, AK=0.455265249
    H,R,AB  EMPTY (no value, no formula)
[10]
    E  =_xlfn.XLOOKUP(B10,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E10  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44508, G=44627  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B10&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I10  (pattern 2 of 2 in this row)  fmt #
        values: I=462
    J:Q  entered values: J=0.4675324675, K=0.4458874459, L=0.4155844156, M=0.3268398268, N=0.2727272727, O=0.4761904762, P=0.8095238095, Q=0.3315508021  fmt 0.00%
    H  EMPTY (no value, no formula)
[11]
    E  =_xlfn.XLOOKUP(B11,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E11  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44602, G=44674  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B11&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I11  (pattern 2 of 2 in this row)  fmt #
        values: I=408
    J:Q  entered values: J=0.6862745098, K=0.6593137255, L=0.5759803922, M=0.4460784314, N=0.4508928571, O=0.5710784314, P=0.8161764706, Q=0.5255255255  fmt 0.00%
    H  EMPTY (no value, no formula)
[12]
    E  =_xlfn.XLOOKUP(B12,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E12  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44712, G=44831  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B12&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I12  (pattern 2 of 2 in this row)  fmt #
        values: I=457
    J:Q  entered values: J=0.6717724289, K=0.6805251641, L=0.6280087527, M=0.4857768053, N=0.3961538462, O=0.5557986871, P=0.8446389497, Q=0.5129533679  fmt 0.00%
    H  EMPTY (no value, no formula)
[13]
    E  =_xlfn.XLOOKUP(B13,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E13  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44867, G=44951  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B13&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I13  (pattern 2 of 4 in this row)  fmt #
        values: I=355
    J:Q  entered values: J=0.6394366197, K=0.6028169014, L=0.5098591549, M=0.414084507, N=0.3233830846, O=0.4732394366, P=0.7521126761, Q=0.5617977528  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I13,$C13)   <- Google-only formula recovered from the export wrapper, as in S13; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=355, T=0.6394366197, U=0.6028169014, V=0.5098591549, W=0.414084507, X=0.3233830846, Y=0.4732394366, Z=0.7521126761, AA=0.5617977528
    AC:AK  =AVERAGE.WEIGHTED(I13,$D13)   <- Google-only formula recovered from the export wrapper, as in AC13; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=355, AD=0.6394366197, AE=0.6028169014, AF=0.5098591549, AG=0.414084507, AH=0.3233830846, AI=0.4732394366, AJ=0.7521126761, AK=0.5617977528
    H,R,AB  EMPTY (no value, no formula)
[14]
    E  =_xlfn.XLOOKUP(B14,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E14  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44840, G=44893  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B14&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I14  (pattern 2 of 4 in this row)  fmt #
        values: I=347
    J:Q  entered values: J=0.590778098, K=0.5417867435, L=0.4812680115, M=0.3515850144, N=0.2711864407, O=0.4207492795, P=0.8472622478, Q=0.4965986395  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I14:I17,$C14:$C17)   <- Google-only formula recovered from the export wrapper, as in S14; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=399.8645001, T=0.6590752455, U=0.6078431766, V=0.5266265181, W=0.4011765744, X=0.3521818038, Y=0.49264579, Z=0.863437001, AA=0.5827700676
    AC:AK  =AVERAGE.WEIGHTED(I14:I17,$D14:$D17)   <- Google-only formula recovered from the export wrapper, as in AC14; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=401.6256392, AD=0.6615309577, AE=0.6100978997, AF=0.5280739401, AG=0.4025748151, AH=0.3539361991, AI=0.4949198856, AJ=0.8631738499, AK=0.5857739231
    H,R,AB  EMPTY (no value, no formula)
[15]
    E  =_xlfn.XLOOKUP(B15,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E15  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44866, G=44915  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B15&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I15  (pattern 2 of 2 in this row)  fmt #
        values: I=341
    J:Q  entered values: J=0.5865102639, K=0.5454545455, L=0.4868035191, M=0.3519061584, N=0.3410404624, O=0.4105571848, P=0.9032258065, Q=0.4837662338  fmt 0.00%
    H  EMPTY (no value, no formula)
[16]
    E  =_xlfn.XLOOKUP(B16,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E16  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44918, G=44992  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B16&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I16  (pattern 2 of 2 in this row)  fmt #
        values: I=348
    J:Q  entered values: J=0.5431034483, K=0.4971264368, L=0.4626436782, M=0.3879310345, N=0.2287234043, O=0.4540229885, P=0.8390804598, Q=0.4794520548  fmt 0.00%
    H  EMPTY (no value, no formula)
[17]
    E  =_xlfn.XLOOKUP(B17,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E17  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44993, G=45111  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B17&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I17  (pattern 2 of 4 in this row)  fmt #
        values: I=495
    J:Q  entered values: J=0.8, K=0.7373737374, L=0.6080808081, M=0.4707070707, N=0.4541832669, O=0.6101010101, P=0.8505050505, Q=0.7482185273  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I17:I18,$C17:$C18)   <- Google-only formula recovered from the export wrapper, as in S17; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=469.2222367, T=0.7255916854, U=0.6665026437, V=0.5613296527, W=0.4367813575, X=0.4047813231, Y=0.5551256953, Z=0.8451943934, AA=0.6576649621
    AC:AK  =AVERAGE.WEIGHTED(I17:I18,$D17:$D18)   <- Google-only formula recovered from the export wrapper, as in AC17; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=477.3139566, AD=0.7489486862, AE=0.6887493, AF=0.5760049855, AG=0.4474307441, AH=0.4202887466, AI=0.5723826172, AJ=0.8468614251, AK=0.6860900073
    H,R,AB  EMPTY (no value, no formula)
[18]
    E  =_xlfn.XLOOKUP(B18,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E18  (pattern 1 of 3 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44463, G=44600  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B18&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I18  (pattern 2 of 3 in this row)  fmt #
        values: I=382
    J:Q,T:AA  entered values: J=0.4738219895, K=0.4267015707, L=0.4031413613, M=0.3219895288, N=0.2376237624, O=0.3691099476, P=0.8272251309, Q=0.3512658228, T=0.3324285538, U=0.2850537867, V=0.2564215864, W=0.173647039, X=0.1796113686, Y=0.4294881272, Z=0.4294881272, AA=0.2827048624  fmt 0.00%
    S  entered values: S=362.3403662  fmt 0
    AC:AK  =AVERAGE.WEIGHTED(I18:I19,$D18:$D19)   <- Google-only formula recovered from the export wrapper, as in AC18; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0
        values: AC=392.1619711, AD=0.4351979049, AE=0.4074522217, AF=0.385436775, AG=0.309180035, AH=0.2452527038, AI=0.3694961383, AJ=0.8276965845, AK=0.3411734081
    H,R,AB  EMPTY (no value, no formula)
[19]
    E  =_xlfn.XLOOKUP(B19,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E19  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44602, G=44712  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B19&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I19  (pattern 2 of 2 in this row)  fmt #
        values: I=408
    J:Q  entered values: J=0.375, K=0.3774509804, L=0.3578431373, M=0.2892156863, N=0.2571428571, O=0.3700980392, P=0.8284313725, Q=0.325443787  fmt 0.00%
    H  EMPTY (no value, no formula)
[20]
    E  =_xlfn.XLOOKUP(B20,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E20  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44924, G=44972  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B20&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I20  (pattern 2 of 4 in this row)  fmt #
        values: I=331
    J:Q  entered values: J=0.2688821752, K=0.2598187311, L=0.2145015106, M=0.1480362538, N=0.1428571429, O=0.4531722054, P=0.836858006, Q=0.2490974729  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I20:I22,$C20:$C22)   <- Google-only formula recovered from the export wrapper, as in S20; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=400.446754, T=0.3576865389, U=0.3060878959, V=0.2590649288, W=0.1734104936, X=0.1993177525, Y=0.4401796718, Z=0.7817740349, AA=0.2981204658
    AC:AK  =AVERAGE.WEIGHTED(I20:I22,$D20:$D22)   <- Google-only formula recovered from the export wrapper, as in AC20; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=399.2485804, AD=0.3568923558, AE=0.3054265235, AF=0.2589818145, AG=0.1734179312, AH=0.1986981276, AI=0.4398434992, AJ=0.7831939224, AK=0.2976357552
    H,R,AB  EMPTY (no value, no formula)
[21]
    E  =_xlfn.XLOOKUP(B21,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E21  (pattern 1 of 2 in this row)  fmt 0
        values: E=Control
    F:G  entered values: F=44825, G=44939  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B21&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I21  (pattern 2 of 2 in this row)  fmt #
        values: I=387
    J:Q  entered values: J=0.3824289406, K=0.3049095607, L=0.2894056848, M=0.1937984496, N=0.2085308057, O=0.4108527132, P=0.819121447, Q=0.309148265  fmt 0.00%
    H  EMPTY (no value, no formula)
[22]
    E  =_xlfn.XLOOKUP(B22,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E22  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44996, G=45126  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B22&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I22  (pattern 2 of 2 in this row)  fmt #
        values: I=480
    J:Q  entered values: J=0.4104166667, K=0.35, L=0.2645833333, M=0.1729166667, N=0.2404580153, O=0.4625, P=0.6875, Q=0.3303030303  fmt 0.00%
    H  EMPTY (no value, no formula)
[23]
    E  =_xlfn.XLOOKUP(B23,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E23  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44551, G=44665  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B23&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I23  (pattern 2 of 4 in this row)  fmt #
        values: I=409
    J:Q  entered values: J=0.3325183374, K=0.2640586797, L=0.2493887531, M=0.1784841076, N=0.1493775934, O=0.2958435208, P=0.586797066, Q=0.3625  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I23:I25,$C23:$C25)   <- Google-only formula recovered from the export wrapper, as in S23; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=396.4971757, T=0.2860195923, U=0.220269078, V=0.2068434304, W=0.1515525702, X=0.160878729, Y=0.3146205864, Z=0.6014795125, AA=0.284369727
    AC:AK  =AVERAGE.WEIGHTED(I23:I25,$D23:$D25)   <- Google-only formula recovered from the export wrapper, as in AC23; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=396.4112521, AD=0.2860619482, AE=0.2202475442, AF=0.2068230177, AG=0.1515047866, AH=0.1608222617, AI=0.3143904225, AJ=0.6013385541, AK=0.2845399501
    H,R,AB  EMPTY (no value, no formula)
[24]
    E  =_xlfn.XLOOKUP(B24,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E24  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44637, G=44721  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B24&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I24  (pattern 2 of 2 in this row)  fmt #
        values: I=352
    J:Q  entered values: J=0.2357954545, K=0.1534090909, L=0.1420454545, M=0.09943181818, N=0.1586538462, O=0.2670454545, P=0.5767045455, Q=0.2315270936  fmt 0.00%
    H  EMPTY (no value, no formula)
[25]
    E  =_xlfn.XLOOKUP(B25,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E25  (pattern 1 of 2 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44718, G=44832  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B25&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I25  (pattern 2 of 2 in this row)  fmt #
        values: I=432
    J:Q  entered values: J=0.2685185185, K=0.2291666667, L=0.2152777778, M=0.1712962963, N=0.1842105263, O=0.4097222222, P=0.6597222222, Q=0.2140350877  fmt 0.00%
    H  EMPTY (no value, no formula)
[26]
    E  =_xlfn.XLOOKUP(B26,'Survey Dates'!A:A,{'Survey Dates'!B:B, 'Survey Dates'!D:D, 'Survey Dates'!E:E})   <- as written in E26  (pattern 1 of 4 in this row)  fmt 0
        values: E=Baseline
    F:G  entered values: F=44637, G=44721  fmt yyyy"-"mm"-"dd
    I  =_xlfn.XLOOKUP(B26&I$1,'Cohort Coverage'!A:A&'Cohort Coverage'!C:C,'Cohort Coverage'!G:O)   <- as written in I26  (pattern 2 of 4 in this row)  fmt #
        values: I=352
    J:Q  entered values: J=0.2357954545, K=0.1534090909, L=0.1420454545, M=0.09943181818, N=0.1586538462, O=0.2670454545, P=0.5767045455, Q=0.2315270936  fmt 0.00%
    S:AA  =AVERAGE.WEIGHTED(I26,$C26)   <- Google-only formula recovered from the export wrapper, as in S26; the stored result is all the export keeps  (pattern 3 of 4 in this row)  fmt 0
        values: S=352, T=0.2357954545, U=0.1534090909, V=0.1420454545, W=0.09943181818, X=0.1586538462, Y=0.2670454545, Z=0.5767045455, AA=0.2315270936
    AC:AK  =AVERAGE.WEIGHTED(I26,$D26)   <- Google-only formula recovered from the export wrapper, as in AC26; the stored result is all the export keeps  (pattern 4 of 4 in this row)  fmt 0
        values: AC=352, AD=0.2357954545, AE=0.1534090909, AF=0.1420454545, AG=0.09943181818, AH=0.1586538462, AI=0.2670454545, AJ=0.5767045455, AK=0.2315270936
    H,R,AB  EMPTY (no value, no formula)
```
