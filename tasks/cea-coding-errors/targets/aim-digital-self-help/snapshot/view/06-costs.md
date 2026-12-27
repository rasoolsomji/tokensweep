# Costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Costing"
[2] A="Estimate" | B="Description" | C="Type of Estimate" | D="Source" | E="Unit" | F="Average / Overall" | G="India" | H="Pakistan" | I="China" | J="Nigeria" | K="Bangladesh" | L="Indonesia" | M="Egypt" | N="Brazil" | O="Tajikistan" | P="Ethiopia" | Q="Malaysia"
[3] A="Total cost at scale - discounted" | C="Calculation" | E="2023 USD"
    F:Q  =F6+F39   <- as written in F3  fmt #,##0
        values: F=1348935.147, G=1304627.534, H=1021179.111, I=2500725.487, J=880404.0658, K=859310.4299, L=1194764.151, M=860250.1852, N=2671883.019, O=1335522.373, P=594100.3007, Q=1615519.959
[5] A="1. Fixed costs"
[6] A="Total fixed costs - at scale, discounted" | B="To add delay -> * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G6:Q6)   <- as written in F6  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=600678.7384
    G:Q  =G7*(1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!$F$7   <- as written in G6  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=583437.8535, H=475609.9573, I=1036019.622, J=426794.4366, K=412944.8971, L=544603.6312, M=420786.2583, N=1095135.793, O=595127.9003, P=315931.8658, Q=701073.9076
[7] A="Total fixed costs at scale" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G7:Q7)   <- as written in F7  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=736692.2392
    G:Q  =(G14+G24+$G$32)*(1+$F$35)+$F$11   <- as written in G7  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=715547.4487, H=583303.7563, I=1270608.674, J=523434.7898, K=506449.2573, L=667919.8761, M=516066.1616, N=1343110.698, O=729884.5081, P=387469.2723, Q=859820.1897
[8] A="Total fixed costs (Year 1)" | B="Held constant across CEAs" | C="Data input" | E="2023 USD" | G:Q="-"
    F  entered values: F=145000  fmt #,##0
[9] A="One-off costs" | B="Program development costs" | C="Data input" | E="2023 USD" | H:Q="-"
    F  =AVERAGE(G9:Q9)   <- as written in F9  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=6430.79037
    G  =G31   <- as written in G9  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=6430.79037
[10] A="Total initial fixed costs + One-off costs" | B="Year 1 - no delay" | C="Calculation" | E="2023 USD" | G:Q="-"
    F  =F8+F9   <- as written in F10  fmt #,##0
        values: F=151430.7904
[11] A="Annualized initial cost (Year 1 fixed costs + one off)" | C="Calculation" | E="2023 USD" | G:Q="-"
    F  =F10/'Tractability & Counterfactuals'!$F$7   <- as written in F11  fmt #,##0
        values: F=30286.15807
[13] A="1.1 Staffing"
[14] A="Total staffing costs" | C="Calculation"
    F  =AVERAGE(G14:Q14)   <- as written in F14  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=563451.6267
    G  =$F$15+G18+$G$21   <- as written in G14  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=546536.0065
    H:Q  =$F$15+H18+$F$21   <- as written in H14  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=440742.3796, I=990579.4166, J=392847.8072, K=379259.5517, L=508434.4264, M=386952.9786, N=1048580.308, O=558005.5101, P=284076.7577, Q=661952.7515
[15] A="Total costs for Co-founder salaries" | C="Calculation" | G:Q="-"
    F  =F16*$F$17   <- as written in F15  fmt #,##0
        values: F=100000
[16] A="Salary for Co-founders" | B="Co-founder salaries of $50000 each, used AIM's Big Costing Sheet" | C="Data input" | D="https://docs.google.com/spreadsheets/d/1GbrTSvMpkzBao1gj5SiwN2hN6_CjCmoBzVPeYrb_r60/edit?gid=23421584#gid=23421584" | E="2023 USD" | G:Q="-"
    F  entered values: F=50000  fmt #,##0
[17] A="Number of Co-founders" | B="AIM charities normally have 2 co-founders" | C="Subjective estimation" | E="#" | G:Q="-"
    F  entered values: F=2  fmt #,##0
