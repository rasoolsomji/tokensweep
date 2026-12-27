# MHI - CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Summary - based on different scenarios" | B="Pilot (projected)" [note] | C="Pilot (actual)" [note] | D="Notes"
[2] A="Summary - Endline Impact, Program Reach & Costs" | B="What we imagined the cost-effectiveness would be" | C="Cost-effectiveness in reality"
[3] A="Endline Impact"
[4] A="$ per DALY saved"
    B:C  =B$49/B126   <- as written in B4  fmt "$"#,##0
        values: B=112.1553297, C=4332.668889
[5] A="$ per life saved"
    B:C  =B$49/B136   <- as written in B5  fmt "$"#,##0
        values: B=11354.28281, C=438626.9295
[6] A="Cost per woman provided counselling"
    B:C  =B$49/B15   <- as written in B6  fmt "$"#,##0.00
        values: B=2.153165682, C=3.293883386
[7] A="Cost per new contraceptive user"
    B:C  =B$49/B19   <- as written in B7  fmt "$"#,##0.00
        values: B=21.53165682, C=109.7961129
[8] A="Cost per unintended birth averted" [note]
    B:C  =B$49/(B94*0.66)   <- as written in B8  fmt "$"#,##0.00
        values: B=189.461832, C=7319.093866
[9] A="Total DALYs saved"
    B:C  =B126   <- as written in B9  fmt 0.00
        values: B=228.7181069, C=6.792927774
[11] A="Reach"
[12] A="Number of hospitals covered"
    B  =Calculations!B26   <- as written in B12
        values: B=6
    C  entered values: C=6
[13] A="Number of providers trained" [note]
    B:C  =B12*8   <- as written in B13
        values: B=48, C=48
[14] A="Discount for decay in counselling consistency based on implemenation quality" [note]
    B:C  entered values: B=0.2, C=0.4  fmt 0.00%
[15] A="Clients reached (annually)" [note]
    B:C  =Calculations!$B41*(1-B14)   <- as written in B15  fmt 0
        values: B=11913.6, C=8935.2
[16] A="Anticipated shift in contraceptive uptake"
    B:C  entered values: B=0.1, C=0.03  fmt 0.00%
[17] A="Discount based on revised estimate of pregnancy risk due to abstinence rates and breastfeeding efficacy"
    B:C  entered values: B=0, C=0.8  fmt 0.00%
[18] A="Discount due to method discontinuation"
    B:C  entered values: B=0, C=0.34  fmt 0.00%
[19] A="Number of new contraceptive users (annually)"
    B:C  =B15*B16   <- as written in B19  fmt 0
        values: B=1191.36, C=268.056
[21] A="Costs"
[22] A="MHI Staff - total"
    B:C  =SUM(B23:B27)   <- as written in B22  fmt "$"#,##0.00
        values: B=12750, C=12750
[23] A="Co-founder salaries" | D="5% inflation allowance for salaries from 2024 onwards"
    B:C  =(69000/4)/2   <- as written in B23  fmt "$"#,##0.00
        values: B=8625, C=8625
[24] A="Program Officer"
    B:C  =(33000/4)/2   <- as written in B24  fmt "$"#,##0.00
        values: B=4125, C=4125
[25] A="Operations Manager" | D="Anticipated 2nd international hire in late 2024"
[26] A="Country Director"
    B:C  entered values: B=0, C=0  fmt "$"#,##0.00
[27] A="MHI Ghana Team" | D="Allowing for 2 FT other Ghana staff at scale - both hired during 2025"
[29] A="Software - total"
    B:C  =SUM(B30:B31)   <- as written in B29  fmt "$"#,##0.00
        values: B=765, C=765
[30] A="SurveyCTO"
    B:C  =(220*12)/4   <- as written in B30  fmt "$"#,##0.00
        values: B=660, C=660
[31] A="Whatsapp API" | D="Expecting increasing costs at scale"
    B:C  =(35*12)/4   <- as written in B31  fmt "$"#,##0.00
        values: B=105, C=105
[33] A="Travel" | D="Rough estimates"
    B:C  =3500   <- as written in B33  fmt "$"#,##0.00
        values: B=3500, C=3500
[35] A="Surveying - total cost"
    B  =Calculations!B5   <- as written in B35  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=3385.48983
    C  =Calculations!B5   <- as written in C35  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=3385.48983
[36] A="Number of facilities surveyed" | D="Anticipated decline in % of intervention facilities that we survey"
    B:C  entered values: B=6, C=6
