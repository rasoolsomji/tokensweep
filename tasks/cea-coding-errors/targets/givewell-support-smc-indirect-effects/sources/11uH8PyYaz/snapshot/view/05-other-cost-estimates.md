# Other cost estimates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] C="Other estimates of cost per child treated in the literature"
[2] A="Note: all of the below are presented as cost per fully dosed child for 4 cycles of treatment. We have not closely vetted the studies underlying the analyses; we merely provide these as a point of comparison. We included all analyses of cost per child treated that we have seen, but we do not know if the below is comprehensive of all relevant studies."
[4] A="Study" | B="Estimate" | C="Description" | D="Source"
[5] A="Nonvignon et al. 2016" | C="Total economic cost from provider's perspective for 4 doses, in USD 2015, was $9.66. We inflated this cost to 2016 USD. We used http://www.in2013dollars.com/2015-dollars-in-2016?amount=9.66 ." | D=""The (average) financial cost per fully dosed child (four rounds of SMC) for the Region was US$9.66 (95 % CI 7.46–14.21), ranging from US$4.61 in Wa East to US$26.14 in Sissala West (Fig. 3)." Pg. 7, Nonvignon et al. 2016"
    B  entered values: B=9.78  fmt "$"#,##0.00
[6] A="Bojang et al. 2011." | C="Total economic cost per dose in 2010 USD (as delivered by community health workers) was $1.63. We inflated that cost to 2016 USD and multiplied by 4 to get an estimate of the cost for 4 months of coverage. 2010 USD $1.63 -> 2016 USD $1.78. See http://www.in2013dollars.com/2010-dollars-in-2016?amount=1.63 ." | D=""At between US$3.47 (using trekking teams) and US$1.63 (using VHWs), the annual economic cost of delivering at least the first dose of each treatment of IPTc under trial conditions are comparable to the range of the costs associated with delivering other malaria interventions. For example, the costs per year of protection in US$ 2008 are reported to be US$1.46–US$4.00 for ITNs [36], US$3.62–US$6.0…"
    B  =1.78*4   <- as written in B6  fmt "$"#,##0.00
        values: B=7.12
[7] A="Patouillard et al. 2011." | C="Total economic costs to receive all 3 doses of all 4 courses delivered by village health workers was $7.56 USD. We were not able to tell which year these dollar figures came from, so we assumed they were from 2011 and inflated them to 2016 dollars, leading the estimate to be $8.03. See http://www.in2013dollars.com/2011-dollars-in-2016?amount=7.56 ." | D=""The economic cost per child receiving at least the first dose of all 4 courses was US$4.58 when IPTc was delivered by VHWs, US$4.93 by OPD nurses and US$ 5.65 by EPI nurses. The unit economic cost of receiving all 3 doses of all 4 courses was US$7.56 and US$8.51 when IPTc was delivered by VHWs or facility-based nurses respectively. The main cost driver for the VHW delivery was supervision, reflec…"
    B  entered values: B=8.03  fmt "$"#,##0.00
[8] A="Ross et al. 2011" | C="Estimated total cost per dose for seasonal "ASAQ" (a different drug regimen of artesunate and amodiaquine) was 0.97 in USD 2009. See Table 3, Pg. 4, Ross et al. 2011. We inflate to 2016 dollars and multiply by 4 to see the cost for 4 doses. See http://www.in2013dollars.com/2009-dollars-in-2016?amount=0.97 ." | D="See Table 3, Pg. 4, Ross et al. 2011."
    B  =1.08*4   <- as written in B8  fmt "$"#,##0.00
        values: B=4.32
[9] A="CHAI analysis 2013" | C="Cost of providing four months of SMC in Kano state, Nigeria, in 2013. See description in source cell. We have not been able to access this analysis ourselves. We inflated 6.10 in 2013 USD to 2016 USD. See http://www.in2013dollars.com/2013-dollars-in-2016?amount=6.10 ." | D=""An analysis by the Clinton Health Access Initiative (CHAI) of the costs of four months of SMC in Kano State, Nigeria, in 2013 estimated a total cost of USD 6.10 per child for door- to-door distribution." Pg. 30, Multi-country cost analysis ACCESS-SMC. We have not been able to access the underlying CHAI cost estimates ourselves."
    B  entered values: B=6.25  fmt "$"#,##0.00
[10] A="Conteh et al. 2010" | C="Economic unit cost to provide 4 months of coverage in Ghana with amodiaquine and artesunate. We use the "AQ & AS Bimonthly" cost estimate of $10.67 (US$2008) and then multiply by 0.66 to get 4 months of coverage instead of 6. See Table 2, Pg. 4, Conteh et al. 2010. For conversation to 2016 dollars, see http://www.in2013dollars.com/2008-dollars-in-2016?amount=7.04 ." | D=""At between US$8.19 and US$14.79 the annual cost of delivering at least the first one dose of each course of IPTc under trial conditions is higher than that of other interventions designed to protect children against malaria. However, when the unit costs are scaled up to a district wide level, costs of delivery fall to between US$1.86 and US$4.33 per child; these costs are within the range of the …"
    B  =(10.67*0.66)*(1.0131)^8   <- as written in B10  fmt "$"#,##0.00
        values: B=7.814962129