[18] A="Total Costs for other Salaries" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G18:Q18)   <- as written in F18  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=447625.1754
    G:Q  =$F$20*G19   <- as written in G18  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=430709.5552, H=324915.9283, I=874752.9652, J=277021.3559, K=263433.1004, L=392607.9751, M=271126.5273, N=932753.8566, O=442179.0588, P=168250.3064, Q=546126.3002
[19] A="Salary for other staff" | B="From Kaya Guides public CEA: "Assuming an average staff salary of $30,000 per year. This may underestimate the average salary in the long-term, but we intend to continue hiring in India to keep costs low." Converted from 2025 dollars to 2023 to account for inflation" | C="Data input" | D="Kaya Public CEA" | E="2023 USD"
    F  =AVERAGE(G19:Q19)   <- as written in F19  (pattern 1 of 4 in this row)  fmt #,##0
        values: F=29841.67836
    G  =30000*'Assumptions & Guidance'!B80   <- as written in G19  (pattern 2 of 4 in this row)  fmt #,##0
        values: G=28713.97035
    H  =INDEX('Cost Conversions'!1:4, 4, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$19   <- as written in H19  (pattern 3 of 4 in this row)  fmt #,##0
        values: H=21661.06189
    I:Q  =INDEX('Cost Conversions'!1:4, 4, MATCH(I2, 'Cost Conversions'!1:1, 0))*$G$19   <- as written in I19  (pattern 4 of 4 in this row)  fmt #,##0
        values: I=58316.86435, J=18468.09039, K=17562.20669, L=26173.865, M=18075.10182, N=62183.59044, O=29478.60392, P=11216.68709, Q=36408.42001
[20] A="Number of other staff (HR support, back office etc.)" | B="Huw from Kaya Guides reported that working at scale might require around 10-20 full time staff to operate at scale, each earning about USD 30-50K" | C="Data input" | D="Expert conversation" | E="#" | G:Q="-"
    F  entered values: F=15  fmt #,##0
[21] A="Other staff costs (staff support)" | B="Kaya Guides also has budget lines for staff support costs like Notion, Claude, Offsites, Conferences etc." | C="Data input" | D="Kaya Public CEA" | E="2023 USD" | H:Q="-"
    F  =G21   <- as written in F21  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=15826.45132
    G  ='Assumptions & Guidance'!$B$80*(((10+20+20.83)*($F$17+$F$20))+24.95+194.44+250+44.44)*12   <- as written in G21  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=15826.45132
[23] A="1.2 Engineering Costs"
[24] A="Total engineering costs" | C="Calculation"
    F  =AVERAGE(G24:Q24)   <- as written in F24  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=24962.48583
    G  =G25+$G$28   <- as written in G24  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=24257.44729
    H:Q  =H25+$F$28   <- as written in H24  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=19847.99714, I=42765.05821, J=17851.76413, K=17285.40926, L=22669.38359, M=17606.06925, N=45182.5199, O=24735.49314, P=13318.21579, Q=29067.98645
[25] A="Total cost for software engineer per year" | C="Calculation"
    F  =AVERAGE(G25:Q25)   <- as written in F25  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=18656.89794
    G:Q  =G26*$F$27   <- as written in G25  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=17951.8594, H=13542.40925, I=36459.47032, J=11546.17624, K=10979.82137, L=16363.79571, M=11300.48136, N=38876.93201, O=18429.90526, P=7012.627903, Q=22762.39856
[26] A="Cost per Software Engineer" | B="Kaya Estimates for 2025-05 to 2025-09 135,000 INR per month, over 2 months. Converted in July 2025." | C="Data input" | D="Kaya Public CEA" | E="2023 USD"
    F  =AVERAGE(G26:Q26)   <- as written in F26  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=1554.741495
    G  =1562.99*'Assumptions & Guidance'!B80   <- as written in G26  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=1495.988284
    H:Q  =INDEX('Cost Conversions'!1:4, 4, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$26   <- as written in H26  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=1128.534104, I=3038.289194, J=962.1813535, K=914.9851145, L=1363.649642, M=941.7067798, N=3239.744334, O=1535.825438, P=584.3856585, Q=1896.866547
[27] A="Number of months Software Engineer needed" | B="Best guess. This could be lower - It seems like Kaya Guides only used a software engineer for 2 months" | C="Subjective estimation" | E="#"
    F  entered values: F=12  fmt #,##0
[28] A="Other engineering costs" | B="Kaya Guides has budget lines for Turn.io, AWS, Cloudflare Workers, GCP, and Phone bills each month" | C="Calculation" | D="Kaya Public CEA" | E="2023 USD"
    F  =G28   <- as written in F28  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=6305.587888
    G  =((499+35+5+10)*12)*'Assumptions & Guidance'!B80   <- as written in G28  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=6305.587888
[30] A="1.3 Program Development Costs"
[31] A="Program development costs" | B="One-off program development costs - Making videos, translation etc. Note that this could be lower given Kaya Guides have already done a lot of work to set this up." | C="Data input" | D="Kaya Public CEA" | E="2023 USD" | H:Q="-"
    F  =AVERAGE(G31:Q31)   <- as written in F31  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=6430.79037
    G  =6718.81*'Assumptions & Guidance'!B80   <- as written in G31  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=6430.79037
[32] A="Total recurring program costs" | C="Calculation" | E="2023 USD" | H:Q="-"
    F  =AVERAGE(G32:P32)   <- as written in F32  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=257.6217419
    G  =SUM(G33:G34)   <- as written in G32  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=257.6217419
[33] A="Website platform - wix" | B="Recurring costs" | C="Data input" | D="Kaya Public CEA" | E="2023 USD" | H:Q="-"
    F  =AVERAGE(G33:P33)   <- as written in F33  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=206.9702983
    G  =216.24*'Assumptions & Guidance'!B80   <- as written in G33  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=206.9702983
[34] A="Domain registration" | B="Recurring costs" | C="Data input" | D="Kaya Public CEA" | E="2023 USD" | H:Q="-"
    F  =AVERAGE(G34:P34)   <- as written in F34  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=50.65144369
    G  =(4.41*12)*'Assumptions & Guidance'!B80   <- as written in G34  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=50.65144369
[35] A="Overheads at scale" | B="Assume 20% of fixed costs (gives wiggle room)" | C="Subjective estimation" | E="%" | G:Q="-"
    F  entered values: F=0.2  fmt 0%
[38] A="2. Variable costs"
[39] A="Total variable cost - at scale discounted" | B="= variable cost * reach (from reach) * (1-discount rate)^delay in reaching scale (from tractability and counterfactuals)" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G39:Q39)   <- as written in F39  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=748256.4085
    G:Q  =(G41+G54+G60+G65)*(1-'Assumptions & Guidance'!$B$13)^'Tractability & Counterfactuals'!$F$7   <- as written in G39  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=721189.6807, H=545569.1534, I=1464705.865, J=453609.6292, K=446365.5327, L=650160.5201, M=439463.9268, N=1576747.227, O=740394.4732, P=278168.4349, Q=914446.0514
[40] A="2.1 Cost for Guides"
[41] A="Total costs for guides" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G41:Q41)   <- as written in F41  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=713088.0709
    G:Q  =$F$42*(G48+G49+G50)   <- as written in G41  (pattern 2 of 2 in this row)  fmt #,##0
        values: G=685728.1169, H=520142.5063, I=1392684.923, J=439450.2532, K=425807.359, L=629252.1243, M=432858.768, N=1481695.21, O=703988.5919, P=262879.035, Q=869481.8931
