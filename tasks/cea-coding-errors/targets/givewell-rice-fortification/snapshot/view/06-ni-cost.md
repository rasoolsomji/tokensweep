# NI Cost

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Title: Scaled delivery of micronutrients through social safety net programs using quality fortified rice in India - Phase 1" | B="Duration: 8 Months"
[2] A="Country: India" | B="Budget:"
    C  entered values: C=763799  fmt #,##0
[3] A="Source: Nutrition International, Budget Phase 1"
[5] B="Phase 1 (8 months)"
[6] A="Cost Categories" | B="Total (USD)" | C="%"
[7] A="Program Activities"
[8] A="Evaluation design and IRB approval - IDinsight"
    B  entered values: B=117733  fmt #,##0
    C  entered values: C=0.15  fmt 0%
[9] A="Baseline Evaluation (pre/post test with process tracing) - IDinsight"
    B  entered values: B=546440  fmt #,##0
    C  entered values: C=0.72  fmt 0%
[10] A="Total Direct Costs"
    B  entered values: B=664173  fmt #,##0
    C  entered values: C=0.87  fmt 0%
[11] A="Indirect 15%"
    B  entered values: B=99626  fmt #,##0
    C  entered values: C=0.13  fmt 0%
[12] A="Grand Total"
    B  entered values: B=763799  fmt #,##0
    C  entered values: C=1  fmt 0%
[14] A="Title: Scaled delivery of micronutrients through social safety net programs using quality fortified rice in India - Phase 2" | B="Duration: 3 Years"
[15] A="Country: India" | B="Budget:"
    C  entered values: C=4706735  fmt #,##0
[16] A="Source: Nutrition International, Budget Phase 2"
[17] B="Years" | E="Total (USD)" | F="%"
[18] A="Cost Categories" | B="Year 1" | C="Year 2" | D="Year 3"
[19] A="Program Activities"
    B:E  entered values: B=811584, C=729690, D=1097637, E=2638911  fmt #,##0
    F  entered values: F=0.56  fmt 0%
[20] A="A. Program implementation to scale and sustain rice fortification"
    B:E  entered values: B=727107, C=645213, D=518194, E=1890513  fmt #,##0
    F  entered values: F=0.4  fmt 0%
[21] A="National-level Technical Assistance"
    B:E  entered values: B=86891, C=34998, D=16896, E=138785  fmt #,##0
[22] A="Program Implementation in West Bengal"
    B:E  entered values: B=395636, C=377081, D=274053, E=1046770  fmt #,##0
[23] A="Funding gaps in program implementation in Madhya Pradesh"
    B:E  entered values: B=244579, C=233134, D=227246, E=704959  fmt #,##0
[24] A="B. Documentation and learning"
    B:E  entered values: B=84478, C=84478, D=579442, E=748398  fmt #,##0
    F  entered values: F=0.16  fmt 0%
[25] A="Evaluation (Pre-Post Test, Process Tracing) - IDinsight" | B:C="-"
    D:E  entered values: D=555306, E=555306  fmt #,##0
[26] A="Benefit Cost Analysis & Cost Analysis"
    B:E  entered values: B=24136, C=24136, D=24136, E=72409  fmt #,##0
[27] A="Studies to produce quality fortified rice and fortified rice kernels" | D="-"
    B:C,E  entered values: B=60341, C=60341, E=120682  fmt #,##0
[28] A="Program Management"
    B:E  entered values: B=443478, C=495753, D=514671, E=1453902  fmt #,##0
    F  entered values: F=0.31  fmt 0%
[29] A="Country Program and Technical Support"
    B:E  entered values: B=214812, C=267390, D=280759, E=762961  fmt #,##0
[30] A="Regional and Global Program and Technical Support"
    B:E  entered values: B=125156, C=131414, D=137985, E=394555  fmt #,##0
