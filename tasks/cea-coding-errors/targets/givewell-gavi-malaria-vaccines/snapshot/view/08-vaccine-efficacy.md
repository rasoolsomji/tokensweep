# Vaccine efficacy

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2]
    I:AK  =Inputs!I2   <- as written in I2
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[3]
    I:AK  =Inputs!I3   <- as written in I3
        values: I=Angola, J=Benin, K=Burkina Faso, L=Burundi, M=Cameroon, N=Central African Republic, O=Chad, P=Cote d'Ivoire, Q=Democratic Republic of the Congo, R=Ethiopia, S=Gambia, T=Ghana, U=Guinea, V=Guinea-Bissau, W=Kenya, X=Liberia, Y=Malawi, Z=Mali, AA=Mozambique, AB=Niger, AC=Nigeria, AD=Other eligible countries, AE=Senegal, AF=Sierra Leone, AG=South Sudan, AH=Sudan, AI=Togo, AJ=Uganda, AK=Zambia
[4] A="Supplemental calculations for the effect size of vaccination efforts" | H="Overall"
[5] E="Final cost-effectiveness estimate (pulled from "CEA" sheet for visibility)" | F="xbenchmark" | G="main"
    I:AK  =CEA!I5   <- as written in I5  fmt #,##0.0
        values: I=7.422440055, J=13.27960498, K=10.49055834, L=9.746202544, M=10.40782025, N=14.07824509, O=7.942254878, P=34.65630816, Q=12.95706922, R=3.94928351, S=4.308983091, T=11.26012524, U=11.46072398, V=3.785096511, W=13.32271691, X=11.01223294, Y=5.738737586, Z=8.165106517, AA=6.4861115, AB=12.839485, AC=57.8222616, AD=5.085784443, AE=4.539689285, AF=16.6738709, AG=8.551130655, AH=4.840696663, AI=8.116310493, AJ=6.897377444, AK=5.871214714
[6] A="Expected number of doses received"
[8] C="Malaria vaccine dropout rates, adjusted for dropout rates over time"
[9] E="Among vaccinated population, percentage who would receive one dose" | F="%" | G="input"
    I:AK  entered values: I=1, J=1, K=1, L=1, M=1, N=1, O=1, P=1, Q=1, R=1, S=1, T=1, U=1, V=1, W=1, X=1, Y=1, Z=1, AA=1, AB=1, AC=1, AD=1, AE=1, AF=1, AG=1, AH=1, AI=1, AJ=1, AK=1  fmt 0%
[10] E="Among children vaccinated, percentage who would receive two doses (relative to those who receive one)" [note] | F="%" | G="supp"
    I:AK  ='Children vaccinated'!I52   <- as written in I10  fmt 0%
        values: I=0.6863622548, J=0.7265791429, K=0.776185928, L=0.7993428773, M=0.7582267893, N=0.7403371227, O=0.694606707, P=0.7171232877, Q=0.7154164259, R=0.7211713184, S=0.778646274, T=0.7925141388, U=0.6963977676, V=0.7611500525, W=0.7798580302, X=0.7200964806, Y=0.7666907888, Z=0.7610323998, AA=0.6986744599, AB=0.754723384, AC=0.7468260883, AD=0.7444721821, AE=0.7783215172, AF=0.7727689741, AG=0.6208333333, AH=0.7243559097, AI=0.7754949725, AJ=0.7656808444, AK=0.7792247744
[11] E="Among children vaccinated, percentage who would receive three doses (relative to those who receive two)" | F="%" | G="supp"
    I:AK  ='Children vaccinated'!I55   <- as written in I11  fmt 0%
        values: I=0.6555094882, J=0.7191599618, K=0.7754552912, L=0.7993423371, M=0.7559253656, N=0.7355289633, O=0.678615289, P=0.7075453677, Q=0.7045451188, R=0.6731102491, S=0.7779800474, T=0.7924434295, U=0.680984992, V=0.7590756093, W=0.7793378086, X=0.7112302071, Y=0.7436692646, Z=0.7590371183, AA=0.6839796833, AB=0.7175417185, AC=0.7141546928, AD=0.7403305383, AE=0.7698678306, AF=0.7718094005, AG=0.5637583893, AH=0.7164564388, AI=0.7747206331, AJ=0.7641425998, AK=0.7576154757
[12] E="Among children vaccinated, percentage who would receive four doses (relative to those who receive three)" | F="%" | G="supp" | H="-"
    I:AK  ='Children vaccinated'!I56   <- as written in I12  fmt 0%
        values: I=0.3933056929, J=0.4314959771, K=0.4652731747, L=0.4796054022, M=0.4535552194, N=0.441317378, O=0.4071691734, P=0.4245272206, Q=0.4227270713, R=0.4038661494, S=0.4667880284, T=0.4754660577, U=0.4085909952, V=0.4554453656, W=0.4676026852, X=0.4267381242, Y=0.4462015587, Z=0.455422271, AA=0.41038781, AB=0.4305250311, AC=0.4284928157, AD=0.444198323, AE=0.4619206984, AF=0.4630856403, AG=0.3382550336, AH=0.4298738633, AI=0.4648323798, AJ=0.4584855599, AK=0.4545692854
[14] C="Share of children who receive 1 to 4 doses"
[15] E="Share of vaccinated children who will receive all 4 doses of the vaccine" | F="%" | G="calc" | H="-"
    I:AK  =I9*I10*I11*I12   <- as written in I15  fmt 0%
        values: I=0.1769549058, J=0.2254681382, K=0.2800467537, L=0.306443202, M=0.259961008, N=0.2403146986, O=0.191927631, P=0.2154039487, Q=0.2130726849, R=0.1960478587, S=0.2827667745, T=0.2986034403, U=0.1937687342, V=0.2631428692, W=0.2841962158, X=0.2185557948, Y=0.2544082329, Z=0.2630755126, AA=0.196115772, AB=0.2331488992, AC=0.2285363671, AD=0.244822345, AE=0.2767850526, AF=0.2761983345, AG=0.1183892617, AH=0.2230914048, AI=0.2792675547, AJ=0.2682550187, AK=0.2683562269