[42] A="Total number of guides needed" | B="Calculation: = Number of people reached / Number of participants a guide can provide treatment to simultaneously" | C="Calculation" | E="#" | G:Q="-"
    F  =F47/F45   <- as written in F42  fmt #,##0.00
        values: F=244.6390818
[43] A="Time required to see one client" | B="Huw from Kaya Guides reported in a call that it takes 15 minutes for a call, 6 minutes to prep, and 6 minutes to write up after." | C="Data input" | D="Interview with Huw from Kaya Guides" | E="Minutes" | G:Q="-"
    F  =15+6+6   <- as written in F43  fmt #,##0
        values: F=27
[44] A="Number of available call slots per month per guide" | B="Assuming coaches work 25 hours per week * 4.3 weeks per month Also assuming some wasted time on no shows etc. (Assumes 30% overhead)" | C="Subjective estimation" | E="#" | G:Q="-"
    F  =(60/F43 * 25)*4.3*(1-30%)   <- as written in F44  fmt #,##0.00
        values: F=167.2222222
[45] A="Number of calls a guide can complete in one year" | B="Number of calls a guide can complete in 1 month * 11 months (estimating 1 month of vacation/sick leave)" | C="Calculation" | E="#" | G:Q="-"
    F  =F44*11   <- as written in F45  fmt #,##0.00
        values: F=1839.444444
