# Weighting of evidence

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] F="Effect sizes (RR)"
[2] B="Study" | C="Description of intervention" | D="Justification for weight on study" | E="Weight on study for each effect size" | F="Effect size on each outcome" | G="95% CI (p-value)" | H="Effect sizes (% reduction)"
[3] A="Neonatal mortality"
[4] D="We put the most weight on Gomez et al. because we believe its package of interventions is closest to what we would consider funding, as it covers the full spectrum of care (including labor management, essential newborn care, and emergency care) and conducts training through a LDHF model."
    B  ='Randomized studies'!B3   <- as written in B4  (pattern 1 of 4 in this row)
        values: B=Gomez et al. 2018
    C  ='Randomized studies'!E3   <- as written in C4  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Low-dose high-frequency (LDHF) of integr…
    E  entered values: E=0.15  fmt #,##0.00
    F:G  ='Randomized studies'!G3   <- as written in F4  (pattern 3 of 4 in this row)
        values: F=0.41, G=0.32 - 0.51 (p < 0.001)
    H  =1-F4   <- as written in H4  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.59
[5]
    E  entered values: E=0.15  fmt #,##0.00
    F:G  ='Randomized studies'!G4   <- as written in F5  (pattern 1 of 2 in this row)
        values: F=0.3, G=0.21 - 0.43 (p < 0.001)
    H  =1-F5   <- as written in H5  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.7
[6] D="This trial focuses on maternal and neonatal emergencies. We guess that we'll mostly be considering programs that include both neonatal emergency care (the main component being newborn resuscitation) as well as other interventions around immediate newborn care. Training was traditional one-off training without mention of refreshers, which we guess would be less effective than a LDHF training model."
    B  ='Randomized studies'!B5   <- as written in B6  (pattern 1 of 4 in this row)
        values: B=Walker et al. 2016
    C  ='Randomized studies'!E5   <- as written in C6  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=PRONTO simulation-based low-cost obstetr…
    E  entered values: E=0.15  fmt #,##0.00
    F:G  ='Randomized studies'!G5   <- as written in F6  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.75, G=0.46 - 1.21 (p = 0.24)
    H  =1-F6   <- as written in H6  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.25
[7] D="This trial focuses on maternal and neonatal emergencies. We guess that we'll mostly be considering programs that include both neonatal emergency care (the main component being newborn resuscitation) as well as other interventions around immediate newborn care. Training was traditional one-off training without mention of refreshers, which we guess would be less effective than a LDHF training model."
    B  ='Randomized studies'!B6   <- as written in B7  (pattern 1 of 4 in this row)
        values: B=Kestler et al. 2020
    C  ='Randomized studies'!E6   <- as written in C7  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=PRONTO simulation-based training integra…
    E  entered values: E=0.15  fmt #,##0.00
    F:G  ='Randomized studies'!G6   <- as written in F7  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.85, G=0.45 - 1.62 (p = 0.622)
    H  =1-F7   <- as written in H7  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.15
[8] D="This trial only includes neonatal resuscitation and ENC (and no management of labor), which we expect to be significant components of programs we would consider funding. This is followed by daily practice sessions, which is likely a lot more frequent than in programs we would consider funding."
    B  ='Randomized studies'!B7   <- as written in B8  (pattern 1 of 4 in this row)
        values: B=Ashish KC et al. 2019
    C  ='Randomized studies'!E7   <- as written in C8  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Neonatal resuscitation quality improveme…
    E  entered values: E=0.15  fmt #,##0.00
    F:G  ='Randomized studies'!G7   <- as written in F8  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.89, G=0.78 - 1.02 (p = 0.09)
    H  =1-F8   <- as written in H8  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.11
[9] D="The main intervention was providing paper copies of a checklist of standard practices and coaching on that checklist, but there was no clinical-skills training, which we would guess is a significant component of programs we would consider funding."
    B  ='Randomized studies'!B8   <- as written in B9  (pattern 1 of 4 in this row)
        values: B=Semrau et al. 2017
    C  ='Randomized studies'!E8   <- as written in C9  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=BetterBirth 8-month coaching-based imple…
    E  entered values: E=0.05  fmt #,##0.00
    F:G  ='Randomized studies'!G8   <- as written in F9  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=1.03, G=0.89 - 1.20 (p = 0.68)
    H  =1-F9   <- as written in H9  (pattern 4 of 4 in this row)  fmt 0%
        values: H=-0.03
