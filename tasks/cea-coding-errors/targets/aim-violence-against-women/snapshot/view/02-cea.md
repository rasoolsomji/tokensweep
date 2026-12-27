# CEA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Community based social empowerment"
[2] B="Estimate" | C="Notes"
[3] A="Cost- provider perspective"
[4] A="Incremental cost of one participant" | C="Average of the three costing estimates of similar programs"
    B  =Calculations!A6   <- as written in B4  fmt 0.00
        values: B=11.51852027
[5] A="Scaling adjustment"
    B  entered values: B=0  fmt 0%
[7] A="Benefit"
[8] A="Proportion women affected" | C="Sardhina et al (2022) report an annual prevalence of 13%, which I have adjusted upwards as the vast majority of academic literature suggests that this is an underestimate and find true rates closer to 15-20%"
    B  entered values: B=0.15  fmt 0.00%
[9] A="Relative reduction in violence against women in year of program" | C="https://docs.google.com/document/d/1d7Vhs3qhXzWhd2NVZgI9r5yGQZSAxhuW3-FHE3UrJcA/edit#heading=h.xu4gjwwmcel0"
    B  =Calculations!B17   <- as written in B9  fmt 0.00%
        values: B=-0.1648562303
[10] A="Internal validity discount" | C="Number of high quality RCT's conducted with low quality of bias. One concern raised is that programs aim to reduce social acceptability of VAWG, and mostly use local interviewers to assess incidence of violence, which may introduce social acceptability bias. ALthough this seems plausible, interviews were trainsed, conducted privately and used validated questionnaires."
    B  entered values: B=0.95  fmt 0.00%
[11] A="External validity discount" | C="There are a number of studies in different settings which show positive results, suggesting external validity. Although cultural and social drivers of violence vary, the intervention is co-designed with community and quite locally tailored, which mitigates some of the concern around external validity."
    B  entered values: B=0.9  fmt 0.00%
[12] A="Total estimated relative reduction in violence in year of program per participant"
    B  =B8*B9*B10*B11   <- as written in B12  fmt 0.00%
        values: B=-0.02114281154
[13] A="Persistence of reduction in violence- yearly retention" | C="These studies showed some persistence of effect at 24 months, and one study lasted over 4 years. This suggests that there is at least a reasonably persistence of effects. I have used a conservative persistence of 45%"
    B  entered values: B=0.45  fmt 0%
[14] A="Total years free from IPV"
    B  =B12*(1+B13)   <- as written in B14  fmt #,##0.00
        values: B=-0.03065707673
[16] A="Spillover effect"
[17] A="Spillover effect" | C="No studies could be identified"
    B  entered values: B=1
[19] A="DALY reduction from each year free from IPV" | C="As per "Health effects of IPV" sheet"
    B  ='Health effects'!$B$12   <- as written in B19  fmt 0.00
        values: B=0.8638317414
[20] A="DALY reduction per participant in year of program (Year 1)"
    B  =B12*B19   <- as written in B20
        values: B=-0.01826383171
[21] A="DALY reduction per participant in subsequent years"
    B  =(B14-B12)*B19   <- as written in B21
        values: B=-0.00821872427
[22] A="Total direct DALY benefit"
    B  =B20+B21   <- as written in B22
        values: B=-0.02648255598
[23] A="Total DALY benefit including flow through effect"
    B  =B17*B22   <- as written in B23
        values: B=-0.02648255598
[25] A="Income benefit from each year free from IPV" | C="As per "Economic Impact of IPV" sheet"
    B  ='Economic impacts'!$B$5   <- as written in B25  fmt 0.000
        values: B=0.04004304535
[26] A="Income benefit from program"
    B  =B12*B25   <- as written in B26
        values: B=-0.0008466225614
[28] A="Cost-effectiveness"
[29] A="Total benefit per participant"
    B  =B26+B23   <- as written in B29
        values: B=-0.02732917854
[30] A="Cost/DALY"
    B  =B4/B29   <- as written in B30
        values: B=-421.4733442
[31] A="Cost for a woman to live a year free from violence"
    B  =B4/B14   <- as written in B31
        values: B=-375.7214158
[35] A="Time series breakdown to make this more similar to other CEAs"
[36] A="At scale costs"
    B  entered values: B=10000000  fmt [$$]#,##0
[37] A="Years to scale"
    B  entered values: B=40
[38] A="Discount"
    B  entered values: B=0.04  fmt 0%