[46] A="Number of participants a guide can see a year"
    F  =F45/4.5   <- as written in F46  fmt #,##0.00
        values: F=408.7654321
[47] A="Number of calls completed by guides at scale" | B="See reach tab" | C="Data input" | D="Reach" | E="#" | G:Q="-"
    F  =Reach!F11   <- as written in F47  fmt #,##0.00
        values: F=450000
[48] A="Salary cost per guide" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =AVERAGE(G48:Q48)   <- as written in F48  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=2858.832787
    G  =239.5*12*'Assumptions & Guidance'!B80   <- as written in G48  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=2750.798359
    H:Q  =INDEX('Cost Conversions'!1:4, 4, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$48   <- as written in H48  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=2075.129729, I=5586.755605, J=1769.24306, K=1682.459401, L=2507.456267, M=1731.594754, N=5957.187964, O=2824.050255, P=1074.558623, Q=3487.926637
[49] A="Phone costs per guide" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =AVERAGE(G49:Q49)   <- as written in F49  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=14.00618689
    G  =13.64*'Assumptions & Guidance'!B80   <- as written in G49  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=13.05528518
    H:Q  =INDEX('Cost Conversions'!1:10, 10, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$49   <- as written in H49  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=12.75825869, I=26.51473432, J=6.769416614, K=14.52347248, L=16.17722431, M=9.445564787, N=24.86746585, O=13.40293858, P=0, Q=16.55369497
[50] A="Phone bill costs per guide" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =AVERAGE(G50:Q50)   <- as written in F50  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=42.01856067
    G  =3.41*12*'Assumptions & Guidance'!B80   <- as written in G50  (pattern 2 of 3 in this row)  fmt #,##0
        values: G=39.16585555
    H:Q  =INDEX('Cost Conversions'!1:10, 10, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$50   <- as written in H50  (pattern 3 of 3 in this row)  fmt #,##0
        values: H=38.27477608, I=79.54420297, J=20.30824984, K=43.57041745, L=48.53167292, M=28.33669436, N=74.60239754, O=40.20881575, P=0, Q=49.6610849
[51] A="Guides to Client Ratio (HLI estimate)" | B="Sense check Note: HLI believes a guide can see 100 clients simultaneously. This assumes 15 minute per call, 25 hours a week. A guide could multitask / juggle more with text. (HLI estimates 100 clients per guide)" | C="Data input" | D="Data from HLI's CEA of Kaya Guides" | E="#"
    F  =(25 * 60) / 15   <- as written in F51  fmt #,##0.00
        values: F=100
[53] A="2.2 Cost for Supervisors"
[54] A="Total costs for supervisers" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G54:Q54)   <- as written in F54  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=67529.1814
    G:Q  =$F$55*G57   <- as written in G54  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=67164.82239, H=47563.12174, I=136408.9253, J=33527.09832, K=36346.34421, L=45155.82326, M=22552.75782, N=169383.0433, O=68953.3761, P=30602.78016, Q=85162.90274
[55] A="Number of supervisors needed" | C="Calculation" | E="#"
    F  =F42/F56   <- as written in F55  fmt #,##0.00
        values: F=17.47422013
[56] A="Supervisor to Guide ratio" | B="Each supervisor can supervise 15 guides" | C="Data input" | D="Interview with Huw from Kaya Guides" | E="#"
    F  entered values: F=14  fmt #,##0.00
[57] A="Cost per supervisor" | B="30000 INR 2025 for supervisors, according to Huw from Kaya Guides, converted to USD 334.65 (Wise), converted from 2025 to 2023 dollars" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =AVERAGE(G57:Q57)   <- as written in F57  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=3864.503302
    G  =334.65*12*'Assumptions & Guidance'!B80   <- as written in G57  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=3843.652071
    H:Q  =INDEX('Cost Conversions'!1:10, 6, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$57   <- as written in H57  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=2721.902401, I=7806.295462, J=1918.660637, K=2079.998074, L=2584.139545, M=1290.630291, N=9693.310606, O=3946.005921, P=1751.310212, Q=4873.631103
[59] A="2.3 Costs for calls"
[60] A="Total call costs" | C="Calculation" | E="2023 USD"
    F  =AVERAGE(G60:Q60)   <- as written in F60  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=10367.23407
    G:Q  =$F$61*G62   <- as written in G60  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=9663.386502, H=9443.530579, I=19625.93097, J=5010.651871, K=10750.12349, L=11974.21342, M=6991.508954, N=18406.63995, O=9920.715936, P=0, Q=12252.87309
[61] A="Number of calls conducted" | B="See Reach tab" | C="Calculation" | E="#"
    F  =Reach!F5   <- as written in F61  fmt #,##0.00
        values: F=177005.2206
[62] A="Cost per call" | B="We apply an estimated 30% overhead cost on data from Kaya Guides' CEA." | C="Subjective estimation" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =AVERAGE(G62:Q62)   <- as written in F62  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=0.05857021638
    G  =(0.0014*(2+5))+(15*0.0024)*'Assumptions & Guidance'!B80*(1+30%)   <- as written in G62  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=0.05459379374
    H:Q  =INDEX('Cost Conversions'!1:10, 10, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$62   <- as written in H62  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=0.05335170652, I=0.1108776956, J=0.0283079327, K=0.06073336966, L=0.06764892797, M=0.03949888558, N=0.103989249, O=0.05604758947, P=0, Q=0.06922322997
[64] A="2.4 Recruitment costs"
[65] A="Total recruitment costs" | C="Calculation" | E="2023 USD"
    F  =average(G65:Q65)   <- as written in F65  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=126701.8805
    G:Q  =(G66*$F20)+(G67*$F42)+(G68*$F55)+(G69*Reach!$F$5)   <- as written in G65  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=121934.5123, H=91954.86574, I=247643.8587, J=78333.82411, K=74533.60166, L=110996.1692, M=76570.03622, N=264289.9696, O=125181.5458, P=47673.13852, Q=154609.1636
[66] A="Cost per Staff" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =average(G66:Q66)   <- as written in F66  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=99.4722612
    G  =100*'Assumptions & Guidance'!B80   <- as written in G66  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=95.71323449
    H:Q  =INDEX('Cost Conversions'!1:4, 4, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$66   <- as written in H66  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=72.20353962, I=194.3895478, J=61.56030132, K=58.54068897, L=87.24621668, M=60.2503394, N=207.2786348, O=98.26201306, P=37.38895697, Q=121.3614
[67] A="Cost per Guide" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =average(G67:Q67)   <- as written in F67  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=26.99677169
    G  =27.14*'Assumptions & Guidance'!B80   <- as written in G67  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=25.97657184
    H:Q  =INDEX('Cost Conversions'!1:4, 4, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$67   <- as written in H67  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=19.59604065, I=52.75732328, J=16.70746578, K=15.88794299, L=23.67862321, M=16.35194211, N=56.25542149, O=26.66831035, P=10.14736292, Q=32.93748397
[68] A="Cost per Supervisor" | C="Subjective estimation" | D="Pro-rated based on cost per guide * difference in salaries" | E="2023 USD"
    F  =average(G68:Q68)   <- as written in F68  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: F=36.4936046
    G:Q  =G67*(G57/G48)   <- as written in G68  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: G=36.29670049, H=25.70369909, I=73.71706988, J=18.11845848, K=19.64201382, L=24.40276522, M=12.18778918, N=91.53669097, O=37.26325702, P=16.53812079, Q=46.02308564
[69] A="Cost per participant" | C="Data input" | D="Data from Kaya Guides' CEA" | E="2023 USD"
    F  =average(G69:Q69)   <- as written in F69  (pattern 1 of 3 in this row)  fmt #,##0.00
        values: F=0.66646415
    G  =0.67*'Assumptions & Guidance'!B80   <- as written in G69  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=0.6412786711
    H:Q  =INDEX('Cost Conversions'!1:4, 4, MATCH(H$2, 'Cost Conversions'!1:1, 0))*$G$69   <- as written in H69  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: H=0.4837637155, I=1.30240997, J=0.4124540188, K=0.3922226161, L=0.5845496518, M=0.403677274, N=1.388766853, O=0.6583554875, P=0.2505060117, Q=0.8131213803
```
