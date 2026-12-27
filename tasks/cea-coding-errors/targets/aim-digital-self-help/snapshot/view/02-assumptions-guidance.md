# Assumptions & Guidance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Assumptions & Information"
[2] A="Description of the model" | B="GUIDED SELF-HELP FOR DEPRESSION IN LMICs"
[4] A="Units and Metrics"
[5] A="Variable cost measured per" | B="Person treated" | C="Each person who receives the 5-week intervention"
[6] A="Impacts measured per" | B="Person treated" | C="Same as above - we measure both costs and impacts per person treated"
[7] A="Impact metric" | B="DALY" | C="Disability-Adjusted Life Years - combines mortality and morbidity (1 DALY = 1 lost year of healthy life)"
[9] A="Discount rates"
[10] A="Discount rate - health impact"
    B  entered values: B=0.014  fmt 0.00%
[11] A="Discount rate - animal welfare impact"
    B  entered values: B=0.014  fmt 0.00%
[12] A="Discount rate - income impact"
    B  entered values: B=0.04  fmt 0%
[13] A="Discount rate - costs"
    B  entered values: B=0.04  fmt 0%
[15] A="Conversions and weights"
[16] A="One year of doubled consumption to DALYs"
    B  entered values: B=0.4
[18] A="Costing guidance"
[19] A="Adjustment for payroll costs - direct labor"
    B  entered values: B=0.1  fmt 0%
[20] A="Adjustment for commodities for supply costs - directly delivered by the organization" | C="Source: https://resource-allocation.biomedcentral.com/articles/10.1186/s12962-017-0083-6#:~:text=were%20not%20able%20to%20find,up"
    B  entered values: B=0.13  fmt 0%
[21] A="Adjustment for bulky commodities (e.g., ITNs)" | C="Source: https://resource-allocation.biomedcentral.com/articles/10.1186/s12962-017-0083-6#:~:text=were%20not%20able%20to%20find,up"
    B  entered values: B=0.26  fmt 0%
[22] A="Adjustment for cold chains" | C="Source: https://resource-allocation.biomedcentral.com/articles/10.1186/s12962-017-0083-6#:~:text=were%20not%20able%20to%20find,up"
    B  entered values: B=0.06  fmt 0%
[23] A="Additional adjustment if the country is a FCAS or Low Income"
    B  entered values: B=0.05  fmt 0%
[25] A="YLLs per death at age x (see YLL Calculation)"
[26]
    A:B  entered values: A=0, B=53.05
[27]
    A:B  entered values: A=5, B=55.1
[28]
    A:B  entered values: A=15, B=51.87
[29]
    A:B  entered values: A=30, B=39.22
[30]
    A:B  entered values: A=45, B=25.38
[31]
    A:B  entered values: A=60, B=13.8
[32]
    A:B  entered values: A=70, B=7.87
[33]
    A:B  entered values: A=80, B=3.74
[34]
    A:B  entered values: A=90, B=1.46
[35]
    A:B  entered values: A=100, B=0.51
[37] A="USD 2023 conversion factors"
[38]
    A  entered values: A=1983
    B  entered values: B=2.571801182  fmt #,##0.000
[39]
    A  entered values: A=1984
    B  entered values: B=2.481978827  fmt #,##0.000
[40]
    A  entered values: A=1985
    B  entered values: B=2.405804658  fmt #,##0.000
[41]
    A  entered values: A=1986
    B  entered values: B=2.358207804  fmt #,##0.000
[42]
    A  entered values: A=1987
    B  entered values: B=2.301358518  fmt #,##0.000
[43]
    A  entered values: A=1988
    B  entered values: B=2.222987868  fmt #,##0.000
[44]
    A  entered values: A=1989
    B  entered values: B=2.138975875  fmt #,##0.000
[45]
    A  entered values: A=1990
    B  entered values: B=2.061638725  fmt #,##0.000
[46]
    A  entered values: A=1991
    B  entered values: B=1.99432365  fmt #,##0.000
[47]
    A  entered values: A=1992
    B  entered values: B=1.9499382  fmt #,##0.000
[48]
    A  entered values: A=1993
    B  entered values: B=1.904751519  fmt #,##0.000
[49]
    A  entered values: A=1994
    B  entered values: B=1.864948139  fmt #,##0.000
[50]
    A  entered values: A=1995
    B  entered values: B=1.826596849  fmt #,##0.000
[51]
    A  entered values: A=1996
    B  entered values: B=1.793802106  fmt #,##0.000
[52]
    A  entered values: A=1997
    B  entered values: B=1.763371384  fmt #,##0.000
[53]
    A  entered values: A=1998
    B  entered values: B=1.743786124  fmt #,##0.000
