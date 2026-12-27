# Paint market

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Estimates of additional exposure due to lead paint"
[3] A="Total size of paint market in Africa (2018) (kg)" | C="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry; http://www.informationresearch.co.uk/uploads/CUBE_press_release/2012-06-04/PaintsMEA_Press%20Release.pdf"
    B  entered values: B=1700000000  fmt #,##0
[4] A="Size of paint market in country X (kg)" | C="Calculation - 54 countries in whole of Africa, average per country"
    B  =B3/54   <- as written in B4  fmt #,##0
        values: B=31481481.48
[5] A="Proportion architectural and decorative coatings for consumer and professional users" | C="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry"
    B  entered values: B=0.83  fmt 0%
[6] A="Current houses not painted with lead paint" | C="Roughly 60% of houses unpainted and 40% painted (expert view). Of the 40% painted, 10% are painted with high lead content already (25% of them, IPEN), so total not already painted with lead is 90%"
    B  entered values: B=0.9  fmt 0%
[7] A="Proportion used in households (and other sources of childhood lead paint exposure)" | C="26% used for residential https://www.datamintelligence.com/research-report/decorative-paints-and-coatings-market; Probably an underestimate as there are other sources of lead exposure e.g.schools, toys, buses, etc. More than half of inspected schools in US have lead paint: https://theconversation.com/lead-based-paint-found-in-half-of-all-inspected-schools-121027"
    B  entered values: B=0.26  fmt 0%
[8] A="Proportion of paint with lead above 10000ppm" | C="IPEN data"
    B  entered values: B=0.25  fmt 0%
[9] A="Size of household lead paint market in country X (kg)" | C="Calculation"
    B  =B8*B4*B5*B6*B7   <- as written in B9  fmt #,##0
        values: B=1528583.333
[10] A="Size of a house in SSA (m2)" | C="https://link.springer.com/chapter/10.1057/978-1-137-59792-2_1; https://www.standardmedia.co.ke/business/article/2001251675/why-some-nairobi-residents-don-t-accommodate-relatives#" [note]
    B  =((0.4*40+0.4*60+0.2*80))   <- as written in B10
        values: B=56
[11] A="Paint needed per house (litres)" | C="https://www.diy.com/help-advice/wall-painting-calculator/Dev_npcart_100008.art" [note]
    B  =B10/10   <- as written in B11
        values: B=5.6
[12] A="Paint needed per house (kg)" | C="Calculation - Search on google suggests 1 litre is between 1 and 1.5kg of paint, use 1.3kg"
    B  =B11*1.3   <- as written in B12  fmt #,##0
        values: B=7.28
[13] A="Number of new houses painted with lead paint" | C="Calculation"
    B  =B9/B12   <- as written in B13  fmt #,##0
        values: B=209970.2381
[14] A="Children under 5 per household" | C="Used by GW in some of their rough analysis"
    B  entered values: B=2
[15] A="Total additional children affected per year" | C="Calculation"
    B  =B13*B14   <- as written in B15  fmt #,##0
        values: B=419940.4762
[16] A="Population" | C="Population in country X"
    B  ='CEA point estimate'!B20   <- as written in B16  fmt #,##0
        values: B=23434782.61
[17] A="Additional exposure to lead per year (base)" | C="Calculation - the proportion of children under 5 of the total population that is additionally exposed each year"
    B  =B15/B16   <- as written in B17  fmt 0.00%
        values: B=0.01791953795
[18] A="Growth in paint market" | C="Rough average of growth numbers from below"
    B  entered values: B=0.05  fmt 0.00%
[19] A="Additional exposure to lead due to growth in lead paint market" | C="Calculation - the proportion of the growth in the paint market that is lead paint used in households/other affecting children"
    B  =B18*B5*B6*B7*B8   <- as written in B19  fmt 0.00%
        values: B=0.00242775
[20] A="Total annual additional exposure" | C="Calculation"
    B  =B17+B19   <- as written in B20  fmt 0.00%
        values: B=0.02034728795
[23] A="Paint market growth rate"
[24] A="Country" | B="Year" | C="Estimate" | D="Source"
[25] A="Global" | B="2020-25" | D="https://www.industryarc.com/Report/15244/paints-and-coating-market.html"
    C  entered values: C=0.051  fmt 0.00%
[26] A="South Africa, Nigeria, and Kenya" | D="http://www.tradenavi.or.kr/CmsWeb/resource/attach/report/[203]Analysis%20of%20the%20Industrial%20Paints%20and%20Coatings%20Market%20in%20South%20Africa,%20Nigeria,%20and%20Kenya-pdf.pdf"
    B  entered values: B=2012
    C  entered values: C=0.07  fmt 0.00%
[27] A="Africa (overall)" | B="2013-2018" | D="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry"
    C  entered values: C=0.04  fmt 0%
[28] A="South Africa" | B="2013-2018" | D="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry"
    C  entered values: C=0.025  fmt 0.00%
[29] A="Mozambique" | B="2013-2018" | D="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry"
    C  entered values: C=0.074  fmt 0.00%
[30] A="Libya" | B="2013-2018" | D="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry"
    C  entered values: C=0.071  fmt 0.00%
[31] A="Ethiopia" | B="2013-2018" | D="https://www.european-coatings.com/Markets-companies/Coatings-market/Profile-of-the-African-paint-industry"
    C  entered values: C=0.067  fmt 0.00%