[40] A="year"
    D:BA  entered values: D=1, E=2, F=3, G=4, H=5, I=6, J=7, K=8, L=9, M=10, N=11, O=12, P=13, Q=14, R=15, S=16, T=17, U=18, V=19, W=20, X=21, Y=22, Z=23, AA=24, AB=25, AC=26, AD=27, AE=28, AF=29, AG=30, AH=31, AI=32, AJ=33, AK=34, AL=35, AM=36, AN=37, AO=38, AP=39, AQ=40, AR=41, AS=42, AT=43, AU=44, AV=45, AW=46, AX=47, AY=48, AZ=49, BA=50
[41] A="% scale"
    D:BA  =MIN(C40/$B$37,1)   <- as written in D41
        values: D=0, E=0.025, F=0.05, G=0.075, H=0.1, I=0.125, J=0.15, K=0.175, L=0.2, M=0.225, N=0.25, O=0.275, P=0.3, Q=0.325, R=0.35, S=0.375, T=0.4, U=0.425, V=0.45, W=0.475, X=0.5, Y=0.525, Z=0.55, AA=0.575, AB=0.6, AC=0.625, AD=0.65, AE=0.675, AF=0.7, AG=0.725, AH=0.75, AI=0.775, AJ=0.8, AK=0.825, AL=0.85, AM=0.875, AN=0.9, AO=0.925, AP=0.95, AQ=0.975, AR=1, AS=1, AT=1, AU=1, AV=1, AW=1, AX=1, AY=1, AZ=1, BA=1
[42] A="Fixed costs"
    D:BA  entered values: D=100000, E=225000, F=225000, G=225000, H=225000, I=225000, J=225000, K=225000, L=225000, M=225000, N=225000, O=225000, P=225000, Q=225000, R=225000, S=225000, T=225000, U=225000, V=225000, W=225000, X=225000, Y=225000, Z=225000, AA=225000, AB=225000, AC=225000, AD=225000, AE=225000, AF=225000, AG=225000, AH=225000, AI=225000, AJ=225000, AK=225000, AL=225000, AM=225000, AN=225000, AO=225000, AP=225000, AQ=225000, AR=225000, AS=225000, AT=225000, AU=225000, AV=225000, AW=225000, AX=225000, AY=225000, AZ=225000, BA=225000  fmt [$$]#,##0
[43] A="Variable costs"
    D:BA  =$B$36*D41   <- as written in D43  fmt [$$]#,##0
        values: D=0, E=250000, F=500000, G=750000, H=1000000, I=1250000, J=1500000, K=1750000, L=2000000, M=2250000, N=2500000, O=2750000, P=3000000, Q=3250000, R=3500000, S=3750000, T=4000000, U=4250000, V=4500000, W=4750000, X=5000000, Y=5250000, Z=5500000, AA=5750000, AB=6000000, AC=6250000, AD=6500000, AE=6750000, AF=7000000, AG=7250000, AH=7500000, AI=7750000, AJ=8000000, AK=8250000, AL=8500000, AM=8750000, AN=9000000, AO=9250000, AP=9500000, AQ=9750000, AR=10000000, AS=10000000, AT=10000000, AU=10000000, AV=10000000, AW=10000000, AX=10000000, AY=10000000, AZ=10000000, BA=10000000
[44] A="Total costs"
    D:BA  =D43+D42   <- as written in D44  fmt [$$]#,##0
        values: D=100000, E=475000, F=725000, G=975000, H=1225000, I=1475000, J=1725000, K=1975000, L=2225000, M=2475000, N=2725000, O=2975000, P=3225000, Q=3475000, R=3725000, S=3975000, T=4225000, U=4475000, V=4725000, W=4975000, X=5225000, Y=5475000, Z=5725000, AA=5975000, AB=6225000, AC=6475000, AD=6725000, AE=6975000, AF=7225000, AG=7475000, AH=7725000, AI=7975000, AJ=8225000, AK=8475000, AL=8725000, AM=8975000, AN=9225000, AO=9475000, AP=9725000, AQ=9975000, AR=10225000, AS=10225000, AT=10225000, AU=10225000, AV=10225000, AW=10225000, AX=10225000, AY=10225000, AZ=10225000, BA=10225000
