# Vit A Questions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="DHS Surveys over time - those with vitamin A questions, since 2010 only"
[3] B="https://dhsprogram.com/methodology/survey-search.cfm?sendsearch=1&YrFrom=2010&YrTo=2024&selmodules=13&crt=1&listgrp=0"
[4] P="Category" | Q="GiveWell" | R="All"
[5] P="Countries surveyed"
    Q  =COUNTIF($Q$10:$Q$27, ">0")   <- as written in Q5  (pattern 1 of 2 in this row)
        values: Q=12
    R  =Q5+COUNTA(P28:P59)   <- as written in R5  (pattern 2 of 2 in this row)
        values: R=44
[6] P="Total surveys completed" | U="THERE'S A PROBLEM BECAUSE THEY USED DHS DATA FOR MADAGASCAR BUT I HAVE NO SURVEYS HERE"
    Q  =SUM(Q$10:Q$27)   <- as written in Q6  (pattern 1 of 2 in this row)
        values: Q=16
    R  =SUM(Q10:Q59)   <- as written in R6  (pattern 2 of 2 in this row)
        values: R=61
[7] P="Total surveys ongoing" | U="Might be in usual set of questions rather than additional?"
    Q  =SUM(R$10:R$27)   <- as written in Q7  (pattern 1 of 2 in this row)
        values: Q=3
    R  =SUM(R10:R59)   <- as written in R7  (pattern 2 of 2 in this row)
        values: R=5
[9] B="Country/Year" | C="Type" | D="Status" | E="Phase" | F="Recode" | G="Dates of Fieldwork" | H="Final Report" | I="Survey Datasets" | J="GPS Datasets" | K="HIV/Other Biomarkers Datasets" | L="SPA Datasets" | M="Country for COUNTIF" | P="Country" | Q="Completed" | R="Ongoing" | S="Total" | U="Country"
    V  entered values: V=2010
    W:AJ  =V9+1   <- as written in W9
        values: W=2011, X=2012, Y=2013, Z=2014, AA=2015, AB=2016, AC=2017, AD=2018, AE=2019, AF=2020, AG=2021, AH=2022, AI=2023, AJ=2024
[10] B="Afghanistan" | P="Angola" | U="Angola"
    Q:R  =COUNTIFS($M$11:$M$120, $P10, $D$11:$D$120, Q$9)   <- as written in Q10  (pattern 1 of 2 in this row)
        values: Q=0, R=0
    S  =SUM(Q10:R10)   <- as written in S10  (pattern 2 of 2 in this row)
        values: S=0
[11] B="Afghanistan 2015" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="06/2015- 02/2016" | H="Available" | I="Data Available" | J="Not Distributed" | K="Not Collected" | L="Not Applicable" | P="Burkina Faso" | U="Burkina Faso"
    M  =IFERROR(LEFT(B11, FIND(" ", B11)-1), "")   <- as written in M11  (pattern 1 of 4 in this row)
        values: M=Afghanistan
    N  =IF(M11="", "", COUNTIF($P$10:$P$27, M11))   <- as written in N11  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P11, $D$11:$D$120, Q$9)   <- as written in Q11  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q11:R11)   <- as written in S11  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[12] B="Bangladesh" | P="Cameroon" | U="Cameroon"
    M  =IFERROR(LEFT(B12, FIND(" ", B12)-1), "")   <- as written in M12  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M12="", "", COUNTIF($P$10:$P$27, M12))   <- as written in N12  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P12, $D$11:$D$120, Q$9)   <- as written in Q12  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q12:R12)   <- as written in S12  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[13] B="Bangladesh 2022" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="08/2022- 12/2022" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable" | P="Chad" | U="Chad"
    M  =IFERROR(LEFT(B13, FIND(" ", B13)-1), "")   <- as written in M13  (pattern 1 of 4 in this row)
        values: M=Bangladesh
    N  =IF(M13="", "", COUNTIF($P$10:$P$27, M13))   <- as written in N13  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P13, $D$11:$D$120, Q$9)   <- as written in Q13  (pattern 3 of 4 in this row)
        values: Q=0, R=0
    S  =SUM(Q13:R13)   <- as written in S13  (pattern 4 of 4 in this row)
        values: S=0
    O  EMPTY (no value, no formula)
[14] B="Bangladesh 2014" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="06/2014- 11/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Côte d'Ivoire" | U="Côte d'Ivoire"
    M  =IFERROR(LEFT(B14, FIND(" ", B14)-1), "")   <- as written in M14  (pattern 1 of 4 in this row)
        values: M=Bangladesh
    N  =IF(M14="", "", COUNTIF($P$10:$P$27, M14))   <- as written in N14  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P14, $D$11:$D$120, Q$9)   <- as written in Q14  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q14:R14)   <- as written in S14  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[15] B="Bangladesh 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="07/2011- 12/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="DRC" | U="DRC"
    M  =IFERROR(LEFT(B15, FIND(" ", B15)-1), "")   <- as written in M15  (pattern 1 of 4 in this row)
        values: M=Bangladesh
    N  =IF(M15="", "", COUNTIF($P$10:$P$27, M15))   <- as written in N15  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P15, $D$11:$D$120, Q$9)   <- as written in Q15  (pattern 3 of 4 in this row)
        values: Q=0, R=1
    S  =SUM(Q15:R15)   <- as written in S15  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[16] B="Burkina Faso" | P="Guinea" | U="Guinea"
    N  =IF(M16="", "", COUNTIF($P$10:$P$27, M16))   <- as written in N16  (pattern 1 of 3 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P16, $D$11:$D$120, Q$9)   <- as written in Q16  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q16:R16)   <- as written in S16  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[17] B="Burkina Faso 2010" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="05/2010- 01/2011" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Burkina Faso" | P="Kenya" | U="Kenya"
    N  =IF(M17="", "", COUNTIF($P$10:$P$27, M17))   <- as written in N17  (pattern 1 of 3 in this row)
        values: N=1
    Q:R  =COUNTIFS($M$11:$M$120, $P17, $D$11:$D$120, Q$9)   <- as written in Q17  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q17:R17)   <- as written in S17  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[18] B="Burundi" | P="Madagascar" | U="Madagascar"
    M  =IFERROR(LEFT(B18, FIND(" ", B18)-1), "")   <- as written in M18  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M18="", "", COUNTIF($P$10:$P$27, M18))   <- as written in N18  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P18, $D$11:$D$120, Q$9)   <- as written in Q18  (pattern 3 of 4 in this row)
        values: Q=0, R=0
    S  =SUM(Q18:R18)   <- as written in S18  (pattern 4 of 4 in this row)
        values: S=0
    O  EMPTY (no value, no formula)
