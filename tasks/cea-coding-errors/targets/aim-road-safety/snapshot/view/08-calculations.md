# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Seat belts - improved law"
[2] A="Expected seat-belt wearing rate"
[3] A="Source" | B="Seat-belt wearing rate" | C="Weighting" | D="Description"
[4] A="Egypt (2003) - drivers and front seat occuptants"
    B:C  entered values: B=0.7, C=0.45  fmt 0%
[5] A="Rear seat belt occupants in other countries whose enforcement is rated as 7"
    B  entered values: B=0.518  fmt 0.00%
    C  entered values: C=0.2  fmt 0%
[6] A="Discounted Egypt seat-belt wearing rate" | D="Seat-belt wearing rate for rear seat occupants appears to be lower than for drivers and front seat occupants in other countries whose enforcement is rated as 7"
    B  =0.7-0.346   <- as written in B6  fmt 0.00%
        values: B=0.354
    C  entered values: C=0.35  fmt 0%
[7] B="Weighted average"
    C  =(B4*C4)+(B5*C5)+(B6*C6)   <- as written in C7  fmt 0%
        values: C=0.5425
[9] A="Ongoing cost of road traffic safety enforcement for government"
[10] A="Source" | B="Estimated annual cost" | C="Description"
[11] A="https://injuryprevention.bmj.com/content/injuryprev/11/2/102.full.pdf - Page 1/4" | C="- The costs of a one year enhanced seatbelt enforcement program in eThekwini, South Africa would be modest at around US$300,000. - ~5.28% of South Africa's population live in eThekwini (World Population Review) - 9,600,412 cars registered in South Africa (source) -> assume 506,580 registered in eThekwini - 4,966,129 cars registered in Egypt (WHO 2018 report) - 9.8x more cars registering in Egypt -…"
    B  =300000*9.8   <- as written in B11  fmt [$$]#,##0.00
        values: B=2940000
[12] A="https://www.erieri.com/salary/job/traffic-sergeant/egypt" | C="Assuming the same number of additional traffic sergeants are needed as in South Africa - 10 additional officers needed in eThekwini * 9.8 for the proportion of more vehicles in Egypt - Annual salary of traffic sergeant in Egypt is EGP 117,217 (source)"
    B  =9310.19*10*9.8   <- as written in B12  fmt [$$]#,##0.00
        values: B=912398.62
[13] A="https://www.who.int/roadsafety/publications/Seat-beltsManual_EN.pdf - Page 176/228" | C="- The costs of a one year intervention focused on seatbelt use in Guangzhou, China is ~US$221,500 - ~0.94% of China's population live in Guangzhou (World Population Review) - 294,694,457 vehicles registered in China (WHO 2018 report) -> assume 2,780,388 registered in Guangzhou - 4,966,129 cars registered in Egypt (WHO 2018 report) - ~1.79x more cars registering in Egypt -> 1.79x the cost for seatb…"
    B  =221500*1.79   <- as written in B13  fmt [$$]#,##0.00
        values: B=396485
[14] A="Average"
    B  =AVERAGE(B11:B13)   <- as written in B14  fmt [$$]#,##0.00
        values: B=1416294.54
[16] A="Seat belts - new law"
[17] A="Expected seat-belt wearing rate"
[18] A="Source" | B="% wearing" | C="Weighting" | D="Description"
[19] A="Seat belt wearing rate in other countries whose enforcement is rated 4 - front seat" | D="Mexico rated the enforcement of their speed limits and helmet laws a 4/10"
    B  entered values: B=0.6865714286  fmt 0.00%
    C  =50%*75%   <- as written in C19  fmt 0.00%
        values: C=0.375
[20] A="Seat belt wearing rate in other countries whose enforcement is rated 7 - front seat" | D="Mexico rated the enforcement of their drink-driving law as 7/10"
    B  entered values: B=0.827227451  fmt 0.00%
    C  =50%*25%   <- as written in C20  fmt 0.00%
        values: C=0.125
[21] A="Seat belt wearing rate in other countries in North America - front seat"
    B:C  entered values: B=0.6311666667, C=0  fmt 0.00%