[32] A="Global" | D="https://www.freedoniagroup.com/World-Paint-Coatings.html"
    B  entered values: B=2020
    C  entered values: C=0.037  fmt 0.00%
[33] A="South Africa" | B="2005-2010" | D="https://www.emerald.com/insight/content/doi/10.1108/acmm.2006.12853dac.008/full/html"
    C  entered values: C=0.08  fmt 0%
[34] A="Global" | B="2019-2025" | D="https://www.industryarc.com/Report/15893/decorative-paints-market.html"
    C  entered values: C=0.053  fmt 0.00%
[35] A="East Africa" | B="2011-2013" | D="12.4 to 14million over two years for a company with 65% market share in East Africa (could be replacing others though): https://www.pcimag.com/articles/98485-africas-coatings-market"
    C  =0.8/12.4   <- as written in C35  fmt 0.00%
        values: C=0.06451612903
[38] A="Urbanization rate SSA" | B="2000-2015" | D="https://link.springer.com/chapter/10.1057/978-1-137-59792-2_1"
    C  entered values: C=0.035  fmt 0.00%
[39] A="Construction rate SSA" | B="2019-2021" | D="https://www.macegroup.com/-/media/mace-dotcom/files/perspectives/tender-cost-updates/200115-mace-ssa-market-view-2019-h2-final.pdf"
    C  entered values: C=0.07  fmt 0%
[60] A="Estimates from Nigeria"
[61] A="Population"
    B  entered values: B=195000000  fmt #,##0
[62] A="Amount of paint (litres)" | C="Page 32, not sure if this is the paint produced in Nigeria only, or decorative paints only, could otherwise be double or more of this figure: https://dokumen.tips/documents/nigeria-decorative-paints-industry-55d98a6aa6d50.html"
    B  entered values: B=40000000  fmt #,##0
[63] A="Proportion leaded" | C="IPEN"
    B  entered values: B=0.25  fmt 0%
[64] A="Currently unpainted households"
    B  =B6   <- as written in B64  fmt 0%
        values: B=0.9
[65] A="Population in Country X"
    B  ='CEA point estimate'!B20   <- as written in B65  fmt #,##0
        values: B=23434782.61
[66] A="Lead paint in country X" | C="Calculation"
    B  =B62*B63*B64*(B65/B61)   <- as written in B66  fmt #,##0
        values: B=1081605.351
[67] A="Proportion decorative paint" | C="Page 32, not sure if this is the paint produced in Nigeria only: https://dokumen.tips/documents/nigeria-decorative-paints-industry-55d98a6aa6d50.html"
    B  entered values: B=0.6  fmt 0%
[68] A="Decorative lead paint in country X (litres)"
    B  =B66*B67   <- as written in B68  fmt #,##0
        values: B=648963.2107
[69] A="Proportion used in households" | C="https://www.datamintelligence.com/research-report/decorative-paints-and-coatings-market"
    B  =B7   <- as written in B69  fmt 0%
        values: B=0.26
[70] A="Household decorative lead paint in country X"
    B  =B69*B68   <- as written in B70  fmt #,##0
        values: B=168730.4348
[71] A="Number of houses painted with lead paint"
    B  =B70/B12   <- as written in B71  fmt #,##0
        values: B=23177.25753
[72] A="Children affected"
    B  =B71*B14   <- as written in B72  fmt #,##0
        values: B=46354.51505
[73] A="Additional exposure to lead per year"
    B  =B72/B16   <- as written in B73  fmt 0.00%
        values: B=0.001978021978
[76] A="Estimate from Kenya/Tanzania"
[77] A="Kenya population"
    B  entered values: B=51390000  fmt #,##0
[78] A="Tanzania population"
    B  entered values: B=56320000  fmt #,##0
[79] A="Amount of paint (litres)" | C="https://www.bizcommunity.com/Article/414/493/160772.html"
    B  entered values: B=91500000  fmt #,##0
[80] A="Lead paint in country X"
    B  =B79*B63*B64*(B65/(B78+B77))   <- as written in B80  fmt #,##0
        values: B=4479283.14
[81] A="Proportion decorative paint"
    B  =B5   <- as written in B81  fmt 0.00%
        values: B=0.83
[82] A="Household lead paint in country X (litres)"
    B  =B80*B81*B69   <- as written in B82  fmt #,##0
        values: B=966629.3015
[83] A="Number of new houses painted with lead paint"
    B  =B82/B11   <- as written in B83  fmt #,##0
        values: B=172612.3753
[84] A="Children affected"
    B  =B83*B14   <- as written in B84  fmt #,##0
        values: B=345224.7505
[85] A="Additional exposure to lead each year"
    B  =B84/B16   <- as written in B85  fmt 0.00%
        values: B=0.01473129733
[86] A="Growth in paint market"
    B  =B18   <- as written in B86  fmt 0.00%
        values: B=0.05
[87] A="Additional exposure to lead due to growth in lead paint market"
    B  =B86*B5*B6*B7*B8   <- as written in B87  fmt 0.00%
        values: B=0.00242775
[88] A="Total annual additional exposure"
    B  =B85+B87   <- as written in B88  fmt 0.00%
        values: B=0.01715904733
```