[10] D="Unclear what program components the trial included. Training was traditional one-off training with infrequent refreshers, which we guess would be less effective than a LDHF training model."
    B  ='Randomized studies'!B9   <- as written in B10  (pattern 1 of 4 in this row)
        values: B=Dumont et al. 2013
    C  ='Randomized studies'!E9   <- as written in C10  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Promotion of maternity death reviews and…
    E  entered values: E=0.05  fmt #,##0.00
    F:G  ='Randomized studies'!G9   <- as written in F10  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.88, G=0.63 - 1.25 (p = 0.4826)
    H  =1-F10   <- as written in H10  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.12
[11] D="Includes similar program components to programs we'd likely consider funding. Training was traditional one-off training with infrequent refreshers, which we guess would be less effective than a LDHF training model."
    B  ='Randomized studies'!B10   <- as written in B11  (pattern 1 of 4 in this row)
        values: B=Goudar et al. 2015
    C  ='Randomized studies'!E10   <- as written in C11  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Community mobilization and interventions…
    E  entered values: E=0.15  fmt #,##0.00
    F:G  ='Randomized studies'!G10   <- as written in F11  (pattern 3 of 4 in this row)  fmt 0.00
        values: F=0.6, G=0.34 - 1.06 (p = 0.076)
    H  =1-F11   <- as written in H11  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.4
[13] A="Stillbirths"
[14] D="We put the most weight on Gomez et al. because we believe its package of interventions is closest to what we would consider funding, as it covers the full spectrum of care (including labor management, essential newborn care, and emergency care) and conducts training through a LDHF model."
    B  ='Randomized studies'!B3   <- as written in B14  (pattern 1 of 4 in this row)
        values: B=Gomez et al. 2018
    C  ='Randomized studies'!E3   <- as written in C14  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Low-dose high-frequency (LDHF) of integr…
    E  entered values: E=0.3  fmt #,##0.00
    F:G  ='Randomized studies'!J3   <- as written in F14  (pattern 3 of 4 in this row)
        values: F=0.64, G=0.53 - 0.77 (p < 0.001)
    H  =1-F14   <- as written in H14  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.36
[15]
    E  entered values: E=0.3  fmt #,##0.00
    F:G  ='Randomized studies'!J4   <- as written in F15  (pattern 1 of 2 in this row)
        values: F=0.48, G=0.36 - 0.63 (p < 0.001)
    H  =1-F15   <- as written in H15  (pattern 2 of 2 in this row)  fmt 0%
        values: H=0.52
[16] D="This trial only includes neonatal resuscitation and ENC (and no management of labor), which we expect to be significant components of programs we would consider funding. This is followed by daily practice sessions, which is likely a lot more frequent than in programs we would consider funding."
    B  ='Randomized studies'!B7   <- as written in B16  (pattern 1 of 4 in this row)
        values: B=Ashish KC et al. 2019
    C  ='Randomized studies'!E7   <- as written in C16  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Neonatal resuscitation quality improveme…
    E  entered values: E=0.3  fmt #,##0.00
    F:G  ='Randomized studies'!J7   <- as written in F16  (pattern 3 of 4 in this row)
        values: F=0.73, G=0.61, 0.88 (p-value <.001)
    H  =1-F16   <- as written in H16  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.27
[17] D="The main intervention was providing paper copies of a checklist of standard practices and coaching on that checklist, but there was no clinical-skills training, which we would guess is a significant component of programs we would consider funding."
    B  ='Randomized studies'!B8   <- as written in B17  (pattern 1 of 4 in this row)
        values: B=Semrau et al. 2017
    C  ='Randomized studies'!E8   <- as written in C17  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=BetterBirth 8-month coaching-based imple…
    E  entered values: E=0.05  fmt #,##0.00
    F:G  ='Randomized studies'!J8   <- as written in F17  (pattern 3 of 4 in this row)
        values: F=0.94, G=0.76–1.16 (p = 0.56)
    H  =1-F17   <- as written in H17  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.06
