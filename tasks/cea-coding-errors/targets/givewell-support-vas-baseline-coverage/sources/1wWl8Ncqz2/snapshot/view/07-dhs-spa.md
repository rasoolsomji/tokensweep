# DHS & SPA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="DHS and SPA Surveys over time - GW countries since 2010 only"
[3] B="https://dhsprogram.com/methodology/survey-search.cfm?sendsearch=1&YrFrom=2010&YrTo=2024&str1=76,50,4,59,243,7,67,20,23,25,61,29,30,36,208,39,41,44,&str2=1,2,3,17,5,6,19,&crt=1&listgrp=0"
[4] O="Category" | P="GiveWell"
[5] B="SPA questionnaire: https://dhsprogram.com/pubs/pdf/SPAQ8/SPA_Combined_QRE_EN_20April2022.pdf" | O="Countries surveyed"
    P  =COUNTIF($P$10:$P$27, ">0")   <- as written in P5
        values: P=18
[6] O="Total surveys completed"
    P  =SUM(P$10:P$27)   <- as written in P6
        values: P=45
[7] O="Total surveys ongoing"
    P  =SUM(Q$10:Q$27)   <- as written in P7
        values: P=8
[9] B="Country/Year" | C="Type" | D="Status" | E="Phase" | F="Recode" | G="Dates of Fieldwork" | H="Final Report" | I="Survey Datasets" | J="GPS Datasets" | K="HIV/Other Biomarkers Datasets" | L="SPA Datasets" | M="Country for COUNTIF" | O="Country" | P="Completed" | Q="Ongoing" | R="Total" | T="Country"
    U  entered values: U=2010
    V:AI  =U9+1   <- as written in V9
        values: V=2011, W=2012, X=2013, Y=2014, Z=2015, AA=2016, AB=2017, AC=2018, AD=2019, AE=2020, AF=2021, AG=2022, AH=2023, AI=2024
[10] B="Angola" | O="Angola" | T="Angola"
    P:Q  =COUNTIFS($M$11:$M$120, $O10, $D$11:$D$120, P$9)   <- as written in P10  (pattern 1 of 2 in this row)
        values: P=1, Q=1
    R  =SUM(P10:Q10)   <- as written in R10  (pattern 2 of 2 in this row)
        values: R=2
[11] B="Angola 2023" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="08/2023- 12/2023" | H:K="Ongoing" | L="Not Applicable" | O="Burkina Faso" | T="Burkina Faso"
    M  =IFERROR(LEFT(B11, FIND(" ", B11)-1), "")   <- as written in M11  (pattern 1 of 3 in this row)
        values: M=Angola
    P:Q  =COUNTIFS($M$11:$M$120, $O11, $D$11:$D$120, P$9)   <- as written in P11  (pattern 2 of 3 in this row)
        values: P=2, Q=0
    R  =SUM(P11:Q11)   <- as written in R11  (pattern 3 of 3 in this row)
        values: R=2
    N  EMPTY (no value, no formula)
[12] B="Angola 2015-16" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="11/2015- 02/2016" | H="Available" | I:K="Data Available" | L="Not Applicable" | O="Cameroon" | T="Cameroon"
    M  =IFERROR(LEFT(B12, FIND(" ", B12)-1), "")   <- as written in M12  (pattern 1 of 3 in this row)
        values: M=Angola
    P:Q  =COUNTIFS($M$11:$M$120, $O12, $D$11:$D$120, P$9)   <- as written in P12  (pattern 2 of 3 in this row)
        values: P=2, Q=0
    R  =SUM(P12:Q12)   <- as written in R12  (pattern 3 of 3 in this row)
        values: R=2
    N  EMPTY (no value, no formula)
[13] B="Burkina Faso" | O="Chad" | T="Chad"
    P:Q  =COUNTIFS($M$11:$M$120, $O13, $D$11:$D$120, P$9)   <- as written in P13  (pattern 1 of 2 in this row)
        values: P=1, Q=0
    R  =SUM(P13:Q13)   <- as written in R13  (pattern 2 of 2 in this row)
        values: R=1
[14] B="Burkina Faso 2021" | C="Standard DHS" | D="Completed" | E:F="DHS-VIII" | G="07/2021- 12/2021" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | M="Burkina Faso" | O="Côte d'Ivoire" | T="Côte d'Ivoire"
    P:Q  =COUNTIFS($M$11:$M$120, $O14, $D$11:$D$120, P$9)   <- as written in P14  (pattern 1 of 2 in this row)
        values: P=2, Q=0
    R  =SUM(P14:Q14)   <- as written in R14  (pattern 2 of 2 in this row)
        values: R=2