[31] A="Other Direct Costs and Shared Utilities"
    B:E  entered values: B=70122, C=66944, D=67757, E=204823  fmt #,##0
[32] A="Travel to Support Program Implementation"
    B:E  entered values: B=33387, C=30006, D=28170, E=91563  fmt #,##0
[33] A="Total Direct Costs"
    B:E  entered values: B=1255062, C=1225443, D=1612308, E=4092813  fmt #,##0
    F  entered values: F=0.87  fmt 0%
[34] A="Indirect 15%"
    B:E  entered values: B=188259, C=183816, D=241846, E=613922  fmt #,##0
[35] A="Grand Total"
    B:E  entered values: B=1443321, C=1409260, D=1854154, E=4706735  fmt #,##0
[37] A="Overall budget - GW calculations"
[38] B="Total (USD)" | C="%"
[39] A="Cost Categories"
[40] A="A. Program implementation to scale and sustain rice fortification"
    B  =sum(B41:B43)   <- as written in B40  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1890514
    C  =B40/$B$55   <- as written in C40  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3455812604
[41] A="National-level Technical Assistance"
    B  =E21   <- as written in B41  fmt #,##0
        values: B=138785
[42] A="Program Implementation in West Bengal"
    B  =E22   <- as written in B42  fmt #,##0
        values: B=1046770
[43] A="Funding gaps in program implementation in Madhya Pradesh"
    B  =E23   <- as written in B43  fmt #,##0
        values: B=704959
[44] A="B. Documentation and learning"
    B  =sum(B45:B47)   <- as written in B44  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1412570
    C  =B44/$B$55   <- as written in C44  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.2582142851
[45] A="Evaluation (Pre-Post Test, Process Tracing) - IDinsight"
    B  =E25+B10   <- as written in B45  fmt #,##0
        values: B=1219479
[46] A="Benefit Cost Analysis & Cost Analysis"
    B  =E26   <- as written in B46  fmt #,##0
        values: B=72409
[47] A="Studies to produce quality fortified rice and fortified rice kernels"
    B  =E27   <- as written in B47  fmt #,##0
        values: B=120682
[48] A="Program Management"
    B  =sum(B49:B52)   <- as written in B48  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=1453902
    C  =B48/$B$55   <- as written in C48  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.265769672
[49] A="Country Program and Technical Support"
    B  =E29   <- as written in B49  fmt #,##0
        values: B=762961
[50] A="Regional and Global Program and Technical Support"
    B  =E30   <- as written in B50  fmt #,##0
        values: B=394555
[51] A="Other Direct Costs and Shared Utilities"
    B  =E31   <- as written in B51  fmt #,##0
        values: B=204823
[52] A="Travel to Support Program Implementation"
    B  =E32   <- as written in B52  fmt #,##0
        values: B=91563
[53] A="Total Direct Costs"
    B  =sum(B40,B44,B48)   <- as written in B53  fmt #,##0
        values: B=4756986
[54] A="Indirect 15%"
    B  =B53*0.15   <- as written in B54  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=713547.9
    C  =B54/$B$55   <- as written in C54  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.1304347826
[55] A="Grand Total"
    B  =sum(B53:B54)   <- as written in B55  (pattern 1 of 2 in this row)  fmt #,##0
        values: B=5470533.9
    C  =sum(C40,C44,C48,C53,C54)   <- as written in C55  (pattern 2 of 2 in this row)  fmt 0.00%
        values: C=1