[18] D="Unclear what program components the trial included. Training was traditional one-off training with infrequent refreshers, which we guess would be less effective than a LDHF training model."
    B  ='Randomized studies'!B9   <- as written in B18  (pattern 1 of 4 in this row)
        values: B=Dumont et al. 2013
    C  ='Randomized studies'!E9   <- as written in C18  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Promotion of maternity death reviews and…
    E  entered values: E=0.05  fmt #,##0.00
    F:G  ='Randomized studies'!J9   <- as written in F18  (pattern 3 of 4 in this row)
        values: F=1.05, G=0.91 - 1.22 (p = 0.4828)
    H  =1-F18   <- as written in H18  (pattern 4 of 4 in this row)  fmt 0%
        values: H=-0.05
[20] A="Maternal mortality"
[21] D="The main intervention was providing paper copies of a checklist of standard practices and coaching on that checklist, but there was no clinical-skills training, which we would guess is a significant component of programs we would consider funding."
    B  ='Randomized studies'!B8   <- as written in B21  (pattern 1 of 4 in this row)
        values: B=Semrau et al. 2017
    C  ='Randomized studies'!E8   <- as written in C21  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=BetterBirth 8-month coaching-based imple…
    E  entered values: E=0.2  fmt #,##0.00
    F:G  ='Randomized studies'!M8   <- as written in F21  (pattern 3 of 4 in this row)
        values: F=1.11, G=0.74–1.53 (p = 0.73)
    H  =1-F21   <- as written in H21  (pattern 4 of 4 in this row)  fmt 0%
        values: H=-0.11
[22] D="Seems to include fairly comprehensive package of maternal care. Training was traditional one-off training with infrequent refreshers, which we guess would be less effective than a LDHF training model. However, of all the trials reporting effects on maternal mortality, the program in this trial seems closest to what we would consider funding."
    B  ='Randomized studies'!B9   <- as written in B22  (pattern 1 of 4 in this row)
        values: B=Dumont et al. 2013
    C  ='Randomized studies'!E9   <- as written in C22  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Promotion of maternity death reviews and…
    E  entered values: E=0.5  fmt #,##0.00
    F:G  ='Randomized studies'!M9   <- as written in F22  (pattern 3 of 4 in this row)
        values: F=0.85, G=0.73 - 0.98 (p = 0.0299)
    H  =1-F22   <- as written in H22  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.15
[23] D="Main intervention is continuum of care orientation, which seems to be intended to encourage continuum of care following discharge rather than focused on labor management or newborn care."
    B  ='Randomized studies'!B11   <- as written in B23  (pattern 1 of 4 in this row)
        values: B=Shibanuma et al. 2021
    C  ='Randomized studies'!E11   <- as written in C23  (pattern 2 of 4 in this row)  fmt #,##0
        values: C=Integrated package of continuum of care …
    E  entered values: E=0.3  fmt #,##0.00
    F:G  ='Randomized studies'!M11   <- as written in F23  (pattern 3 of 4 in this row)
        values: F=0.11, G=0.11 to 1.00 (p = 0.050)
    H  =1-F23   <- as written in H23  (pattern 4 of 4 in this row)  fmt 0%
        values: H=0.89
[26] A="Pooled effect sizes"
[27] B="Outcome" | C="Effect size (RR)" | D="Percentage reduction in outcome"
[28] B="Neonatal mortality"
    C  =sumproduct(E4:E11,F4:F11)   <- as written in C28  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.6655
    D  =1-C28   <- as written in D28  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.3345
[29] B="Stillbirths"
    C  =SUMPRODUCT(E14:E18,F14:F18)   <- as written in C29  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.6545
    D  =1-C29   <- as written in D29  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.3455
[30] B="Maternal mortality"
    C  =SUMPRODUCT(E21:E23,F21:F23)   <- as written in C30  (pattern 1 of 2 in this row)  fmt #,##0.00
        values: C=0.68
    D  =1-C30   <- as written in D30  (pattern 2 of 2 in this row)  fmt 0%
        values: D=0.32
```