[15] B="Burkina Faso 2010" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="05/2010- 01/2011" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Burkina Faso" | O="DRC" | T="DRC"
    P:Q  =COUNTIFS($M$11:$M$120, $O15, $D$11:$D$120, P$9)   <- as written in P15  (pattern 1 of 2 in this row)
        values: P=2, Q=1
    R  =SUM(P15:Q15)   <- as written in R15  (pattern 2 of 2 in this row)
        values: R=3
[16] B="Cameroon" | O="Guinea" | T="Guinea"
    M  =IFERROR(LEFT(B16, FIND(" ", B16)-1), "")   <- as written in M16  (pattern 1 of 3 in this row)
        values: M=
    P:Q  =COUNTIFS($M$11:$M$120, $O16, $D$11:$D$120, P$9)   <- as written in P16  (pattern 2 of 3 in this row)
        values: P=2, Q=0
    R  =SUM(P16:Q16)   <- as written in R16  (pattern 3 of 3 in this row)
        values: R=2
    N  EMPTY (no value, no formula)
[17] B="Cameroon 2018" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="06/2018- 12/2018" | H="Available" | I:K="Data Available" | L="Not Applicable" | O="Kenya" | T="Kenya"
    M  =IFERROR(LEFT(B17, FIND(" ", B17)-1), "")   <- as written in M17  (pattern 1 of 3 in this row)
        values: M=Cameroon
    P:Q  =COUNTIFS($M$11:$M$120, $O17, $D$11:$D$120, P$9)   <- as written in P17  (pattern 2 of 3 in this row)
        values: P=3, Q=0
    R  =SUM(P17:Q17)   <- as written in R17  (pattern 3 of 3 in this row)
        values: R=3
    N  EMPTY (no value, no formula)
[18] B="Cameroon 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="01/2011- 08/2011" | H="Available" | I:K="Data Available" | L="Not Applicable" | O="Madagascar" | T="Madagascar"
    M  =IFERROR(LEFT(B18, FIND(" ", B18)-1), "")   <- as written in M18  (pattern 1 of 3 in this row)
        values: M=Cameroon
    P:Q  =COUNTIFS($M$11:$M$120, $O18, $D$11:$D$120, P$9)   <- as written in P18  (pattern 2 of 3 in this row)
        values: P=1, Q=0
    R  =SUM(P18:Q18)   <- as written in R18  (pattern 3 of 3 in this row)
        values: R=1
    N  EMPTY (no value, no formula)
[19] B="Chad" | O="Mali" | T="Mali"
    M  =IFERROR(LEFT(B19, FIND(" ", B19)-1), "")   <- as written in M19  (pattern 1 of 3 in this row)
        values: M=
    P:Q  =COUNTIFS($M$11:$M$120, $O19, $D$11:$D$120, P$9)   <- as written in P19  (pattern 2 of 3 in this row)
        values: P=2, Q=1
    R  =SUM(P19:Q19)   <- as written in R19  (pattern 3 of 3 in this row)
        values: R=3
    N  EMPTY (no value, no formula)
[20] B="Chad 2014-15" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="10/2014- 04/2015" | H="Available" | I:K="Data Available" | L="Not Applicable" | O="Mozambique" | T="Mozambique"
    M  =IFERROR(LEFT(B20, FIND(" ", B20)-1), "")   <- as written in M20  (pattern 1 of 3 in this row)
        values: M=Chad
    P:Q  =COUNTIFS($M$11:$M$120, $O20, $D$11:$D$120, P$9)   <- as written in P20  (pattern 2 of 3 in this row)
        values: P=1, Q=1
    R  =SUM(P20:Q20)   <- as written in R20  (pattern 3 of 3 in this row)
        values: R=2
    N  EMPTY (no value, no formula)
[21] B="Congo Democratic Republic" | O="Niger" | T="Niger"
    P:Q  =COUNTIFS($M$11:$M$120, $O21, $D$11:$D$120, P$9)   <- as written in P21  (pattern 1 of 2 in this row)
        values: P=1, Q=0
    R  =SUM(P21:Q21)   <- as written in R21  (pattern 2 of 2 in this row)
        values: R=1
