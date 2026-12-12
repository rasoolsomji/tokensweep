# NetsIRS

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What is this? Simplified BOTEC of our AMF CEA, updated to account for lower burden in countries where GF operates."
[2] A="Source: GiveWell cost-effectiveness model 2023"
[3] A="Notes: This is a simplified version of our AMF CEA in DRC. The only changes are: i) baseline burden; ii) implementor adjustments; iii) funging adjustments. Aside from these adjustments, the rest of the parameters are the same."
[5] A="Bed nets - campaign distributions"
[6] B="GF countries" | D="Notes"
[7] A="Cost per net" | D="Combined cost per net with multi-year adjustment and children under 5 as a % of the total population covered."
    B  entered values: B=5.85  fmt "$"#,##0.00
[8] A="Number of people covered per net" | D="Current CEA assumption"
    B  entered values: B=2.2
[9] A="Fraction of nets used" | D="Current CEA assumption"
    B  entered values: B=0.63  fmt 0%
[10] A="Equivalent coverage-years for an LLIN over a 36-month distribution" | D="Current CEA assumption"
    B  entered values: B=1.74
[11] A="Percent of population under 5 years old" | D="Current CEA assumption"
    B  entered values: B=0.16  fmt 0%
[12] A="Adjustment for net coverage years lost due to residual nets from previous distributions" | D="Current CEA assumption"
    B  entered values: B=0.97  fmt 0%
[13] A="Cost per u5 covered per year"
    B  =B7/B8/B9/B10/B11/B12   <- as written in B13  fmt "$"#,##0.00
        values: B=15.62973701
[14] A="Baseline mortality risk (per child year)" | D="Figures taken from AMF CEA in DRC (line 62)"
    B  entered values: B=0.008  fmt 0.00%
[15] A="Burden adjustment for GF program areas vs. DRC" | D="This adjustment accounts for the fact that GF programs are not as targeted to high-burden areas as AMF's program in DRC. See Calcs tab for more details."
    B  =Calcs!E145   <- as written in B15  fmt 0%
        values: B=0.8529192172
[16] A="Treatment effect of bed nets on u5 mortality (per child year)" | D="Figures taken from AMF CEA in DRC (line 53)"
    B  entered values: B=0.39  fmt 0%
[17] A="Probability AMF saves a child's life per year"
    B  =B16*B15*B14   <- as written in B17  fmt 0.00%
        values: B=0.002661107958
[18] A="Value assigned to averting a death"
    B  entered values: B=116  fmt #,##0
[19] A="Mortality benefits per child treated"
    B  =B17*B18   <- as written in B19  fmt 0.00
        values: B=0.3086885231
[20] A="Over 5 mortality effects as % of u5"
    B  =936/6262   <- as written in B20  fmt 0.0%
        values: B=0.1494730118
[21] A="Development effects as % of mortality effects"
    B  =3908/6262   <- as written in B21  fmt 0.0%
        values: B=0.624081763
[22] A="Units of value from over 5 mortality effects"
    B  =B19*B20   <- as written in B22  fmt 0.00
        values: B=0.04614060326
[23] A="Units of value from development effects"
    B  =B19*B21   <- as written in B23  fmt 0.00
        values: B=0.1926468777
[24] A="Units of value per $"
    B  =(B19+B22+B23)/B13   <- as written in B24  fmt #,##0.00
        values: B=0.03502784491
[25] A="Initial CE estimates"
    B  =B24/0.003355   <- as written in B25  fmt 0.0
        values: B=10.44049029
[26] A="Implementor level adjustments" | D="We adjust for our relative confidence that funds are used effectively for their intended purpose by implementors. For GiveWell top charities, this adjustment is usually 91-85%. Here we are accounting for slightly lower confidence in GF implementors."
    B  entered values: B=0.7  fmt 0%
[27] A="Intervention level adjustments"
    B  entered values: B=1.48  fmt 0%
[28] A="Leverage and funging adjustments" | D="Guess; it's hard to know how to treat leverage & funging for GF. GF probably crowds out other programs, but comprises a large share of the total funding pool anyway, so assume a fairly high adjustment"
    B  entered values: B=0.9  fmt 0%
[29] A="Bottom-line cost-effectiveness estimates (campaign)"
    B  =B25*B26*B27*B28   <- as written in B29  fmt 0.0
        values: B=9.734713143
[31] A="Bed nets - continuous distributions (CD)"
[32] B="GF countries"
[33] A="Adjustment for cost differences between CD and mass campaigns" [note] | D="It seems likely that CD costs could be somewhat higher than mass campaigns due to smaller scale. This input is based on one literature source that offered a comparative value that seemed reasonable. See cell note for more details."
    B  entered values: B=0.75  fmt 0%
[34] A="Percent of recipients already owning enough nets (in absence of CD)" [note] | D="A guess. These distributions generally occur through antenatal clinics, vaccination visits, and schools and in addition to mass campaigns. Some nets are needed due to new births, other shortfalls of nets, and nets wearing out. Still, CD seems more likely to overallocate nets relative to mass campaigns (which we assume are overallocated by 20%). For example, one new birth likely doesn't imply a nee…"
    B  entered values: B=0.5  fmt 0%
[35] A="Proportion of "extra" nets distributed that are eventually used, GiveWell CEA "Overall" value" [note] | D="We assumed this in a previous CEA; see cell note for more details"
    B  entered values: B=0.5  fmt 0%
[36] A="Adjustment for preexisting nets, GiveWell CEA "Overall" value" [note] | D="We provide a surplus net assumption in our current AMF CEA; it seems fair to account for this when imposing a relative adjustment"
    B  entered values: B=0.97  fmt 0%
[37] A="Adjustment for additional preexisting nets in CD"
    B  =(1-B34*B35)/B36   <- as written in B37  fmt 0%
        values: B=0.7731958763
[38] A="Bottom-line cost-effectiveness estimates (continuous)"
    B  =B29*B33*B37   <- as written in B38  fmt 0.0
        values: B=5.645130044
[40] A="IRS"
[41] A="Notes: these assumptions come from a previous BOTEC GiveWell had written on IRS, which focused on the key differences between IRS and bed nets"
[42] B="GF countries"
[43] A="Cost per u5 covered per year" | D="Assumption made in previous GiveWell BOTEC"
    B  =5.33/0.16   <- as written in B43  fmt "$"#,##0.00
        values: B=33.3125
[44] A="Relative cost-difference of IRS vs. bed nets" | D="Calculation"
    B  =B13/B43   <- as written in B44  fmt 0%
        values: B=0.4691853512
[45] A="Relative efficacy of IRS vs. bednets" | D="Assumption made in previous GiveWell BOTEC"
    B  entered values: B=0.7  fmt 0%
[46] A="Bottom-line CE estimates (IRS)"
    B  =B29*B44*B45   <- as written in B46  fmt 0.0
        values: B=3.197169363
```