[37] A="Surveying - per facility surveyed cost" | D="See Columns F and G for anticipated cost reductions as we scale"
    B:C  =B35/B$12   <- as written in B37  fmt "$"#,##0.00
        values: B=564.2483051, C=564.2483051
[39] A="Monitoring/Incentives - total cost"
    B  =Calculations!B11   <- as written in B39  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=1259.850719
    C  =B39*4   <- as written in C39  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=5039.402875
[40] A="Incentives - per provider cost"
    B:C  =B39/B$13   <- as written in B40  fmt "$"#,##0.00
        values: B=26.24688998, C=104.9875599
[42] A="Training delivery (inc. material provision) - total cost"
    B  =Calculations!B9   <- as written in B42  (pattern 1 of 2 in this row)  fmt "$"#,##0.00
        values: B=3991.614125
    C  =Calculations!B9   <- as written in C42  (pattern 2 of 2 in this row)  fmt "$"#,##0.00
        values: C=3991.614125
[43] A="Training delivery (inc. material provision) - per provider cost" | D="See Columns F and G for anticipated cost reductions as we scale"
    B:C  =B42/B$13   <- as written in B43  fmt "$"#,##0.00
        values: B=83.15862761, C=83.15862761
[45] A="Misc. other costs"
    B:C  =SUM(B46:B47)   <- as written in B45  fmt "$"#,##0.00
        values: B=0, C=0
[46] A="Ghana office" | D="Anticipating we establish an Accra office for start of 2025 as we hire a Ghana team beyond the Country Director"
    B:C  entered values: B=0, C=0  fmt "$"#,##0.00
[47] A="Contigency/Other Costs (5% of total costs excl. contigency)"
    B:C  entered values: B=0, C=0  fmt "$"#,##0.00
[49] A="Total Cost"
    B:C  =SUM(B22,B29,B33,B35,B39,B42,B45)   <- as written in B49  fmt "$"#,##0
        values: B=25651.95467, C=29431.50683
[50] A="Cost per provider trained (inc. overhead)"
    B:C  =B49/B$13   <- as written in B50  fmt "$"#,##0.00
        values: B=534.4157224, C=613.1563923
[51] A="Cost per client reached (inc. overhead)"
    B:C  =B49/B$15   <- as written in B51  fmt "$"#,##0.00
        values: B=2.153165682, C=3.293883386
[52] A="Cost per new contraceptive user (inc. overhead)"
    B:C  =B51/B16   <- as written in B52  fmt "$"#,##0.00
        values: B=21.53165682, C=109.7961129
[54] A="Costs - % breakdown"
[55] A="MHI Staff"
    B:C  =B22/B49   <- as written in B55  fmt 0.00%
        values: B=0.4970381463, C=0.433209216
[56] A="Software"
    B:C  =B29/B49   <- as written in B56  fmt 0.00%
        values: B=0.02982228878, C=0.02599255296
[57] A="Travel"
    B:C  =B33/B$49   <- as written in B57  fmt 0.00%
        values: B=0.1364418441, C=0.1189201769
[58] A="Surveying"
    B:C  =B35/B$49   <- as written in B58  fmt 0.00%
        values: B=0.1319778502, C=0.1150294428
[59] A="Monitoring and Incentives"
    B:C  =B39/B$49   <- as written in B59  fmt 0.00%
        values: B=0.04911324438, C=0.1712247662
[60] A="Training Delivery (inc. Materials)"
    B:C  =B42/B$49   <- as written in B60  fmt 0.00%
        values: B=0.1556066263, C=0.1356238452
[61] A="Misc. other costs"
    B:C  =B45/B$49   <- as written in B61  fmt 0.00%
        values: B=0, C=0
[62]
    B:C  =SUM(B55:B61)   <- as written in B62  fmt 0.00%
        values: B=1, C=1
[64] A="Program Effects - Births Delayed" [note]
[65] A="Effect on short-spaced births"
[66] A="Percent of births that are short-spaced (target country)"
    B:C  entered values: B=0.16, C=0.16  fmt 0%
[67] A="Short-spaced births delayed as a result of intervention"
    B  =B19*B66   <- as written in B67  (pattern 1 of 2 in this row)  fmt 0.00
        values: B=190.6176
    C  =(C19*(1-C18)*(1-C17))*C66   <- as written in C67  (pattern 2 of 2 in this row)  fmt 0.00
        values: C=5.66134272
[69] A="DALYs for Neonatal Deaths (SBI)"
[70] A="Neonatal deaths averted through shorter birth intervals"
    B:C  =(Calculations!$B47*(1-Calculations!$B48)*B67)   <- as written in B70  fmt 0.00
        values: B=0.8286147072, C=0.0246098568
