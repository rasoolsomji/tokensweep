# Pesticide suicide (Nepal+India)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Pesticide Suicide Prevention Cost-effectiveness model"
[3] B="Unit" | C="Source" | D="Explanation" | E="Value"
    G  entered values: G=2017
    H:Q  =G3+1   <- as written in H3
        values: H=2018, I=2019, J=2020, K=2021, L=2022, M=2023, N=2024, O=2025, P=2026, Q=2027
[5] A="More subjective judgements"
[7] A="Scenario:" | C="(Change this in 'Scenarios' sheet)"
    B  =Scenarios!B1   <- as written in B7
        values: B=Baseline (staff inputs)
[9] A="ASSUMPTIONS"
[11] A="Staff inputs - evidence" | D="Mean" | E="Median" | G="Andrew" | H="Chelsea" | I="Chris" | J="Elie" | K="Isabel" | L="James" | M="Josh" | N="Natalie" | O="Sophie"
[12] A="Internal validity adjustment" | C="https://drive.google.com/file/d/0B551Ijx9v_RoNmNXb3FuTTZZOEk/view?usp=sharing"
    D  =average(G12:O12)   <- as written in D12  (pattern 1 of 4 in this row)  fmt 0.00%
        values: D=0.6711111111
    E  =median(G12:O12)   <- as written in E12  (pattern 2 of 4 in this row)  fmt 0.00%
        values: E=0.7
    G:L,N  entered values: G=0.7, H=0.7, I=0.7, J=0.5, K=0.7, L=0.68, N=0.7  fmt 0.00%
    M  =L12   <- as written in M12  (pattern 3 of 4 in this row)  fmt 0.00%
        values: M=0.68
    O  =L12   <- as written in O12  (pattern 4 of 4 in this row)  fmt 0.00%
        values: O=0.68
    F  EMPTY (no value, no formula)
[13] A="External validity adjustment (Nepal)"
    D  =average(G13:O13)   <- as written in D13  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.6866666667
    E  =median(G13:O13)   <- as written in E13  (pattern 2 of 3 in this row)  fmt 0.00%
        values: E=0.74
    G:L,N:O  entered values: G=0.7, H=0.8, I=0.45, J=0.75, K=0.8, L=0.74, N=0.7, O=0.5  fmt 0.00%
    M  =L13   <- as written in M13  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.74
    F  EMPTY (no value, no formula)
[14] A="External validity adjustment (India)"
    D  =average(G14:O14)   <- as written in D14  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=0.6477777778
    E  =median(G14:O14)   <- as written in E14  (pattern 2 of 3 in this row)  fmt 0.00%
        values: E=0.64
    G:L,N:O  entered values: G=0.7, H=0.8, I=0.45, J=0.75, K=0.8, L=0.64, N=0.6, O=0.45  fmt 0.00%
    M  =L14   <- as written in M14  (pattern 3 of 3 in this row)  fmt 0.00%
        values: M=0.64
    F  EMPTY (no value, no formula)
[15] A="% chance of success (at implementing bans) India"
    D  =average(G15:O15)   <- as written in D15  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.1
    E  =median(G15:O15)   <- as written in E15  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.1
    G:O  entered values: G=0.1, H=0.1, I=0.1, J=0.1, K=0.1, L=0.1, M=0.1, N=0.1, O=0.1  fmt 0.00%
    F  EMPTY (no value, no formula)
[16] A="% chance of success (at implementing bans) Nepal"
    D  =average(G16:O16)   <- as written in D16  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.57
    E  =median(G16:O16)   <- as written in E16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.6
    G:O  entered values: G=0.6, H=0.6, I=0.6, J=0.33, K=0.6, L=0.6, M=0.6, N=0.6, O=0.6  fmt 0.00%
    F  EMPTY (no value, no formula)