[16] E="Share of vaccinated children who will receive only 3 doses of the vaccine" | F="%" | G="calc" | H="-"
    I:AK  =I9*I10*I11-I15   <- as written in I16  fmt 0%
        values: I=0.2729620646, J=0.2970584905, K=0.3218507312, L=0.3325054016, M=0.3132018549, N=0.3042246977, O=0.2794431002, P=0.2919933116, Q=0.2909704658, R=0.289379947, S=0.3230044906, T=0.3294191818, U=0.2804676941, V=0.3146275707, W=0.3235766324, X=0.2935985743, Y=0.3157561422, Z=0.314576327, AA=0.2817633638, AB=0.3083966147, AC=0.3048129885, AD=0.3063331464, AE=0.3224196454, AF=0.3202320241, AG=0.2316107383, AH=0.2958780507, AI=0.3215244013, AJ=0.3168343324, AK=0.3219965213
[17] E="Share of vaccinated children who will receive only 2 doses of the vaccine" | F="%" | G="calc" | H="-"
    I:AK  =I9*I10-(I16+I15)   <- as written in I17  fmt 0%
        values: I=0.2364452844, J=0.2040525142, K=0.1742884432, L=0.1603942736, M=0.1850639264, N=0.1957977264, O=0.2232359758, P=0.2097260274, Q=0.2113732751, R=0.2357435126, S=0.1728750088, T=0.1644915167, U=0.2221613394, V=0.1833796126, W=0.1720851819, X=0.2079421116, Y=0.1965264137, Z=0.1833805601, AA=0.2207953241, AB=0.2131778701, AC=0.2134767327, AD=0.1933166907, AE=0.1791168192, AF=0.1763386155, AG=0.2708333333, AH=0.2053864542, AI=0.1747030165, AJ=0.1805914934, AK=0.1888720263
[18] E="Share of vaccinated children who will receive only 1 dose of the vaccine" | F="%" | G="calc" | H="-"
    I:AK  =I9-SUM(I15:I17)   <- as written in I18  fmt 0%
        values: I=0.3136377452, J=0.2734208571, K=0.223814072, L=0.2006571227, M=0.2417732107, N=0.2596628773, O=0.305393293, P=0.2828767123, Q=0.2845835741, R=0.2788286816, S=0.221353726, T=0.2074858612, U=0.3036022324, V=0.2388499475, W=0.2201419698, X=0.2799035194, Y=0.2333092112, Z=0.2389676002, AA=0.3013255401, AB=0.245276616, AC=0.2531739117, AD=0.2555278179, AE=0.2216784828, AF=0.2272310259, AG=0.3791666667, AH=0.2756440903, AI=0.2245050275, AJ=0.2343191556, AK=0.2207752256
[20] A="Malaria vaccine efficacy"
[22] C="Data from clinical trials"
[23] E="Efficacy of RTS,S vaccine against multiple episodes of clinical malaria, 0-12 months after primary series" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H117   <- as written in H23  fmt 0%
        values: H=0.551
[24]
    E:H  =Inputs!E118   <- as written in E24
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.68
[25]
    E:H  =Inputs!E119   <- as written in E25
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.62
[26]
    E:H  =Inputs!E120   <- as written in E26
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.75
[27]
    E:H  =Inputs!E121   <- as written in E27
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.28
[28]
    E:H  =Inputs!E122   <- as written in E28
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.45
[29]
    E:H  =Inputs!E123   <- as written in E29
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.05
[30]
    E:H  =Inputs!E124   <- as written in E30
        values: E=Efficacy of RTS,S vaccine against multip…, F=%, G=input, H=0.25
[31]
    E:AK  =Inputs!E131   <- as written in E31
        values: E=Efficacy of R21 vaccine against multiple…, F=%, G=input, H=0.79, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=-, T=-, U=-, V=-, W=-, X=-, Y=-, Z=-, AA=-, AB=-, AC=-, AD=-, AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=-
[32]
    E:H  =Inputs!E132   <- as written in E32
        values: E=Efficacy of R21 vaccine against multiple…, F=%, G=input, H=0.68
[33] F="%" | G="input" | I:AK="-"
    E,H  =Inputs!E126   <- as written in E33
        values: E=Efficacy of RTS,S malaria vaccine, 19-30…, H=0.161
[34] F="%" | G="input" | I:AK="-"
    E,H  =Inputs!E127   <- as written in E34
        values: E=Efficacy of RTS,S malaria vaccine, 31-46…, H=0.029
[35] F="%" | G="input" | I:AK="-"
    E,H  =Inputs!E128   <- as written in E35
        values: E=Efficacy of RTS,S malaria vaccine, 19-30…, H=0.374
[36] F="%" | G="input" | I:AK="-"
    E,H  =Inputs!E129   <- as written in E36
        values: E=Efficacy of RTS,S malaria vaccine, 31-46…, H=0.123
[37] F="%" | G="input" | I:AK="-"
    E,H  =Inputs!E134   <- as written in E37
        values: E=Partial efficacy from receiving 2 doses …, H=0.4
[38]
    E:H  =Inputs!E135   <- as written in E38
        values: E=Weight on the 6–18 month window for mont…, F=%, G=input, H=0.8