[57] A="Source: West Bengal, Ration Card Count"
[58] A="S.No" | B="District Name" | C="NFSA" | M="Non-NFSA" | S="GEN" | T="Total (Excl GEN)"
[59] C="AAY" | E="PHH" | I="Total PHH" | K="Total NFSA" | Q="Total non-NFSA"
[60] E="PHH" | G="SPHH" | I="(PHH + SPHH)" | K="(AAY+PHH)" | M="RKSY-I" | O="RKSY-II" | Q="(RKSY-I + RKSY-II)"
[61] C="Ration Cards" | D="Beneficiaries" | E="Ration Cards" | F="Beneficiaries" | G="Ration Cards" | H="Beneficiaries" | I="Ration Cards" | J="Beneficiaries" | K="Ration Cards" | L="Beneficiaries" | M="Ration Cards" | N="Beneficiaries" | O="Ration Cards" | P="Beneficiaries" | Q="Ration Cards" | R:T="Beneficiaries"
[62] B="Darjeeling" | C="1,59,968" | D="5,98,028" | E:F="1,81,921" | G:H="2,08,688" | I:J="3,90,609" | K="5,50,577" | L="9,88,637" | M:N="2,69,560" | Q:R="3,49,222" | T="13,37,859"
    A  entered values: A=1
    O:P,S  entered values: O=79662, P=79662, S=28678  fmt #,##0
[63] B="Jalpaiguri" | C="1,16,155" | D="3,71,112" | E:F="5,18,299" | G:H="6,26,617" | I:J="11,44,916" | K="12,61,071" | L="15,16,028" | M:N="4,35,481" | O:P="1,18,499" | Q:R="5,53,980" | T="20,70,008"
    A  entered values: A=2
    S  entered values: S=39011  fmt #,##0
[64] B="Coochbehar" | E:F="11,40,407" | G:H="9,75,816" | I:J="21,16,223" | K="21,44,156" | L="21,94,915" | M:N="7,80,922" | Q:R="8,76,727" | T="30,71,642"
    A  entered values: A=3
    C:D,O:P,S  entered values: C=27933, D=78692, O=95805, P=95805, S=15887  fmt #,##0
[65] B="Uttar Dinajpur" | E:F="11,27,716" | G:H="11,38,862" | I:J="22,66,578" | K="22,89,803" | L="23,35,376" | M:N="8,09,077" | Q:R="8,39,195" | T="31,74,571"
    A  entered values: A=4
    C:D,O:P,S  entered values: C=23225, D=68798, O=30118, P=30118, S=23953  fmt #,##0
[66] B="Dakshin Dinajpur" | E:F="5,92,943" | G:H="5,36,164" | I:J="11,29,107" | K="11,43,527" | L="11,69,099" | M:N="4,31,138" | Q:R="4,64,341" | T="16,33,440"
    A  entered values: A=5
    C:D,O:P,S  entered values: C=14420, D=39992, O=33203, P=33203, S=20902  fmt #,##0
[67] B="Malda" | D="1,71,987" | E:F="12,11,317" | G:H="16,05,458" | I:J="28,16,775" | K="28,74,664" | L="29,88,762" | M:N="12,62,243" | Q:R="13,45,875" | T="43,34,637"
    A  entered values: A=6
    C,O:P,S  entered values: C=57889, O=83632, P=83632, S=30666  fmt #,##0
[68] B="Murshidabad" | D="2,61,363" | E:F="29,39,659" | G:H="28,50,231" | I:J="57,89,890" | K="58,87,107" | L="60,51,253" | M:N="15,48,025" | O:P="2,01,509" | Q:R="17,49,534" | T="78,00,787"
    A  entered values: A=7
    C,S  entered values: C=97217, S=28888  fmt #,##0
[69] B="Birbhum" | C="1,14,909" | D="3,68,682" | E:F="9,27,614" | G:H="14,71,702" | I:J="23,99,316" | K="25,14,225" | L="27,67,998" | M:N="7,99,455" | O:P="1,11,150" | Q:R="9,10,605" | T="36,78,603"
    A  entered values: A=8
    S  entered values: S=19792  fmt #,##0
[70] B="Purba Bardhaman" | D="2,38,723" | E:F="12,83,273" | G:H="17,97,268" | I:J="30,80,541" | K="31,62,202" | L="33,19,264" | M:N="11,61,600" | O:P="3,56,471" | Q:R="15,18,071" | T="48,37,335"
    A  entered values: A=9
    C,S  entered values: C=81661, S=37212  fmt #,##0