[17] A="Discount of government costs (0% = no government costs are counted; 100% = government costs are 'full' costs)" | C="Guess; other ways of treating government costs would be a) setting to 100%, b) calculating counterfactual use of funds and netting off benefits."
    D  =average(G17:O17)   <- as written in D17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: D=0.6111111111
    E  =median(G17:O17)   <- as written in E17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: E=0.5
    G:O  entered values: G=0.5, H=0.5, I=1, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=1  fmt 0.00%
    F  EMPTY (no value, no formula)
[19] A="Staff inputs - values" | D="Mean" | E="Median" | G="Andrew" | H="Chelsea" | I="Chris" | J="Elie" | K="Isabel" | L="James" | M="Josh" | N="Natalie" | O="Sophie"
[20] A="Staff value of suicide death prevented" | C="https://www.hsph.harvard.edu/means-matter/means-matter/"
    D  =average(G20:O20)   <- as written in D20  (pattern 1 of 2 in this row)  fmt 0.00
        values: D=44.08888889
    E  =median(G20:O20)   <- as written in E20  (pattern 2 of 2 in this row)  fmt 0.00
        values: E=32
    G:O  entered values: G=32, H=80, I=0, J=60, K=72, L=22.8, M=30, N=100, O=0  fmt 0.00
    F  EMPTY (no value, no formula)
[21] A="Value assigned to averting the death of an under-5 — AMF" [note]
    D  =average(G21:O21)   <- as written in D21  (pattern 1 of 3 in this row)
        values: D=#REF!
    E  =median(G21:O21)   <- as written in E21  (pattern 2 of 3 in this row)
        values: E=#REF!
    G  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1qw9pEpqw-nLf9mGZg1-5uWjfBSdY500fjpuvrzUxQ6Y/edit#gid=329077006","Value assignments!B16")   <- Google-only formula recovered from the export wrapper, as in G21; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=#REF!
    H:O  entered values: H=80, I=50, J=15, K=36, L=31, M=10, N=50, O=0.14  fmt 0.00
    F  EMPTY (no value, no formula)
[22] A="Value assigned to averting the death of an individual 5 or older — AMF"
    D  =average(G22:O22)   <- as written in D22  (pattern 1 of 3 in this row)
        values: D=#REF!
    E  =median(G22:O22)   <- as written in E22  (pattern 2 of 3 in this row)
        values: E=#REF!
    G  =IMPORTRANGE("https://docs.google.com/spreadsheets/d/1qw9pEpqw-nLf9mGZg1-5uWjfBSdY500fjpuvrzUxQ6Y/edit#gid=329077006","Value assignments!B17")   <- Google-only formula recovered from the export wrapper, as in G22; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=#REF!
    H:O  entered values: H=120, I=100, J=60, K=72, L=38, M=30, N=100, O=0.15  fmt 0.00
    F  EMPTY (no value, no formula)
[23] A="Value of a suicide death prevented relative to that of a young child" | C="Calc"
    D  =average(G23:O23)   <- as written in D23  (pattern 1 of 3 in this row)
        values: D=#REF!
    E  =median(G23:O23)   <- as written in E23  (pattern 2 of 3 in this row)
        values: E=#REF!
    G:O  =G20/G21   <- as written in G23  (pattern 3 of 3 in this row)  fmt 0.00
        values: G=#REF!, H=1, I=0, J=4, K=2, L=0.735483871, M=3, N=2, O=0
    F  EMPTY (no value, no formula)
[24] A="Value of a suicide death prevented relative to that of an adult"
    D  =average(G24:O24)   <- as written in D24  (pattern 1 of 3 in this row)
        values: D=#REF!
    E  =median(G24:O24)   <- as written in E24  (pattern 2 of 3 in this row)
        values: E=#REF!
    G:O  =G20/G22   <- as written in G24  (pattern 3 of 3 in this row)  fmt 0.0
        values: G=#REF!, H=0.6666666667, I=0, J=1, K=1, L=0.6, M=1, N=1, O=0
    F  EMPTY (no value, no formula)