[39]
    E:H  =Inputs!E136   <- as written in E39
        values: E=Weight on the 18+ month window for month…, F=%, G=input, H=0.5
[40]
    E:H  =Inputs!E137   <- as written in E40
        values: E=Weight on the 18+ month window for month…, F=%, G=input, H=1
[41]
    E:H  =Inputs!E138   <- as written in E41
        values: E=Share of the year-2 dose-4 increment lef…, F=%, G=input, H=0.5
[43] C="Malaria transmission intensity"
[44] E="Malaria transmission intensity"
    F:AK  =Inputs!F114   <- as written in F44
        values: F=char, G=input, H=-, I=Medium, J=Medium, K=Medium, L=Medium, M=Medium, N=Medium, O=Medium, P=Medium, Q=Medium, R=Medium, S=Medium, T=Medium, U=Medium, V=Medium, W=Medium, X=Medium, Y=Medium, Z=Medium, AA=Medium, AB=Medium, AC=Medium, AD=Medium, AE=Medium, AF=Medium, AG=Medium, AH=Medium, AI=Medium, AJ=Medium, AK=Medium
[46] C="Malaria vaccine efficacy (4 doses)"
[47] E="Estimated vaccine efficacy, months 0-6 after primary series" | F="%" | G="calc" | H="-"
    I:AK  =I55   <- as written in I47  fmt 0%
        values: I=0.71, J=0.71, K=0.71, L=0.71, M=0.71, N=0.71, O=0.71, P=0.71, Q=0.71, R=0.71, S=0.71, T=0.71, U=0.71, V=0.71, W=0.71, X=0.71, Y=0.71, Z=0.71, AA=0.71, AB=0.71, AC=0.71, AD=0.71, AE=0.71, AF=0.71, AG=0.71, AH=0.71, AI=0.71, AJ=0.71, AK=0.71
[48] E="Estimated vaccine efficacy, months 7-12 after primary series"
    I:AK  =I56   <- as written in I48  fmt 0%
        values: I=0.4406580645, J=0.4406580645, K=0.4406580645, L=0.4406580645, M=0.4406580645, N=0.4406580645, O=0.4406580645, P=0.4406580645, Q=0.4406580645, R=0.4406580645, S=0.4406580645, T=0.4406580645, U=0.4406580645, V=0.4406580645, W=0.4406580645, X=0.4406580645, Y=0.4406580645, Z=0.4406580645, AA=0.4406580645, AB=0.4406580645, AC=0.4406580645, AD=0.4406580645, AE=0.4406580645, AF=0.4406580645, AG=0.4406580645, AH=0.4406580645, AI=0.4406580645, AJ=0.4406580645, AK=0.4406580645
[49] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =1-(1-I57)*((1-$H$35)/(1-$H$33))   <- as written in I49  fmt 0%
        values: I=0.4442685637, J=0.4442685637, K=0.4442685637, L=0.4442685637, M=0.4442685637, N=0.4442685637, O=0.4442685637, P=0.4442685637, Q=0.4442685637, R=0.4442685637, S=0.4442685637, T=0.4442685637, U=0.4442685637, V=0.4442685637, W=0.4442685637, X=0.4442685637, Y=0.4442685637, Z=0.4442685637, AA=0.4442685637, AB=0.4442685637, AC=0.4442685637, AD=0.4442685637, AE=0.4442685637, AF=0.4442685637, AG=0.4442685637, AH=0.4442685637, AI=0.4442685637, AJ=0.4442685637, AK=0.4442685637
[50] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =1-(1-I58)*(1-$H$36)/(1-$H$34)   <- as written in I50  fmt 0%
        values: I=0.2205746859, J=0.2205746859, K=0.2205746859, L=0.2205746859, M=0.2205746859, N=0.2205746859, O=0.2205746859, P=0.2205746859, Q=0.2205746859, R=0.2205746859, S=0.2205746859, T=0.2205746859, U=0.2205746859, V=0.2205746859, W=0.2205746859, X=0.2205746859, Y=0.2205746859, Z=0.2205746859, AA=0.2205746859, AB=0.2205746859, AC=0.2205746859, AD=0.2205746859, AE=0.2205746859, AF=0.2205746859, AG=0.2205746859, AH=0.2205746859, AI=0.2205746859, AJ=0.2205746859, AK=0.2205746859
[51] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =1-(1-I59)*(1-$H$41*(1-(1-$H$36)/(1-$H$34)))   <- as written in I51  fmt 0%
        values: I=0.1184299293, J=0.1184299293, K=0.1184299293, L=0.1184299293, M=0.1184299293, N=0.1184299293, O=0.1184299293, P=0.1184299293, Q=0.1184299293, R=0.1184299293, S=0.1184299293, T=0.1184299293, U=0.1184299293, V=0.1184299293, W=0.1184299293, X=0.1184299293, Y=0.1184299293, Z=0.1184299293, AA=0.1184299293, AB=0.1184299293, AC=0.1184299293, AD=0.1184299293, AE=0.1184299293, AF=0.1184299293, AG=0.1184299293, AH=0.1184299293, AI=0.1184299293, AJ=0.1184299293, AK=0.1184299293
[52] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[54] C="Malaria vaccine efficacy (3 doses)"
[55] E="Estimated vaccine efficacy, months 0-6 after primary series" | F="%" | G="calc" | H="-"
    I:AK  =AVERAGE(AVERAGE($H25,$H26), AVERAGE($H31,$H32))   <- as written in I55  fmt 0%
        values: I=0.71, J=0.71, K=0.71, L=0.71, M=0.71, N=0.71, O=0.71, P=0.71, Q=0.71, R=0.71, S=0.71, T=0.71, U=0.71, V=0.71, W=0.71, X=0.71, Y=0.71, Z=0.71, AA=0.71, AB=0.71, AC=0.71, AD=0.71, AE=0.71, AF=0.71, AG=0.71, AH=0.71, AI=0.71, AJ=0.71, AK=0.71