[19] B="Burundi 2016-17" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="10/2016- 02/2017" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Mali" | U="Mali"
    M  =IFERROR(LEFT(B19, FIND(" ", B19)-1), "")   <- as written in M19  (pattern 1 of 4 in this row)
        values: M=Burundi
    N  =IF(M19="", "", COUNTIF($P$10:$P$27, M19))   <- as written in N19  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P19, $D$11:$D$120, Q$9)   <- as written in Q19  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q19:R19)   <- as written in S19  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[20] B="Burundi 2010" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="08/2010- 01/2011" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Mozambique" | U="Mozambique" | V="Incomplete from here onwards"
    M  =IFERROR(LEFT(B20, FIND(" ", B20)-1), "")   <- as written in M20  (pattern 1 of 4 in this row)
        values: M=Burundi
    N  =IF(M20="", "", COUNTIF($P$10:$P$27, M20))   <- as written in N20  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P20, $D$11:$D$120, Q$9)   <- as written in Q20  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q20:R20)   <- as written in S20  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[21] B="Cambodia" | P="Niger" | U="Niger"
    M  =IFERROR(LEFT(B21, FIND(" ", B21)-1), "")   <- as written in M21  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M21="", "", COUNTIF($P$10:$P$27, M21))   <- as written in N21  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P21, $D$11:$D$120, Q$9)   <- as written in Q21  (pattern 3 of 4 in this row)
        values: Q=0, R=0
    S  =SUM(Q21:R21)   <- as written in S21  (pattern 4 of 4 in this row)
        values: S=0
    O  EMPTY (no value, no formula)
[22] B="Cambodia 2021-22" | C="Standard DHS" | D="Completed" | E:F="DHS-VIII" | G="09/2021- 02/2022" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Nigeria" | U="Nigeria"
    M  =IFERROR(LEFT(B22, FIND(" ", B22)-1), "")   <- as written in M22  (pattern 1 of 4 in this row)
        values: M=Cambodia
    N  =IF(M22="", "", COUNTIF($P$10:$P$27, M22))   <- as written in N22  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P22, $D$11:$D$120, Q$9)   <- as written in Q22  (pattern 3 of 4 in this row)
        values: Q=0, R=0
    S  =SUM(Q22:R22)   <- as written in S22  (pattern 4 of 4 in this row)
        values: S=0
    O  EMPTY (no value, no formula)
[23] B="Cambodia 2014" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="06/2014- 12/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Senegal" | U="Senegal"
    M  =IFERROR(LEFT(B23, FIND(" ", B23)-1), "")   <- as written in M23  (pattern 1 of 4 in this row)
        values: M=Cambodia
    N  =IF(M23="", "", COUNTIF($P$10:$P$27, M23))   <- as written in N23  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P23, $D$11:$D$120, Q$9)   <- as written in Q23  (pattern 3 of 4 in this row)
        values: Q=3, R=1
    S  =SUM(Q23:R23)   <- as written in S23  (pattern 4 of 4 in this row)
        values: S=4
    O  EMPTY (no value, no formula)
[24] B="Cambodia 2010 (1)" | C="Standard DHS" | D="Completed" | E="DHS-VI" | F="DHS-V" | G="07/2010- 01/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Sierra Leone" | U="Sierra Leone"
    M  =IFERROR(LEFT(B24, FIND(" ", B24)-1), "")   <- as written in M24  (pattern 1 of 4 in this row)
        values: M=Cambodia
    N  =IF(M24="", "", COUNTIF($P$10:$P$27, M24))   <- as written in N24  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P24, $D$11:$D$120, Q$9)   <- as written in Q24  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q24:R24)   <- as written in S24  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[25] B="Cameroon" | P="Tanzania" | U="Tanzania"
    M  =IFERROR(LEFT(B25, FIND(" ", B25)-1), "")   <- as written in M25  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M25="", "", COUNTIF($P$10:$P$27, M25))   <- as written in N25  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P25, $D$11:$D$120, Q$9)   <- as written in Q25  (pattern 3 of 4 in this row)
        values: Q=2, R=1
    S  =SUM(Q25:R25)   <- as written in S25  (pattern 4 of 4 in this row)
        values: S=3
    O  EMPTY (no value, no formula)
[26] B="Cameroon 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="01/2011- 08/2011" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Togo" | U="Togo"
    M  =IFERROR(LEFT(B26, FIND(" ", B26)-1), "")   <- as written in M26  (pattern 1 of 4 in this row)
        values: M=Cameroon
    N  =IF(M26="", "", COUNTIF($P$10:$P$27, M26))   <- as written in N26  (pattern 2 of 4 in this row)
        values: N=1
    Q:R  =COUNTIFS($M$11:$M$120, $P26, $D$11:$D$120, Q$9)   <- as written in Q26  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q26:R26)   <- as written in S26  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[27] B="Comoros" | P="Uganda" | U="Uganda"
    M  =IFERROR(LEFT(B27, FIND(" ", B27)-1), "")   <- as written in M27  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M27="", "", COUNTIF($P$10:$P$27, M27))   <- as written in N27  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P27, $D$11:$D$120, Q$9)   <- as written in Q27  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q27:R27)   <- as written in S27  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[28] B="Comoros 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="08/2012- 12/2012" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Afghanistan"
    M  =IFERROR(LEFT(B28, FIND(" ", B28)-1), "")   <- as written in M28  (pattern 1 of 4 in this row)
        values: M=Comoros
    N  =IF(M28="", "", COUNTIF($P$10:$P$27, M28))   <- as written in N28  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P28, $D$11:$D$120, Q$9)   <- as written in Q28  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q28:R28)   <- as written in S28  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[29] B="Congo" | P="Bangladesh"
    M  =IFERROR(LEFT(B29, FIND(" ", B29)-1), "")   <- as written in M29  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M29="", "", COUNTIF($P$10:$P$27, M29))   <- as written in N29  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P29, $D$11:$D$120, Q$9)   <- as written in Q29  (pattern 3 of 4 in this row)
        values: Q=2, R=1
    S  =SUM(Q29:R29)   <- as written in S29  (pattern 4 of 4 in this row)
        values: S=3
    O  EMPTY (no value, no formula)