[22] A="Based on "Expected increase in seat-belt usage after law introduced" below"
    B  ='Seat belts - New law'!B15+'Seat belts - New law'!B16   <- as written in B22  fmt 0%
        values: B=0.79
    C  entered values: C=0.5  fmt 0%
[23]
    C  =(B19*C19)+(B20*C20)+(B21*C21)+(B22*C22)   <- as written in C23  fmt 0%
        values: C=0.7558677171
[25] A="Source" | B="% wearing" | C="Weighting" | D="Description"
[26] A="Expected seat belt wearing rate based on proportion of current front:rear seat-belt wearing rate" | D="Calculation: 73% * (49%/6%)"
    B:C  entered values: B=0.08981103299, C=0.5  fmt 0.00%
[27] A="Seat belt wearing rate in other countries whose enforcement is rated 4 - rear seat" | D="Mexico rated the enforcement of their speed limits and helmet laws a 4/10"
    B  entered values: B=0.2273333333  fmt 0.00%
    C  =2/6   <- as written in C27  fmt 0.00%
        values: C=0.3333333333
[28] A="Seat belt wearing rate in other countries whose enforcement is rated 7 - rear seat" | D="Mexico rated the enforcement of their drink-driving law as 7/10"
    B  entered values: B=0.5180625  fmt 0.00%
    C  =1/6   <- as written in C28  fmt 0.00%
        values: C=0.1666666667
[29] A="Seat belt wearing rate in other countries in North America - rear seat"
    B:C  entered values: B=0.4172, C=0  fmt 0.00%
[30]
    C  =(B26*C26)+(B27*C27)+(B28*C28)+(B29*C29)   <- as written in C30  fmt 0%
        values: C=0.2070270443
[32] A="Expected increase in seat-belt usage after law introduced" | B="Estimated pp increase"
[33] A="https://www.easst.co.uk/wp-content/uploads/2019/04/EASST-10-year-impact-report-web-1.pdf - Page 15/42"
    B  entered values: B=0.13  fmt 0%
[34] A="https://web.stanford.edu/~leinav/pubs/RESTAT2003.pdf - Page 2/16"
    B  entered values: B=0.22  fmt 0%
[35] A="https://www.pacts.org.uk/wp-content/uploads/Final-Full-Web-Version-16.05.2019.pdf - Page 17/85"
    B  entered values: B=0.55  fmt 0%
[36] A="https://www.pacts.org.uk/wp-content/uploads/Final-Full-Web-Version-16.05.2019.pdf - Page 17/85"
    B  entered values: B=0.3  fmt 0%
[37]
    B  =AVERAGE(B33:B36)   <- as written in B37  fmt 0%
        values: B=0.3
[38] A="Child restraints - new law"
[39] A="Expected use of child restraints after law introduced"
[40] A="https://docs.google.com/spreadsheets/d/1J7aIljnUgz6tZ0fohdkik8EQEXrJPpKL0RCYDipyVbU/edit#gid=0"
    B  entered values: B=0.4229  fmt 0.00%
[42] A="Expected usage after law introduced if seats provided"
[43] A="Source" | B="Change in use"
[44] A="https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004334.pub2/epdf/full - Page 21/31" | C="2.34x"
    B  =B40*2.34   <- as written in B44  fmt 0.00%
        values: B=0.989586
[45] A="https://www.fiafoundation.org/media/597506/fiaf-annual-report-2018.pdf - Page 30/33" | C="8% increase in permanent use following distribution (and education) campaign, and 7% increase in use of the frequency 2-3 days/week - ~11% increase in use"
    B  =B40+0.11   <- as written in B45  fmt 0%
        values: B=0.5329
[46]
    B  =AVERAGE(B44:B45)   <- as written in B46  fmt 0%
        values: B=0.761243
[48] A="Cost of child seat"
[49] A="https://children.costhelper.com/car-seat.html#:~:text=Experts%20recommend%20starting%20with%20an,convertible%20seats%20%2450%2D%24290."
    B  =AVERAGE(30,180)   <- as written in B49
        values: B=105
[50] A="https://thensmc.com/resources/showcase/increasing-child-restraint-use-motor-vehicles"
    B  entered values: B=46