[56] E="Estimated vaccine efficacy, months 7-12 after primary series"
    I:AK  =I55*((1-$H38)+$H38*IFS(I$44="High",$H$27/$H$25,I$44="Medium",AVERAGE($H$27/$H$25,$H$28/$H$26),I$44="Low",$H$28/$H$26))   <- as written in I56  fmt 0%
        values: I=0.4406580645, J=0.4406580645, K=0.4406580645, L=0.4406580645, M=0.4406580645, N=0.4406580645, O=0.4406580645, P=0.4406580645, Q=0.4406580645, R=0.4406580645, S=0.4406580645, T=0.4406580645, U=0.4406580645, V=0.4406580645, W=0.4406580645, X=0.4406580645, Y=0.4406580645, Z=0.4406580645, AA=0.4406580645, AB=0.4406580645, AC=0.4406580645, AD=0.4406580645, AE=0.4406580645, AF=0.4406580645, AG=0.4406580645, AH=0.4406580645, AI=0.4406580645, AJ=0.4406580645, AK=0.4406580645
[57] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I55*IFS(I$44="High",$H$27/$H$25,I$44="Medium",AVERAGE($H$27/$H$25,$H$28/$H$26),I$44="Low",$H$28/$H$26)*((1-$H$39)+$H$39*IFS(I$44="High",$H$29/$H$27,I$44="Medium",AVERAGE($H$29/$H$27,$H$30/$H$28),I$44="Low",$H$30/$H$28))   <- as written in I57  fmt 0%
        values: I=0.2551778354, J=0.2551778354, K=0.2551778354, L=0.2551778354, M=0.2551778354, N=0.2551778354, O=0.2551778354, P=0.2551778354, Q=0.2551778354, R=0.2551778354, S=0.2551778354, T=0.2551778354, U=0.2551778354, V=0.2551778354, W=0.2551778354, X=0.2551778354, Y=0.2551778354, Z=0.2551778354, AA=0.2551778354, AB=0.2551778354, AC=0.2551778354, AD=0.2551778354, AE=0.2551778354, AF=0.2551778354, AG=0.2551778354, AH=0.2551778354, AI=0.2551778354, AJ=0.2551778354, AK=0.2551778354
[58] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I55*IFS(I$44="High",$H$27/$H$25,I$44="Medium",AVERAGE($H$27/$H$25,$H$28/$H$26),I$44="Low",$H$28/$H$26)*((1-$H$40)+$H$40*IFS(I$44="High",$H$29/$H$27,I$44="Medium",AVERAGE($H$29/$H$27,$H$30/$H$28),I$44="Low",$H$30/$H$28))   <- as written in I58  fmt 0%
        values: I=0.1370330901, J=0.1370330901, K=0.1370330901, L=0.1370330901, M=0.1370330901, N=0.1370330901, O=0.1370330901, P=0.1370330901, Q=0.1370330901, R=0.1370330901, S=0.1370330901, T=0.1370330901, U=0.1370330901, V=0.1370330901, W=0.1370330901, X=0.1370330901, Y=0.1370330901, Z=0.1370330901, AA=0.1370330901, AB=0.1370330901, AC=0.1370330901, AD=0.1370330901, AE=0.1370330901, AF=0.1370330901, AG=0.1370330901, AH=0.1370330901, AI=0.1370330901, AJ=0.1370330901, AK=0.1370330901
[59] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I58 * I$58/I$57   <- as written in I59  fmt 0%
        values: I=0.0735881616, J=0.0735881616, K=0.0735881616, L=0.0735881616, M=0.0735881616, N=0.0735881616, O=0.0735881616, P=0.0735881616, Q=0.0735881616, R=0.0735881616, S=0.0735881616, T=0.0735881616, U=0.0735881616, V=0.0735881616, W=0.0735881616, X=0.0735881616, Y=0.0735881616, Z=0.0735881616, AA=0.0735881616, AB=0.0735881616, AC=0.0735881616, AD=0.0735881616, AE=0.0735881616, AF=0.0735881616, AG=0.0735881616, AH=0.0735881616, AI=0.0735881616, AJ=0.0735881616, AK=0.0735881616
[60] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[62] C="Malaria vaccine efficacy (2 doses)"
[63] E="Estimated vaccine efficacy, months 0-6 after primary series" | F="%" | G="calc" | H="-"
    I:AK  =$H37*I55   <- as written in I63  fmt 0%
        values: I=0.284, J=0.284, K=0.284, L=0.284, M=0.284, N=0.284, O=0.284, P=0.284, Q=0.284, R=0.284, S=0.284, T=0.284, U=0.284, V=0.284, W=0.284, X=0.284, Y=0.284, Z=0.284, AA=0.284, AB=0.284, AC=0.284, AD=0.284, AE=0.284, AF=0.284, AG=0.284, AH=0.284, AI=0.284, AJ=0.284, AK=0.284
[64] E="Estimated vaccine efficacy, months 7-12 after primary series"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[65] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[66] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[67] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[68] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[70] C="Share of malaria deaths by age group"
[71] E="Share of u5 malaria mortality for children under 6 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I65   <- as written in I71  fmt 0%
        values: I=0.1337315349, J=0.1192929438, K=0.134234158, L=0.1589401522, M=0.1230489053, N=0.1415370517, O=0.1029332515, P=0.1535521638, Q=0.1379330429, R=0.1828990842, S=0.1462921014, T=0.1689268783, U=0.1414431052, V=0.1227682521, W=0.1840925855, X=0.1546626603, Y=0.1654199852, Z=0.1244476739, AA=0.1580153739, AB=0.1005652562, AC=0.1134190628, AD=0.1522610944, AE=0.1912167435, AF=0.1248680613, AG=0.1781039237, AH=0.09404218728, AI=0.1211518207, AJ=0.1543708366, AK=0.1472374232