[30] B="Congo 2011-12" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="09/2011- 02/2012" | H="Available" | I="Data Available" | J:K="Not Collected" | L="Not Applicable" | P="Burundi"
    M  =IFERROR(LEFT(B30, FIND(" ", B30)-1), "")   <- as written in M30  (pattern 1 of 4 in this row)
        values: M=Congo
    N  =IF(M30="", "", COUNTIF($P$10:$P$27, M30))   <- as written in N30  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P30, $D$11:$D$120, Q$9)   <- as written in Q30  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q30:R30)   <- as written in S30  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[31] B="Congo Democratic Republic" | P="Cambodia"
    N  =IF(M31="", "", COUNTIF($P$10:$P$27, M31))   <- as written in N31  (pattern 1 of 3 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P31, $D$11:$D$120, Q$9)   <- as written in Q31  (pattern 2 of 3 in this row)
        values: Q=3, R=0
    S  =SUM(Q31:R31)   <- as written in S31  (pattern 3 of 3 in this row)
        values: S=3
    O  EMPTY (no value, no formula)
[32] B="Congo Democratic Republic 2023" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="10/2023- 01/2024" | H:K="Ongoing" | L="Not Applicable" | M="DRC" | P="Comoros"
    N  =IF(M32="", "", COUNTIF($P$10:$P$27, M32))   <- as written in N32  (pattern 1 of 3 in this row)
        values: N=1
    Q:R  =COUNTIFS($M$11:$M$120, $P32, $D$11:$D$120, Q$9)   <- as written in Q32  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q32:R32)   <- as written in S32  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[33] B="Cote d'Ivoire" | P="Congo"
    N  =IF(M33="", "", COUNTIF($P$10:$P$27, M33))   <- as written in N33  (pattern 1 of 3 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P33, $D$11:$D$120, Q$9)   <- as written in Q33  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q33:R33)   <- as written in S33  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[34] B="Cote d'Ivoire 2021" | C="Standard DHS" | D="Completed" | E:F="DHS-VIII" | G="09/2021- 12/2021" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | M="Côte d'Ivoire" | P="Egypt"
    N  =IF(M34="", "", COUNTIF($P$10:$P$27, M34))   <- as written in N34  (pattern 1 of 3 in this row)
        values: N=1
    Q:R  =COUNTIFS($M$11:$M$120, $P34, $D$11:$D$120, Q$9)   <- as written in Q34  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q34:R34)   <- as written in S34  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[35] B="Cote d'Ivoire 2011-12 (2)" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="12/2011- 05/2012" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Côte d'Ivoire" | P="Equatorial Guinea"
    N  =IF(M35="", "", COUNTIF($P$10:$P$27, M35))   <- as written in N35  (pattern 1 of 3 in this row)
        values: N=1
    Q:R  =COUNTIFS($M$11:$M$120, $P35, $D$11:$D$120, Q$9)   <- as written in Q35  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q35:R35)   <- as written in S35  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[36] B="Egypt" | P="Ethiopia"
    M  =IFERROR(LEFT(B36, FIND(" ", B36)-1), "")   <- as written in M36  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M36="", "", COUNTIF($P$10:$P$27, M36))   <- as written in N36  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P36, $D$11:$D$120, Q$9)   <- as written in Q36  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q36:R36)   <- as written in S36  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[37] B="Egypt 2014" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="04/2014- 06/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Gabon"
    M  =IFERROR(LEFT(B37, FIND(" ", B37)-1), "")   <- as written in M37  (pattern 1 of 4 in this row)
        values: M=Egypt
    N  =IF(M37="", "", COUNTIF($P$10:$P$27, M37))   <- as written in N37  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P37, $D$11:$D$120, Q$9)   <- as written in Q37  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q37:R37)   <- as written in S37  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[38] B="Equatorial Guinea" | P="Gambia"
    N  =IF(M38="", "", COUNTIF($P$10:$P$27, M38))   <- as written in N38  (pattern 1 of 3 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P38, $D$11:$D$120, Q$9)   <- as written in Q38  (pattern 2 of 3 in this row)
        values: Q=2, R=0
    S  =SUM(Q38:R38)   <- as written in S38  (pattern 3 of 3 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[39] B="Equatorial Guinea 2011" | C="Standard DHS" | D="Completed" | E="DHS-VI" | F="--" | G="07/2011- 11/2011" | H="Available" | I:K="Not In Public Domain" | L="Not Applicable" | M="Equatorial Guinea" | P="Ghana"
    N  =IF(M39="", "", COUNTIF($P$10:$P$27, M39))   <- as written in N39  (pattern 1 of 3 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P39, $D$11:$D$120, Q$9)   <- as written in Q39  (pattern 2 of 3 in this row)
        values: Q=1, R=0
    S  =SUM(Q39:R39)   <- as written in S39  (pattern 3 of 3 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[40] B="Ethiopia" | P="Haiti"
    M  =IFERROR(LEFT(B40, FIND(" ", B40)-1), "")   <- as written in M40  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M40="", "", COUNTIF($P$10:$P$27, M40))   <- as written in N40  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P40, $D$11:$D$120, Q$9)   <- as written in Q40  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q40:R40)   <- as written in S40  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[41] B="Ethiopia 2016" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="01/2016- 06/2016" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="India"
    M  =IFERROR(LEFT(B41, FIND(" ", B41)-1), "")   <- as written in M41  (pattern 1 of 4 in this row)
        values: M=Ethiopia
    N  =IF(M41="", "", COUNTIF($P$10:$P$27, M41))   <- as written in N41  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P41, $D$11:$D$120, Q$9)   <- as written in Q41  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q41:R41)   <- as written in S41  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[42] B="Ethiopia 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="12/2010- 05/2011" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Indonesia"
    M  =IFERROR(LEFT(B42, FIND(" ", B42)-1), "")   <- as written in M42  (pattern 1 of 4 in this row)
        values: M=Ethiopia
    N  =IF(M42="", "", COUNTIF($P$10:$P$27, M42))   <- as written in N42  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P42, $D$11:$D$120, Q$9)   <- as written in Q42  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q42:R42)   <- as written in S42  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[43] B="Gabon" | P="Jordan"
    M  =IFERROR(LEFT(B43, FIND(" ", B43)-1), "")   <- as written in M43  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M43="", "", COUNTIF($P$10:$P$27, M43))   <- as written in N43  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P43, $D$11:$D$120, Q$9)   <- as written in Q43  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q43:R43)   <- as written in S43  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[44] B="Gabon 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="01/2012- 05/2012" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Kyrgyz Republic"
    M  =IFERROR(LEFT(B44, FIND(" ", B44)-1), "")   <- as written in M44  (pattern 1 of 4 in this row)
        values: M=Gabon
    N  =IF(M44="", "", COUNTIF($P$10:$P$27, M44))   <- as written in N44  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P44, $D$11:$D$120, Q$9)   <- as written in Q44  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q44:R44)   <- as written in S44  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[45] B="Gambia" | P="Lao People's Democratic Republic"
    M  =IFERROR(LEFT(B45, FIND(" ", B45)-1), "")   <- as written in M45  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M45="", "", COUNTIF($P$10:$P$27, M45))   <- as written in N45  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P45, $D$11:$D$120, Q$9)   <- as written in Q45  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q45:R45)   <- as written in S45  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[46] B="Gambia 2019-20" | C="Standard DHS" | D="Completed" | E="DHS-VIII" | F="DHS-VII" | G="11/2019- 03/2020" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | P="Lesotho"
    M  =IFERROR(LEFT(B46, FIND(" ", B46)-1), "")   <- as written in M46  (pattern 1 of 4 in this row)
        values: M=Gambia
    N  =IF(M46="", "", COUNTIF($P$10:$P$27, M46))   <- as written in N46  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P46, $D$11:$D$120, Q$9)   <- as written in Q46  (pattern 3 of 4 in this row)
        values: Q=1, R=1
    S  =SUM(Q46:R46)   <- as written in S46  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[47] B="Gambia 2013" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="02/2013- 04/2013" | H="Available" | I="Data Available" | J="Not Collected" | K="Data Available" | L="Not Applicable" | P="Liberia"
    M  =IFERROR(LEFT(B47, FIND(" ", B47)-1), "")   <- as written in M47  (pattern 1 of 4 in this row)
        values: M=Gambia
    N  =IF(M47="", "", COUNTIF($P$10:$P$27, M47))   <- as written in N47  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P47, $D$11:$D$120, Q$9)   <- as written in Q47  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q47:R47)   <- as written in S47  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[48] B="Ghana" | P="Malawi"
    M  =IFERROR(LEFT(B48, FIND(" ", B48)-1), "")   <- as written in M48  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M48="", "", COUNTIF($P$10:$P$27, M48))   <- as written in N48  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P48, $D$11:$D$120, Q$9)   <- as written in Q48  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q48:R48)   <- as written in S48  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[49] B="Ghana 2011 (3)" | C="MICS" | D="Completed" | E="DHS-VI" | F="--" | G="09/2011- 12/2011" | H="Available" | I="mics.unicef.org" | J="Not Distributed" | K="Not Collected" | L="Not Applicable" | P="Namibia"
    M  =IFERROR(LEFT(B49, FIND(" ", B49)-1), "")   <- as written in M49  (pattern 1 of 4 in this row)
        values: M=Ghana
    N  =IF(M49="", "", COUNTIF($P$10:$P$27, M49))   <- as written in N49  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P49, $D$11:$D$120, Q$9)   <- as written in Q49  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q49:R49)   <- as written in S49  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[50] B="Guinea" | P="Nepal"
    M  =IFERROR(LEFT(B50, FIND(" ", B50)-1), "")   <- as written in M50  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M50="", "", COUNTIF($P$10:$P$27, M50))   <- as written in N50  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P50, $D$11:$D$120, Q$9)   <- as written in Q50  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q50:R50)   <- as written in S50  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[51] B="Guinea 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2012- 10/2012" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Pakistan"
    M  =IFERROR(LEFT(B51, FIND(" ", B51)-1), "")   <- as written in M51  (pattern 1 of 4 in this row)
        values: M=Guinea
    N  =IF(M51="", "", COUNTIF($P$10:$P$27, M51))   <- as written in N51  (pattern 2 of 4 in this row)
        values: N=1
    Q:R  =COUNTIFS($M$11:$M$120, $P51, $D$11:$D$120, Q$9)   <- as written in Q51  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q51:R51)   <- as written in S51  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[52] B="Haiti" | P="Papua New Guinea"
    M  =IFERROR(LEFT(B52, FIND(" ", B52)-1), "")   <- as written in M52  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M52="", "", COUNTIF($P$10:$P$27, M52))   <- as written in N52  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P52, $D$11:$D$120, Q$9)   <- as written in Q52  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q52:R52)   <- as written in S52  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[53] B="Haiti 2013 (4)" | C="Special" | D="Completed" | E="DHS-VI" | F="--" | G="05/2013- 06/2013" | H="Not Available" | I="Not In Public Domain" | J:K="Not Collected" | L="Not Applicable" | P="Peru"
    M  =IFERROR(LEFT(B53, FIND(" ", B53)-1), "")   <- as written in M53  (pattern 1 of 4 in this row)
        values: M=Haiti
    N  =IF(M53="", "", COUNTIF($P$10:$P$27, M53))   <- as written in N53  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P53, $D$11:$D$120, Q$9)   <- as written in Q53  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q53:R53)   <- as written in S53  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[54] B="Haiti 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="01/2012- 06/2012" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Rwanda"
    M  =IFERROR(LEFT(B54, FIND(" ", B54)-1), "")   <- as written in M54  (pattern 1 of 4 in this row)
        values: M=Haiti
    N  =IF(M54="", "", COUNTIF($P$10:$P$27, M54))   <- as written in N54  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P54, $D$11:$D$120, Q$9)   <- as written in Q54  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q54:R54)   <- as written in S54  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[55] B="India" | P="Tajikistan"
    M  =IFERROR(LEFT(B55, FIND(" ", B55)-1), "")   <- as written in M55  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M55="", "", COUNTIF($P$10:$P$27, M55))   <- as written in N55  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P55, $D$11:$D$120, Q$9)   <- as written in Q55  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q55:R55)   <- as written in S55  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[56] B="India 2015-16" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="01/2015- 12/2016" | H="Available" | I:K="Data Available" | L="Not Applicable" | P="Timor-Leste"
    M  =IFERROR(LEFT(B56, FIND(" ", B56)-1), "")   <- as written in M56  (pattern 1 of 4 in this row)
        values: M=India
    N  =IF(M56="", "", COUNTIF($P$10:$P$27, M56))   <- as written in N56  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P56, $D$11:$D$120, Q$9)   <- as written in Q56  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q56:R56)   <- as written in S56  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[57] B="Indonesia" | P="Yemen"
    M  =IFERROR(LEFT(B57, FIND(" ", B57)-1), "")   <- as written in M57  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M57="", "", COUNTIF($P$10:$P$27, M57))   <- as written in N57  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P57, $D$11:$D$120, Q$9)   <- as written in Q57  (pattern 3 of 4 in this row)
        values: Q=1, R=0
    S  =SUM(Q57:R57)   <- as written in S57  (pattern 4 of 4 in this row)
        values: S=1
    O  EMPTY (no value, no formula)
