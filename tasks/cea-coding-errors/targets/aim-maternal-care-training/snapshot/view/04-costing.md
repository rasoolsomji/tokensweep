# Costing

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costing"
[2] A="Estimate" | B="Description" | C="Source" | D="Unit" | E="Inputs/averages" | J="India"
    F:I,K:O  =Reach!F2   <- as written in F2
        values: F=Ghana, G=Nigeria, H=Pakistan, I=Ethiopia, K=Chad, L=Guinea-Bissau, M=Sierra Leone, N=Angola, O=Côte d'Ivoire
[3] A="TOTALS"
[4] A="Total costs (w/commodities)" | D="2023 USD"
    E  =AVERAGE(F4:O4)   <- as written in E4  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=5415421.325
    F:O  =F6+F8   <- as written in F4  (pattern 2 of 2 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=1762861.093, G=5913374.603, H=5750235.856, I=5510483.599, J=25368056.33, K=2130501.82, L=560703.4724, M=910229.0921, N=2459508.048, O=3788259.345
[5] A="Total costs (only training)" | D="2023 USD"
    E  =AVERAGE(F5:O5)   <- as written in E5  (pattern 1 of 2 in this row)  fmt #,##0
        values: E=4194852.916
    F:O  =F7+F8   <- as written in F5  (pattern 2 of 2 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0.0
        values: F=1312152.324, G=4531730.503, H=3659599.655, I=4431895.097, J=19556261.23, K=1988573.406, L=535382.1618, M=772315.1338, N=1909847.258, O=3250772.39
[6] A="Total variable costs (w/commodities)" | D="2023 USD"
    F:O  =F19+F23+F27+F35+F51+F57   <- as written in F6  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=1292861.093, G=5443374.603, H=5280235.856, I=5040483.599, J=24898056.33, K=1660501.82, L=90703.47239, M=440229.0921, N=1989508.048, O=3318259.345
[7] A="Total variable costs (only training)" | D="2023 USD"
    F:O  =F19+F23+F27+F35+F51   <- as written in F7  fmt [>999999]0,,"M";[>999]0,"K";0
        values: F=842152.324, G=4061730.503, H=3189599.655, I=3961895.097, J=19086261.23, K=1518573.406, L=65382.16183, M=302315.1338, N=1439847.258, O=2780772.39
[8] A="Total fixed costs" | B="Note: For small countries (like Guines-Bissau), these dominate." | D="2023 USD"
    F:O  =$E$11   <- as written in F8  fmt [>999999]0,,"M";[>999]0,"K";0
        values: F=470000, G=470000, H=470000, I=470000, J=470000, K=470000, L=470000, M=470000, N=470000, O=470000
[10] A="FIXED COSTS"
[11] A="Total fixed costs at scale" | D="2023 USD"
    E  =$E$12+$E$14+$E$15   <- as written in E11  fmt [>999999]0,,"M";[>999]0,"K";0
        values: E=470000
[12] A="Annualized set-up costs" | D="2023 USD"
    E  =$E$13/'Tractability & Counterfactuals'!F9   <- as written in E12  fmt [>999999]0,,"M";[>999]0,"K";0
        values: E=20000
[13] A="Set-up costs" | B="Scoping visits, curriculum development, etc." | D="2023 USD"
    E  entered values: E=100000  fmt [>999999]0,,"M";[>999]0,"K";0
[14] A="Founder salaries" | B="Default value - Rough average of founder salaries in incubated organizations, weighting older organizations x2" | D="2023 USD"
    E  entered values: E=100000  fmt [>999999]0,,"M";[>999]0,"K";0
[15] A="Additional annual fixed costs at scale" | B="7 staff at 50K USD added on (naively) for - M&E, - technical support, - supply support for facilities" | D="2023 USD"
    E  =50000*7   <- as written in E15  fmt [>999999]0,,"M";[>999]0,"K";0
        values: E=350000
[17] A="VARIABLE COSTS"
[18] A="Trainers and Supervisors"
[19] A="Total cost of trainers and supervisors" | B="Number of staff needed from reach tab + adj. for payroll costs." | D="USD 2023"
    F:O  =SUM(Reach!F7:F8)*F20*(1+'Assumptions & Guidance'!$B$45)   <- as written in F19  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=32011.10546, G=144772.3702, H=153071.3672, I=128740.8474, J=1078283.947, K=63890.73819, L=5301.307724, M=13340.76247, N=61491.42742, O=152641.1641
[20] A="Yearly pay per Trainer / Supervisor" | B="Assuming high skill workers" | C="Costing Spreadsheet" | D="USD 2023"
    F  ='Cost Conversions'!B6*12   <- as written in F20  (pattern 1 of 2 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=3512.864129
    G:O  =IFNA('Cost Conversions'!C6*12, 'Cost Conversions'!C11*$F20)   <- as written in G20  (pattern 2 of 2 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: G=2423.182075, H=3437.640291, I=2211.826016, J=4854.359662, K=4536.504262, L=2409.685329, M=2911.909194, N=3040.77123, O=5236.170744
[22] A="Master mentors"
[23] A="Total cost of master mentors" | B="Number of staff needed from reach tab + adj. for payroll costs." | D="USD 2023"
    F:O  =Reach!F6*F24*(1+'Assumptions & Guidance'!$B$45)   <- as written in F23  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=396037.2793, G=1677506.19, H=1466411.225, I=992595.9728, J=9696989.822, K=756730.9803, L=22735.67523, M=129931.5179, N=497437.6572, O=1161568.33
[24] A="Yearly Pay per full time MM" | B="Assuming medium skill workers * 30% increase" | C="AIM's Internal big costing spreadsheet" | D="USD 2023"
    F:L,N:O  ='Cost Conversions'!B2*12*1.3*'Assumptions & Guidance'!$B$98   <- as written in F24  (pattern 1 of 2 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=3766.594274, G=2433.41728, H=2854.133869, I=1477.948158, J=3783.448647, K=4656.686753, L=2488.073801, N=2131.866109, O=3453.337195
    M  =L24   <- as written in M24  (pattern 2 of 2 in this row)  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: M=2488.073801
[26] A="Additional costs - MM trainings"
[27] A="Additional training costs per all MM" | D="USD 2023"
    F:O  =F28*Reach!F6   <- as written in F27  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=12622.50979, G=64447.41551, H=44222.85217, I=88152.6092, J=239028.0581, K=21739.3768, L=1149.217281, M=4473.851613, N=26546.49639, O=45840.69088
[28] A="Additional training costs per MM" | D="USD 2023"
    F:O  =$F$29*(F86/$F$86)   <- as written in F28  fmt #,##0.00
        values: F=132.0538827, G=102.8372957, H=94.67994507, I=144.382497, J=102.5870336, K=147.155089, L=138.3407846, M=94.23733733, N=125.1472072, O=149.9125748
[29] A="Additional training costs per MM - Ghana" | B="2 trainings" | D="USD 2023"
    F  =SUM($E$30,F31)*2   <- as written in F29  fmt #,##0.00
        values: F=132.0538827
[30] A="Training Equipment per MM - everywhere" | B="The Willcox 2017 study says the training equipment for 3 Train the MM sessions (30 MMs) was ($788 + $1261 +$631+$473). This number divided by 3 gives the cost per "train the MM program" (tables 1& 2). I assume training materials can be reused at least 3 times" | C="(Willcox 2017)" | D="USD 2023"
    E  =(788+1261+631+473)/90/3*'Assumptions & Guidance'!B98   <- as written in E30  fmt #,##0
        values: E=14.27866571
[31] A="Additionals per MM - Ghana" | B="The Willcox 2017 study says the "Transportation, Accommodation, materials, food, facilitator costs" to train 30 MMs was ($952 + $1523 + $762 + $572). However, this cost includes facilitator costs, so realistically this should cost less, but we will keep it as is to be conservative." | C="Calculation" | D="USD 2023"
    F  =F32/3   <- as written in F31  fmt #,##0.00
        values: F=51.74827564
[32] A="Additionals for 3 trainings per MM -Ghana" | B="The Willcox 2017 study says the "Transportation, Accommodation, materials, food, facilitator costs" to train 30 MMs was ($952 + $1523 + $762 + $572). However, this cost includes facilitator costs, so realistically this should cost less." | C="(Willcox 2017)" | D="USD 2023"
    F  =(952+1523+762+572)/30*'Assumptions & Guidance'!B98   <- as written in F32  fmt [$$]#,##0.00
        values: F=155.2448269
[34] A="Additional Costs for LDHF Trainings"
[35] A="Total Additonal costs"
    F:O  =F36*Reach!F5   <- as written in F35  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=382672.2421, G=2078969.466, H=1459996.389, I=2621046.772, J=7715776.393, K=643817.8016, L=34483.47783, M=147902.3789, N=814813.9318, O=1352413.592
[36] A="Costs per 2 LDHF training sessions for each facility." | C="Calculation" | D="USD 2023"
    F:O  =F37*2+$F42/$F48   <- as written in F36  fmt #,##0
        values: F=640.873559, G=531.0472774, H=500.3834808, I=687.2172974, J=530.1065329, K=697.639578, L=664.5062665, M=498.7197012, N=614.9110986, O=708.0050738
[37] A="Costs for MM transport, accomodation, materials, and food" | D="USD 2023"
    F  =sum(F38:F41)*'Assumptions & Guidance'!B107   <- as written in F37  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=248.1978283
    G:O  =$F$37*(G86/$F$86)   <- as written in G37  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=193.2846875, H=177.9527892, I=271.3696975, J=192.8143152, K=276.5808378, L=260.014182, M=177.1208994, N=235.2165981, O=281.7635856
[38] A="Cost for transport per LDHF for MM" | B="STC Accra to Tamale Fare Details 2025 | PDF costs 240 Ghana, which is equal to roughly 21 USD, multiplied by 2 for round trip." | C="Scribd.com" | D="USD 2026"
    F  =21*2   <- as written in F38  fmt #,##0
        values: F=42
[39] A="Cost for accomodation for 5 nights for MM" | B="Chose a random location in ghana: - booking.com/guest-house/city/gh/kumasi.html cost 24 per night for a location rated "wonderful" on Booking" | C="Booking.com" | D="USD 2026"
    F  =24*5   <- as written in F39  fmt #,##0
        values: F=120
[40] A="Costs for food for MM" | B="Assuming this costs 1/2 the cost of the hotel, for a quick estimate" | C="Calculation" | D="USD 2026"
    F  =F39*0.5   <- as written in F40  fmt #,##0
        values: F=60
[41] A="Materials for facility for training" | B="Rough estimate for printed materials + training materials. Most of this is for first training session." | C="Subjective Estimate" | D="USD 2026"
    F  entered values: F=50  fmt #,##0
[42] A="Training Materials for facilites to keep (mama-Natalie, Neo-Natalie, Delivery Set)" | B="The Gomez 2018 study reported "MamaNatalie® and NeoNatalie™ simulators were given to each site to enable regular practice of targeted skills. Each site also received newborn resuscitation equipment (NeoNatalie resuscitator, penguin suction [Laerdal], and basic delivery sets)."" | D="USD 2023"
    F  =(sum(F43:F46)*(1+F47))*'Assumptions & Guidance'!B107   <- as written in F42  fmt #,##0
        values: F=433.4337075
[43] A="Mama-Natalie costs" | C="https://shop.laerdalglobalhealth.com/product/mamanatalie/" | D="USD 2026"
    F  entered values: F=260  fmt #,##0
[44] A="Neo-Natalie" | C="https://shop.laerdalglobalhealth.com/product/neonatalie/" | D="USD 2026"
    F  entered values: F=85  fmt #,##0
[45] A="NeoNatalie Resuscitator" | C="https://shop.laerdalglobalhealth.com/product/neonatalie-resuscitator/" | D="USD 2026"
    F  entered values: F=28  fmt #,##0
[46] A="Penguin Newborn Suction" | C="https://shop.laerdalglobalhealth.com/product/penguin/" | D="USD 2026"
    F  entered values: F=7  fmt #,##0.00
[47] A="Other material costs (upward adjustment cost of 25% to be conservative)" | C="Subjective Estimation"
    F  entered values: F=0.25  fmt 0%
[48] A="How long materials last before needing to be replaced" | B="According to UNFPA, minimum lifespan should be at least 5 years. I'm setting this lower to account for the risk of theft (or other kinds of loss)." | C="https://globalsupply.unfpa.org/products/normal-uncomplicated-childbirth-simulator-dark-1002060.html" | D="years"
    F  entered values: F=3  fmt 0.0
[50] A="2.c.iv Costs for mMentoring Text Messages"
[51] A="Total costs for mMentoring Text Messages all facilities" | C="Calculation" | D="USD 2023"
    F:O  =F52*Reach!F5   <- as written in F51  fmt [>999999]0.0,,"M";[>999]0.0,"K";0
        values: F=18809.18731, G=96035.06195, H=65897.8225, I=131358.895, J=356183.0088, K=32394.50924, L=1712.483765, M=6666.622911, N=39557.74494, O=68308.61336
[52] A="Total costs for mMentoring Text Messages per facility" | C="Calculation" | D="USD 2023"
    F  =F54*'Assumptions & Guidance'!B98   <- as written in F52  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=31.50035327
    G:O  =$F$52*(G86/$F$86)   <- as written in G52  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=24.5309799, H=22.5851119, I=34.44124147, J=24.47128198, K=35.10262019, L=33.00004132, M=22.47953151, N=29.85282339, O=35.76039544
[53] A="Costs for mMentoring Text Messages for 40 facilities" | B="Automated practice reminders and interactive SMS based quiz questions on trained content Willcox 2017 study reported it cost 2061 for all 40 facilities over 2 years." | C="(Willcox 2017)" | D="USD 2017"
    F  =2061   <- as written in F53  fmt #,##0
        values: F=2061
[54] A="Costs for mMentoring Text Messages per facility" | C="Calculation" | D="USD 2017"
    F  =F53/40/2   <- as written in F54  fmt #,##0
        values: F=25.7625
[56] A="2.c.v Costs for non-training commodities" | B="We erred on the side of over-estimating procurement costs, and do not high very high levels of confidence with the estimates below."
[57] A="Total costs for non-training commodities for all reach" | D="USD 2023"
    F:O  =$E$58*Reach!F4*(1+'Assumptions & Guidance'!$B$46)   <- as written in F57  fmt [>999999]0,,"M";[>999]0,"K";0
        values: F=450708.7693, G=1381644.1, H=2090636.201, I=1078588.502, J=5811795.098, K=141928.4134, L=25321.31056, M=137913.9583, N=549660.7898, O=537486.9548
[58] A="Total costs for non-training commodities per birth reached" | B="The use of oxytocin (10 IU, IM/IV) is recommended for the prevention of PPH for all births according to the WHO" | D="USD 2023"
    E  =sum(E69,E64,E84,E75)   <- as written in E58  fmt #,##0.00
        values: E=0.7572745146
[59] A="Oxytocin Costs" | B="Used for parenteral uterotonic (PPH prevention)"
[60] A="Percent of births for which Oxytocin is needed" | B="The use of oxytocin (10 IU, IM/IV) is recommended for the prevention of PPH for all births." | C="WHO" | D="%"
    E  entered values: E=1  fmt 0%
[61] A="Percent of facilities that have enough Oxytocin" | B="Naively Estimating that 50% of facilities already have Oxytocin" | C="Subjective Estimates"
    E  entered values: E=0.5  fmt 0%
[62] A="Cost per dose of Oxytocin" | B="Pack of 100 (10 IU/mL, 1 mL ampoule) costs 26.89" | C="UNFPA 2026" | D="USD 2022"
    E  =26.89/100   <- as written in E62  fmt #,##0.00
        values: E=0.2689
[63] A="Doses Needed of Oxytocin" | B="Average of 1 to 4 doses "According to the WHO recommendations for the prevention and treatment of PPH, for PPH prevention 10 IU is administered as intramuscular or slow intravenous injection and for PPH treatment, 10–40 IU is administered as an intravenous (IV) infusion." technical information for life-saving mnch products - module iii 2023" | C="WHO" | D="Count"
    E  entered values: E=1  fmt #,##0.00
[64] A="Total cost for oxytocin per birth" | C="Calculation" | D="USD 2023"
    E  =E60*E61*E62*E63*'Assumptions & Guidance'!B103   <- as written in E64  fmt #,##0.00
        values: E=0.1392918223
[65] A="Misoprostol" | B="Misoprostol 400-800 mcg tablet"
[66] A="Percent of births for which Misoprostol is needed" | B="Very likely an overestimate" | C="Demissie 2025" | D="%"
    E  entered values: E=0.1  fmt 0%
[67] A="Cost per dose of MIsoprostol" | B="Misoprostol 400-800 mcg tablet" | C="technical information for life-saving mnch products - module iii (2023)" | D="USD 2022"
    E  entered values: E=0.2  fmt #,##0.00
[68] A="Doses Needed of MIsoprostol" | B="Number of doses neded for treatment" | C="Single dose: - "the dose for PPH prevention (400-600 micrograms) and treatment (800 micrograms)" technical information for life-saving mnch products - module iii 2023" | D="Count"
    E  entered values: E=1  fmt #,##0.00
[69] A="Total cost for MIsoprostoln per birth reached" | C="Calculation" | D="USD 2023"
    E  =E66*E67*E68*'Assumptions & Guidance'!B103   <- as written in E69  fmt #,##0.00
        values: E=0.02072024132
[70] A="Tranexamic acid (TXA)" | B=""Administer medications to treat postpartum hemorrhage (PPH) (Lambert 2023) Uterine atony is a major cause of PPH, and oxytocin is recommended as the first-line treatment. Other options, such as intravenous ergometrine, intramuscular carboprost, and misoprostol, are also available. TXA is a pro-hemostatic drug that offers a complementary biochemical hemostatic effect along with oxytocin. (Anaposol…"
[71] A="Percent of births for which TXA is needed" | B="An upper end estimate is 12.6%, as "The pooled prevalence of objectively diagnosed postpartum haemorrhage (≥500 mL) after vaginal birth was 12·6% (95% CI 10·1–15·2, τ2=0·02 [n=329 782])". In reality "the pooled prevalence of PPH after vaginal birth based on subjective methods was 3.9% (95% CI 3.0-4.9)"" | C="Yunas 2026" | D="%"
    E  entered values: E=0.126  fmt 0%
[72] A="Cost for pack of ten of Tranexamic acid, injection, 100mg/ml, 10ml ampoule" | C="UNFPA" | D="USD 2026"
    E  entered values: E=23.7  fmt [$$]#,##0.00
[73] A="Doses needed of TXA for treament" | C="Lambert 2023 specifies "one 1-mL ampoule of OXY (10 IU, approx. 17 μg) and two 5-mL ampoules of TXA injection (1000 mg) ... These doses are the ‘standard of care’ and are used at the E-MOTIVE implementation sites"" | D="Count"
    E  =average(1,2)   <- as written in E73  fmt #,##0.00
        values: E=1.5
[74] A="Cost per dose of TXA needed" | B="Cost for 10 doses / 10 doses * number of doses needed" | C="calculation" | D="USD 2026"
    E  =E72/10*E73   <- as written in E74  fmt #,##0.00
        values: E=3.555
[75] A="Cost per birth reached" | B="Cost per birth" | D="USD 2023"
    E  =E71*E74*'Assumptions & Guidance'!B107   <- as written in E75  fmt #,##0.00
        values: E=0.4087325486
[76] A="Magnesium Sulfate"
[77] A="Percent of births for which magnesium sulfate is needed" | B=""Pre‐eclampsia and eclampsia are hypertensive disorders of pregnancy experienced by 4.6% and 1.4% of women, respectively, during pregnancy and childbirth" Eddy 2021" | C="Eddy 2021" | D="%"
    E  entered values: E=0.046  fmt 0.00%
[78] A="Cost for Magnesium Suflate (pack of 100)" | B="Pack of 100 of Magnesium sulphate 500mg/ml injection in 10ml amp" | C="UNFPA 2026" | D="USD 2026"
    E  entered values: E=51.04  fmt #,##0.00
[79] A="Number of grams per ampoule" | B="500 mg/mL × 10 mL = 5,000 mg = 5 grams per ampoule" | C="Calculation"
    E  =0.5*10   <- as written in E79  fmt #,##0.00
        values: E=5
[80] A="Number of grams per pack of 100" | B="grams per ampoule * number of ampoules" | C="Calculation"
    E  =E79*100   <- as written in E80  fmt #,##0.00
        values: E=500
[81] A="Price per gram" | B="Cost for pack of 100/ grams in pack of 100" | C="Calculation"
    E  =E78/E80   <- as written in E81  fmt #,##0.00
        values: E=0.10208
[82] A="Grams needed for Magnesium Sulfate" | B="Pritchard regimen (the most common in LMICs because it's mostly IM, no infusion pump needed): Loading: 4g IV + 10g IM (5g each buttock) = 14g Maintenance: 5g IM every 4 hours for 24 hours = 6 doses × 5g = 30g Total per case: 44g over 24 hours At $0.12/g (mid-range UNFPA price): ~$5.30 per treated case (Adeniyi 2020)" | C="(Adeniyi 2020)" | D="grams"
    E  entered values: E=44  fmt #,##0.00
[83] A="Cost per full treatment dose of Magnesium Sulfate" | C="Calculation" | D="USD 2026"
    E  =E82*E81   <- as written in E83  fmt #,##0.00
        values: E=4.49152
[84] A="Cost per birth reached" | D="USD 2023"
    E  =E83*E77*'Assumptions & Guidance'!B107   <- as written in E84  fmt #,##0.00
        values: E=0.1885299024
[86] A="Price level conversion ratio"
    F:O  =FILTER(data_pricelevel!$BP:$BP,data_pricelevel!$A:$A=F2)   <- Google-only formula recovered from the export wrapper, as in F86; the stored result is all the export keeps  fmt 0.00
        values: F=0.3154807898, G=0.2456814642, H=0.2261933026, I=0.3449342288, J=0.2450835805, K=0.3515580364, L=0.3305003918, M=0.2251358991, N=0.2989805296, O=0.3581457547
```