[22] B="Congo Democratic Republic 2023" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="10/2023- 01/2024" | H:K="Ongoing" | L="Not Applicable" | M="DRC" | O="Nigeria" | T="Nigeria"
    P:Q  =COUNTIFS($M$11:$M$120, $O22, $D$11:$D$120, P$9)   <- as written in P22  (pattern 1 of 2 in this row)
        values: P=2, Q=1
    R  =SUM(P22:Q22)   <- as written in R22  (pattern 2 of 2 in this row)
        values: R=3
[23] B="Congo Democratic Republic 2017-18" | C="SPA" | D="Completed" | E="DHS-VII" | F="--" | G="10/2017- 04/2018" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available" | M="DRC" | O="Senegal" | T="Senegal"
    P:Q  =COUNTIFS($M$11:$M$120, $O23, $D$11:$D$120, P$9)   <- as written in P23  (pattern 1 of 2 in this row)
        values: P=15, Q=1
    R  =SUM(P23:Q23)   <- as written in R23  (pattern 2 of 2 in this row)
        values: R=16
[24] B="Congo Democratic Republic 2013-14 (1)" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="08/2013- 02/2014" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="DRC" | O="Sierra Leone" | T="Sierra Leone"
    P:Q  =COUNTIFS($M$11:$M$120, $O24, $D$11:$D$120, P$9)   <- as written in P24  (pattern 1 of 2 in this row)
        values: P=2, Q=0
    R  =SUM(P24:Q24)   <- as written in R24  (pattern 2 of 2 in this row)
        values: R=2
[25] B="Cote d'Ivoire" | O="Tanzania" | T="Tanzania"
    P:Q  =COUNTIFS($M$11:$M$120, $O25, $D$11:$D$120, P$9)   <- as written in P25  (pattern 1 of 2 in this row)
        values: P=3, Q=1
    R  =SUM(P25:Q25)   <- as written in R25  (pattern 2 of 2 in this row)
        values: R=4
[26] B="Cote d'Ivoire 2021" | C="Standard DHS" | D="Completed" | E:F="DHS-VIII" | G="09/2021- 12/2021" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | M="Côte d'Ivoire" | O="Togo" | T="Togo"
    P:Q  =COUNTIFS($M$11:$M$120, $O26, $D$11:$D$120, P$9)   <- as written in P26  (pattern 1 of 2 in this row)
        values: P=1, Q=1
    R  =SUM(P26:Q26)   <- as written in R26  (pattern 2 of 2 in this row)
        values: R=2
[27] B="Cote d'Ivoire 2011-12 (2)" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="12/2011- 05/2012" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Côte d'Ivoire" | O="Uganda" | T="Uganda"
    P:Q  =COUNTIFS($M$11:$M$120, $O27, $D$11:$D$120, P$9)   <- as written in P27  (pattern 1 of 2 in this row)
        values: P=2, Q=0
    R  =SUM(P27:Q27)   <- as written in R27  (pattern 2 of 2 in this row)
        values: R=2
[28] B="Guinea"
    M  =IFERROR(LEFT(B28, FIND(" ", B28)-1), "")   <- as written in M28
        values: M=
[29] B="Guinea 2018" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="02/2018- 06/2018" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B29, FIND(" ", B29)-1), "")   <- as written in M29
        values: M=Guinea
[30] B="Guinea 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2012- 10/2012" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B30, FIND(" ", B30)-1), "")   <- as written in M30
        values: M=Guinea
[31] B="Kenya"
    M  =IFERROR(LEFT(B31, FIND(" ", B31)-1), "")   <- as written in M31
        values: M=
[32] B="Kenya 2022" | C="Standard DHS" | D="Completed" | E:F="DHS-VIII" | G="02/2022- 07/2022" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B32, FIND(" ", B32)-1), "")   <- as written in M32
        values: M=Kenya
[33] B="Kenya 2014" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="05/2014- 10/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B33, FIND(" ", B33)-1), "")   <- as written in M33
        values: M=Kenya
[34] B="Kenya 2010" | C="SPA" | D="Completed" | E="DHS-VI" | F="--" | G="01/2010- 04/2010" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B34, FIND(" ", B34)-1), "")   <- as written in M34
        values: M=Kenya
[35] B="Madagascar"
    M  =IFERROR(LEFT(B35, FIND(" ", B35)-1), "")   <- as written in M35
        values: M=