[58] B="Indonesia 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="05/2012- 07/2012" | H="Available" | I="Data Available" | J:K="Not Collected" | L="Not Applicable" | P="Zambia"
    M  =IFERROR(LEFT(B58, FIND(" ", B58)-1), "")   <- as written in M58  (pattern 1 of 4 in this row)
        values: M=Indonesia
    N  =IF(M58="", "", COUNTIF($P$10:$P$27, M58))   <- as written in N58  (pattern 2 of 4 in this row)
        values: N=0
    Q:R  =COUNTIFS($M$11:$M$120, $P58, $D$11:$D$120, Q$9)   <- as written in Q58  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q58:R58)   <- as written in S58  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[59] B="Jordan" | P="Zimbabwe"
    M  =IFERROR(LEFT(B59, FIND(" ", B59)-1), "")   <- as written in M59  (pattern 1 of 4 in this row)
        values: M=
    N  =IF(M59="", "", COUNTIF($P$10:$P$27, M59))   <- as written in N59  (pattern 2 of 4 in this row)
        values: N=
    Q:R  =COUNTIFS($M$11:$M$120, $P59, $D$11:$D$120, Q$9)   <- as written in Q59  (pattern 3 of 4 in this row)
        values: Q=2, R=0
    S  =SUM(Q59:R59)   <- as written in S59  (pattern 4 of 4 in this row)
        values: S=2
    O  EMPTY (no value, no formula)