[26] A="CPSP costs"
[27] A="Nepal" | B="USD" | C="https://drive.google.com/file/d/0B5P5oVcA7cCfd3lfVTBxaHVUNkE/view?usp=sharing" | D="From proposed budget May 2017; 2017 taken as year 1"
    G:H  entered values: G=74000, H=64000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[28] A="India" | B="USD" | C="https://drive.google.com/file/d/0B5P5oVcA7cCfd3lfVTBxaHVUNkE/view?usp=sharing" | D="From proposed budget May 2017; 2017 taken as year 1"
    G:H  entered values: G=140000, H=130000  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[29] A="Unallocated" | B="USD" | C="https://drive.google.com/file/d/0B5P5oVcA7cCfd3lfVTBxaHVUNkE/view?usp=sharing" | D="From proposed budget May 2017; 2017 taken as year 1"
    G:H  entered values: G=399055, H=407862  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
[30] A="Total" | B="USD" | C="Calc"
    G:H  =sum(G27:G29)   <- as written in G30  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=613055, H=601862
[32] A="Government costs"
[33] A="Costs per population per year (bottom up from Sri Lanka)" | B="USD per capita" | C="Manuweera email" | D="Per capita costs estimated from Sri Lankan pesticide bans. Additional costs estimated to account for missing information (See Govt. costs)"
    E  entered values: E=0.007
[34] A="Benchmark Tobacco regulation costs" | B="USD per capita" | C="Nigam 2015 - "The costs associated with implementing a ban are estimated to be similar to the cost of implementing an alcohol and tobacco ban in low and middle income countries. Since India is a middle income country, we assume that the cost of implementing a ban on pesticides is approximately $20,000 per year per one million population, , or $.02 per capita"" | D="Outside view benchmark against tobacco regulation used in DCP"
    E  entered values: E=0.02
[35] A="Cost used in model"
    D  =Scenarios!B7   <- as written in D35  (pattern 1 of 2 in this row)
        values: D=Baseline
    E  =index(Scenarios!$C$51:$C$54,match(Scenarios!B7,Scenarios!B51:B54))   <- as written in E35  (pattern 2 of 2 in this row)
        values: E=0.0135
[37] A="Other"
[38] A="Discount rate" | B="%" | C="Parameters"
    E  =Parameters!C6   <- as written in E38  fmt 0.00%
        values: E=0.025
[39] A="Discounting factor" | C="Calc"
    G  entered values: G=1  fmt 0.00
    H:Q  =$G$39*(1-$E$38)^(H3-$G$3)   <- as written in H39  fmt 0.00
        values: H=0.975, I=0.950625, J=0.926859375, K=0.9036878906, L=0.8810956934, M=0.859068301, N=0.8375915935, O=0.8166518037, P=0.7962355086, Q=0.7763296209
[41] A="CALCULATIONS"
[43] A="Nepal"
[45] A="Nepal population" | B="#" | C="World Bank"
    G:Q  ='Parameters from other countries'!P14   <- as written in G45  fmt #,##0
        values: G=29187000, H=29522000, I=29854000, J=30184000, K=30511000, L=30832000, M=31147000, N=31455000, O=31754000, P=32044000, Q=32325000
[47] A="Total government costs of implementing regulation" | B="USD" | C="Calc" | D="Implementation expected at end of year 2"
    G:Q  =index(Scenarios!C$28:C$29,match(Scenarios!$B$19,Scenarios!$B$28:$B$29,0))   <- as written in G47  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=0, H=0, I=0, J=407484, K=411898.5, L=416232, M=420484.5, N=424642.5, O=428679, P=432594, Q=436387.5
[48] A="Discount of government costs" | B="%" | C="input" | D="Guess; other ways of treating government costs would be a) setting to 100%, b) calculating counterfactual use of funds and netting off benefits. In original cea, I did not discount government costs (https://docs.google.com/spreadsheets/d/16I0Rr5UpM5Vd9nzm7Bxz8zPF7vmy_Q7Xq5RJsVFXIhI/edit?usp=sharing) but now think it is reasonable to do so (after discussing with Natalie for GPI)"
    E  =Scenarios!$B$9   <- as written in E48  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=0.5
    G:Q  =$E$48   <- as written in G48  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5
    F  EMPTY (no value, no formula)