[71] B="Nadia" | D="1,49,020" | E:F="15,04,925" | G:H="19,68,833" | I:J="34,73,758" | K="35,28,397" | L="36,22,778" | M:N="12,20,463" | O:P="3,99,076" | Q:R="16,19,539" | T="52,42,317"
    A  entered values: A=10
    C,S  entered values: C=54639, S=32166  fmt #,##0
[72] B="North 24 Paraganas" | D="2,42,291" | E:F="24,36,930" | G:H="26,01,576" | I:J="50,38,506" | K="51,17,519" | L="52,80,797" | M:N="23,22,957" | O:P="8,95,391" | Q:R="32,18,348" | S="2,33,911" | T="84,99,145"
    A  entered values: A=11
    C  entered values: C=79013  fmt #,##0
[73] B="Hooghly" | D="1,62,552" | E:F="14,29,259" | G:H="14,02,818" | I:J="28,32,077" | K="28,89,662" | L="29,94,629" | M:N="16,70,749" | O:P="6,58,699" | Q:R="23,29,448" | T="53,24,077"
    A  entered values: A=12
    C,S  entered values: C=57585, S=53082  fmt #,##0
[74] B="Bankura" | D="3,63,433" | E:F="9,68,193" | G:H="12,44,177" | I:J="22,12,370" | K="23,09,092" | L="25,75,803" | M:N="8,42,993" | O:P="2,04,783" | Q:R="10,47,776" | T="36,23,579"
    A  entered values: A=13
    C,S  entered values: C=96722, S=35490  fmt #,##0
[75] B="Purulia" | D="3,90,653" | E:F="9,74,946" | G:H="9,30,768" | I:J="19,05,714" | K="20,02,085" | L="22,96,367" | M:N="6,06,187" | Q:R="6,63,400" | T="29,59,767"
    A  entered values: A=14
    C,O:P,S  entered values: C=96371, O=57213, P=57213, S=15311  fmt #,##0
[76] B="Howrah" | E:F="16,15,736" | G:H="8,91,759" | I:J="25,07,495" | K="25,31,618" | L="25,79,476" | M:N="11,19,596" | O:P="6,78,337" | Q:R="17,97,933" | T="43,77,409"
    A  entered values: A=15
    C:D,S  entered values: C=24123, D=71981, S=55871  fmt #,##0
[77] B="Kolkata" | E:F="4,42,397" | G:H="3,86,299" | I:J="8,28,696" | K="8,47,063" | L="8,78,767" | M:N="13,54,998" | O:P="5,58,759" | Q:R="19,13,757" | S="3,12,799" | T="27,92,524"
    A  entered values: A=16
    C:D  entered values: C=18367, D=50071  fmt #,##0
[78] B="South 24 Paraganas" | D="2,12,540" | E:F="27,72,902" | G:H="28,84,838" | I:J="56,57,740" | K="57,27,892" | L="58,70,280" | M:N="21,97,755" | O:P="2,74,154" | Q:R="24,71,909" | T="83,42,189"
    A  entered values: A=17
    C,S  entered values: C=70152, S=56514  fmt #,##0
[79] B="Paschim Medinipur" | C="1,00,952" | D="3,28,685" | E:F="15,56,026" | G:H="13,36,566" | I:J="28,92,592" | K="29,93,544" | L="32,21,277" | M:N="12,95,852" | O:P="2,39,584" | Q:R="15,35,436" | T="47,56,713"
    A  entered values: A=18
    S  entered values: S=30583  fmt #,##0
[80] B="Purba Medinipur" | D="1,29,372" | E:F="22,10,467" | G:H="15,35,994" | I:J="37,46,461" | K="37,86,726" | L="38,75,833" | M:N="11,73,116" | O:P="3,07,797" | Q:R="14,80,913" | T="53,56,746"
    A  entered values: A=19
    C,S  entered values: C=40265, S=12361  fmt #,##0