[60] B="Jordan 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="09/2012- 12/2012" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B60, FIND(" ", B60)-1), "")   <- as written in M60  (pattern 1 of 2 in this row)
        values: M=Jordan
    N  =IF(M60="", "", COUNTIF($P$10:$P$27, M60))   <- as written in N60  (pattern 2 of 2 in this row)
        values: N=0
[61] B="Kenya"
    M  =IFERROR(LEFT(B61, FIND(" ", B61)-1), "")   <- as written in M61  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M61="", "", COUNTIF($P$10:$P$27, M61))   <- as written in N61  (pattern 2 of 2 in this row)
        values: N=
[62] B="Kenya 2014" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="05/2014- 10/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B62, FIND(" ", B62)-1), "")   <- as written in M62  (pattern 1 of 2 in this row)
        values: M=Kenya
    N  =IF(M62="", "", COUNTIF($P$10:$P$27, M62))   <- as written in N62  (pattern 2 of 2 in this row)
        values: N=1
[63] B="Kyrgyz Republic"
    N  =IF(M63="", "", COUNTIF($P$10:$P$27, M63))   <- as written in N63
        values: N=
[64] B="Kyrgyz Republic 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="08/2012- 12/2012" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable" | M="Kyrgyz Republic"
    N  =IF(M64="", "", COUNTIF($P$10:$P$27, M64))   <- as written in N64
        values: N=0
[65] B="Lao People's Democratic Republic"
    N  =IF(M65="", "", COUNTIF($P$10:$P$27, M65))   <- as written in N65
        values: N=
[66] B="Lao People's Democratic Republic 2011-12 (5)" | C="Special" | D="Completed" | E="DHS-VI" | F="--" | G="09/2011- 02/2012" | H="Available" | I="mics.unicef.org" | J:K="Not Collected" | L="Not Applicable" | M="Lao People's Democratic Republic"
    N  =IF(M66="", "", COUNTIF($P$10:$P$27, M66))   <- as written in N66
        values: N=0
[67] B="Lesotho"
    M  =IFERROR(LEFT(B67, FIND(" ", B67)-1), "")   <- as written in M67  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M67="", "", COUNTIF($P$10:$P$27, M67))   <- as written in N67  (pattern 2 of 2 in this row)
        values: N=
[68] B="Lesotho 2023" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="11/2023- 01/2024" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B68, FIND(" ", B68)-1), "")   <- as written in M68  (pattern 1 of 2 in this row)
        values: M=Lesotho
    N  =IF(M68="", "", COUNTIF($P$10:$P$27, M68))   <- as written in N68  (pattern 2 of 2 in this row)
        values: N=0