[45] A="People reached"
    D:BA  =D43/$B4   <- as written in D45  fmt #,##0
        values: D=0, E=21704.17675, F=43408.35351, G=65112.53026, H=86816.70702, I=108520.8838, J=130225.0605, K=151929.2373, L=173633.414, M=195337.5908, N=217041.7675, O=238745.9443, P=260450.1211, Q=282154.2978, R=303858.4746, S=325562.6513, T=347266.8281, U=368971.0048, V=390675.1816, W=412379.3583, X=434083.5351, Y=455787.7119, Z=477491.8886, AA=499196.0654, AB=520900.2421, AC=542604.4189, AD=564308.5956, AE=586012.7724, AF=607716.9491, AG=629421.1259, AH=651125.3026, AI=672829.4794, AJ=694533.6562, AK=716237.8329, AL=737942.0097, AM=759646.1864, AN=781350.3632, AO=803054.5399, AP=824758.7167, AQ=846462.8934, AR=868167.0702, AS=868167.0702, AT=868167.0702, AU=868167.0702, AV=868167.0702, AW=868167.0702, AX=868167.0702, AY=868167.0702, AZ=868167.0702, BA=868167.0702
[46] A="DALYs avereted in year 1"
    D:BA  =ABS(C45*$B20)   <- as written in D46  fmt 0
        values: D=0, E=0, F=396.4014317, G=792.8028634, H=1189.204295, I=1585.605727, J=1982.007158, K=2378.40859, L=2774.810022, M=3171.211454, N=3567.612885, O=3964.014317, P=4360.415749, Q=4756.81718, R=5153.218612, S=5549.620044, T=5946.021475, U=6342.422907, V=6738.824339, W=7135.22577, X=7531.627202, Y=7928.028634, Z=8324.430065, AA=8720.831497, AB=9117.232929, AC=9513.634361, AD=9910.035792, AE=10306.43722, AF=10702.83866, AG=11099.24009, AH=11495.64152, AI=11892.04295, AJ=12288.44438, AK=12684.84581, AL=13081.24725, AM=13477.64868, AN=13874.05011, AO=14270.45154, AP=14666.85297, AQ=15063.2544, AR=15459.65584, AS=15856.05727, AT=15856.05727, AU=15856.05727, AV=15856.05727, AW=15856.05727, AX=15856.05727, AY=15856.05727, AZ=15856.05727, BA=15856.05727
[47] A="DALYs averted in year 2"
    D:BA  =ABS(B45*$B21)   <- as written in D47
        values: D=0, E=0, F=0, G=178.3806443, H=356.7612885, I=535.1419328, J=713.522577, K=891.9032213, L=1070.283866, M=1248.66451, N=1427.045154, O=1605.425798, P=1783.806443, Q=1962.187087, R=2140.567731, S=2318.948375, T=2497.32902, U=2675.709664, V=2854.090308, W=3032.470952, X=3210.851597, Y=3389.232241, Z=3567.612885, AA=3745.993529, AB=3924.374174, AC=4102.754818, AD=4281.135462, AE=4459.516106, AF=4637.896751, AG=4816.277395, AH=4994.658039, AI=5173.038684, AJ=5351.419328, AK=5529.799972, AL=5708.180616, AM=5886.561261, AN=6064.941905, AO=6243.322549, AP=6421.703193, AQ=6600.083838, AR=6778.464482, AS=6956.845126, AT=7135.22577, AU=7135.22577, AV=7135.22577, AW=7135.22577, AX=7135.22577, AY=7135.22577, AZ=7135.22577, BA=7135.22577
[48] A="Total DALYs averted"
    D:BA  =D47+D46   <- as written in D48  fmt 0
        values: D=0, E=0, F=396.4014317, G=971.1835076, H=1545.965584, I=2120.74766, J=2695.529735, K=3270.311811, L=3845.093887, M=4419.875963, N=4994.658039, O=5569.440115, P=6144.222191, Q=6719.004267, R=7293.786343, S=7868.568419, T=8443.350495, U=9018.132571, V=9592.914647, W=10167.69672, X=10742.4788, Y=11317.26087, Z=11892.04295, AA=12466.82503, AB=13041.6071, AC=13616.38918, AD=14191.17125, AE=14765.95333, AF=15340.73541, AG=15915.51748, AH=16490.29956, AI=17065.08163, AJ=17639.86371, AK=18214.64579, AL=18789.42786, AM=19364.20994, AN=19938.99201, AO=20513.77409, AP=21088.55617, AQ=21663.33824, AR=22238.12032, AS=22812.90239, AT=22991.28304, AU=22991.28304, AV=22991.28304, AW=22991.28304, AX=22991.28304, AY=22991.28304, AZ=22991.28304, BA=22991.28304
[50] A="NPV costs"
    B  =NPV($B$38,D44:BA44)   <- as written in B50  fmt [$$]#,##0
        values: B=93239982.17
[51] A="NPV DALYs averted"
    B  =NPV($B$38,D48:BA48)   <- as written in B51  fmt #,##0
        values: B=189330.9473