[51] A="https://www.thecarconnection.com/tips-article/1087289_how-much-do-child-car-seats-cost"
    B  =AVERAGE(71,99,75,213,100,200,126,230,148,286,440,69,82,89,160,90,152,275,330,139,161,154,184,43,52,150,216,182,239,219,280,250,300,263,300)   <- as written in B51
        values: B=181.9142857
[52] A="https://www.babysafechildrestraints.com.au/child-restraints-price-list/"
    B  entered values: B=50
[53] A="https://www.fiafoundation.org/media/597506/fiaf-annual-report-2018.pdf"
    B  =AVERAGE(177.17,413.4)   <- as written in B53
        values: B=295.285
[54]
    B  =AVERAGE(B49:B53)   <- as written in B54
        values: B=135.6398571
[56] A="Drink driving"
[57] A="Reducing BAC from 0.1g/dl to 0.05g/dl may contribute to a reduction of 6-18% in alcohol-related road traffic fatalities Therefore we have: 0.1->0.05 = 12% 0.09->0.05 = 9.6% 0.08->0.05 = 7.2% 0.07->0.05 = 4.8% 0.06->0.05 = 2.4% https://www.who.int/publications/i/item/9789241565684 We have assumed Indonesian drivers have an average BAC of 0.08 for the general population as is the case for countries …"
    B  entered values: B=0.072  fmt 0.00%
[58] A="https://www.racfoundation.org/assets/rac_foundation/content/downloadables/saving_lives_by_lowering_legal_drink-drive_limit_Allsop_December_2015.pdf" | C="Also assumes an average BAC of 0.08. “In conclusion, it is estimated here that, in round figures, lowering the BAC limit from 80 to 50 at the beginning of 2010 would, over the four years 2010–13, in every year have saved about 25 lives and saved about 95 people from being seriously injured.” Based on this calculation, and using data on those killed and seriously injured in England and Wales in 201…"
    B  entered values: B=0.1042  fmt 0.00%
[59] A="https://www.racfoundation.org/assets/rac_foundation/content/downloadables/saving_lives_by_lowering_legal_drink-drive_limit_Allsop_December_2015.pdf" | C="Also assumes an average BAC of 0.08. “In conclusion, it is estimated here that, in round figures, lowering the BAC limit from 80 to 50 at the beginning of 2010 would, over the four years 2010–13, in every year have saved about 25 lives and saved about 95 people from being seriously injured.” Based on this calculation, and using data on those killed and seriously injured in England and Wales in 201…"
    B  entered values: B=0.0766  fmt 0.00%
[60]
    B  =AVERAGE(B57:B59)   <- as written in B60  fmt 0.00%
        values: B=0.08426666667
[62] A="Speed limits"
[63] A="Cost of speed bumps" | B="Cost per speed bump" | C="Total cost per speed bump over 30 years - A speed bump is assumed to last 10 years before it must be reconstructed (source)"
[64] A="https://www.radarsign.com/affordable-speed-bumps-costly/"
    B  entered values: B=3500
    C  =B64*3   <- as written in C64
        values: C=10500
[65] A="https://web.archive.org/web/20070320152041/http://www.ite.org/traffic/hump.htm"
    B  entered values: B=2000
    C  =B65*3   <- as written in C65
        values: C=6000
[66] A="https://findanyanswer.com/how-much-do-asphalt-speed-bumps-cost"
    B  entered values: B=2600
    C  =B66*3   <- as written in C66
        values: C=7800
[67] A="https://link.springer.com/article/10.1186/1478-7547-4-2#Tab1"
    B  entered values: B=1000
    C  =B67*3   <- as written in C67
        values: C=3000
[68] A="https://www.businessinsider.co.za/how-high-speed-bumps-should-be-in-south-africa-and-how-much-they-cost-2019-10"
    B  entered values: B=1350
    C  =B68*3   <- as written in C68
        values: C=4050
[69] A="http://guide.saferoutesinfo.org/engineering/speed_humps.cfm"
    B  entered values: B=2500
    C  =B69*3   <- as written in C69
        values: C=7500
[70]
    C  =AVERAGE(C64:C69)   <- as written in C70
        values: C=6475
```