[49] A="Discounted costs of implementing regulation" | C="Calc" | D="Discount applied to account for lower value of counterfactual government funds."
    G:Q  =G48*G47*G39   <- as written in G49  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=0, H=0, I=0, J=188840.1828, K=186113.8433, L=183370.1113, M=180612.4525, N=177838.4941, O=175040.7393, P=172223.3518, Q=169390.2712
[51] A="CPSP costs" | B="USD" | C="Budget: https://drive.google.com/file/d/0BzAIIXuyq_nxN2hwcTBFSlhUc1E/view?usp=sharing" | D="Unallocated costs split between Nepal and India in proportion to allocated costs"
    G:I  =index(Scenarios!C$30:C$31,match(Scenarios!$B$20,Scenarios!$B$30:$B$31,0))   <- as written in G51  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=211990.9813, H=193588.6021, I=193588.6021
[53] A="Suicides per 100,000" | B="#" | C="Global Health Observatory; http://ihmeuw.org/438o"
    E  entered values: E=6.5
[54] A="Proportion of suicides with pesticide" | B="%" | C=""Pesticide poisoning is estimated to be responsible for 50% of suicides in the country" - https://drive.google.com/file/d/0B5P5oVcA7cCfeFlkTEc5VlVmUUE/view?usp=sharing"
    E  entered values: E=0.5  fmt 0.00%
[55] A="Total pesticide suicides (do nothing)" | B="#" | C="Calc"
    G:Q  =($E$53/100000*$E$54*G45)*index(Scenarios!$C$48:$C$50,match(Scenarios!$B$8,Scenarios!$B$48:$B$50,0))*index(Scenarios!$C$48:$C$50,match(Scenarios!$B$8,Scenarios!$B$48:$B$50,0))   <- as written in G55  fmt #,##0
        values: G=948.5775, H=959.465, I=970.255, J=980.98, K=991.6075, L=1002.04, M=1012.2775, N=1022.2875, O=1032.005, P=1041.43, Q=1050.5625
[56] A="Reduction in pesticide suicide mortality following pesticide ban" | B="%" | C="Gunnell 2007b - "In the 10 years after 1995, Sri Lanka’s suicide rates declined by 50% (Figure 1)"" | D="Assume HHPs start to be regulated in year 3 and experience a similar decline in suicides as Sri Lanka. Note: Sri Lankan banned different pesticides in 1995 (year 0), 1996 and 1997"
    E  entered values: E=0.45  fmt 0.00%
    G:Q  =index(Scenarios!C$32:C$33,match(Scenarios!$B$19,Scenarios!$B$32:$B$33,0))   <- as written in G56  fmt 0.00%
        values: G=0, H=0, I=0, J=0.05, K=0.1, L=0.15, M=0.2, N=0.25, O=0.3, P=0.35, Q=0.4
    F  EMPTY (no value, no formula)
[58] A="Reduction after internal validity adjustment" | B="%" | C="Dawson et al. 2010" | D="Best guess. Study was observational and cannot establish causality. In favour of high proportion of causality: 1) The most lethal pesticides have case fatality of 20-40%, compared to c.10% on average in Dawson et al. (2010). Substitution of most lethal pesticides with less lethal pesticides would therefore have been more than sufficient to explain the decline. 2) 37% decline in pesticide suicides …"
    E  =Scenarios!$B$6   <- as written in E58  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=0.7
    H:Q  =$E$58*H56   <- as written in H58  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0, I=0, J=0.035, K=0.07, L=0.105, M=0.14, N=0.175, O=0.21, P=0.245, Q=0.28
    F:G  EMPTY (no value, no formula)
[59] A="Reduction after external validity adjustment" | B="%" | D="Best guess. Sri Lanka and Korea may have particular cultures of suicide which make this particular form of method restriction less likely to work elsewhere"
    E  =Scenarios!B17   <- as written in E59  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=0.74
    H:Q  =$E$59*H58   <- as written in H59  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0, I=0, J=0.0259, K=0.0518, L=0.0777, M=0.1036, N=0.1295, O=0.1554, P=0.1813, Q=0.2072
    F:G  EMPTY (no value, no formula)
