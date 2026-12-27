# Randomized Studies

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] H="Effect sizes (RR)" | O="LDHF Training Elements" | S="Additional intervention elements" | V="Content covered"
[2] B="Study" | C="Type of study" | D="Setting" | E="Description of intervention" [note] | F="Potential biases, limitations" | G="N (facilities and births)" | H="Neonatal mortality" | I="NNM 95% CI (p-value)" | J="Control group neonatal mortality rate" | K="Stillbirths" | L="Stillbirths 95% CI (p-value)" | M="Control group stillbirth rate" | N="Notes" | O="Comparator training" | P="Initial training" | Q="Frequency of follow up practice sessions" | R="Additional mentoring for SBAs" | S="Additional training" | T="Equipment supplied" | U="Other" | V="Respectful maternity care" | W="infection prevention and control" | X="Clinical decisionmaking" | Y="Evidence-based support of normal labor / birth" | Z="Immediate newborn care" | AA="Newborn resusciation" | AB="Data collection, use and reporting" | AC="Antenatal corticosteroids for preterm birth" | AD="Management of (pre-)/eclampsia" | AE="Management of postpartum hemorrhage" | AF="Maternal / newborn sepsis" | AG="Kangaroo mother care" | AH="Misc. additional"
[3] A="Repeated healthcare worker training including neonatal resuscitation"
[4] B="Gomez et al. 2018" | C="Step wedge cluster RCT" | D="Ghana" | E="LDHF of integrated package of maternal/neonatal interventions" [note] | F="Generally appears high quality, althought it's retrospectively registered" [note] | G="40 facilities allocated to treatment over 4 waves, encompassing approximately 106K births (38K pre-intervention, 68K post-intervention)." [note] | I="0.32 - 0.51 (p < 0.001)" [note] | L="0.53 - 0.77 (p < 0.001)" [note] | N=""Adjusting for region and health facility type, the RR of 24-h newborn mortality in the 40 enrolled hospitals was 0·41 (95% CI 0·32–0·51; p < 0.001) in months 1–6 and 0·30 (95% CI 0·21–0·43; p < 0·001) in months 7–12 compared to baseline. The adjusted RR of intrapartum stillbirth was 0·64 (95% CI 0·53–0·77; p < 0·001) in months 1–6 and 0·48 (95% CI 0·36–0·63; p < 0·001) in months 7–12 compared to …" | O="10 day training with subset of skilled birth attendants" [note] | P="8 Days (2 x 4 day session)" [note] | Q="Weekly" [note] | R="SMS content (reminders/practice quizzes) and mentoring calls" [note] | S="Health information officer and data collection training" [note] | T="Simulators, resuscitation equipment and delivery kits" [note] | V:X="Y" | Y="Y" [note] | Z:AB="Y" | AC:AF="Y" [note] | AG="Y"
    H,K  entered values: H=0.41, K=0.64
    J  =7.6/1000   <- as written in J4  (pattern 1 of 2 in this row)
        values: J=0.0076
    M  =10.3/1000   <- as written in M4  (pattern 2 of 2 in this row)
        values: M=0.0103
[5] I="0.21 - 0.43 (p < 0.001)" [note] | L="0.36 - 0.63 (p < 0.001)" [note]
    H,K  entered values: H=0.3, K=0.48