[72] E="Share of u5 malaria mortality for children aged 6-12 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I66*50%   <- as written in I72  fmt 0%
        values: I=0.1543648718, J=0.1495806777, K=0.1486220218, L=0.152070796, M=0.1505702773, N=0.1476308327, O=0.148190975, P=0.1539485225, Q=0.1610502874, R=0.1486032664, S=0.1486149041, T=0.1417638171, U=0.1544306583, V=0.1322898557, W=0.1734990494, X=0.1660802868, Y=0.1560860757, Z=0.1411361701, AA=0.164857244, AB=0.147890659, AC=0.1459090656, AD=0.157561386, AE=0.1431064355, AF=0.1614268599, AG=0.1544922984, AH=0.1491154676, AI=0.1424751283, AJ=0.1654713353, AK=0.1609603624
[73] E="Share of u5 malaria mortality for children aged 12-18 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I66*50%   <- as written in I73  fmt 0%
        values: I=0.1543648718, J=0.1495806777, K=0.1486220218, L=0.152070796, M=0.1505702773, N=0.1476308327, O=0.148190975, P=0.1539485225, Q=0.1610502874, R=0.1486032664, S=0.1486149041, T=0.1417638171, U=0.1544306583, V=0.1322898557, W=0.1734990494, X=0.1660802868, Y=0.1560860757, Z=0.1411361701, AA=0.164857244, AB=0.147890659, AC=0.1459090656, AD=0.157561386, AE=0.1431064355, AF=0.1614268599, AG=0.1544922984, AH=0.1491154676, AI=0.1424751283, AJ=0.1654713353, AK=0.1609603624
[74] E="Share of u5 malaria mortality for children aged 19-30 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I67   <- as written in I74  fmt 0%
        values: I=0.2125037794, J=0.2137030751, K=0.2231049558, L=0.2099998161, M=0.2203647281, N=0.1990621538, O=0.2218156127, P=0.2118057035, Q=0.204364244, R=0.2021573731, S=0.20993696, T=0.2065493672, U=0.2134111389, V=0.220146428, W=0.1914234982, X=0.2086840945, Y=0.2054061965, Z=0.2147747146, AA=0.2058892194, AB=0.2287402955, AC=0.2187191134, AD=0.210908952, AE=0.2000297276, AF=0.2171829414, AG=0.2050696244, AH=0.2500746238, AI=0.2179035152, AJ=0.210719313, AK=0.217192425
[75] E="Share of u5 malaria mortality for children aged 31-42 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I68   <- as written in I75  fmt 0%
        values: I=0.1571639768, J=0.1662870503, K=0.1573167371, L=0.1499173759, M=0.1613283248, N=0.1648056516, O=0.1706976744, P=0.1498480351, Q=0.1533908554, R=0.146244804, S=0.1577664521, T=0.1555484481, U=0.1536637757, V=0.1761522434, W=0.130144327, X=0.1409470686, Y=0.1459506667, Z=0.1705521086, AA=0.1417023674, AB=0.1691152521, AC=0.1695674771, AD=0.1478328727, AE=0.1481662631, AF=0.153188111, AG=0.142286742, AH=0.1622109015, AI=0.169547763, AJ=0.1407368719, AK=0.1446097708
[76] E="Share of u5 malaria mortality for children aged 43-54 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I69   <- as written in I76  fmt 0%
        values: I=0.1299639768, J=0.1390870503, K=0.1301167371, L=0.1227173759, M=0.1341283248, N=0.1376056516, O=0.1434976744, P=0.1226480351, Q=0.1261908554, R=0.119044804, S=0.1305664521, T=0.1283484481, U=0.1264637757, V=0.1489522434, W=0.102944327, X=0.1137470686, Y=0.1187506667, Z=0.1433521086, AA=0.1145023674, AB=0.1419152521, AC=0.1423674771, AD=0.1206328727, AE=0.1209662631, AF=0.125988111, AG=0.115086742, AH=0.1350109015, AI=0.142347763, AJ=0.1135368719, AK=0.1174097708
[77] E="Share of u5 malaria mortality for children aged 55-59 months" | F="%" | G="supp" | H="-"
    I:AK  ='Malaria mortality'!I70   <- as written in I77  fmt 0%
        values: I=0.05790698841, J=0.06246852515, K=0.05798336853, L=0.05428368794, M=0.05998916241, N=0.06172782581, O=0.06467383718, P=0.05424901754, Q=0.05602042768, R=0.05244740199, S=0.05820822605, T=0.05709922406, U=0.05615688786, V=0.0674011217, W=0.0443971635, X=0.04979853432, Y=0.05230033337, Z=0.06460105428, AA=0.05017618371, AB=0.06388262605, AC=0.06410873853, AD=0.05324143633, AE=0.05340813155, AF=0.05591905548, AG=0.05046837101, AH=0.06043045073, AI=0.06409888149, AJ=0.04969343596, AK=0.0516298854
[79] C="Share of malaria deaths by age group, adjusted for malaria mortality that would be missed due to late doses"
[80] E="% of doses received 6 months late" [note] | F="%" | G="input"
    H:AK  =Inputs!H144   <- as written in H80  fmt 0%
        values: H=0.25, I=0.25, J=0.25, K=0.25, L=0.25, M=0.25, N=0.25, O=0.25, P=0.25, Q=0.25, R=0.25, S=0.25, T=0.25, U=0.25, V=0.25, W=0.25, X=0.25, Y=0.25, Z=0.25, AA=0.25, AB=0.25, AC=0.25, AD=0.25, AE=0.25, AF=0.25, AG=0.25, AH=0.25, AI=0.25, AJ=0.25, AK=0.25