[61] A="Suicides prevented (discounted) after IVA and EVA" | B="#"
    H:Q  =H59*H55*H39   <- as written in H61  fmt 0
        values: H=0, I=0, J=23.5490702, K=46.41817114, L=68.60079609, M=90.09216705, N=110.8855944, O=130.9693709, P=150.3382288, Q=168.9887535
[62] A="% chance of success (at implementing bans)" | B="%" | C="https://drive.google.com/file/d/0B5P5oVcA7cCfeFlkTEc5VlVmUUE/view?usp=sharing" | D="Eddleston has received a letter from Nepal, indicating strong interest in assistance"
    E  =Scenarios!B18   <- as written in E62  fmt 0.00%
        values: E=0.6
[64] A="Expected costs" | B="USD" | C="Calc" | D="This assumes "failure" means no government costs but still full CPSP costs"
    G:Q  =$E$62*(G51+G49)+(1-$E$62)*G51   <- as written in G64  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=211990.9813, H=193588.6021, I=193588.6021, J=113304.1097, K=111668.306, L=110022.0668, M=108367.4715, N=106703.0965, O=105024.4436, P=103334.0111, Q=101634.1627
[65] A="Expected suicides prevented" | B="#" | C="Calc" | D="Discounted by chance of success at implementing bans"
    H:Q  =H61*$E$62   <- as written in H65  fmt 0
        values: H=0, I=0, J=14.12944212, K=27.85090269, L=41.16047765, M=54.05530023, N=66.53135663, O=78.58162255, P=90.2029373, Q=101.3932521
[67] A="Cost per suicide averted" | B="USD"
    E  =sum(G64:Q64)/sum(G65:Q65)   <- as written in E67  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=3079.150792
[69] A="India"
[71] A="Population" | B="#" | C="World Bank"
    G:Q  =index(Scenarios!C$36:C$37,match(Scenarios!$B$15,Scenarios!$B$36:$B$37,0))   <- as written in G71  fmt #,##0
        values: G=1340000000, H=1360000000, I=1370000000, J=1390000000, K=1400000000, L=1420000000, M=1430000000, N=1450000000, O=1460000000, P=1480000000, Q=1490000000
[73] A="Total government costs of implementing regulation" | B="USD" | C="Calc" | D="This may be an overestimate - I would expect costs of pesticide regulation would not scale linearly with population size. Leaving it like this for simplicity"
    G:Q  =index(Scenarios!C$40:C$41,match(Scenarios!$B$13,Scenarios!$B$40:$B$41,0))   <- as written in G73  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=0, H=0, I=0, J=18765000, K=18900000, L=19170000, M=19305000, N=19575000, O=19710000, P=19980000, Q=20115000
[74] A="Discount of government costs" | B="%" | C="input" | D="Guess; other ways of treating government costs would be a) setting to 100%, b) calculating counterfactual use of funds and netting off benefits."
    E  =Scenarios!$B$9   <- as written in E74  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=0.5
    G:Q  =$E$74   <- as written in G74  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0.5, H=0.5, I=0.5, J=0.5, K=0.5, L=0.5, M=0.5, N=0.5, O=0.5, P=0.5, Q=0.5
    F  EMPTY (no value, no formula)
[75] A="Discounted costs of implementing regulation" | C="Calc" | D="Discount applied to account for lower value of counterfactual government funds."
    G:Q  =G74*G73*G39   <- as written in G75  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=0, H=0, I=0, J=8696258.086, K=8539850.566, L=8445302.221, M=8292156.776, N=8197927.721, O=8048103.525, P=7954392.731, Q=7807935.162
