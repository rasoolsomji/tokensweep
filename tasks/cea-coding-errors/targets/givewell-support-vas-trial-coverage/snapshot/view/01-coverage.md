# Coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="P"
[2] A="Study" | B="Year" | C="Estimated coverage of target population" | D="Source" | E="Weights in GiveWell's meta-analysis" [note] | F="Imdad weights excluding studies without coverage estimates" | G="Modified weights (including only studies with coverage estimates)"
[3] A="Agarwal et al 1995" | D="Data was only analyzed where children received at least one dose of the drug, accordingly coverage was 100%: "All children below 6 years were initially registered i.e. experimental 11139 and control 6639, children receiving at least one dose of drug were finally included in trial i.e. 9987 and 5260, respectively." Agarwal et al 1995, Pg. 670. The paper alludes to data collected on the proportion o…"
    B  entered values: B=1995
    C  entered values: C=1  fmt 0.00%
    E  entered values: E=0.0385941  fmt 0.0%
    F  =E3   <- as written in F3  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.0385941
    G  =F3/$F$16   <- as written in G3  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.04208159538
[4] A="Daulaire et al 1992" | D=""During the supplementation campaign 3345 (88%) of the 3786 eligible children received vitamin A." Daulaire et al 1992, Pg. 208. The study does not specify how data about coverage was collected or verified."
    B  entered values: B=1992
    C  =3345/3786   <- as written in C4  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.883518225
    E  entered values: E=0.0961523  fmt 0.0%
    F  =E4   <- as written in F4  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.0961523
    G  =F4/$F$16   <- as written in G4  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.104840952
[5] A="DEVTA Trial 2013" | D=""Estimated compliance with 6-monthly retinol supplements was 86%." Awasthi et al 2013, Pg. 1469. The study does not specify how data about coverage was collected or verified."
    B  entered values: B=2013
    C  entered values: C=0.86  fmt 0.00%
    E  entered values: E=0.1649903  fmt 0.0%
    F  =E5   <- as written in F5  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.1649903
    G  =F5/$F$16   <- as written in G5  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.17989939
[6] A="Fisker et al 2014" | C="Not reported" | D="Coverage estimates were not reported."
    B  entered values: B=2014
    E:F  entered values: E=0.0828745, F=0  fmt 0.0%
    G  =F6/$F$16   <- as written in G6  fmt 0%
        values: G=0
[7] A="Herrera et al 1992 (2nd treatment round)" | D="We calculate coverage for the 2nd dose as = (study cohort - children excluded from analysis - children who missed this dose) / (study cohort - children excluded from analysis). Data is drawn from Figure entitled "Status of study cohort throughout study" in Herrera et al 1992, Pg. 268 which divides the study participants that "Entered trial received 1st dose (28753)" into the following categories a…"
    B  entered values: B=1992
    C  =(28753-135-93-2139)/(28753-135-93)   <- as written in C7  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.9250131464
    E  =0.1075068/2   <- as written in E7  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.0537534
    F  =E7   <- as written in F7  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.0537534
    G  =F7/$F$16   <- as written in G7  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.05861074178
[8] A="Herrera et al 1992 (3rd treatment round)" | D="We calculate coverage for the 3rd dose as = (study cohort - children excluded from analysis - children who missed this dose) / (study cohort - children excluded from analysis). Data is drawn from Figure entitled "Status of study cohort throughout study" in Herrera et al 1992, Pg. 268 which received the second dose (and therefore was eligible to receive further treatment) into the following categor…"
    B  entered values: B=1992
    C  =(24978-1181-59-168)/(24978-168-59)   <- as written in C8  (pattern 1 of 4 in this row)  fmt 0.00%
        values: C=0.9522847562
    E  =0.1075068/2   <- as written in E8  (pattern 2 of 4 in this row)  fmt 0.0%
        values: E=0.0537534
    F  =E8   <- as written in F8  (pattern 3 of 4 in this row)  fmt 0.0%
        values: F=0.0537534
    G  =F8/$F$16   <- as written in G8  (pattern 4 of 4 in this row)  fmt 0%
        values: G=0.05861074178