[36] B="Madagascar 2021" | C="Standard DHS" | D="Completed" | E="DHS-VIII" | F="DHS-VII" | G="03/2021- 07/2021" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B36, FIND(" ", B36)-1), "")   <- as written in M36
        values: M=Madagascar
[37] B="Mali"
    M  =IFERROR(LEFT(B37, FIND(" ", B37)-1), "")   <- as written in M37
        values: M=
[38] B="Mali 2023-24" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="12/2023- 03/2024" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B38, FIND(" ", B38)-1), "")   <- as written in M38
        values: M=Mali
[39] B="Mali 2018" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="08/2018- 11/2018" | H="Not Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B39, FIND(" ", B39)-1), "")   <- as written in M39
        values: M=Mali
[40] B="Mali 2012-13" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="11/2012- 02/2013" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B40, FIND(" ", B40)-1), "")   <- as written in M40
        values: M=Mali
[41] B="Mozambique"
    M  =IFERROR(LEFT(B41, FIND(" ", B41)-1), "")   <- as written in M41
        values: M=
[42] B="Mozambique 2022-23" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="07/2022- 03/2023" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B42, FIND(" ", B42)-1), "")   <- as written in M42
        values: M=Mozambique
[43] B="Mozambique 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2011- 11/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B43, FIND(" ", B43)-1), "")   <- as written in M43
        values: M=Mozambique
[44] B="Niger"
    M  =IFERROR(LEFT(B44, FIND(" ", B44)-1), "")   <- as written in M44
        values: M=
[45] B="Niger 2017 (3)" | C="Standard DHS" | D="Under Audit" | E="DHS-VII" | F="--" | G="10/2017- 02/2018" | H="Not Available" | I:K="Not Distributed" | L="Not Applicable"
    M  =IFERROR(LEFT(B45, FIND(" ", B45)-1), "")   <- as written in M45
        values: M=Niger
[46] B="Niger 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="02/2012- 06/2012" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B46, FIND(" ", B46)-1), "")   <- as written in M46
        values: M=Niger
[47] B="Nigeria"
    M  =IFERROR(LEFT(B47, FIND(" ", B47)-1), "")   <- as written in M47
        values: M=
[48] B="Nigeria 2023" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="12/2023- 03/2024" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B48, FIND(" ", B48)-1), "")   <- as written in M48
        values: M=Nigeria
[49] B="Nigeria 2018" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="08/2018- 12/2018" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B49, FIND(" ", B49)-1), "")   <- as written in M49
        values: M=Nigeria
[50] B="Nigeria 2013" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="02/2013- 06/2013" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B50, FIND(" ", B50)-1), "")   <- as written in M50
        values: M=Nigeria
[51] B="Senegal"
    M  =IFERROR(LEFT(B51, FIND(" ", B51)-1), "")   <- as written in M51
        values: M=
[52] B="Senegal 2023" | C="Continuous DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="02/2023- 08/2023" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B52, FIND(" ", B52)-1), "")   <- as written in M52
        values: M=Senegal
[53] B="Senegal 2019" | C="Continuous DHS" | D="Completed" | E="DHS-VIII" | F="DHS-VII" | G="04/2019- 12/2019" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B53, FIND(" ", B53)-1), "")   <- as written in M53
        values: M=Senegal
[54] B="Senegal 2019" | C="SPA" | D="Completed" | E="DHS-VIII" | F="--" | G="04/2019- 02/2020" | H="Available" | I="Not Applicable" | J:K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B54, FIND(" ", B54)-1), "")   <- as written in M54
        values: M=Senegal
[55] B="Senegal 2018" | C="Continuous DHS" | D="Completed" | E="DHS-VIII" | F="DHS-VII" | G="06/2018- 12/2018" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B55, FIND(" ", B55)-1), "")   <- as written in M55
        values: M=Senegal
[56] B="Senegal 2018" | C="SPA" | D="Completed" | E="DHS-VIII" | F="--" | G="04/2018- 12/2018" | H="Available" | I="Not Applicable" | J="Not Yet Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B56, FIND(" ", B56)-1), "")   <- as written in M56
        values: M=Senegal
[57] B="Senegal 2017" | C="Continuous DHS" | D="Completed" | E:F="DHS-VII" | G="04/2017- 12/2017" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B57, FIND(" ", B57)-1), "")   <- as written in M57
        values: M=Senegal
[58] B="Senegal 2017" | C="SPA" | D="Completed" | E="DHS-VII" | F="--" | G="03/2017- 12/2017" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B58, FIND(" ", B58)-1), "")   <- as written in M58
        values: M=Senegal