[69] B="Lesotho 2014" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="09/2014- 12/2014" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B69, FIND(" ", B69)-1), "")   <- as written in M69  (pattern 1 of 2 in this row)
        values: M=Lesotho
    N  =IF(M69="", "", COUNTIF($P$10:$P$27, M69))   <- as written in N69  (pattern 2 of 2 in this row)
        values: N=0
[70] B="Liberia"
    M  =IFERROR(LEFT(B70, FIND(" ", B70)-1), "")   <- as written in M70  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M70="", "", COUNTIF($P$10:$P$27, M70))   <- as written in N70  (pattern 2 of 2 in this row)
        values: N=
[71] B="Liberia 2019-20" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="10/2019- 02/2020" | H="Available" | I:J="Data Available" | K="Not Yet Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B71, FIND(" ", B71)-1), "")   <- as written in M71  (pattern 1 of 2 in this row)
        values: M=Liberia
    N  =IF(M71="", "", COUNTIF($P$10:$P$27, M71))   <- as written in N71  (pattern 2 of 2 in this row)
        values: N=0
[72] B="Malawi"
    M  =IFERROR(LEFT(B72, FIND(" ", B72)-1), "")   <- as written in M72  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M72="", "", COUNTIF($P$10:$P$27, M72))   <- as written in N72  (pattern 2 of 2 in this row)
        values: N=
[73] B="Malawi 2015-16 (6)" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="10/2015- 02/2016" | H="Available" | I:J="Data Available" | K="HIV/Other Biomarkers Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B73, FIND(" ", B73)-1), "")   <- as written in M73  (pattern 1 of 2 in this row)
        values: M=Malawi
    N  =IF(M73="", "", COUNTIF($P$10:$P$27, M73))   <- as written in N73  (pattern 2 of 2 in this row)
        values: N=0
[74] B="Malawi 2010 (7)" | C="Standard DHS" | D="Completed" | E="DHS-VI" | F="DHS-V" | G="06/2010- 11/2010" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B74, FIND(" ", B74)-1), "")   <- as written in M74  (pattern 1 of 2 in this row)
        values: M=Malawi
    N  =IF(M74="", "", COUNTIF($P$10:$P$27, M74))   <- as written in N74  (pattern 2 of 2 in this row)
        values: N=0
[75] B="Mali"
    M  =IFERROR(LEFT(B75, FIND(" ", B75)-1), "")   <- as written in M75  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M75="", "", COUNTIF($P$10:$P$27, M75))   <- as written in N75  (pattern 2 of 2 in this row)
        values: N=
[76] B="Mali 2012-13" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="11/2012- 02/2013" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B76, FIND(" ", B76)-1), "")   <- as written in M76  (pattern 1 of 2 in this row)
        values: M=Mali
    N  =IF(M76="", "", COUNTIF($P$10:$P$27, M76))   <- as written in N76  (pattern 2 of 2 in this row)
        values: N=1
[77] B="Mozambique"
    M  =IFERROR(LEFT(B77, FIND(" ", B77)-1), "")   <- as written in M77  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M77="", "", COUNTIF($P$10:$P$27, M77))   <- as written in N77  (pattern 2 of 2 in this row)
        values: N=
[78] B="Mozambique 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2011- 11/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B78, FIND(" ", B78)-1), "")   <- as written in M78  (pattern 1 of 2 in this row)
        values: M=Mozambique
    N  =IF(M78="", "", COUNTIF($P$10:$P$27, M78))   <- as written in N78  (pattern 2 of 2 in this row)
        values: N=1
[79] B="Namibia"
    M  =IFERROR(LEFT(B79, FIND(" ", B79)-1), "")   <- as written in M79  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M79="", "", COUNTIF($P$10:$P$27, M79))   <- as written in N79  (pattern 2 of 2 in this row)
        values: N=
[80] B="Namibia 2013 (8)" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="05/2013- 09/2013" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B80, FIND(" ", B80)-1), "")   <- as written in M80  (pattern 1 of 2 in this row)
        values: M=Namibia
    N  =IF(M80="", "", COUNTIF($P$10:$P$27, M80))   <- as written in N80  (pattern 2 of 2 in this row)
        values: N=0
[81] B="Nepal"
    M  =IFERROR(LEFT(B81, FIND(" ", B81)-1), "")   <- as written in M81  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M81="", "", COUNTIF($P$10:$P$27, M81))   <- as written in N81  (pattern 2 of 2 in this row)
        values: N=
[82] B="Nepal 2016" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="06/2016- 01/2017" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B82, FIND(" ", B82)-1), "")   <- as written in M82  (pattern 1 of 2 in this row)
        values: M=Nepal
    N  =IF(M82="", "", COUNTIF($P$10:$P$27, M82))   <- as written in N82  (pattern 2 of 2 in this row)
        values: N=0
[83] B="Nepal 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="01/2011- 06/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B83, FIND(" ", B83)-1), "")   <- as written in M83  (pattern 1 of 2 in this row)
        values: M=Nepal
    N  =IF(M83="", "", COUNTIF($P$10:$P$27, M83))   <- as written in N83  (pattern 2 of 2 in this row)
        values: N=0
[84] B="Pakistan"
    M  =IFERROR(LEFT(B84, FIND(" ", B84)-1), "")   <- as written in M84  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M84="", "", COUNTIF($P$10:$P$27, M84))   <- as written in N84  (pattern 2 of 2 in this row)
        values: N=
[85] B="Pakistan 2012-13 (9)" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="10/2012- 04/2013" | H="Available" | I="Data Available" | J="Not Distributed" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B85, FIND(" ", B85)-1), "")   <- as written in M85  (pattern 1 of 2 in this row)
        values: M=Pakistan
    N  =IF(M85="", "", COUNTIF($P$10:$P$27, M85))   <- as written in N85  (pattern 2 of 2 in this row)
        values: N=0
[86] B="Papua New Guinea"
    N  =IF(M86="", "", COUNTIF($P$10:$P$27, M86))   <- as written in N86
        values: N=
[87] B="Papua New Guinea 2016-18" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="10/2016- 12/2018" | H="Available" | I="Data Available" | J:K="Not Collected" | L="Not Applicable" | M="Papua New Guinea"
    N  =IF(M87="", "", COUNTIF($P$10:$P$27, M87))   <- as written in N87
        values: N=0
