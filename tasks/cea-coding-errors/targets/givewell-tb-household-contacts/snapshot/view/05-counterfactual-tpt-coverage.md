# Counterfactual TPT coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Bihar" | C="Uttar Pradesh" | D="Sources" | E="Notes"
[2] A="TPT initiations by under-5 household contacts (HHCs) of bacteriologically confirmed PTB index patients in districts not supported by a Global Fund-supported project which we believe temporarily boosted TPT initiation rates" | D="Estimates provided by experts with extensive implementation experience"
    B:C  entered values: B=4817, C=36389  fmt #,##0
[3] A="Number of eligible under-5 HHCs of bacteriologically and clinically confirmed PTB index cases in districts not supported by a Global Fund-supported project which we believe temporarily boosted TPT initiation rates" | D="Estimates provided by experts with extensive implementation experience" | E=""Eligible" children are HHCs under 5 that screen negative for TB disease based on symptoms during the health worker's household visit, or who screen positive for TB disease and then test negative after being referred to a facility."
    B:C  entered values: B=62063, C=159022  fmt #,##0
[4] A="TPT initiations for under-5 HHCs of bacteriologically confirmed PTB index patients as % of eligible under-5 HHCs of all PTB index cases in districts not supported by a Global Fund-supported project which we believe temporarily boosted TPT initiation rates" | D="Calc" | E="TPT initiations are only reported at a district level for bacteriologically confirmed contacts, but we are estimating the counterfactual TPT coverage rate among under-5 HHCs of both bacteriologically and clinically confirmed PTB index patients because both of these cohorts would be targeted in this type of program. For this reason, we first estimate counterfactual TPT coverage among under-5 HHCs o…"
    B:C  =B2/B3   <- as written in B4  fmt 0%
        values: B=0.07761468186, C=0.2288299732
[5] A="TPT initiations by HHCs of bacteriologically confirmed PTB index patients" | D="India TB Report 2023, Figure 5.2, p.53" | E="We use national estimates in the absence of state-specific estimates"
    B  entered values: B=812311  fmt #,##0
[6] A="TPT initiations by HHCs of clinically confirmed PTB index patients" | D="India TB Report 2023, Figure 5.2, p.53" | E="We use national estimates in the absence of state-specific estimates"
    B  entered values: B=369085  fmt #,##0
[7] A="Adjustment to include TPT initiations for under-5 HHCs of clinically diagnosed PTB index patients" | D="Calc"
    B  =sum(B5:C6)/B5-1   <- as written in B7  fmt 0%
        values: B=0.4543641536
[8] A="Proportion of targeted districts that were supported by a Global Fund-supported project which we believe temporarily boosted TPT initiation rates" | D="Reports from implementer" | E="As a rough approximation, we assume that the number of notifications in districts supported by the Global Fund-supported project is similar to the number in districts not supported by this project, such that we can use the number of districts rather than the number of notifications for this calculation"
    B  =7/26   <- as written in B8  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.2692307692
    C  =15/47   <- as written in C8  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3191489362
[9] A="Upward adjustment to coverage in districts that received support from the Global-Fund-supported project, relative to districts that did not receive support from this project, after the conclusion of the project" | D="Assumption" | E="Based on conversations with implementer, our best guess is that following the conclusion of the Global Fund-supported project, TPT coverage in districts supported by this project will revert mostly but not completely to the level in districts that were not supported by this project. We assume TPT coverage will be 20% higher in districts that received support from this project compared to those tha…"
    B:C  entered values: B=0.2, C=0.2  fmt 0%
[10] A="2022 TPT initiation rate for under-5 HHCs of all notified PTB index patients, with higher coverage in districts that received support from the Global Fund-supported project" | D="Calc" | E="This is just an intermediate calculation step"
    B  =B4*(1+B7)*(1-B8)+B4*(1+B7)*B8*(1+B9)   <- as written in B10  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.1189581655
    C  =C4*(1+B7)*(1-C8)+C4*(1+B7)*C8*(1+C9)   <- as written in C10  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3540447982
[11] A="TPT initiation rate annual growth rate" | D="Assumption" | E="Implementer staff informed us that their best guess, given knowledge of timing of current programming and TPT coverage data quality, is a growth rate of 5-10% per year. We've adjusted these estimates upwards to put some weight on the possibility that the growth in TPT coverage reported in the 2023 India TB Report (p. 53, Figure 5.2) continues (note that Figure 5.2 includes all HHCs, not just under…"
    B:C  entered values: B=0.3, C=0.1  fmt 0%
[12] A="2025 TPT initiation rate for under-5 HHCs of all notified PTB index patients"
    B:C  =B10*(1+B11)^3   <- as written in B12  fmt 0%
        values: B=0.2613510897, C=0.4712336264
[13] A="2026 TPT initiation rate for under-5 HHCs of all notified PTB index patients"
    B:C  =B12*(1+B11)   <- as written in B13  fmt 0%
        values: B=0.3397564166, C=0.5183569891
[14] A="Percentage point change between 2026 and 2025"
    B:C  =B13-B12   <- as written in B14  fmt 0%
        values: B=0.0784053269, C=0.04712336264
```