[9] A="Pant et al 1996" | D=""A total of 75% of the children participated in the capsule distribution programme at 12 months and 80% at 24 months after the programme began. These rates are higher than normal in community health programmes in Nepal, because the monitoring activities (every 4 months) encouraged community health volunteers to be active." Pant et al 1996, Pg. 537. We take the mean of these coverage estimates. Not…"
    B  entered values: B=1996
    C  =0.775   <- as written in C9  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.775
    E  entered values: E=0.0631944  fmt 0.0%
    F  =E9   <- as written in F9  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.0631944
    G  =F9/$F$16   <- as written in G9  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.06890486296
[10] A="Rahmathullah et al 1990" | D="The paper does not provide a precise coverage estimate. It relevantly states: "During each of the 52 weeks of the study, at least 88 percent of the children were contacted. There was no difference in rates of contact between the treated and control groups"; "Nearly 42 percent of the children received all the doses"; and "More than 90 percent of the children received at least 322 µmol (307,000 IU),…"
    B  entered values: B=1990
    C  entered values: C=0.88  fmt 0.00%
    E  entered values: E=0.0636537  fmt 0.0%
    F  =E10   <- as written in F10  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.0636537
    G  =F10/$F$16   <- as written in G10  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.06940566688
[11] A="Ross 1993 SURVIVAL" | D=""Dosing compliance was similar in the two groups; an average of 89.5% of eligible children were successfully treated in each round." Ross et al 1993, Pg. 10. The study does not specify how data about coverage was collected or verified."
    B  entered values: B=1993
    C  entered values: C=0.895  fmt 0.00%
    E  entered values: E=0.13144  fmt 0.0%
    F  =E11   <- as written in F11  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.13144
    G  =F11/$F$16   <- as written in G11  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1433173697
[12] A="Sommer et al 1986" | D="See "Table V - Number Reported to Have Received Vitamin A Capsules During Follow-Up", Sommer at al 1986, Pg. 1171 which reports that in programme villages 93.2% of children consumed at least 1 capsule and 78.1% consumed 2 capsules. We use the mean of these figures as the reported coverage rate. Data about coverage was gathered through "interrogation of the child's guardian(s)". The paper does not …"
    B  entered values: B=1986
    C  =(0.932+0.781)/2   <- as written in C12  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.8565
    E  entered values: E=0.092099  fmt 0.0%
    F  =E12   <- as written in F12  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.092099
    G  =F12/$F$16   <- as written in G12  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.1004213819
[13] A="Vijayaragavan et al 1990" | D=""About 58% of the treatment group had received two doses of vitamin A and 34% had received at least one dose-ie, about 92% of the children had received one or more doses of vitamin A." Vijayaraghavan et al 1990, Pg. 1343. We take the mean of 58% and 92% as our best guess of coverage. The study does not specify how data about coverage was collected or verified."
    B  entered values: B=1990
    C  =(0.58+0.92)/2   <- as written in C13  (pattern 1 of 3 in this row)  fmt 0.00%
        values: C=0.75
    E  entered values: E=0.0419856  fmt 0.0%
    F  =E13   <- as written in F13  (pattern 2 of 3 in this row)  fmt 0.0%
        values: F=0.0419856
    G  =F13/$F$16   <- as written in G13  (pattern 3 of 3 in this row)  fmt 0%
        values: G=0.04577956297
[14] A="West et al 1991" | D=""Capsule coverage remained high and equal in each group throughout the trial-about 88% of children in each group received the capsule contents from the staff at each visit. Capsules were left in the home for about 10% of children at each visit, of whom about 65% were estimated (by history on follow-up of a subsample) to have received the capsule contents from the parents. Thus, about 93% of all el…"
    B  entered values: B=1991
    C  entered values: C=0.93  fmt 0.00%
    E  entered values: E=0.1175092  fmt 0.0%
    F  =E14   <- as written in F14  (pattern 1 of 2 in this row)  fmt 0.0%
        values: F=0.1175092
    G  =F14/$F$16   <- as written in G14  (pattern 2 of 2 in this row)  fmt 0%
        values: G=0.1281277348
[16] A="Total"
    E:G  =sum(E3:E14)   <- as written in E16  fmt 0%
        values: E=0.9999999, F=0.9171254, G=1
[17] A="Coverage estimate"
    G  =sumproduct(C3:C14,G3:G14)   <- as written in G17  fmt 0%
        values: G=0.8817054658
```
