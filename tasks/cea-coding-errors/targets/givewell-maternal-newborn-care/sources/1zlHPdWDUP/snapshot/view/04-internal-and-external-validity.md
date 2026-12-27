# Internal and external validity

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Internal validity"
[2] C="Outcome" | D="IV adjustment" | E="Rationale"
[3] C="Neonatal mortality" | E="We've put weight on 7 efficacy trials for the effect size on neonatal mortality. We haven't reviewed the quality of these studies in depth. Provisionally, we see this evidence as moderately strong since it is based on 7 trials with reasonably consistent results, there's supporting evidence from non-experimental studies, and the mechanism is plausible. Moreover, because mortality is an objective me…"
    D  entered values: D=0.8  fmt 0%
[4] C="Stillbirths" | E="Evidence base is smaller than for neonatal mortality (we've put weight on 4 studies rather than 7)."
    D  entered values: D=0.75  fmt 0%
[5] C="Maternal mortality" | E="Only 3 trials reporting effect on maternal mortality, with one study underpowered. High heterogeneity in effect sizes. Publication bias seems particularly likely for maternal mortality results, since only a relatively small proportion of all the studies on maternal and neonatal care actually report maternal mortality outcomes. On the other hand, there is some supporting evidence coming from additi…"
    D  entered values: D=0.6  fmt 0%
[7] A="External validity"
[8] B="Category" | C="Mediator" | D="EV adjustment" | E="Rationale"
[9] A="Neonatal mortality and stillbirths"
[10] B="Population characteristics" | C="Prevalence of neonatal mortality" | E="Burden is explicitly incorporated into CEA. It's possible that the % effect size may differ in settings with higher baseline mortality rates. We don't adjust for that here since baseline mortality rates don't seem to be correlated with the percentage effect size among the studies we've reviewed, but the baseline mortality rates also don't vary that much across the studies."
    D  entered values: D=1
[11] C="Observable population characteristics that influence responsiveness to intervention" | E="No obvious relevant observable mediators."
    D  entered values: D=1
[12] C="Unobservable population characteristics" | E="No obvious unobservables to adjust for. But this could include things like: proportion of deliveries happening in facilities could cause some kind of selection effect in the facility delivery outcomes (we haven't checked what proportion of deliveries are in facilities in the settings of the trials)."
    D  entered values: D=1
[14] B="Intervention characteristics" | C="Quality of implementation" | E="Seven efficacy trials. Quality of implementation likely higher in RCTs than in real-world settings, especially for a somewhat complex package of interventions like this."
    D  entered values: D=0.85
[15] C="Basic characteristics of intervention (e.g. dosage, treatment model, duration)" | E="This is a major uncertainty, as the program components vary across trials. Our guess is that we are most likely to fund programs similar to that studied in the Ghana trial; this is already accounted for in the weighting of the studies, but we may need to adjust additionally for this as we learn more about the details of real-world programs. In addition, the theory of LDHF is that it should be more…"
    D  entered values: D=1
[18] B="Environmental characteristics" | C="Environmental interaction effects" | E="The resources of the health facilities in which the trials took place may affect the impact that the intervention can have. We would guess that the facilities in these trials are generally better equipped than the average facility that a program we'd fund would support (especially if we're thinking of the opportunity to expand to all facilities where deliveries take place across a country). In mor…"
    D  entered values: D=0.9
[19] C="Unobservable population characteristics (e.g., selection of study sites)" | E="No obvious unobservables in environment to adjust for. This could include things like: representation across rural/urban settings."
    D  entered values: D=1
[21] C="Overall"
    D  =product(D10:D19)   <- as written in D21  fmt 0%
        values: D=0.765
[23] A="Maternal mortality"
[24] C="Overall" | E="High heterogeneity may partially reflect more variance in effect sizes achieved in different settings. We're uncertain about how intensively real-world programs we'd consider funding will focus on obstetric emergencies compared to the studies included."
    D  entered values: D=0.6  fmt 0%
```