[11] A="Cost analysis of the seasonal malaria chemoprevention project in Katsina state, Nigeria" | C="Total economic cost per child covered for four cycles in Katsina state, Nigeria in 2014, including start-up, design and service delivery costs. We inflated the cost to 2016 dollars from 2014 dollars. See http://www.in2013dollars.com/2014-dollars-in-2016?amount=5.46 ." | D="We use the most conservative cost estimate, which includes "start-up, design and service delivery costs." Our understanding is that this estimate includes research costs as well. See Scenario A, Table 8, Pg. 25, Cost analysis of the seasonal malaria chemoprevention project in Katsina state, Nigeria. Another relevant quote for a more optimistic estimate in the paper: "The total cost per child fully…"
    B  entered values: B=5.51  fmt "$"#,##0.00
[12] A="ACCESS-SMC multi-country cost analysis, August 2016 (the cost analysis on which our cost estimates are largely based, though we significantly adjust the cost numbers)" | C="Total cost for four cycles of SMC, using administrative coverage figures to determine coverage rates. A range of country estimates are provided. For simplicity, we took the average cost and inflated it to 2016 dollars from 2015 dollars. See http://www.in2013dollars.com/2015-dollars-in-2016?amount=4.52 ." | D=""The weighted average recurrent cost was US $1.07 per cycle or US $4.27 for four cycles." Pg. 30, ACCESS-SMC multi-country cost analysis, January 2017."
    B  entered values: B=4.27  fmt "$"#,##0.00
[15] C="More details from Malaria Consortium's cost analysis of the SMC project in Katsina state, Nigeria"
[17] A="Table 4: Cost of SMC disaggregated by project phase and cost type"
[18] A="Phase" | B="Cost type" | D="Total"
[19] B="Financial" | C="Economic"
[20] A="Design" | C="-"
    B,D  entered values: B=120287.96, D=120287.96  fmt "$"#,##0.00
[21] A="Start-Up" | C="-"
    B,D  entered values: B=308096.39, D=308096.39  fmt "$"#,##0.00
[22] A="Service Delivery"
    B:C  entered values: B=906768.53, C=183299.94  fmt "$"#,##0.00
    D  =B22+C22   <- as written in D22  fmt "$"#,##0.00
        values: D=1090068.47
[23] A="Totals"
    B  =sum(B20:B22)   <- as written in B23  (pattern 1 of 3 in this row)  fmt "$"#,##0.00
        values: B=1335152.88
    C  =C22   <- as written in C23  (pattern 2 of 3 in this row)  fmt "$"#,##0.00
        values: C=183299.94
    D  =sum(B23:C23)   <- as written in D23  (pattern 3 of 3 in this row)  fmt "$"#,##0.00
        values: D=1518452.82
[25] A="Source: Pg. 20, Cost analysis of the seasonal malaria chemoprevention project in Katsina state, Nigeria"
[27] A="Table 5: Percentage contribution of cost categories to the total economic cost"
[28] A="Cost category" | B="% cost in 2013" | C="% cost in 2014"
[29] B="Total number of children covered = 487,354" | C="Total number of children covered = 1,112,330"
[30] A="Communication"
    B:C  entered values: B=0.0046, C=0.01  fmt 0.0%
[31] A="Supervision"
    B:C  entered values: B=0.005, C=0.024  fmt 0.0%
[32] A="Distribution costs"
    B:C  entered values: B=0.002, C=0.005  fmt 0.0%
[33] A="Meetings"
    B:C  entered values: B=0.005, C=0.007  fmt 0.0%
[34] A="International Travel"
    B:C  entered values: B=0.011, C=0.006  fmt 0.0%
[35] A="Overheads"
    B:C  entered values: B=0.02, C=0.034  fmt 0.0%
[36] A="Procurement"
    B:C  entered values: B=0.313, C=0.412  fmt 0.0%
[37] A="Opportunity Cost"
    B:C  entered values: B=0.035, C=0.07  fmt 0.0%
[38] A="Domestic Travel"
    B:C  entered values: B=0.088, C=0.058  fmt 0.0%
[39] A="TA"
    B:C  entered values: B=0.108, C=0.075  fmt 0.0%
[40] A="Training"
    B:C  entered values: B=0.141, C=0.114  fmt 0.0%
[41] A="HR"
    B:C  entered values: B=0.266, C=0.187  fmt 0.0%
[42] A="Total"
    B  entered values: B=1  fmt 0.0%
    C  entered values: C=1  fmt 0%
[44] A="Source: Pgs. 20-21, Cost analysis of the seasonal malaria chemoprevention project in Katsina state, Nigeria"
[46] A="Total economic cost per child covered for four cycles in Katsina state, Nigeria in 2014, including start-up, design and service delivery costs. We inflated the cost to 2016 dollars from 2014 dollars. See http://www.in2013dollars.com/2014-dollars-in-2016?amount=5.46 ."
[47] A="Scenario" | B="Total economic cost" | C="Economic cost per child (per round of four cycles) acceptably covered (2014)"
[48] A="Scenario A: Total economic cost for SMC delivery including start-up, design and service delivery costs"
    B:C  entered values: B=1518452.82, C=5.46  fmt "$"#,##0.00
[49] A="Scenario B: Total economic cost for SMC delivery excluding research related costs"
    B:C  entered values: B=1230021.11, C=4.89  fmt "$"#,##0.00
[50] A="Scenario C: Total economic costs excluding design, start-up and research related costs"
    B:C  entered values: B=801636.76, C=3.35  fmt "$"#,##0.00
[52] A="Source: Pgs. 24-25, Cost analysis of the seasonal malaria chemoprevention project in Katsina state, Nigeria"
```