[77] A="CPSP costs" | B="USD" | C="Budget: https://drive.google.com/file/d/0BzAIIXuyq_nxN2hwcTBFSlhUc1E/view?usp=sharing" | D="Unallocated costs split between Nepal and India in proportion to allocated costs"
    G:I  =index(Scenarios!C$44:C$45,match(Scenarios!$B$14,Scenarios!$B$44:$B$45,0))   <- as written in G77  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=401064.0187, H=393226.8479, I=393226.8479
[79] A="Total pesticide suicides (do nothing)" | B="#" | C="Calculations here: https://drive.google.com/a/centreforeffectivealtruism.org/file/d/0B551Ijx9v_RoQWwyVm1DWDNZNms/view?usp=sharing; Patel 2012."Poisoning, mostly from pesticides (chiefly organophosphates) used in agriculture, was the leading method of suicide in both men and women, corresponding to about 92 000 deaths nationally at ages 15 years and older"" | D="Includes some adjustment for rural-urban migration and decline in pesticide suicides 2010-13 from Indian crime data;"
    G:Q  =index(Scenarios!C$38:C$39,match(Scenarios!$B$15,Scenarios!$B$38:$B$39,0))*index(Scenarios!$C$48:$C$50,match(Scenarios!$B$8,Scenarios!$B$48:$B$50,0))   <- as written in G79  fmt 0
        values: G=63600, H=64000, I=64300, J=64600, K=64900, L=65200, M=65400, N=65700, O=65900, P=66100, Q=66200
[80] A="Reduction in pesticide suicide mortality following pesticide ban" | B="%" | C="Gunnell 2007b - "In the 10 years after 1995, Sri Lanka’s suicide rates declined by 50% (Figure 1)"" | D="Assume HHPs start to be regulated at start of year 3 and experience a similar decline in suicides as Sri Lanka. Note: Sri Lankan banned different pesticides in 1995 (year 0), 1996 and 1997"
    E  entered values: E=0.45  fmt 0.00%
    G:Q  =index(Scenarios!C$42:C$43,match(Scenarios!$B$13,Scenarios!$B$42:$B$43,0))   <- as written in G80  fmt 0.00%
        values: G=0, H=0, I=0, J=0.05, K=0.1, L=0.15, M=0.2, N=0.25, O=0.3, P=0.35, Q=0.4
    F  EMPTY (no value, no formula)
[81] A="Reduction after internal validity adjustment" | C="Dawson et al. 2010" | D="Best guess. Study was observational and cannot establish causality. In favour of high proportion of causality: 1) The most lethal pesticides have case fatality of 20-40%, compared to c.10% on average in Dawson et al. (2010). Substitution of most lethal pesticides with less lethal pesticides would therefore have been more than sufficient to explain the decline. 2) 37% decline in pesticide suicides …"
    E  =Scenarios!$B$6   <- as written in E81  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=0.7
    G:Q  =$E$81*G80   <- as written in G81  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0, H=0, I=0, J=0.035, K=0.07, L=0.105, M=0.14, N=0.175, O=0.21, P=0.245, Q=0.28
    F  EMPTY (no value, no formula)
[82] A="Reduction after external validity adjustment" | D="Best guess. Sri Lanka and Korea may have particular cultures of suicide which make this particular form of method restriction less likely to work elsewhere"
    E  =Scenarios!B11   <- as written in E82  (pattern 1 of 2 in this row)  fmt 0.00%
        values: E=0.64
    G:Q  =$E$82*G81   <- as written in G82  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=0, H=0, I=0, J=0.0224, K=0.0448, L=0.0672, M=0.0896, N=0.112, O=0.1344, P=0.1568, Q=0.1792
    F  EMPTY (no value, no formula)
[84] A="Suicides prevented (discounted) after IVA and EVA"
    G:Q  =G82*G79*G39   <- as written in G84  fmt 0
        values: G=0, H=0, I=0, J=1341.20259, K=2627.490616, L=3860.467915, M=5034.002793, N=6163.333982, O=7233.052359, P=8252.567004, Q=9209.629345
