# Comparative cost-effectiveness 

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Back-of-the-envelope calculation: Global Fund marginal cost-effectiveness vs GiveWell cost-effectiveness"
[3] A="Bednets - Mass Campaigns"
[4] A="Average baseline mortality comparison: 2020 GiveWell AMF cost-effectiveness analysis vs. Global Fund marginal" | B="2020 "Overall"" [note] | C="Global Fund marginal" [note] | D="Notes"
[5] A="Baseline 1-59 month-old all-cause mortality in AMF countries before mass distribution of nets (per 1,000 child-years, GBD 2004)"
    B  entered values: B=23.7
    C  =C6/C7   <- as written in C5  fmt 0.00
        values: C=17.92549907
[6] A="1-59 month-old all-cause mortality in AMF countries (per 1,000 child-years, GBD 2017)"
    B:C  entered values: B=12, C=8.71
[7] A="Mortality in AMF contexts today relative to pre-nets baseline"
    B:C  entered values: B=0.51, C=0.4859  fmt 0%
[8] A="Portion of mortality difference attributed to nets"
    B  entered values: B=0.25  fmt 0%
    C  =B8   <- as written in C8  fmt 0%
        values: C=0.25
[9] A="Counterfactual mortality in AMF contexts with no bednet distribution (per 1,000 child-years)"
    B  entered values: B=15  fmt 0.0
    C  =C6+C5*(1-C7)*C8   <- as written in C9  fmt 0.00
        values: C=11.01387477
[10] A="Ratio of expected Global Fund marginal mortality rate to GiveWell "Overall" mortality rate"
    C  =C9/B9   <- as written in C10  fmt 0%
        values: C=0.7342583179
[12] A="Expected Global Fund marginal cost-effectiveness relative to GiveWell cost effectiveness for LLINs" | D="Assumes Global Fund costs are similar to AMF costs for the same intervention"
    B  =C10   <- as written in B12  fmt 0%
        values: B=0.7342583179
[14] A="Bednets - Continuous Distribution (CD)"
[15] A="Adjustments for key differences relative to LLIN cost-effectiveness" | C="Notes"
[16] A="Adjustment for mortality rate differences" | C="Our Global Fund child mortality estimate is based on marginal funding directed toward all vector control interventions for malaria and remains the same across all relevant interventions."
    B  =C10   <- as written in B16  fmt 0%
        values: B=0.7342583179
[17] A="Adjustment for cost differences between CD and mass campaigns" [note] | C="It seems likely that CD costs could be somewhat higher than mass campaigns due to smaller scale. This input is based on one literature source that offered a comparative value that seemed reasonable. However, some CD programs charge for nets, reducing costs. See cell note for more details."
    B  entered values: B=0.75  fmt 0%
[18] A="Percent of recipients already owning enough nets (in absence of CD)" [note] | C="An unsubstantiated guess. These distributions generally occur through antenatal clinics, vaccination visits, and schools and in addition to mass campaigns. Some nets are needed due to new births, other shortfalls of nets, and nets wearing out. Still, CD seems more likely to overallocate nets relative to mass campaigns (which we assume are overallocated by 20%). For example, one new birth likely do…"
    B  entered values: B=0.5  fmt 0%
[19] A="Proportion of "extra" nets distributed that are eventually used, GiveWell CEA "Overall" value" [note]
    B  entered values: B=0.5  fmt 0%
[20] A="Adjustment for preexisting nets, GiveWell CEA "Overall" value" [note]
    B  entered values: B=0.9  fmt 0%
[21] A="Adjustment for additional preexisting nets in CD"
    B  =(1-B18*B19)/B20   <- as written in B21  fmt 0%
        values: B=0.8333333333
[23] A="Expected Global Funding CD cost-effectiveness relative to GiveWell cost effectiveness for LLINs"
    B  =B16*B17*B21   <- as written in B23  fmt 0%
        values: B=0.4589114487
