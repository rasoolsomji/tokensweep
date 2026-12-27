# Assumptions & Guidance

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Simulation-based training for BEmONC"
[2] A="Description of the model:" | B="This model estimates the cost-effectiveness of a charity that trains skill birth attendants in facilities in LMICs in BEmONC using low-dose, high-frequency simulation-based training. The charity employs a cascade model: It employs a trainer who then trains charity-employed master mentors (MMs). MMs travel to facilites to deliver the training + train in-facility-champions (IFCs) who are tasked with…"
[4] A="Color-coding"
[5] A="Sourced input"
[6] A="Guessed input"
[7] A="Calculation"
[8] A="Value pulled directly another tab"
[10] A="Model perspective: [Adapted Payer Perspective]"
[11] A="Cost" | B="Modeled as" | C="Notes"
[12] A="Direct service/healthcare costs borne by service user / patient (e.g., out of pocket)" | B="Not included"
[13] A="Direct costs incurred through use of service / healthcare (e.g., transport)" | B="Not included"
[14] A="Direct costs of provision by payer / philanthropist" | B="Direct cost"
[15] A="In-direct costs of provision by other actors / payers" | B="Not included" | C="This should ideally be included as a disbenefit"
[16] A="Monetized productivity costs (e.g., from caregivers and patients, farmers)" | B="Not included"
[17] A="Non-sector costs (e.g., spillovers on justice, education, etc.)" | B="Not included"
[21] A="Outcome inclusion/exclusion"
[22] A="Outcome" | B="Included/Excluded" | C="Notes" | D="Impact on model" [note] | E="Quantification and Evidence" [note] | F="Simplicity" [note] | G="Consistency" [note]
[23] A="Health benefits" | B="Included"
    D:G  entered values: D=3, E=3, F=2, G=3
[24] A="Income benefits" | B="Excluded"
    D:G  entered values: D=2, E=3, F=3, G=2
[25] A="Spillovers to family members" | B="Excluded"
    D:G  entered values: D=2, E=2, F=2, G=2
[29] A="Units and Metrics"
[30] A="Variable cost measured per" | B="Person"
[31] A="Impacts measured per" | B="Person"
[32] A="Impact metric" | B="DALY"
[34] A="Discount rates - see [INTERNAL] Discount rate"
[35] A="Discount rate - health impact"
    B  entered values: B=0.035  fmt 0.00%
[36] A="Discount rate - animal welfare impact"
    B  entered values: B=0.035  fmt 0.00%
[37] A="Discount rate - income impact"
    B  entered values: B=0.064  fmt 0.0%
[38] A="Discount rate - costs"
    B  entered values: B=0.064  fmt 0.0%
[40] A="Conversions and weights"
[41] A="One year of doubled consumption to DALYs"
    B  entered values: B=0.4
[42] A="One DALY to WELLBYs" [note]
    B  entered values: B=3.82
[44] A="Costing guidance"
[45] A="Adjustment for payroll costs - direct labor"
    B  entered values: B=0.1  fmt 0%
[46] A="Adjustment for commodities for supply costs - directly delivered by the organization" | C="Source: https://resource-allocation.biomedcentral.com/articles/10.1186/s12962-017-0083-6#:~:text=were%20not%20able%20to%20find,up"
    B  entered values: B=0.13  fmt 0%
[47] A="Adjustment for bulky commodities (e.g., ITNs)" | C="Source: https://resource-allocation.biomedcentral.com/articles/10.1186/s12962-017-0083-6#:~:text=were%20not%20able%20to%20find,up"
    B  entered values: B=0.26  fmt 0%
[48] A="Adjustment for cold chains" | C="Source: https://resource-allocation.biomedcentral.com/articles/10.1186/s12962-017-0083-6#:~:text=were%20not%20able%20to%20find,up"
    B  entered values: B=0.06  fmt 0%
[49] A="Additional adjustment if the country is a FCAS or Low Income"
    B  entered values: B=0.05  fmt 0%
[51] A="YLLs per death at age x (see YLL Calculation)"
[52]
    A:B  entered values: A=0, B=29
[53]
    A:B  entered values: A=5, B=33
[54]
    A:B  entered values: A=15, B=34
[55]
    A:B  entered values: A=30, B=28
[56]
    A:B  entered values: A=45, B=19
[57]
    A:B  entered values: A=60, B=11
[58]
    A:B  entered values: A=70, B=7
[59]
    A:B  entered values: A=80, B=3
[60]
    A:B  entered values: A=90, B=1
[61]
    A:B  entered values: A=100, B=0.5
[63] A="USD 2023 conversion factors"
[64]
    A  entered values: A=1983
    B  entered values: B=2.571801182  fmt #,##0.000
[65]
    A  entered values: A=1984
    B  entered values: B=2.481978827  fmt #,##0.000
[66]
    A  entered values: A=1985
    B  entered values: B=2.405804658  fmt #,##0.000
[67]
    A  entered values: A=1986
    B  entered values: B=2.358207804  fmt #,##0.000
[68]
    A  entered values: A=1987
    B  entered values: B=2.301358518  fmt #,##0.000
[69]
    A  entered values: A=1988
    B  entered values: B=2.222987868  fmt #,##0.000
[70]
    A  entered values: A=1989
    B  entered values: B=2.138975875  fmt #,##0.000
[71]
    A  entered values: A=1990
    B  entered values: B=2.061638725  fmt #,##0.000
