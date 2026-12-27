# Non-experimental studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] G="Effect sizes (RR)"
[2] B="Study" | C="Type of study" | D="Setting" | E="Description of intervention" | F="N" | G="Neonatal mortality" | H="NNM 95% CI (p-value)" | I="Stillbirths" | J="Stillbirths 95% CI (p-value)" | K="Maternal mortality" | L="Other effects"
[3] A="Maternal care"
[4] B="Nelissen et al. 2017" | C="Pre/post" | D="Rural referral hospital in Tanzania" | E="Simulation-based training on management of PPH" | G:J="NR" | K="Underpowered" [note] | L="38% reduction in PPH (from 2.1% to 1.3%)" [note]
    F  =3622+5824   <- as written in F4  fmt #,##0
        values: F=9446
[5] B="Spitzer et al. 2014" | C="Pre/post" | D="Western Kenya" | E="Emergency obstetric and neonatal care training program" | G:K="NR" | L="34% reduction in PPH (from 3.5% to 2.3%, p=0.029)" [note]
    F  =1741+1812   <- as written in F5  fmt #,##0
        values: F=3553
[6] B="Egenberg et al. 2017" | C="Pre/post" | D="Tanzania" | E="Multi-professional, scenario-based training on the prevention and management of PPH" | K="43% (7 deaths before vs. 4 deaths after; p=0.35)" [note] | L="47% drop in whole blood transfusion rates" [note]
    F  entered values: F=3308  fmt #,##0
[7] B="Crofts et al. 2015" | C="Pre/post" | D="Zimbabwe" | E="Onsite obstetric emergencies training programme for maternity staff" | G:J="NR" | K="34% reduction (0.74% pre to 0.49% post)" [note]
    F  =9078+9884   <- as written in F7  fmt #,##0
        values: F=18962
[8] B="Fournier et al. 2008" | C="Pre/post" | D="Mali" | K="RR=0.48 (0.31–0.75)" [note]
    F  entered values: F=48846  fmt #,##0
[9] B="Hounton et al. 2008" | C="Nonrandomized control" | D="Burkina Faso" | F="Unclear" | K="RR=0.70 (0.44–1.11)" [note]
[11] A="LDHF Training"
[12] B="Shikuku et al. 2019" | C="Pre/post with nonrandomized control" | D="Rural Kenya" | E="LDHF of integrated package of maternal/neonatal interventions" [note] | H="P = 0.2313" | J="(p=0.0491)" [note]
    F  =1084+1096   <- as written in F12  (pattern 1 of 2 in this row)  fmt #,##0
        values: F=2180
    G  =0.003/0.005   <- as written in G12  (pattern 2 of 2 in this row)
        values: G=0.6
    I  entered values: I=0.2
[13] B="Atukanda and Conecker 2017" | C="Pre/post" | D="Uganda" | E="LDHF of HMS and HBB interventions" [note] | F="Outcomes reported below" [note]
[14] B="Evans et al. 2018" | E="Peer-assisted learning after HMS (Bleeding after birth) and HBB onsite training, low-dose, high-frequency training and practice on simulators to prevent and treat postpartum hemorrhage and neonatal asphyxia" | H="NR" | J="NR"
    F  entered values: F=15000  fmt #,##0
    G  =1-0.62   <- as written in G14  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: G=0.38
    I  =1-0.34   <- as written in I14  (pattern 2 of 2 in this row)  fmt #,##0.00
        values: I=0.66
[15] B="Mduma et al. 2015" | C="Pre/post" | D="rural Tanzania" | E=""The objective was to assess the impact of frequent brief (3–5 min weekly) on-site HBB simulation training on newborn resuscitation practices in the delivery room and the potential impact on 24-h neonatal mortality."" [note] | H="(p=0.040)" [note] | J="p=.517"
    F  =4894+4814   <- as written in F15  (pattern 1 of 3 in this row)  fmt #,##0
        values: F=9708
    G  =7.2/11.1   <- as written in G15  (pattern 2 of 3 in this row)  fmt #,##0.00
        values: G=0.6486486486
    I  =14.5/16   <- as written in I15  (pattern 3 of 3 in this row)  fmt #,##0.00
        values: I=0.90625
[16] B="Average effect size"
    G,I  =AVERAGE(G12:G15)   <- as written in G16  fmt 0.00
        values: G=0.5428828829, I=0.58875
```