[85] A="% chance of success (at implementing bans)" | B="%" | D="India is a producer of pesticides and Eddleston indicated he has less (but still some) contacts there; this model assumes India would be approached at a national level"
    E  =Scenarios!B12   <- as written in E85  fmt 0.00%
        values: E=0.1
[87] A="Expected costs" | B="USD" | D="This assumes "failure" means no government costs but still full CPSP costs"
    G:Q  =($E$85*(G75+G77)+(1-$E$85)*G77)*G39   <- as written in G87  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: G=401064.0187, H=383396.1767, I=373811.2723, J=806020.8334, K=771735.9545, L=744111.9416, M=712352.9033, N=686651.5344, O=657249.826, P=633356.9941, Q=606153.1344
[88] A="Expected suicides prevented"
    G:Q  =G84*$E$85*G39   <- as written in G88  fmt 0
        values: G=0, H=0, I=0, J=124.3106194, K=237.4431452, L=340.1441654, M=432.4552227, N=516.2356731, O=590.6885255, P=657.0986885, Q=714.9708058
[90] A="Cost per suicide averted"
    E  =sum(G87:Q87)/sum(G88:Q88)   <- as written in E90  fmt _("$"* #,##0_);_("$"* \(#,##0\);_("$"* "-"??_);_(@_)
        values: E=1875.243335
[92] A="Cost-effectiveness"
[93] A="Cost per suicide averted" | C="Calc" | D="Assuming benefits continue for 10 years"
    E  =sum(G87:Q87,G64:Q64)/sum(G88:Q88,G65:Q65)   <- as written in E93  fmt [$$]#,##0
        values: E=2014.83299
[94] A="Value of a suicide death prevented relative to that of a young child" | C="2016 CEA" | D="Using median staff estimate for adult from malaria for now"
    E  =E23   <- as written in E94
        values: E=#REF!
[95] A="Cost per equivalent U5 life saved" | C="Calc"
    E  =E93/E94   <- as written in E95  fmt [$$]#,##0
        values: E=#REF!
[96] A="GD: rough median cost per equivalent AMF death averted" | C="2016 CEA" | D="Median staff estimate"
    E  =importrange("https://docs.google.com/spreadsheets/d/1KiWfiAGX_QZhRbC9xkzf3I8IqsXC5kkr-nwY_feVlcM/edit#gid=115155829","Cash!B78")   <- Google-only formula recovered from the export wrapper, as in E96; the stored result is all the export keeps  fmt [$$]#,##0
        values: E=7701.507056
[98] A="CPSP is X times as effective as GiveDirectly"
    E  =E96/E95   <- as written in E98  fmt 0.0
        values: E=#REF!
[100] A="Sources"
[101] A="WHO suicide rates" | C="http://apps.who.int/gho/data/node.main.MHSUICIDE?lang=en"
[102] A="Gunnell 2007a (burden of disease)" | C="https://drive.google.com/file/d/0B551Ijx9v_RoNEFhNmRMbHJuWm8/view?usp=sharing"
[103] A="Gunnell 2007b (Sri Lanka)" | C="https://drive.google.com/file/d/0B551Ijx9v_RoNmNXb3FuTTZZOEk/view?usp=sharing"
[104] A="Nigam 2015" | C="http://dcp-3.org/resources/self-harm-india-cost-effectiveness-analysis-proposed-pesticide-ban"
[105] A="Dawson et al. 2010" | C="https://drive.google.com/file/d/0B551Ijx9v_RobmpQYWRhSEREZjA/view?usp=sharing"
[106] A="Florentine 2010" | C="https://drive.google.com/file/d/0B551Ijx9v_RoRmlIa2NrMnM1a3c/view?usp=sharing"
[107] A="Previous draft writeup" | C="https://docs.google.com/document/d/15aAmVTA4iJ4GjGizP2h3sgztf2YK3ayxc0gTvrR9ocY/edit?usp=sharing"
[108] A="Cha 2016" | C="https://drive.google.com/file/d/0B551Ijx9v_RoeF9DRW9sc3pteWM/view?usp=sharing"
```
