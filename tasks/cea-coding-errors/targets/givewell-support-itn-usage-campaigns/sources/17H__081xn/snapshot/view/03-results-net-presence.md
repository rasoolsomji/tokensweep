# Results Net presence

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Summary statistic name" | C="Net presence" [note]
[3] A="Numerator: wording of question" | C="Nets reported received by households are classified as either hanging, not hanging, missing, or worn out."
[4] A="Numerator: responses to question which are counted in the summary statistic" | C="Nets reported received by households are classified as either hanging, not hanging, missing, or worn out."
[5] A="Denominator" | C="Nets reported received by households"
[7] A="Assumed people coverage per net"
    C  entered values: C=1.8
[9] A="Programs we have results for"
[10] A="Program" | C="Survey period (months post-distribution)" | D="If varies by location, summary statistic details" | E="Result" [note] | J="Sample size (# households)" | K="# people in surveyed households" | L="Inferred coverage" [note] | N="95% confidence interval" | P="Notes" [note]
[11] A="Country" | B="Distribution year" | E="Nets received" | F="% hanging" | G="% not hanging" | H="% missing" | I="% worn out" | L="Hanging nets" | M="Usable nets"
[12] A="PNG" | D="N/A" | N:O="Not provided" | P="-"
    B:C  entered values: B=2017, C=18
    E,J:K  entered values: E=4281, J=1484, K=7626  fmt #,##0
    F  =2629/E12   <- as written in F12  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.6141088531
    G  =420/E12   <- as written in G12  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.09810791871
    H  =394/E12   <- as written in H12  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.09203457136
    I  =838/E12   <- as written in I12  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.1957486569
    L  =E12*F12*$C$7/K12   <- as written in L12  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.6205350118
    M  =E12*(F12+G12)*$C$7/K12   <- as written in M12  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.7196695515
[13] C="24-30" [note] | D="N/A" | N:O="Not provided" | P="-"
    E,K  entered values: E=989, K=1943  fmt #,##0
    F  =624/E13   <- as written in F13  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.6309403438
    G  =92/E13   <- as written in G13  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.09302325581
    H  =32/E13   <- as written in H13  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.03235591507
    I  =241/E13   <- as written in I13  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.2436804853
    J  entered values: J=396
    L  =E13*F13*$C$7/K13   <- as written in L13  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.5780751415
    M  =E13*(F13+G13)*$C$7/K13   <- as written in M13  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.6633041688
[14] A="Togo" | D="N/A" | N:O="Not provided" | P="PDM implementer is a branch of Togo's Ministry of Health and was involved in the distribution; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~45% rate of matching from audits"
    B:C  entered values: B=2017, C=20
    E,J:K  entered values: E=36888, J=14052, K=65130  fmt #,##0
    F  =30884/E14   <- as written in F14  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8372370419
    G  =1538/E14   <- as written in G14  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.04169377575
    H  =792/E14   <- as written in H14  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.02147039688
    I  =3162/E14   <- as written in I14  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.08571893299
    L  =E14*F14*$C$7/K14   <- as written in L14  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.8535421465
    M  =E14*(F14+G14)*$C$7/K14   <- as written in M14  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.8960479042
[15] D="N/A" | N:O="Not provided" | P="PDM implementer is a branch of Togo's Ministry of Health and was involved in the distribution; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~45% rate of matching from audits"
    C  entered values: C=24
    E,J:K  entered values: E=39240, J=14937, K=69593  fmt #,##0
    F  =33623/E15   <- as written in F15  (pattern 1 of 5 in this row)  fmt 0%
        values: F=0.8568552497
    G  =626/E15   <- as written in G15  (pattern 2 of 5 in this row)  fmt 0%
        values: G=0.01595310907
    H  entered values: H=0.01  fmt 0%
    I  =4488/E15   <- as written in I15  (pattern 3 of 5 in this row)  fmt 0%
        values: I=0.1143730887
    L  =E15*F15*$C$7/K15   <- as written in L15  (pattern 4 of 5 in this row)  fmt 0%
        values: L=0.8696478094
    M  =E15*(F15+G15)*$C$7/K15   <- as written in M15  (pattern 5 of 5 in this row)  fmt 0%
        values: M=0.885839093