[71] A="DALYs associated with a neonatal death"
    B:C  entered values: B=61.63, C=61.63  fmt 0.00
[72] A="DALYs averted through reductions in neonatal deaths - SBI"
    B:C  =B70*B71   <- as written in B72  fmt 0.00
        values: B=51.0675244, C=1.516705475
[74] A="DALYs for Under-5 Deaths (SBI)" [note]
[75] A="Under-5 deaths averted"
    B:C  =(Calculations!$B54*(1-Calculations!$B55)*B67)   <- as written in B75  fmt 0.00
        values: B=0.6484810752, C=0.01925988793
[76] A="DALYs associated with an under-5 death"
    B:C  entered values: B=59.13, C=59.13  fmt 0.00
[77] A="DALYs averted through reductions in under-5 deaths - SBI"
    B:C  =B75*B76   <- as written in B77  fmt 0.00
        values: B=38.34468598, C=1.138837174
[79] A="DALYs for Maternal Deaths (SBIs)"
[80] A="Maternal deaths averted - SBI"
    B:C  =(Calculations!$B60*(1-Calculations!$B61)*B$67)   <- as written in B80  fmt 0.00
        values: B=0.1502981652, C=0.004463855508
[81] A="DALYs lost per maternal death"
    B:C  entered values: B=34.08, C=34.08  fmt #,##0.00
[82] A="DALYs averted from reductions in maternal deaths - SBI"
    B:C  =B80*B81   <- as written in B82  fmt 0.00
        values: B=5.122161472, C=0.1521281957
[84] A="DALYs from reduced abortion likelihood (SBIs)"
[85] A="Increased risk of abortion with short-spaced pregnancies"
    B:C  =(Calculations!$B65*(5/25))+(Calculations!$B66*(3/25))+(Calculations!$B67*(6/25))+(Calculations!$B68*(11/25))   <- as written in B85  fmt 0.00
        values: B=4.0644, C=4.0644
[86] A="% of pregnancies that do not result in a birth in Ghana"
    B:C  entered values: B=0.38, C=0.38  fmt 0%
[87] A="Number of pregnancies we delay"
    B:C  =B67*(1+B86)   <- as written in B87  fmt 0.00
        values: B=263.052288, C=7.812652954
[88] A="Number of abortions we prevent through delayed births"
    B:C  =(B87*Calculations!$B73)   <- as written in B88  fmt #,##0
        values: B=124.2886549, C=3.69137305
[89] A="DALYs lost per unsafe abortion"
    B:C  =Calculations!$B79   <- as written in B89  fmt #,##0.00
        values: B=0.2181959523, C=0.2181959523
[90] A="DALYs averted from reduced abortions"
    B:C  =B88*B89   <- as written in B90  fmt #,##0.00
        values: B=27.11928141, C=0.805442658
[92] A="Program Effects - Births Averted"
[93] A="Number of births averted"
[94] A="Number of births averted" [note]
    B  =B19*Calculations!$B90   <- as written in B94  (pattern 1 of 2 in this row)  fmt 0
        values: B=205.1420994
    C  =(C19*(1-C18)*(1-C17))*Calculations!$B90   <- as written in C94  (pattern 2 of 2 in this row)  fmt 0
        values: C=6.092720354
[96] A="DALYs for neonatal deaths (Births Averted)"
[97] A="Neonatal deaths averted"
    B:C  =B94*Calculations!$B93   <- as written in B97  fmt 0.00
        values: B=4.718268287, C=0.1401325681
[98] A="DALYs averted through reductions in neonatal deaths - births averted"
    B:C  =B97*Calculations!$B96   <- as written in B98  fmt 0.00
        values: B=14.53934373, C=0.4318185087
[100] A="DALYs for Under-5 Deaths (Births Averted)"
[101] A="Under-5 deaths averted (excl. neonatal mortality)"
    B:C  =B94*Calculations!$B100   <- as written in B101  fmt 0.00
        values: B=9.436536575, C=0.2802651363
[102] A="DALYs averted through reductions in under-5 deaths - births averted"
    B:C  =B101*Calculations!$B103   <- as written in B102  fmt 0.00
        values: B=27.89912038, C=0.8286038754
[104] A="DALYs for maternal deaths (Births Averted)"
[105] A="Maternal deaths averted"
    B:C  =B94*Calculations!$B106   <- as written in B105  fmt 0.00
        values: B=0.6318376663, C=0.01876557869