[81] E="Share of u5 malaria mortality for children under 6 months, targeted by intervention" [note] | F="%" | G="calc" | H="-"
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[82] E="Share of u5 malaria mortality for children aged 6-12 months, targeted by intervention" [note] | F="%" | G="calc"
    I:AK  =(1-I80)*I72   <- as written in I82  fmt 0%
        values: I=0.1157736539, J=0.1121855083, K=0.1114665163, L=0.114053097, M=0.112927708, N=0.1107231245, O=0.1111432312, P=0.1154613919, Q=0.1207877155, R=0.1114524498, S=0.1114611781, T=0.1063228628, U=0.1158229937, V=0.09921739181, W=0.130124287, X=0.1245602151, Y=0.1170645568, Z=0.1058521276, AA=0.123642933, AB=0.1109179943, AC=0.1094317992, AD=0.1181710395, AE=0.1073298266, AF=0.121070145, AG=0.1158692238, AH=0.1118366007, AI=0.1068563462, AJ=0.1241035015, AK=0.1207202718
[83] E="Share of u5 malaria mortality for children aged 12-18 months, targeted by intervention" | F="%" | G="calc" | H="-"
    I:AK  =I73   <- as written in I83  fmt 0%
        values: I=0.1543648718, J=0.1495806777, K=0.1486220218, L=0.152070796, M=0.1505702773, N=0.1476308327, O=0.148190975, P=0.1539485225, Q=0.1610502874, R=0.1486032664, S=0.1486149041, T=0.1417638171, U=0.1544306583, V=0.1322898557, W=0.1734990494, X=0.1660802868, Y=0.1560860757, Z=0.1411361701, AA=0.164857244, AB=0.147890659, AC=0.1459090656, AD=0.157561386, AE=0.1431064355, AF=0.1614268599, AG=0.1544922984, AH=0.1491154676, AI=0.1424751283, AJ=0.1654713353, AK=0.1609603624
[84] E="Share of u5 malaria mortality for children aged 19-30 months, targeted by intervention" | F="%" | G="calc" | H="-"
    I:AK  ='Malaria mortality'!I67   <- as written in I84  fmt 0%
        values: I=0.2125037794, J=0.2137030751, K=0.2231049558, L=0.2099998161, M=0.2203647281, N=0.1990621538, O=0.2218156127, P=0.2118057035, Q=0.204364244, R=0.2021573731, S=0.20993696, T=0.2065493672, U=0.2134111389, V=0.220146428, W=0.1914234982, X=0.2086840945, Y=0.2054061965, Z=0.2147747146, AA=0.2058892194, AB=0.2287402955, AC=0.2187191134, AD=0.210908952, AE=0.2000297276, AF=0.2171829414, AG=0.2050696244, AH=0.2500746238, AI=0.2179035152, AJ=0.210719313, AK=0.217192425
[85] E="Share of u5 malaria mortality for children aged 31-42 months, targeted by intervention" | F="%" | G="calc" | H="-"
    I:AK  ='Malaria mortality'!I68   <- as written in I85  fmt 0%
        values: I=0.1571639768, J=0.1662870503, K=0.1573167371, L=0.1499173759, M=0.1613283248, N=0.1648056516, O=0.1706976744, P=0.1498480351, Q=0.1533908554, R=0.146244804, S=0.1577664521, T=0.1555484481, U=0.1536637757, V=0.1761522434, W=0.130144327, X=0.1409470686, Y=0.1459506667, Z=0.1705521086, AA=0.1417023674, AB=0.1691152521, AC=0.1695674771, AD=0.1478328727, AE=0.1481662631, AF=0.153188111, AG=0.142286742, AH=0.1622109015, AI=0.169547763, AJ=0.1407368719, AK=0.1446097708
[86] E="Share of u5 malaria mortality for children aged 43-54 months, targeted by intervention" | F="%" | G="calc" | H="-"
    I:AK  ='Malaria mortality'!I69   <- as written in I86  fmt 0%
        values: I=0.1299639768, J=0.1390870503, K=0.1301167371, L=0.1227173759, M=0.1341283248, N=0.1376056516, O=0.1434976744, P=0.1226480351, Q=0.1261908554, R=0.119044804, S=0.1305664521, T=0.1283484481, U=0.1264637757, V=0.1489522434, W=0.102944327, X=0.1137470686, Y=0.1187506667, Z=0.1433521086, AA=0.1145023674, AB=0.1419152521, AC=0.1423674771, AD=0.1206328727, AE=0.1209662631, AF=0.125988111, AG=0.115086742, AH=0.1350109015, AI=0.142347763, AJ=0.1135368719, AK=0.1174097708
[87] E="Share of u5 malaria mortality for children aged 55-59 months, targeted by intervention" [note] | F="%" | G="calc" | H="-"
    I:AK  ='Malaria mortality'!I70   <- as written in I87  fmt 0%
        values: I=0.05790698841, J=0.06246852515, K=0.05798336853, L=0.05428368794, M=0.05998916241, N=0.06172782581, O=0.06467383718, P=0.05424901754, Q=0.05602042768, R=0.05244740199, S=0.05820822605, T=0.05709922406, U=0.05615688786, V=0.0674011217, W=0.0443971635, X=0.04979853432, Y=0.05230033337, Z=0.06460105428, AA=0.05017618371, AB=0.06388262605, AC=0.06410873853, AD=0.05324143633, AE=0.05340813155, AF=0.05591905548, AG=0.05046837101, AH=0.06043045073, AI=0.06409888149, AJ=0.04969343596, AK=0.0516298854
