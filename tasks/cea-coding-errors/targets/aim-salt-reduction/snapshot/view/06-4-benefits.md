# 4. Benefits

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="What do we expect to happen when the recommended components (sodium policies) get introduced?"
[2] A="• We expect sodium intake to decrease via lower sodium content in foods (see section 3 in report). We here aim to understand by how much. • We have noted in Section 4 of the report, the evidence for these programs often comes from multi-component interventions with very heterogenous results, we therefore do not think that we can add the effects of other interventions onto reformulation, as they ca…"
[4] A="Reformulation intake studies - i.e., what reduction in sodium consumption do we expect?"
[5] A="Study" | B="Nature of study and input" | C="Sodium reduction (g/day)" | D="p05" | E="p95" | F="Weight"
[6] A="Federici (2019)" | B="A systematic review, mostly HIC, mostly models. Input is unweighted average of all studies that reported result in Na g/day, considering only mandatory reformulation. p05 is the min result and p95 the max"
    C:E  entered values: C=0.7265, D=0.009, E=1.82  fmt 0.000
    F  entered values: F=2
[7] A="Tan (2023)" | B="A review of all evidence, with weights applied. A process similar to CE research."
    C  entered values: C=0.226  fmt 0.000
    F  entered values: F=2
[8] A="Gressier et al. (2021)" | B="Meta analysis, mostly HIC, mostly voluntary"
    C:E  entered values: C=0.57, D=0.25, E=0.89  fmt 0.000
    F  entered values: F=1
[9] A="Hyseni et al. (2017)" | B="Average of results from two studies, mandatory reformulation,"
    C  =AVERAGE(1.6,1.4)   <- as written in C9  fmt 0.000
        values: C=1.5
    F  entered values: F=1
[10] A="Charlton et al. (2021)" | B="Pre-post study, South Africa mandatory reformulation"
    C  entered values: C=1.15  fmt 0.000
    F  entered values: F=2
[11] A="McLaren et al (2016)" | B="Cochrane Review, p05 smallest reduction, p95 largest reduction and used squiqqle for a median"
    C:E  entered values: C=0.742, D=0.35, E=1.15  fmt 0.000
    F  entered values: F=1
[12] A="Resulting set" | B="A roughly weighted average based on subjective guesses on the quality of the estimate, without any discounts applied for HICs or quality (done in main CEA)"
    C  =AVERAGE.WEIGHTED(C6,F6,C7,F7,C8,F8,C9,F9,C10,F10,C11,F11)   <- Google-only formula recovered from the export wrapper, as in C12; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.000
        values: C=0.7796666667
    D  =AVERAGE.WEIGHTED(D6,F6,D8,F8,D11,F11)   <- Google-only formula recovered from the export wrapper, as in D12; the stored result is all the export keeps  (pattern 2 of 3 in this row)
        values: D=0.1545
    E  =AVERAGE.WEIGHTED(E6,F6,E8,F8,E11,F11)   <- Google-only formula recovered from the export wrapper, as in E12; the stored result is all the export keeps  (pattern 3 of 3 in this row)
        values: E=1.42
[14] A="Health improvment - i.e., what relationship between sodium consumption and health effects do we expect?"
[15] A="Study" | B="Nature of study and input" | C="Sodium Reduction (g/day)" | D="Corresponding health gain (RR CVD event)" | E="Corresponding health gain (RR CVD event) p05" | F="Corresponding health gain (RR CVD event) p95"
[16] A="He and MacGregor (2011)" | B="Meta-analysis"
    C  =AVERAGE(2,2.3)   <- as written in C16
        values: C=2.15
    D  entered values: D=0.8  fmt 0.0
    E:F  entered values: E=0.64, F=0.99
```