[59] B="Senegal 2016" | C="SPA" | D="Completed" | E="DHS-VII" | F="--" | G="03/2016- 11/2016" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B59, FIND(" ", B59)-1), "")   <- as written in M59
        values: M=Senegal
[60] B="Senegal 2016 (4)" | C="Continuous DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="01/2016- 10/2016" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B60, FIND(" ", B60)-1), "")   <- as written in M60
        values: M=Senegal
[61] B="Senegal 2015" | C="Continuous DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="01/2015- 10/2015" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B61, FIND(" ", B61)-1), "")   <- as written in M61
        values: M=Senegal
[62] B="Senegal 2015" | C="SPA" | D="Completed" | E="DHS-VII" | F="--" | G="01/2015- 10/2015" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B62, FIND(" ", B62)-1), "")   <- as written in M62
        values: M=Senegal
[63] B="Senegal 2014 (5)" | C="Continuous DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="01/2014- 10/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B63, FIND(" ", B63)-1), "")   <- as written in M63
        values: M=Senegal
[64] B="Senegal 2014 (6)" | C="SPA" | D="Completed" | E="DHS-VII" | F="--" | G="01/2014- 10/2014" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B64, FIND(" ", B64)-1), "")   <- as written in M64
        values: M=Senegal
[65] B="Senegal 2012-13" | C="Continuous DHS" | D="Completed" | E:F="DHS-VI" | G="09/2012- 06/2013" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B65, FIND(" ", B65)-1), "")   <- as written in M65
        values: M=Senegal
[66] B="Senegal 2012-13 (7)" | C="SPA" | D="Completed" | E="DHS-VI" | F="--" | G="11/2012- 07/2013" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B66, FIND(" ", B66)-1), "")   <- as written in M66
        values: M=Senegal
[67] B="Senegal 2010-11" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="10/2010- 04/2011" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B67, FIND(" ", B67)-1), "")   <- as written in M67
        values: M=Senegal
[68] B="Sierra Leone"
[69] B="Sierra Leone 2019" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="05/2019- 08/2019" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Sierra Leone"
[70] B="Sierra Leone 2013" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2013- 10/2013" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Sierra Leone"
[71] B="Tanzania"
    M  =IFERROR(LEFT(B71, FIND(" ", B71)-1), "")   <- as written in M71
        values: M=
[72] B="Tanzania 2022" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="DHS-VII" | G="03/2022- 07/2022" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B72, FIND(" ", B72)-1), "")   <- as written in M72
        values: M=Tanzania
[73] B="Tanzania 2015-16 (8)" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="08/2015- 02/2016" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B73, FIND(" ", B73)-1), "")   <- as written in M73
        values: M=Tanzania
[74] B="Tanzania 2014-15" | C="SPA" | D="Completed" | E="DHS-VII" | F="--" | G="10/2014- 03/2015" | H="Available" | I="Not Applicable" | J="Data Available" | K="Not Collected" | L="Data Available"
    M  =IFERROR(LEFT(B74, FIND(" ", B74)-1), "")   <- as written in M74
        values: M=Tanzania
[75] B="Tanzania 2010 (9)" | C="Standard DHS" | D="Completed" | E="DHS-VI" | F="DHS-V" | G="12/2009- 05/2010" | H="Available" | I:J="Data Available" | K="Other Biomarkers Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B75, FIND(" ", B75)-1), "")   <- as written in M75
        values: M=Tanzania
[76] B="Togo"
    M  =IFERROR(LEFT(B76, FIND(" ", B76)-1), "")   <- as written in M76
        values: M=
[77] B="Togo 2024" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="09/2024- 11/2024" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B77, FIND(" ", B77)-1), "")   <- as written in M77
        values: M=Togo
[78] B="Togo 2013-14" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="11/2013- 04/2014" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B78, FIND(" ", B78)-1), "")   <- as written in M78
        values: M=Togo
[79] B="Uganda"
    M  =IFERROR(LEFT(B79, FIND(" ", B79)-1), "")   <- as written in M79
        values: M=
[80] B="Uganda 2016" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="06/2016- 12/2016" | H="Available" | I:J="Data Available" | K="Other Biomarkers Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B80, FIND(" ", B80)-1), "")   <- as written in M80
        values: M=Uganda
[81] B="Uganda 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2011- 12/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B81, FIND(" ", B81)-1), "")   <- as written in M81
        values: M=Uganda
```