[81] B="Alipurduar" | C="1,06,453" | D="3,67,027" | E:F="2,75,010" | G:H="3,82,280" | I:J="6,57,290" | K="7,63,743" | L="10,24,317" | M:N="3,17,106" | Q:R="3,67,413" | T="13,91,730"
    A  entered values: A=20
    O:P,S  entered values: O=50307, P=50307, S=12046  fmt #,##0
[82] B="Paschim Bardhaman" | E:F="4,78,911" | G:H="5,36,161" | I:J="10,15,072" | K="10,38,421" | L="10,97,003" | M:N="9,84,715" | O:P="3,36,416" | Q:R="13,21,131" | T="24,18,134"
    A  entered values: A=21
    C:D,S  entered values: C=23349, D=81931, S=79211  fmt #,##0
[83] B="Jhargram" | D="2,70,197" | E:F="3,44,245" | G:H="4,18,016" | I:J="7,62,261" | K="8,40,852" | L="10,32,458" | M:N="1,37,595" | Q:R="1,41,266" | T="11,73,724"
    A  entered values: A=22
    C,O:P,S  entered values: C=78591, O=3671, P=3671, S=9851  fmt #,##0
[84] B="Kalimpong" | D="2,31,331" | L="2,31,343" | T="2,32,616"
    A,E:J,O:P,S  entered values: A=23, E=7, F=7, G=5, H=5, I=12, J=12, O=0, P=0, S=189
    C,K,M:N,Q:R  entered values: C=50621, K=50633, M=1273, N=1273, Q=1273, R=1273  fmt #,##0
[85] B="Total" | C="15,90,580" | D="52,48,461" | E:F="2,69,33,103" | G:H="2,77,30,896" | I:J="5,46,63,999" | K="5,62,54,579" | L="5,99,12,460" | M:N="2,27,42,856" | O:P="57,74,236" | Q:R="2,85,17,092" | S="11,84,374" | T="8,84,29,552"
[86] B="GW calculation - estimates using the decimal system"
    C:T  entered values: C=1590580, D=5248461, E=26933103, F=26933103, G=27730896, H=27730896, I=54663999, J=54663999, K=56254579, L=59912460, M=22742856, N=22742856, O=5774236, P=5774236, Q=28517092, R=28517092, S=1184374, T=88429552  fmt #,##0
[87] A="Source: Department of Food & Supplies, Government of West Bengal"
    T  =SUM(R86,P86,N86,L86,J86,H86,F86,D86)   <- as written in T87  fmt #,##0
        values: T=231523103
[88] A="Category" | B="Rice (free of cost)"
[89] A="AAY" | B="21 kg per family"
[90] A="PHH/ SPHH" | B="3 kg per head"
[91] A="RKSY I" | B="5 kg per head"
[92] A="RKSY II" | B="2 kg per head"
[95] A="Cost sense-checks"
[96] A="NI cost per state, per year"
    B  =(E35-E25)/3/2   <- as written in B96  fmt #,##0
        values: B=691904.8333
[97] A="EvAc budget" | C="Evidence Action IFA supplementation CEA [2022]"
    B  entered values: B=10786671  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[98] A="Number of states" | C="Evidence Action IFA supplementation CEA [2022]"
    B  entered values: B=5
[99] A="Number of years" | C="Evidence Action IFA supplementation CEA [2022]"
    B  entered values: B=4
[100] A="Cost per state/year"
    B  =B97/(B98*B99)   <- as written in B100  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: B=539333.55
[101] A="NI vs EvAc cost per state"
    B  =B96/B100   <- as written in B101
        values: B=1.282888545
[102] A="NI "light touch" budget"
    B  =5000000/16/3   <- as written in B102  fmt #,##0
        values: B=104166.6667
```
