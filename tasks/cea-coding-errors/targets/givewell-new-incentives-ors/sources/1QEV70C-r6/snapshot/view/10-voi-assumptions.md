# VOI_assumptions

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] A="Variable" | B="Aggregate" | C="Cameroon" | D="Democratic Republic of the Congo" | E="Ethiopia" | F="Senegal" | G="Bauchi" | H="Borno" | I="Gombe" | J="Jigawa" | K="Kaduna" | L="Kano" | M="Katsina" | N="Kebbi" | O="Nasarawa" | P="Plateau" | Q="Sokoto" | R="Taraba" | S="Yobe" | T="Zamfara" | U="Sources for countries" | V="Sources for Nigerian states"
[3] A="Total <5 population" | U="Global Burden of Disease Study 2019 (GBD 2019) Population Estimates 1950-2019" | V="Nigerian states data available at GeoPoDe. Data downloaded here. We have used the sum of U5 population estimates for Bauchi, Borno, Gombe, Jigawa, Kaduna, Kano, Katsina, Kebbi, Nasarawa, Plateau, Sokoto, Taraba, Yobe, and Zamfara."
    B  =SUM(C3:T3)   <- as written in B3  fmt #,##0.0
        values: B=56805232.75
    C:F  entered values: C=4207109.249, D=13629465.15, E=16679669.9, F=2150606.828  fmt #,##0.0
    G:T  entered values: G=1679355.625, H=1145527.68, I=793357.1328, J=1255652.82, K=2099621.828, L=3466575.469, M=1965897.812, N=1110740.828, O=897324.0859, P=1197659.195, Q=1444597.5, R=1129106.484, S=925049.2578, T=1027915.906  fmt #,##0
[4] A="Share of children treated for diarrhea in counterfactual" | U="https://vizhub.healthdata.org/lbd/ort" [note] | V="UNICEF 2021 MICS survey, Table TC.3.3, percentage of children with diarrhea who received any ORS, p. 213"
    B  =SUMPRODUCT($C$3:$T$3,$C$4:$T$4)/$B$3   <- as written in B4  fmt 0.00%
        values: B=0.3982094239
    C:T  entered values: C=0.28907, D=0.40624, E=0.40142, F=0.28734, G=0.456, H=0.461, I=0.437, J=0.417, K=0.501, L=0.424, M=0.342, N=0.384, O=0.412, P=0.326, Q=0.353, R=0.411, S=0.531, T=0.529  fmt 0.00%
[5] A="Number of under-5 deaths related to diarrheal disease" | U="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/0e3e46c3d88b866a3615f35af1bfd59b" | V="Source: Institute for Health Metrics and Evaluation (IHME). Used with permission. All rights reserved. Commercial organizations wishing to acquire a license to access and download IHME data should contact services@healthdata.org."
    B  =SUM(C5:T5)   <- as written in B5  fmt #,##0.0
        values: B=171224.9723
    C:T  entered values: C=13471.72799, D=18979.54673, E=25139.06448, F=3000.114618, G=10838.59819, H=2343.985392, I=3391.496919, J=10111.64371, K=4668.894586, L=26312.02747, M=14752.04547, N=5897.697688, O=1488.494934, P=2051.705485, Q=11416.75972, R=4971.836451, S=4232.710572, T=8156.621906  fmt #,##0.0
[6] A="Diarrheal diseases - DALYs per 100,000 under 5 children" | U="https://vizhub.healthdata.org/gbd-results?params=gbd-api-2019-permalink/9f722e9981d496041d33f43337aa23cf" | V="Source: Institute for Health Metrics and Evaluation (IHME). Used with permission. All rights reserved. Commercial organizations wishing to acquire a license to access and download IHME data should contact services@healthdata.org."
    B  =SUMPRODUCT(C6:T6,C3:T3)/B3   <- as written in B6  fmt 0.0
        values: B=28284.85766
    C:T  entered values: C=28448.24189, D=12645.65093, E=13513.00187, F=12722.27287, G=67666.67849, H=21738.9103, I=45739.34262, J=81585.20965, K=26923.23299, L=67490.95272, M=66393.18987, N=54757.13603, O=17550.26912, P=12198.52849, Q=73514.59851, R=34878.07882, S=43111.74386, T=84651.37465  fmt 0.0
```