[88] B="Peru"
    M  =IFERROR(LEFT(B88, FIND(" ", B88)-1), "")   <- as written in M88  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M88="", "", COUNTIF($P$10:$P$27, M88))   <- as written in N88  (pattern 2 of 2 in this row)
        values: N=
[89] B="Peru 2011" | C="Continuous DHS" | D="Completed" | E="DHS-VI" | F="DHS-V" | G="03/2011- 12/2011" | H="Available" | I="Data Available" | J:K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B89, FIND(" ", B89)-1), "")   <- as written in M89  (pattern 1 of 2 in this row)
        values: M=Peru
    N  =IF(M89="", "", COUNTIF($P$10:$P$27, M89))   <- as written in N89  (pattern 2 of 2 in this row)
        values: N=0
[90] B="Peru 2010" | C="Continuous DHS" | D="Completed" | E="DHS-VI" | F="DHS-V" | G="03/2010- 12/2010" | H="Available" | I="Data Available" | J:K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B90, FIND(" ", B90)-1), "")   <- as written in M90  (pattern 1 of 2 in this row)
        values: M=Peru
    N  =IF(M90="", "", COUNTIF($P$10:$P$27, M90))   <- as written in N90  (pattern 2 of 2 in this row)
        values: N=0
[91] B="Rwanda"
    M  =IFERROR(LEFT(B91, FIND(" ", B91)-1), "")   <- as written in M91  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M91="", "", COUNTIF($P$10:$P$27, M91))   <- as written in N91  (pattern 2 of 2 in this row)
        values: N=
[92] B="Rwanda 2014-15" | C="Standard DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="11/2014- 04/2015" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B92, FIND(" ", B92)-1), "")   <- as written in M92  (pattern 1 of 2 in this row)
        values: M=Rwanda
    N  =IF(M92="", "", COUNTIF($P$10:$P$27, M92))   <- as written in N92  (pattern 2 of 2 in this row)
        values: N=0
[93] B="Rwanda 2010" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="09/2010- 03/2011" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B93, FIND(" ", B93)-1), "")   <- as written in M93  (pattern 1 of 2 in this row)
        values: M=Rwanda
    N  =IF(M93="", "", COUNTIF($P$10:$P$27, M93))   <- as written in N93  (pattern 2 of 2 in this row)
        values: N=0
[94] B="Senegal"
    M  =IFERROR(LEFT(B94, FIND(" ", B94)-1), "")   <- as written in M94  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M94="", "", COUNTIF($P$10:$P$27, M94))   <- as written in N94  (pattern 2 of 2 in this row)
        values: N=
[95] B="Senegal 2023" | C="Continuous DHS" | D="Ongoing" | E="DHS-VIII" | F="--" | G="02/2023- 08/2023" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B95, FIND(" ", B95)-1), "")   <- as written in M95  (pattern 1 of 2 in this row)
        values: M=Senegal
    N  =IF(M95="", "", COUNTIF($P$10:$P$27, M95))   <- as written in N95  (pattern 2 of 2 in this row)
        values: N=1
[96] B="Senegal 2014 (10)" | C="Continuous DHS" | D="Completed" | E="DHS-VII" | F="DHS-VI" | G="01/2014- 10/2014" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B96, FIND(" ", B96)-1), "")   <- as written in M96  (pattern 1 of 2 in this row)
        values: M=Senegal
    N  =IF(M96="", "", COUNTIF($P$10:$P$27, M96))   <- as written in N96  (pattern 2 of 2 in this row)
        values: N=1
[97] B="Senegal 2012-13" | C="Continuous DHS" | D="Completed" | E:F="DHS-VI" | G="09/2012- 06/2013" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B97, FIND(" ", B97)-1), "")   <- as written in M97  (pattern 1 of 2 in this row)
        values: M=Senegal
    N  =IF(M97="", "", COUNTIF($P$10:$P$27, M97))   <- as written in N97  (pattern 2 of 2 in this row)
        values: N=1
[98] B="Senegal 2010-11" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="10/2010- 04/2011" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B98, FIND(" ", B98)-1), "")   <- as written in M98  (pattern 1 of 2 in this row)
        values: M=Senegal
    N  =IF(M98="", "", COUNTIF($P$10:$P$27, M98))   <- as written in N98  (pattern 2 of 2 in this row)
        values: N=1
[99] B="Sierra Leone"
    N  =IF(M99="", "", COUNTIF($P$10:$P$27, M99))   <- as written in N99
        values: N=
[100] B="Sierra Leone 2013" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2013- 10/2013" | H="Available" | I:K="Data Available" | L="Not Applicable" | M="Sierra Leone"
    N  =IF(M100="", "", COUNTIF($P$10:$P$27, M100))   <- as written in N100
        values: N=1
[101] B="Tajikistan"
    M  =IFERROR(LEFT(B101, FIND(" ", B101)-1), "")   <- as written in M101  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M101="", "", COUNTIF($P$10:$P$27, M101))   <- as written in N101  (pattern 2 of 2 in this row)
        values: N=
[102] B="Tajikistan 2012" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="07/2012- 09/2012" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B102, FIND(" ", B102)-1), "")   <- as written in M102  (pattern 1 of 2 in this row)
        values: M=Tajikistan
    N  =IF(M102="", "", COUNTIF($P$10:$P$27, M102))   <- as written in N102  (pattern 2 of 2 in this row)
        values: N=0
[103] B="Tanzania"
    M  =IFERROR(LEFT(B103, FIND(" ", B103)-1), "")   <- as written in M103  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M103="", "", COUNTIF($P$10:$P$27, M103))   <- as written in N103  (pattern 2 of 2 in this row)
        values: N=
[104] B="Tanzania 2022" | C="Standard DHS" | D="Ongoing" | E="DHS-VIII" | F="DHS-VII" | G="03/2022- 07/2022" | H:J="Ongoing" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B104, FIND(" ", B104)-1), "")   <- as written in M104  (pattern 1 of 2 in this row)
        values: M=Tanzania
    N  =IF(M104="", "", COUNTIF($P$10:$P$27, M104))   <- as written in N104  (pattern 2 of 2 in this row)
        values: N=1