[72]
    A  entered values: A=1991
    B  entered values: B=1.99432365  fmt #,##0.000
[73]
    A  entered values: A=1992
    B  entered values: B=1.9499382  fmt #,##0.000
[74]
    A  entered values: A=1993
    B  entered values: B=1.904751519  fmt #,##0.000
[75]
    A  entered values: A=1994
    B  entered values: B=1.864948139  fmt #,##0.000
[76]
    A  entered values: A=1995
    B  entered values: B=1.826596849  fmt #,##0.000
[77]
    A  entered values: A=1996
    B  entered values: B=1.793802106  fmt #,##0.000
[78]
    A  entered values: A=1997
    B  entered values: B=1.763371384  fmt #,##0.000
[79]
    A  entered values: A=1998
    B  entered values: B=1.743786124  fmt #,##0.000
[80]
    A  entered values: A=1999
    B  entered values: B=1.719477122  fmt #,##0.000
[81]
    A  entered values: A=2000
    B  entered values: B=1.681371875  fmt #,##0.000
[82]
    A  entered values: A=2001
    B  entered values: B=1.644255273  fmt #,##0.000
[83]
    A  entered values: A=2002
    B  entered values: B=1.619122345  fmt #,##0.000
[84]
    A  entered values: A=2003
    B  entered values: B=1.587875285  fmt #,##0.000
[85]
    A  entered values: A=2004
    B  entered values: B=1.546300746  fmt #,##0.000
[86]
    A  entered values: A=2005
    B  entered values: B=1.499253537  fmt #,##0.000
[87]
    A  entered values: A=2006
    B  entered values: B=1.454352972  fmt #,##0.000
[88]
    A  entered values: A=2007
    B  entered values: B=1.416008941  fmt #,##0.000
[89]
    A  entered values: A=2008
    B  entered values: B=1.389129848  fmt #,##0.000
[90]
    A  entered values: A=2009
    B  entered values: B=1.380674776  fmt #,##0.000
[91]
    A  entered values: A=2010
    B  entered values: B=1.364141986  fmt #,##0.000
[92]
    A  entered values: A=2011
    B  entered values: B=1.336558144  fmt #,##0.000
[93]
    A  entered values: A=2012
    B  entered values: B=1.312099245  fmt #,##0.000
[94]
    A  entered values: A=2013
    B  entered values: B=1.290171446  fmt #,##0.000
[95]
    A  entered values: A=2014
    B  entered values: B=1.268102451  fmt #,##0.000
[96]
    A  entered values: A=2015
    B  entered values: B=1.256400639  fmt #,##0.000
[97]
    A  entered values: A=2016
    B  entered values: B=1.244592837  fmt #,##0.000
[98]
    A  entered values: A=2017
    B  entered values: B=1.222721136  fmt #,##0.000
[99]
    A  entered values: A=2018
    B  entered values: B=1.195314199  fmt #,##0.000
[100]
    A  entered values: A=2019
    B  entered values: B=1.175922943  fmt #,##0.000
[101]
    A  entered values: A=2020
    B  entered values: B=1.160619106  fmt #,##0.000
[102]
    A  entered values: A=2021
    B  entered values: B=1.110073564  fmt #,##0.000
[103]
    A  entered values: A=2022
    B  entered values: B=1.036012066  fmt #,##0.000
[104]
    A  entered values: A=2023
    B  entered values: B=1  fmt #,##0.000
[105]
    A  entered values: A=2024
    B  entered values: B=0.9763802793  fmt #,##0.000
[106]
    A  entered values: A=2025
    B  entered values: B=0.949  fmt #,##0.000
[107]
    A  entered values: A=2026
    B  =1/1.0959   <- as written in B107  fmt #,##0.000
        values: B=0.9124920157
[109] A="Useful data sources"
[110] A="Health burden"
[111] A="Institute for Health Metrics and Evaluation (IHME) Global Burden of Disease"
[112] A="UNICEF Data Warehouse"
[113] A="WHO Global Health Observatory"
[114] A="WHO Noncommunicable Diseases Data Portal"
[115] A="Our World in Data"
[116] A="World Bank Open Data"
[118] A="Socio-demographic and other indicators"
[119] A="https://catalog.ihsn.org/home"
[120] A="UN Population Division Data Portal (population data and forecasts)"
[121] A="World Bank Open Data"
[122] A="Demographic and Health Surveys (good for health behaviors and knowledge)"
[124] A="Animal welfare"
[125] A="SADs work: Final v.2"
[126] A="Our World in Data"
[127] A="FAOSTAT"
[128] A="Animal Protection Index"
[129] A="Voiceless Animal Cruelty Index"
[130] A="Animal Legal and Historical Center Website"
[131] A="Animal Welfare Legislation Database (Awld) At Every Level In The World"
[132] A="Animal welfare database"
[133] A="The Animal Welfare Library"
[134] A="Welfare Footprint"
[136] A="Costing"
[137] A="AIM's big costing spreadsheet"
[138] A="https://www.rescue.org/cost-analysis"
[139] A="https://supply.unicef.org/"
[140] A="https://supplycentre.oxfam.org.uk"
[141] A="Pro-publica non-profit explorer"
[142] A="https://haiweb.org/storage/2019/09/National-Pricing-Sources-2019-1.pdf"
[143] A="https://www.rhsupplies.org/activities-resources/publications/"
[144] A="Global Health Cost Consortium"
[145] A="ILO Statistics on Labor Costs"
```