[6] B="Xu et al., 2014" | C="Cluster (hospital-based) RCT" | D="China" | E="Neonatal resuscitation training package of seminars, workshops, and hospital resuscitation teams" [note] | G="22 hospitals (11 treatment, 11 control) across eight counties, encompassing 120K births over 3 years (62K treatment, 58K control)" [note] | H:M="NR" [note] | N="Neonatal mortality rate and stillbirth rate not reported "In this study, birth asphyxia, also called asphyxia neonatorum, was defined as a failure to start regular respiration within a minute of birth."...asphyxia-related deaths in the delivery room decreased from 27.6 to 5.0 per 100,000 (P = 0.076). There was no difference over time in asphyxia rates for the control counties"" | O="Routine in-service maternal and child health care training" [note] | P="Cascade training" [note] | Q="Non-standard/flexible (i.e. on-the-job training)" [note] | T="Resuscitation equipment" [note] | U="Quality management team in each hospital" [note] | AA="Y" [note]
[7] B="Walker et al., 2016" | C="Cluster (hospital-based) RCT" | D="Mexico" | E="PRONTO simulation-based low-cost obstetric and neonatal emergency and team training program" [note] | G="24 hospitals (12 treatment, 12 control), encompassing 51K births" [note] | I="0.46 - 1.21 (p = 0.24)" [note] | K:M="NR" | N="Stillbirth rate not reported. Table 3 shows neonatal mortality IRR(DID) for the cumulative 12 month follow-up of 0.73 (CI: 0.48 - 1.10, p = 0.13) for all hospitals and 0.75 (CI: 0.46 - 1.21, p = 0.24) excluding nonrandomized hospitals "Hospital-based neonatal mortality was selected as the main outcome of interest, which we defined as the neonatal deaths occurring in the study hospitals from birth …" | O="No specified training (i.e. routine)" [note] | P="3 days total (2-day and 1-day session)" [note] | Q="Not included or specified" [note] | AA="Y" [note] | AD:AE="Y" [note] | AH="-Shoulder dystocia -Teamwork + communication" [note]
    H  entered values: H=0.75  fmt 0.00
    J  =10/1000   <- as written in J7  fmt 0.00
        values: J=0.01
[8] B="Kestler et al., 2020" | C="Step wedge cluster RCT" | D="Guatemala" | E="PRONTO simulation-based training integrated package of maternal/neonatal interventions" [note] | G="33 health centers over six waves, encompassing 24K births" [note] | I="0.45 - 1.62 (p = 0.622)" [note] | K:M="NR" | N="Neonatal mortality rate and stillbirth rate not reported. ""For outcomes other than the number of deliveries per health center, treatment effects were reported as time‐adjusted risk ratios (aRRs) with 95% CIs...The outcome measures were ... ; (4) perinatal mortality, defined as stillbirth or death of new‐ born (≥28 gestational weeks) occurring at the health facility before the mother and/or neonat…" | O="No specified training (i.e. routine)" | P="3 days (intervention period was 4 months)" [note] | Q="Not included or specified" | U="-Social marketing campaign to promote health center delivery -Outreach activities to promote health center delivery" [note] | V="Y" [note] | Z:AA="Y" [note] | AH="-Teamwork + communication" [note]
    H  entered values: H=0.85  fmt 0.00
    J  =average(0,2,5,1.7,19,1)/1000   <- as written in J8  fmt 0.00
        values: J=0.004783333333
[10] A="Quality improvement programs"
[11] B="Ashish KC et al. 2019" | C="Stepped-wedge cRCT" [note] | E="Neonatal resuscitation quality improvement package" [note] | G="12 hospitals over four waves, encompassing 89K births" [note] | I="0.78 - 1.02 (p = 0.09)" [note] | L="0.61, 0.88 (p-value <.001)" [note] | N="Early neonatal mortality only covers first 7 days, not 28 days. Outcome measure definitions: "Outcome variables...Intrapartum-related mortality defined as intrapartum stillbirth (no breathing 10 minutes after delivery) and neonatal death within the first 24 hours of life...Early neonatal deaths (i.e., first seven-day neonatal mortality)." Results: "Based on the ITT, using GLMM analyses, the incide…" | O="No specified training (i.e. routine)" [note] | Q="Daily" [note] | S="-Leadership and accountability training for hospital management" [note] | Z:AA="Y" [note]
    H  entered values: H=0.89  fmt #,##0.00
    J  =12.7/1000   <- as written in J11  (pattern 1 of 2 in this row)
        values: J=0.0127
    K  entered values: K=0.73
    M  =6.8/1000   <- as written in M11  (pattern 2 of 2 in this row)
        values: M=0.0068
[13] B="Pooled average"
    H  =AVERAGE(H4:H11)   <- as written in H13  (pattern 1 of 2 in this row)  fmt 0.00
        values: H=0.64
    K  =AVERAGE(K4)   <- as written in K13  (pattern 2 of 2 in this row)  fmt 0.00
        values: K=0.64
```