[105] B="Tanzania 2015-16 (11)" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="08/2015- 02/2016" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B105, FIND(" ", B105)-1), "")   <- as written in M105  (pattern 1 of 2 in this row)
        values: M=Tanzania
    N  =IF(M105="", "", COUNTIF($P$10:$P$27, M105))   <- as written in N105  (pattern 2 of 2 in this row)
        values: N=1
[106] B="Tanzania 2010 (12)" | C="Standard DHS" | D="Completed" | E="DHS-VI" | F="DHS-V" | G="12/2009- 05/2010" | H="Available" | I:J="Data Available" | K="Other Biomarkers Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B106, FIND(" ", B106)-1), "")   <- as written in M106  (pattern 1 of 2 in this row)
        values: M=Tanzania
    N  =IF(M106="", "", COUNTIF($P$10:$P$27, M106))   <- as written in N106  (pattern 2 of 2 in this row)
        values: N=1
[107] B="Timor-Leste"
    M  =IFERROR(LEFT(B107, FIND(" ", B107)-1), "")   <- as written in M107  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M107="", "", COUNTIF($P$10:$P$27, M107))   <- as written in N107  (pattern 2 of 2 in this row)
        values: N=
[108] B="Timor-Leste 2016" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="09/2016- 12/2016" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B108, FIND(" ", B108)-1), "")   <- as written in M108  (pattern 1 of 2 in this row)
        values: M=Timor-Leste
    N  =IF(M108="", "", COUNTIF($P$10:$P$27, M108))   <- as written in N108  (pattern 2 of 2 in this row)
        values: N=0
[109] B="Togo"
    M  =IFERROR(LEFT(B109, FIND(" ", B109)-1), "")   <- as written in M109  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M109="", "", COUNTIF($P$10:$P$27, M109))   <- as written in N109  (pattern 2 of 2 in this row)
        values: N=
[110] B="Togo 2013-14" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="11/2013- 04/2014" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B110, FIND(" ", B110)-1), "")   <- as written in M110  (pattern 1 of 2 in this row)
        values: M=Togo
    N  =IF(M110="", "", COUNTIF($P$10:$P$27, M110))   <- as written in N110  (pattern 2 of 2 in this row)
        values: N=1
[111] B="Uganda"
    M  =IFERROR(LEFT(B111, FIND(" ", B111)-1), "")   <- as written in M111  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M111="", "", COUNTIF($P$10:$P$27, M111))   <- as written in N111  (pattern 2 of 2 in this row)
        values: N=
[112] B="Uganda 2011" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="06/2011- 12/2011" | H="Available" | I:J="Data Available" | K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B112, FIND(" ", B112)-1), "")   <- as written in M112  (pattern 1 of 2 in this row)
        values: M=Uganda
    N  =IF(M112="", "", COUNTIF($P$10:$P$27, M112))   <- as written in N112  (pattern 2 of 2 in this row)
        values: N=1
[113] B="Yemen"
    M  =IFERROR(LEFT(B113, FIND(" ", B113)-1), "")   <- as written in M113  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M113="", "", COUNTIF($P$10:$P$27, M113))   <- as written in N113  (pattern 2 of 2 in this row)
        values: N=
[114] B="Yemen 2013" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="09/2013- 11/2013" | H="Available" | I="Data Available" | J:K="Not Collected" | L="Not Applicable"
    M  =IFERROR(LEFT(B114, FIND(" ", B114)-1), "")   <- as written in M114  (pattern 1 of 2 in this row)
        values: M=Yemen
    N  =IF(M114="", "", COUNTIF($P$10:$P$27, M114))   <- as written in N114  (pattern 2 of 2 in this row)
        values: N=0
[115] B="Zambia"
    M  =IFERROR(LEFT(B115, FIND(" ", B115)-1), "")   <- as written in M115  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M115="", "", COUNTIF($P$10:$P$27, M115))   <- as written in N115  (pattern 2 of 2 in this row)
        values: N=
[116] B="Zambia 2018" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="07/2018- 01/2019" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B116, FIND(" ", B116)-1), "")   <- as written in M116  (pattern 1 of 2 in this row)
        values: M=Zambia
    N  =IF(M116="", "", COUNTIF($P$10:$P$27, M116))   <- as written in N116  (pattern 2 of 2 in this row)
        values: N=0
[117] B="Zambia 2013-14 (13)" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="08/2013- 04/2014" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B117, FIND(" ", B117)-1), "")   <- as written in M117  (pattern 1 of 2 in this row)
        values: M=Zambia
    N  =IF(M117="", "", COUNTIF($P$10:$P$27, M117))   <- as written in N117  (pattern 2 of 2 in this row)
        values: N=0
[118] B="Zimbabwe"
    M  =IFERROR(LEFT(B118, FIND(" ", B118)-1), "")   <- as written in M118  (pattern 1 of 2 in this row)
        values: M=
    N  =IF(M118="", "", COUNTIF($P$10:$P$27, M118))   <- as written in N118  (pattern 2 of 2 in this row)
        values: N=
[119] B="Zimbabwe 2015 (14)" | C="Standard DHS" | D="Completed" | E:F="DHS-VII" | G="07/2015- 12/2015" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B119, FIND(" ", B119)-1), "")   <- as written in M119  (pattern 1 of 2 in this row)
        values: M=Zimbabwe
    N  =IF(M119="", "", COUNTIF($P$10:$P$27, M119))   <- as written in N119  (pattern 2 of 2 in this row)
        values: N=0
[120] B="Zimbabwe 2010-11" | C="Standard DHS" | D="Completed" | E:F="DHS-VI" | G="09/2010- 03/2011" | H="Available" | I:K="Data Available" | L="Not Applicable"
    M  =IFERROR(LEFT(B120, FIND(" ", B120)-1), "")   <- as written in M120  (pattern 1 of 2 in this row)
        values: M=Zimbabwe
    N  =IF(M120="", "", COUNTIF($P$10:$P$27, M120))   <- as written in N120  (pattern 2 of 2 in this row)
        values: N=0
```
