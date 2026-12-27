# EV adjustments

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Category" | B="Mediator" | C="Reasoning" | D="EV adjustment"
[2] A="Population characteristics" | B="Prevalence of maternal syphilis" | C="Explicitly incorporated into CEA." [note]
    D  entered values: D=1
[3] B="Baseline rates of stillbirths, preterm birth, and neonatal mortality" | C="The baseline APO rates don’t seem to be correlated with the rates among infected women across the studies included, suggesting that any relationship between the baseline rates and the rates among women with syphilis is relatively weak."
    D  entered values: D=1
[4] B="Observable population characteristics that influence responsiveness to intervention" | C="I can’t think of relevant observable mediators here."
    D  entered values: D=1
[5] B="Unobservable population characteristics" | C="Unclear which direction this goes. Studies varied in sample selection and representation across rural and urban settings. The high consistency across studies in Blencowe et al. 2011 suggests that these unobservable factors may not play a huge role in mediating the treatment effect." [note]
    D  entered values: D=1
[6] A="Intervention characteristics" | B="Quality of implementation" | C="In naturalistic settings, so no need to adjust for being implemented with higher quality than in clinics."
    D  entered values: D=1
[7] B="Test performance" | C="Adjusted explicitly for the difference in diagnostic performance between tests used in the evidence base and those that Evidence Action plans to use." [note]
    D  entered values: D=1
[8] B="Timing of screen and treat" | C="No particular reason to believe women were treated earlier or later than they would be in Liberia."
    D  entered values: D=1
[9] B="Treatment dosage" | C="Dosage and number of injections will be the same as in the studies."
    D  entered values: D=1
[10] A="Environmental characteristics" | B="Environmental interaction effects" | C="The quality of antenatal care that women receive independent of syphilis status might influence the treatment effect. The studies in the meta-analyses are generally either studies from the 1950s conducted in high-income countries or more recent studies conducted in lower- and middle-income countries, yet the results are remarkably consistent across studies. Based on this as well as the nature of t…"
    D  entered values: D=1
[11] B="Unobservable population characteristics (e.g., selection of study sites)" | C="Unclear which direction this goes. Studies varied in sample selection and representation across rural and urban settings. The high consistency across studies in Blencowe et al. suggests that these unobservable factors may not play a huge role in mediating the treatment effect." [note]
    D  entered values: D=1
[13] C="Overall"
    D  =product(D2:D11)   <- as written in D13
        values: D=1
```