[16] A="Uganda" | D="N/A" | N:O="Not provided" | P="Paper-based data collection; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~40% rate of matching from audits"
    B:C  entered values: B=2017, C=11
    E,J:K  entered values: E=57198, J=21100, K=102511  fmt #,##0
    F  =47055/E16   <- as written in F16  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8226686248
    G  =8100/E16   <- as written in G16  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.1416133431
    H  =1393/E16   <- as written in H16  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.02435399839
    I  =650/E16   <- as written in I16  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.01136403371
    L  =E16*F16*$C$7/K16   <- as written in L16  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.8262430373
    M  =E16*(F16+G16)*$C$7/K16   <- as written in M16  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.9684716762
[17] D="N/A" | N:O="Not provided" | P="Paper-based data collection; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~40% rate of matching from audits"
    C  entered values: C=11
    E,J:K  entered values: E=98977, J=34968, K=175435  fmt #,##0
    F  =80347/E17   <- as written in F17  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8117744527
    G  =13727/E17   <- as written in G17  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.1386887863
    H  =3333/E17   <- as written in H17  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.03367449003
    I  =1570/E17   <- as written in I17  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.01586227103
    L  =E17*F17*$C$7/K17   <- as written in L17  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.8243771197
    M  =E17*(F17+G17)*$C$7/K17   <- as written in M17  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.965219027
[18] D="N/A" | N:O="Not provided" | P="Paper-based data collection; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~40% rate of matching from audits"
    C  entered values: C=44179  fmt m-d
    E,J:K  entered values: E=172929, J=58960, K=307910  fmt #,##0
    F  =138612/E18   <- as written in F18  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8015543952
    G  =21365/E18   <- as written in G18  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.1235478144
    H  =7856/E18   <- as written in H18  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.04542904892
    I  =5096/E18   <- as written in I18  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.02946874151
    L  =E18*F18*$C$7/K18   <- as written in L18  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.8103069079
    M  =E18*(F18+G18)*$C$7/K18   <- as written in M18  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.9352037933
[19] D="N/A" | N:O="Not provided" | P="Paper-based data collection; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~40% rate of matching from audits"
    C  entered values: C=18
    E,J:K  entered values: E=329927, J=114715, K=591345  fmt #,##0
    F  =260226/E19   <- as written in F19  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.7887381148
    G  =35918/E19   <- as written in G19  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.1088665068
    H  =15883/E19   <- as written in H19  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.04814095239
    I  =17900/E19   <- as written in I19  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.05425442598
    L  =E19*F19*$C$7/K19   <- as written in L19  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.7921041017
    M  =E19*(F19+G19)*$C$7/K19   <- as written in M19  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.9014352028
[20] D="N/A" | N:O="Not provided" | P="Paper-based data collection; data collectors and/or supervisors were involved in the distribution; moderate sample attrition; ~40% rate of matching from audits"
    C  entered values: C=24
    E,J:K  entered values: E=171141, J=58763, K=313948  fmt #,##0
    F  =125361/E20   <- as written in F20  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.7325012709
    G  =13642/E20   <- as written in G20  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.0797120503
    H  =10093/E20   <- as written in H20  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.0589747635
    I  =22045/E20   <- as written in I20  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.1288119153
    L  =E20*F20*$C$7/K20   <- as written in L20  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.7187489648
    M  =E20*(F20+G20)*$C$7/K20   <- as written in M20  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.7969644655
[21] A="Zambia" | D="N/A" | N:O="Not provided" | P="Paper-based data collection; data collectors and/or supervisors were involved in the distribution; high sample attrition; ~60% rate of matching from audits"
    B  entered values: B=2017
    C  entered values: C=44180  fmt m-d
    E,J:K  entered values: E=31228, J=15260, K=82850  fmt #,##0
    F  =25291/E21   <- as written in F21  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.809882157
    G  =2026/E21   <- as written in G21  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.06487767388
    H  =1275/E21   <- as written in H21  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.04082874344
    I  =2636/E21   <- as written in I21  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.08441142564
    L  =E21*F21*$C$7/K21   <- as written in L21  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.5494725407
    M  =E21*(F21+G21)*$C$7/K21   <- as written in M21  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.5934894387
