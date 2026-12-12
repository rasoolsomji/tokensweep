# Source 2019 costs

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="http://files.givewell.org/files/DWDA%202009/Malaria%20Consortium/Malaria_Consortium_SMC_Global_Financial_Report_2019.pdf"
[3] A="SMC Global Financial Report - Expenditure Breakdown by Country and Activity Type"
[4] A="For the Reporting Period: 2019"
[6] C="Burkina Faso" | D="Chad" | E="Nigeria" | F="Above Country" | G="TOTAL"
[7] A="Staff"
    C:G  entered values: C=357772, D=428590, E=1425936, F=342003, G=2554301  fmt #,##0
[9] B="SPAQ" | F="-"
    C:E,G  entered values: C=1640610, D=1298503, E=4056099, G=6995212  fmt #,##0
[10] B="Freight"
    F:G  entered values: F=691105, G=691105  fmt #,##0
[11] B="Procurement and management of commodities"
    C:G  entered values: C=131634, D=163027, E=146662, F=11747, G=453069  fmt #,##0
[12] A="Commodities"
    C:G  entered values: C=1772243, D=1461530, E=4202761, F=702852, G=8139386  fmt #,##0
[14] A="Travel"
    C:G  entered values: C=5125, D=1307, E=23479, F=74813, G=104724  fmt #,##0
[16] B="Macro-Level Planning and Review" | F="-"
    C,E,G  entered values: C=3729, E=35797, G=40179  fmt #,##0
    D  entered values: D=653
[17] B="Micro-Level Planning and Review" | F="-"
    C:E,G  entered values: C=45260, D=6475, E=111407, G=163141  fmt #,##0
[18] B="Training and Implementation Tools" | F="-"
    C:E,G  entered values: C=79050, D=47304, E=306865, G=433219  fmt #,##0
[19] B="Training Delivery" | F="-"
    C:E,G  entered values: C=238001, D=85635, E=557827, G=881462  fmt #,##0
[20] B="SPAQ Administration" | F="-"
    C:E,G  entered values: C=1397004, D=1331093, E=1990146, G=4718244  fmt #,##0
[21] B="Supervision and In-Process Monitoring"
    C:G  entered values: C=411329, D=192031, E=564703, F=27757, G=1195821  fmt #,##0
[22] B="Monitoring & Evaluation"
    C:G  entered values: C=244858, D=142099, E=223016, F=3658, G=613630  fmt #,##0
[23] B="Community Engagement, Social and Behavior Change" | F="-"
    C:E,G  entered values: C=141266, D=108408, E=243361, G=493035  fmt #,##0
[24] A="SMC delivery"
    C:G  entered values: C=2560496, D=1913698, E=4033122, F=31415, G=8538730  fmt #,##0
[27] B="Research Staff"
    C:G  entered values: C=3618, D=6613, E=7350, F=42758, G=60339  fmt #,##0
[28] B="Research Activities"
    C:G  entered values: C=53727, D=4238, E=51698, F=17999, G=127662  fmt #,##0
[29] A="Research"
    C:G  entered values: C=57345, D=10851, E=59048, F=60757, G=188001  fmt #,##0
[31] B="Communications & Advocacy Staff" | C:D="-"
    F:G  entered values: F=4604, G=4604  fmt #,##0
[32] B="Communications & Advocacy Activities"
    C:G  entered values: C=6532, D=15216, E=9288, F=3773, G=34810  fmt #,##0
[33] A="Communications & Advocacy"
    C:G  entered values: C=6532, D=15216, E=9288, F=8376, G=39414  fmt #,##0
[35] B="Equipment and Office Costs"
    C:G  entered values: C=78048, D=89755, E=66862, F=30531, G=265196  fmt #,##0
[36] B="Management Fee"
    C:G  entered values: C=580507, D=470514, E=1178459, F=150090, G=2379570  fmt #,##0
[37] A="Overheads"
    C:G  entered values: C=658556, D=560269, E=1245321, F=180620, G=2644767  fmt #,##0
[39] A="TOTAL ESTIMATED COST"
    C:G  entered values: C=5418069, D=4391462, E=10998955, F=1400837, G=22209323  fmt #,##0
[43] A="Information below added by GiveWell"
[45] B="Other costs" | C="Value" | D="Source"
[46] B="In-kind contribution of SPAQ for use in Zamfara, Nigeria from PMI" | D="Malaria Consortium, Summary Narrative Report 2019" [note]
    C  entered values: C=880000  fmt "$"#,##0
[47] B="Operational costs of implementing SMC in five LGAs in Jigawa, Nigeria from DFID" | D="Malaria Consortium, Summary Narrative Report 2019" [note]
    C  entered values: C=204133  fmt "$"#,##0
[48] B="In-kind contribution of vitamin A capsules for implementation research in Nigeria from Vitamin Angels" | D="Malaria Consortium, Summary Narrative Report 2019" [note]
    C  entered values: C=1760  fmt "$"#,##0
[49] B="Estimate of government contributions (as a percentage of total recurrent costs)" | D="Percentage of total recurrent costs (excluding research and overheads) that were government contributions in 2015 and 2016, the years in which the ACCESS-SMC project commissioned a full costing analysis. We did not request estimates of government contributions from 2017 or 2018 or of "start-up costs" vs. "recurrent costs" for 2017 or 2018 as our understanding is that this data was not collected ag…"
    C  ='Source 2017 ACCESS-SMC and Give'!B23   <- as written in C49  fmt 0.0%
        values: C=0.1179251792
[50] B="Estimate of government contributions" | D="Calculation"
    C  =sum(G7,G12,G14,G24,G33)/(1-C49)-sum(G7,G12,G14,G24,G33)   <- as written in C50  fmt "$"#,##0
        values: C=2590464.74
[51] B="Total cost, including overheads and government contributions" | D="Calculation"
    C  =sum(G39,C46:C48,C50)   <- as written in C51  fmt "$"#,##0
        values: C=25885680.74
[54] B="Combination of costs reported by Malaria Consortium and other costs (added by GiveWell)"
[55] C="Burkina Faso" | D="Chad" | E="Nigeria"
[56] B="In-country costs covered by Malaria Consortium"
    C:E  =C39   <- as written in C56  fmt "$"#,##0
        values: C=5418069, D=4391462, E=10998955
[57] B="Above-country costs allocation, including above-country overhead costs (weighted by in-country costs)"
    C:E  =$F$39*(C56/sum($C$56:$E$56))   <- as written in C57  fmt "$"#,##0
        values: C=364746.9366, D=295635.2737, E=740454.7897
[58] B="Total costs attributed to Malaria Consortium"
    C:E  =sum(C56:C57)   <- as written in C58  fmt "$"#,##0
        values: C=5782815.937, D=4687097.274, E=11739409.79
[59] B="Costs covered by other philanthropic actors"
    C:D  entered values: C=0, D=0  fmt "$"#,##0
    E  =sum(C46:C48)   <- as written in E59  fmt "$"#,##0
        values: E=1085893
[60] B="Total government contributions (weighted by in-country costs)"
    C:E  =$C$50*(C56/sum($C$56:$E$56))   <- as written in C60  fmt "$"#,##0
        values: C=674499.6585, D=546696.548, E=1369268.533
[61] B="Total costs"
    C:E  =sum(C58:C60)   <- as written in C61  fmt "$"#,##0
        values: C=6457315.595, D=5233793.822, E=14194571.32
```