[106] A="DALYs averted through reductions in maternal deaths - births averted"
    B:C  =B105*Calculations!$B109   <- as written in B106  fmt 0.00
        values: B=21.7415341, C=0.6457235627
[108] A="DALYs for pregnancy conditions, excl. abortion (Births Averted)" [note]
[109] A="Postpartum anemia"
    B:C  =B$94*Calculations!$B113   <- as written in B109  fmt #,##0.00
        values: B=1.907821525, C=0.05666229929
[110] A="Caesarean section for obstructed labor"
    B:C  =B$94*Calculations!$B114   <- as written in B110  fmt #,##0.00
        values: B=1.431891854, C=0.04252718807
[111] A="Fistula"
    B:C  =B$94*Calculations!$B115   <- as written in B111  fmt #,##0.00
        values: B=14.36361305, C=0.4265993076
[112] A="Postpartum depression"
    B:C  =B$94*Calculations!$B116   <- as written in B112  fmt #,##0.00
        values: B=10.05196287, C=0.2985432973
[113] A="Chronic hypertension"
    B:C  =B$94*Calculations!$B117   <- as written in B113  fmt #,##0.00
        values: B=0.9219689067, C=0.02738247653
[114] A="DALYs averted from pregnancy conditions, excl. abortion"
    B:C  =SUM(B109:B113)   <- as written in B114  fmt #,##0.00
        values: B=28.67725821, C=0.8517145688
[116] A="DALYs for reduced abortions (Births Averted)"
[117] A="Number of pregnancies we avert"
    B:C  =B94*(1+B86)   <- as written in B117  fmt #,##0.00
        values: B=283.0960972, C=8.407954088
[118] A="% of pregnancies in Ghana that end in abortion"
    B:C  entered values: B=0.23, C=0.23  fmt 0%
[119] A="Number of abortions we prevent - births averted"
    B:C  =B117*B118   <- as written in B119  fmt #,##0
        values: B=65.11210236, C=1.93382944
[120] A="DALYs saved from reduced abortions - births averted"
    B:C  =B119*Calculations!$B79   <- as written in B120  fmt #,##0.00
        values: B=14.20719718, C=0.4219537564
[122] A="Endline Impact"
[123] A="Neonatal DALYs saved"
    B:C  =B72+B98   <- as written in B123  fmt 0.00
        values: B=65.60686813, C=1.948523984
[124] A="Other under-5 DALYs saved"
    B:C  =B77+B102   <- as written in B124  fmt 0.00
        values: B=66.24380636, C=1.967441049
[125] A="Maternal DALYs saved"
    B:C  =B82+B90+B106+B114+B120   <- as written in B125  fmt 0.00
        values: B=96.86743237, C=2.876962742
[126] A="Total DALYs saved"
    B:C  =SUM(B123:B125)   <- as written in B126  fmt 0.00
        values: B=228.7181069, C=6.792927774
[127] A="Non-maternal DALYs as %"
    B:C  =SUM(B123+B124)/B126   <- as written in B127  fmt 0.00%
        values: B=0.5764767656, C=0.5764767656
[128] A="Endline impact - % of total"
[129] A="Neonatal DALYs"
    B:C  =B123/B$126   <- as written in B129  fmt 0.00%
        values: B=0.286845974, C=0.286845974
[130] A="Other under-5 DALYs"
    B:C  =B124/B$126   <- as written in B130  fmt 0.00%
        values: B=0.2896307917, C=0.2896307917
[131] A="Maternal DALYs"
    B:C  =B125/B$126   <- as written in B131  fmt 0.00%
        values: B=0.4235232344, C=0.4235232344
[133] A="Lives Saved"
[134] A="Maternal deaths prevented"
    B:C  =B80+B105   <- as written in B134  fmt 0.00
        values: B=0.7821358315, C=0.0232294342
[135] A="Under-5 deaths, incl. neonatal (births delayed only)"
    B:C  =B70+B75   <- as written in B135  fmt 0.00
        values: B=1.477095782, C=0.04386974474
[136] A="Lives Saved (total)"
    B:C  =SUM(B134:B135)   <- as written in B136  fmt 0.00
        values: B=2.259231614, C=0.06709917893
[138] A="DALYs from births delayed"
    B:C  =B72+B77+B82+B90   <- as written in B138  fmt #,##0.00
        values: B=121.6536533, C=3.613113502
[139] A="DALYs from births averted"
    B:C  =B120+B114+B106+B102+B98   <- as written in B139  fmt #,##0.00
        values: B=107.0644536, C=3.179814272
```