[89] C="Reduction in malaria mortality"
[90] E="Reduction in malaria mortality in treated population over first five years of life, children who receive 4 doses" [note] | F="%" | G="calc"
    H  =AVERAGE(I90:AK90)   <- as written in H90  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.2922744237
    I:AK  =SUMPRODUCT(I47:I52,I82:I87)   <- as written in I90  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2946881882, J=0.2936579844, K=0.2938610431, L=0.2888866264, M=0.2958995535, N=0.284753775, O=0.2974049513, P=0.2914927433, Q=0.2962989089, R=0.2807830023, S=0.2881564455, T=0.2792323403, U=0.2939687358, V=0.2830382067, W=0.2947836751, X=0.2988945661, Y=0.2894085948, Z=0.2873621139, AA=0.2967187268, AB=0.2996526669, AC=0.2934254734, AD=0.2939270826, AE=0.2751398545, AF=0.3022915866, AG=0.2864659817, AH=0.307982164, AI=0.2897146819, AJ=0.299134886, AK=0.2989337271
[91] E="Reduction in malaria mortality in treated population over first five years of life, children who receive 3 doses" [note] | F="%" | G="calc"
    H  =AVERAGE(I91:AK91)   <- as written in H91  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.2333458175
    I:AK  =SUMPRODUCT(I55:I60,I82:I87)   <- as written in I91  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.2355481499, J=0.2331199196, K=0.2326968088, L=0.2311504074, M=0.2347384496, N=0.2271743596, O=0.2347666301, P=0.2334239498, Q=0.2391823873, R=0.2250012136, S=0.2294244211, T=0.2214256332, U=0.2351064918, V=0.2200152369, W=0.2430985961, X=0.242558776, Y=0.2330502461, Z=0.2260738495, AA=0.2408144539, AB=0.235908109, AC=0.23151777, AD=0.2362865699, AE=0.2195137005, AF=0.2427771971, AG=0.2306416627, AH=0.2410898862, AI=0.2279637315, AJ=0.2424412407, AK=0.2405188606
[92] E="Reduction in malaria mortality in treated population over first five years of life, 2 doses" | F="%" | G="calc"
    H  =AVERAGE(I92:AK92)   <- as written in H92  (pattern 1 of 2 in this row)  fmt 0%
        values: H=0.03247735559
    I:AK  =SUMPRODUCT(I63:I68,I82:I87)   <- as written in I92  (pattern 2 of 2 in this row)  fmt 0%
        values: I=0.0328797177, J=0.03186068435, K=0.03165649063, L=0.03239107955, M=0.03207146906, N=0.03144536736, O=0.03156467767, P=0.03279103529, Q=0.03430371121, R=0.03165249574, S=0.03165497458, T=0.03019569304, U=0.03289373022, V=0.02817773927, W=0.03695529752, X=0.03537510108, Y=0.03324633413, Z=0.03006200423, AA=0.03511459298, AB=0.03150071037, AC=0.03107863097, AD=0.03356057521, AE=0.03048167077, AF=0.03438392117, AG=0.03290685956, AH=0.0317615946, AI=0.03034720233, AJ=0.03524539442, AK=0.03428455719
[93] E="Reduction in malaria mortality in treated population over first five years of life, 1 dose" | F="%" | G="input"
    H  =AVERAGE(I93:AK93)   <- as written in H93  fmt 0%
        values: H=0
    I:AK  entered values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0  fmt 0%
[94] E="Reduction in malaria mortality in treated population over first five years of life, aggregated across the expected number of doses received" | F="%" | G="calc" | H="-"
    I:AK  =SUMPRODUCT(I90:I93,I15:I18)   <- as written in I94  fmt 0%
        values: I=0.1242164841, J=0.1419620232, K=0.1627058297, L=0.1705814455, M=0.156378136, N=0.1436994999, O=0.1297305143, P=0.1378240536, Q=0.1399791025, R=0.1276196162, S=0.1610585409, T=0.1612885237, U=0.1302094406, V=0.1488695682, W=0.1687968891, X=0.1438960235, Y=0.1537487586, Z=0.1522282038, AA=0.1337970507, AB=0.149332206, AC=0.1442625797, AD=0.1508301454, AE=0.1523899085, AF=0.1673006791, AG=0.09624585632, AH=0.1465647805, AI=0.1595055609, AJ=0.1634231615, AK=0.1641423573
[96] C="Adjustments"
[97] E="Internal validity adjustment" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H139   <- as written in H97  fmt 0%
        values: H=0
[98] E="External validity adjustment" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H140   <- as written in H98  fmt 0%
        values: H=-0.05
[99] E="Ratio of the reduction in malaria mortality to the reduction in malaria incidence" | F="%" | G="input" | I:AK="-"
    H  =Inputs!H141   <- as written in H99  fmt 0%
        values: H=1
[100] E="Reduction in malaria mortality in treated population over first five years of life, aggregated across the expected number of doses received, IV/EV adjusted" [note] | F="%" | G="calc" | H="-"
    I:AC,AE:AK  =I94*(1+$H97)*(1+$H98)*$H99   <- as written in I100  fmt 0%
        values: I=0.1180056599, J=0.134863922, K=0.1545705382, L=0.1620523733, M=0.1485592292, N=0.1365145249, O=0.1232439886, P=0.1309328509, Q=0.1329801474, R=0.1212386354, S=0.1530056139, T=0.1532240975, U=0.1236989686, V=0.1414260898, W=0.1603570447, X=0.1367012223, Y=0.1460613207, Z=0.1446167936, AA=0.1271071981, AB=0.1418655957, AC=0.1370494507, AE=0.1447704131, AF=0.1589356451, AG=0.0914335635, AH=0.1392365414, AI=0.1515302828, AJ=0.1552520034, AK=0.1559352394
    AD  entered values: AD=0.1416832092  fmt 0.0%