[53] A="$/DALY"
    B  =B50/B51   <- as written in B53  fmt [$$]#,##0
        values: B=492.4709008
[55] A="As expected gone up a bit as assuming benefits delayed from costs and applying a discount rate but in the same ball park"
[59] A="EXTERNALITIES"
[61] A="Number of unwanted pregnancies in group without IPV" | C="WHO, 2012, global – "Pooled estimates showed increased odds of unintended pregnancy (adjusted OR 1.69; 95% CI, 1.53–1.86) ... after adjusting for confounding factors. Reducing IPV by 50% could potentially reduce unintended pregnancy by 2%–18%"
    B  entered values: B=0.125  fmt 0.00%
[62] A="Number of unwanted pregnancies in group with IPV" | C="WHO, 2012, global – "Pooled estimates showed increased odds of unintended pregnancy (adjusted OR 1.69; 95% CI, 1.53–1.86) ... after adjusting for confounding factors. Reducing IPV by 50% could potentially reduce unintended pregnancy by 2%–18%"
    B  entered values: B=0.226  fmt 0.00%
[63] A="If stopped, 1 case of IVP would prevent following % of unwanted pregnancies"
    B  =B62-B61   <- as written in B63  fmt 0.00%
        values: B=0.101
[64] A="Pregnancies stopped per program participant"
    B  =B63*B12   <- as written in B64  fmt 0.00%
        values: B=-0.002135423966
[66] A="NPV unwated pregnacies stopped"
    B  =NPV($B$38,D45:BA45)*B64   <- as written in B66  fmt #,##0
        values: B=-16412.00396
[67] A="$/unwanted pregnacies stopped"
    B  =B50/B66   <- as written in B67  fmt [$$]#,##0
        values: B=-5681.206415
[69] A="OTHER DATA NOT USED"
[70] A="Odds ratio abortion / etc. due to IPV, aOR" | C="WHO, 2012, global – "Pooled estimates showed increased odds of ... abortion (adjusted OR 2.68; 95% CI, 2.34–3.06), after adjusting for confounding factors. Reducing IPV by 50% could potentially reduce ... abortion by 4.5%–40%""
    B  entered values: B=2.68
[71] A="Odds ratio unwanted pregnancies due to IPV, aOR" | C="Silverman et al 2007, Bangladesh – Women experiencing violence from husbands were more likely to report both unwanted pregnancy (ORsadj 1.46–1.54) and a pregnancy loss in the form of miscarriage, induced abortion, [or stillbirth] (ORsadj 1.43–1.69)."
    B  =(1.46+1.54)/2   <- as written in B71
        values: B=1.5
[72] A="Odds ratio abortion / etc. due to IPV, aOR" | C="Silverman et al 2007, Bangladesh – Women experiencing violence from husbands were more likely to report both unwanted pregnancy (ORsadj 1.46–1.54) and a pregnancy loss in the form of miscarriage, induced abortion, [or stillbirth] (ORsadj 1.43–1.69)."
    B  =(1.43+1.69)/2   <- as written in B72
        values: B=1.56
[73] A="Odds ratio unplanned pregnancies due to IPV, aOR" | C="Martin et all, 1999, India – Unplanned pregnancies were significantly more common among wives of abusive men, especially sexually abusive men who used force (OR, 2.62; 95% CI, 1.91-3.60)."
    B  entered values: B=2.62
[74] A="% of survey whp had unplanned pregnancies"
    B  entered values: B=0.11  fmt 0%
[75] A="Odds ratio unwanted birth due to IPV, aRRR" | C="Ismayilova, 2010, E Europe – Women with a history of intimate partner violence demonstrated higher risks of their last pregnancy ending in abortion (aRRR=2.1, 95% CI=1.4, 3.2 in Azerbaijan and aRRR=1.6, 95% CI=1.1, 2.3 in Moldova) or in unwanted live birth (aRRR=4.8, 95% CI=1.8, 12.7 in Ukraine)"
    B  entered values: B=4.8
[76] A="Odds ratio abortion due to IPV, aRRR" | C="Ismayilova, 2010, E Europe – Women with a history of intimate partner violence demonstrated higher risks of their last pregnancy ending in abortion (aRRR=2.1, 95% CI=1.4, 3.2 in Azerbaijan and aRRR=1.6, 95% CI=1.1, 2.3 in Moldova) or in unwanted live birth (aRRR=4.8, 95% CI=1.8, 12.7 in Ukraine)"
    B  entered values: B=2.1
```