[54]
    A  entered values: A=1999
    B  entered values: B=1.719477122  fmt #,##0.000
[55]
    A  entered values: A=2000
    B  entered values: B=1.681371875  fmt #,##0.000
[56]
    A  entered values: A=2001
    B  entered values: B=1.644255273  fmt #,##0.000
[57]
    A  entered values: A=2002
    B  entered values: B=1.619122345  fmt #,##0.000
[58]
    A  entered values: A=2003
    B  entered values: B=1.587875285  fmt #,##0.000
[59]
    A  entered values: A=2004
    B  entered values: B=1.546300746  fmt #,##0.000
[60]
    A  entered values: A=2005
    B  entered values: B=1.499253537  fmt #,##0.000
[61]
    A  entered values: A=2006
    B  entered values: B=1.454352972  fmt #,##0.000
[62]
    A  entered values: A=2007
    B  entered values: B=1.416008941  fmt #,##0.000
[63]
    A  entered values: A=2008
    B  entered values: B=1.389129848  fmt #,##0.000
[64]
    A  entered values: A=2009
    B  entered values: B=1.380674776  fmt #,##0.000
[65]
    A  entered values: A=2010
    B  entered values: B=1.364141986  fmt #,##0.000
[66]
    A  entered values: A=2011
    B  entered values: B=1.336558144  fmt #,##0.000
[67]
    A  entered values: A=2012
    B  entered values: B=1.312099245  fmt #,##0.000
[68]
    A  entered values: A=2013
    B  entered values: B=1.290171446  fmt #,##0.000
[69]
    A  entered values: A=2014
    B  entered values: B=1.268102451  fmt #,##0.000
[70]
    A  entered values: A=2015
    B  entered values: B=1.256400639  fmt #,##0.000
[71]
    A  entered values: A=2016
    B  entered values: B=1.244592837  fmt #,##0.000
[72]
    A  entered values: A=2017
    B  entered values: B=1.222721136  fmt #,##0.000
[73]
    A  entered values: A=2018
    B  entered values: B=1.195314199  fmt #,##0.000
[74]
    A  entered values: A=2019
    B  entered values: B=1.175922943  fmt #,##0.000
[75]
    A  entered values: A=2020
    B  entered values: B=1.160619106  fmt #,##0.000
[76]
    A  entered values: A=2021
    B  entered values: B=1.110073564  fmt #,##0.000
[77]
    A  entered values: A=2022
    B  entered values: B=1.036012066  fmt #,##0.000
[78]
    A  entered values: A=2023
    B  entered values: B=1  fmt #,##0.000
[79]
    A  entered values: A=2024
    B  entered values: B=0.9763802793  fmt #,##0.000
[80]
    A  entered values: A=2025
    B  entered values: B=0.9571323449  fmt #,##0.000
[82] A="Useful data sources"
[83] A="Health burden"
[84] A="Institute for Health Metrics and Evaluation (IHME) Global Burden of Disease"
[85] A="UNICEF Data Warehouse"
[86] A="WHO Global Health Observatory"
[87] A="WHO Noncommunicable Diseases Data Portal"
[88] A="Our World in Data"
[89] A="World Bank Open Data"
[91] A="Socio-demographic and other indicators"
[92] A="https://catalog.ihsn.org/home"
[93] A="UN Population Division Data Portal (population data and forecasts)"
[94] A="World Bank Open Data"
[95] A="Demographic and Health Surveys (good for health behaviors and knowledge)"
[97] A="Animal welfare"
[98] A="SADs spreadsheet: 2025 02 _ SADs (Suffering-Adjusted Days) system for animal welfare decisions"
[99] A="Our World in Data"
[100] A="FAOSTAT"
[101] A="Animal Protection Index"
[102] A="Voiceless Animal Cruelty Index"
[103] A="Animal Legal and Historical Center Website"
[104] A="Animal Welfare Legislation Database (Awld) At Every Level In The World"
[105] A="Animal welfare database"
[106] A="The Animal Welfare Library"
[107] A="Welfare Footprint"
[109] A="Costing"
[110] A="AIM's big costing spreadsheet"
[111] A="https://www.rescue.org/cost-analysis"
[112] A="https://supply.unicef.org/"
[113] A="https://supplycentre.oxfam.org.uk"
[114] A="Pro-publica non-profit explorer"
[115] A="https://haiweb.org/storage/2019/09/National-Pricing-Sources-2019-1.pdf"
[116] A="https://www.rhsupplies.org/activities-resources/publications/"
[117] A="Global Health Cost Consortium"
[118] A="ILO Statistics on Labor Costs"
```