[101] E="Reduction in malaria incidence during first five years of life, aggregated across the expected number of doses received, IV/EV adjusted" [note] | F="%" | G="calc" | H="-"
    I:AK  =(SUMPRODUCT(I47:I52,{6;6;12;12;12;12})*I15 + SUMPRODUCT(I55:I60,{6;6;12;12;12;12})*I16 + SUMPRODUCT(I63:I68,{6;6;12;12;12;12})*I17)/60*(1+$H97)*(1+$H98)   <- as written in I101  fmt 0%
        values: I=0.1060532571, J=0.122468854, K=0.1406586994, L=0.1492053132, M=0.1340537279, N=0.1274961266, O=0.1108438876, P=0.1190220466, Q=0.1182623764, R=0.1142105643, S=0.1415509261, T=0.1466816459, U=0.1114928253, V=0.13511166, W=0.1420117824, X=0.1201050605, Y=0.133434898, Z=0.1350841618, AA=0.1123181235, AB=0.1269405685, AC=0.1250490858, AD=0.1290098484, AE=0.1400595511, AF=0.1394004001, AG=0.08368335271, AH=0.1216578191, AI=0.1404041938, AJ=0.1367925874, AK=0.1380632765
[103] C="Malaria vaccine efficacy (illustrative)"
[104] E="Estimated vaccine efficacy, months 0-12 after primary series" | F="%" | G="calc" | H="-"
    I:AK  =I47*I$15+I55*I$16+I63*I$17   <- as written in I104  fmt 0%
        values: I=0.3865915097, J=0.4289448204, K=0.4768451321, L=0.4992054823, M=0.4595037878, N=0.4422295257, O=0.3980722363, P=0.4198142466, Q=0.4179006472, R=0.4116048997, S=0.4791941008, T=0.4926116524, U=0.3998016844, V=0.4622968223, W=0.4803909139, X=0.4226851617, Y=0.4606302078, Z=0.4622128852, AA=0.4020000584, AB=0.44503983, AC=0.4393054346, AD=0.446222339, AE=0.4763045122, AF=0.4735457214, AG=0.3254166667, AH=0.4267980664, AI=0.4761779455, AJ=0.4667014233, AK=0.4727901066
[105] E="Estimated vaccine efficacy, months 13-24 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I49*I$15+I57*I$16+I65*I$17   <- as written in I105  fmt 0%
        values: I=0.1482693706, J=0.1759711485, K=0.2065451419, L=0.2209910899, M=0.195414675, N=0.1843956658, O=0.1565750984, P=0.1702074241, Q=0.1689107093, R=0.1609412491, S=0.2080479755, T=0.2167205953, U=0.1576544963, V=0.197192087, W=0.2088290293, X=0.1720173177, Y=0.1935995491, Z=0.1971490863, AA=0.1590278376, AB=0.1822767072, AC=0.1793130422, AD=0.1869363008, AE=0.205241245, AF=0.2044223521, AG=0.1116985541, AH=0.1746140185, AI=0.2061156962, AJ=0.200026371, AK=0.2013886108
[106] E="Estimated vaccine efficacy, months 25-36 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I50*I$15+I58*I$16+I66*I$17   <- as written in I106  fmt 0%
        values: I=0.07643660796, J=0.09043940667, K=0.105875425, L=0.1131578557, M=0.1002598357, N=0.09469618958, O=0.08062732847, P=0.08752540411, Q=0.08687102262, R=0.08289782322, S=0.106633496, T=0.1110056885, U=0.08117383247, V=0.101157044, W=0.1070271969, X=0.08844059567, Y=0.09938505595, Z=0.1011351647, AA=0.08186907923, AB=0.09368728632, AC=0.09217880312, AD=0.0959793895, AE=0.1052339364, AF=0.1048047447, AG=0.05785200939, AH=0.08975340013, AI=0.1056588354, AJ=0.1025870541, AK=0.1033167688
[107] E="Estimated vaccine efficacy, months 37-48 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I51*I$15+I59*I$16+I67*I$17   <- as written in I107  fmt 0%
        values: I=0.0410435335, J=0.04856216386, K=0.05685032085, L=0.06076050797, M=0.05383511251, N=0.05084778897, O=0.04329367978, P=0.04699752541, Q=0.04664616466, R=0.04451287235, S=0.05725735576, T=0.0596049363, U=0.04358711947, V=0.0543168559, W=0.05746874726, X=0.04748892664, Y=0.05336546304, Z=0.05430510794, AA=0.04396042495, AB=0.05030614757, AC=0.04949617325, AD=0.05153678608, AE=0.05650590317, AF=0.05627543516, AG=0.03106464033, AH=0.0481938211, AI=0.05673402636, AJ=0.05508467894, AK=0.05547654101
[108] E="Estimated vaccine efficacy, months 49-60 after primary series" [note] | F="%" | G="calc" | H="-"
    I:AK  =I52*I$15+I60*I$16+I68*I$17   <- as written in I108  fmt 0%
        values: I=0, J=0, K=0, L=0, M=0, N=0, O=0, P=0, Q=0, R=0, S=0, T=0, U=0, V=0, W=0, X=0, Y=0, Z=0, AA=0, AB=0, AC=0, AD=0, AE=0, AF=0, AG=0, AH=0, AI=0, AJ=0, AK=0
```