[25] A="Indoor Residual Spraying (IRS)"
[26] A="Rough IRS cost-effectiveness estimate on a "relative to AMF" basis"
[27] A="NOTE: this analysis assumes independent treatment with IRS and LLINs. When used together, joint cost effectiveness will probably be lower, though it's unclear how to attribute that across programs"
[29] A="Cost differences"
[30] A="LLIN cost per person covered, GiveWell cost-effectiveness analysis "Overall"" [note]
    B  entered values: B=2.75  fmt "$"#,##0.00
[31] A="Equivalent coverage years per person, GiveWell cost-effectiveness analysis "Overall"" [note]
    B  entered values: B=1.96
[32] A="LLIN cost per person year of coverage, GiveWell cost-effectiveness analysis "Overall""
    B  =B30/B31   <- as written in B32  fmt "$"#,##0.00
        values: B=1.403061224
[33] A="IRS cost per person year of coverage, PMI 2017 average" [note] | C="Simple average across all PMI IRS treatment countries reported in 2017 report. We assume that IRS happens annually and PMI is reporting an annual cost."
    B  entered values: B=5.73  fmt "$"#,##0.00
[34] A="Ratio of LLIN to IRS costs per person year of coverage"
    B  =B32/B33   <- as written in B34  fmt 0%
        values: B=0.2448623428
[36] A="Benefit differences"
[37] A="Reduction in malaria incidence from LLINs, GiveWell cost-effectiveness analysis" [note] | C="Input from Pryce et al. 2018 Cochrane review."
    B  entered values: B=0.45
[38] A="Reduction in malaria prevalence from IRS relative to no intervention, Pluess 2010 Cochrane review" [note] | C="Main benefit reported in GiveWell's quality of evidence assessment (QEA) and CEA of IRS. The QEA says that country results were variable."
    B  entered values: B=0.14
[39] A="IRS:ITN reinfection ratio in direct comparison, Curtis 1998" [note] | C="Secondary source on benefits from GiveWell QEA of IRS"
    B  entered values: B=1.22
[40] A="Implied IRS protective efficacy, Curtis 1998"
    B  =1-(1-B37)*B39   <- as written in B40  fmt 0.00
        values: B=0.329
[41] A="50/50 average of implied reduction in malaria prevalence from IRS"
    B  =average(B40,B38)   <- as written in B41  fmt 0.00
        values: B=0.2345
[42] A="Country adjustment for disease burden in Global Fund marginal countries relative to AMF countries" | C="An approximation based off of relative total under-5 mortality. It assumes that malaria prevalence and malaria-caused mortality scale with differences in overall mortality."
    B  =C10   <- as written in B42  fmt 0%
        values: B=0.7342583179
[43] A="IRS protective efficacy, adjusted for disease burden"
    B  =B41*B42   <- as written in B43  fmt 0.00
        values: B=0.1721835755
[44] A="Ratio of IRS effect size to LLIN effect size"
    B  =B43/B37   <- as written in B44  fmt 0%
        values: B=0.3826301679
[46] A="Expected IRS cost-effectiveness relative to GiveWell cost-effectiveness for LLINs"
    B  =B34*B44   <- as written in B46  fmt 0%
        values: B=0.09369171935
[48] A="Alternative analyses"
[49] A="IRS is how much less cost-effective than LLINs according to DCP-3?" [note] | C="IRS appears to look quite cost effective according to DCP-3, possibly more cost-effective than nets. We are uncertain about how DCP-3's assumptions differ from our own and if they're evaluating treatment in different areas."
    B  entered values: B=0  fmt 0.00%
[50] A="Weight on DCP-3 results" | C="Currently, we place no weight on the DCP-3 result since GiveWell's current and past analyses of IRS lead us to disagree with the implication that IRS and nets are ~equally cost-effective."
    B  entered values: B=0  fmt 0.00%
[52] A="Final expected IRS cost-effectiveness relative to GiveWell cost-effectiveness for LLINs"
    B  =B50*B49+(1-B50)*B46   <- as written in B52  fmt 0%
        values: B=0.09369171935
```