[22] A="Ghana" | D="N/A" | N:O="Not provided" | P="Low sample attrition; ~25% rate of matching from audits"
    B:C  entered values: B=2018, C=10
    E,J:K  entered values: E=71676, J=27870, K=135471  fmt #,##0
    F  =50679/E22   <- as written in F22  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.7070567554
    G  =14438/E22   <- as written in G22  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.2014342318
    H  =3796/E22   <- as written in H22  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.05296054467
    I  =3439/E22   <- as written in I22  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.04797979798
    L  =E22*F22*$C$7/K22   <- as written in L22  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.6733706845
    M  =E22*(F22+G22)*$C$7/K22   <- as written in M22  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.8652080519
[23] A="Malawi" | D="N/A" | N:O="Not provided" | P="Data collectors and/or supervisors were involved in the distribution; high sample attrition; ~10% rate of matching from audits"
    B:C  entered values: B=2018, C=11
    E,J:K  entered values: E=51655, J=22577, K=98618  fmt #,##0
    F  =34732/E23   <- as written in F23  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.6723840867
    G  =13574/E23   <- as written in G23  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.2627819185
    H  =2651/E23   <- as written in H23  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.05132126609
    I  =2373/E23   <- as written in I23  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.04593940567
    L  =E23*F23*$C$7/K23   <- as written in L23  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.6339370095
    M  =E23*(F23+G23)*$C$7/K23   <- as written in M23  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.8816929972
[24] A="PNG" | D="N/A" | N:O="Not provided" | P="-"
    B:C  entered values: B=2018, C=16
    E,J:K  entered values: E=4093, J=1537, K=7782  fmt #,##0
    F  =2946/E24   <- as written in F24  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.7197654532
    G  =228/E24   <- as written in G24  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.05570486196
    H  =93/E24   <- as written in H24  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.02272172001
    I  =826/E24   <- as written in I24  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.2018079648
    L  =E24*F24*$C$7/K24   <- as written in L24  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.6814186584
    M  =E24*(F24+G24)*$C$7/K24   <- as written in M24  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.734155744
[25] A="Guinea" | D="N/A" | N:O="Not provided" | P="Moderate sample attrition; ~55% rate of matching from audits"
    B:C  entered values: B=2019, C=9
    E,J:K  entered values: E=53432, J=15148, K=106552  fmt #,##0
    F  =43850/E25   <- as written in F25  (pattern 1 of 6 in this row)  fmt 0%
        values: F=0.8206692619
    G  =6537/E25   <- as written in G25  (pattern 2 of 6 in this row)  fmt 0%
        values: G=0.1223424165
    H  =2117/E25   <- as written in H25  (pattern 3 of 6 in this row)  fmt 0%
        values: H=0.03962045216
    I  =928/E25   <- as written in I25  (pattern 4 of 6 in this row)  fmt 0%
        values: I=0.01736786944
    L  =E25*F25*$C$7/K25   <- as written in L25  (pattern 5 of 6 in this row)  fmt 0%
        values: L=0.7407650725
    M  =E25*(F25+G25)*$C$7/K25   <- as written in M25  (pattern 6 of 6 in this row)  fmt 0%
        values: M=0.8511956603
[27] A="Programs we don't have results for"
[28] A="Program" | C="Results expected" | D="What we know about this program that may affect results on summary statistic"
[29] A="Country" | B="Distribution year"
[30] A="DRC" | D="We have seen some PDM results from the 2015 distribution in DRC. See cell note for details." [note]
    B  entered values: B=2019
    C  entered values: C=44044  fmt mmmm yyyy
[31] A="PNG" | D="N/A"
    B  entered values: B=2019
    C  entered values: C=44075  fmt mmmm yyyy
```
