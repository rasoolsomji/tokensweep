# VAS coverage

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] B="Philanthropic-funded states" | I="Global Fund supported states" | M="Notes and sources"
[2] A="Source" | B="Average" | C="Bauchi" | D="Kebbi" | E="FCT" | F="Plateau" | G="Kogi" | H="Sokoto" | I="Kaduna" | J="Kano" | K="Jigawa" | L="Niger" | M="Weights" | N="Notes"
[3] A="2018 DHS" [note]
[4] N="Definition: Percentage of children age 6-59 months who received vitamin A supplements in the six months preceding the survey Fieldwork Aug - Dec 2018 Coverage was 45% nationally. See DHS 2018 report, p. 266: https://dhsprogram.com/pubs/pdf/FR359/FR359.pdf"
    B  =AVERAGE(C4:N4)   <- as written in B4  fmt 0%
        values: B=0.397
    C:M  entered values: C=0.205, D=0.452, E=0.53, F=0.564, G=0.632, H=0.448, I=0.275, J=0.13, K=0.718, L=0.363, M=0.05  fmt 0%
[5] A="National Nutrition and Health Survey (NNHS) 2018" [note]
[6] N="Definition: Percentage of children 6-59 months of age who received vitamin A tablets 6 months prior to the survey Fieldwork February - May 2018 Coverage was 41% nationally. See NNHS 2018 report, p. 109, table 25: https://www.unicef.org/nigeria/media/2181/file/Nigeria-NNHS-2018.pdf"
    B  =AVERAGE(C6:L6)   <- as written in B6  fmt 0%
        values: B=0.3391
    C:M  entered values: C=0.293, D=0.238, E=0.406, F=0.257, G=0.2, H=0.062, I=0.376, J=0.37, K=0.739, L=0.45, M=0.05  fmt 0%
[7] A="New Incentives coverage data"
[8] E:G="n/a" | L="n/a" | N="Results are only for 6-12 month olds Rapid assessments conducted over the course of September 2021 - July 2023." [note]
    B  =AVERAGE(C8:L8)   <- as written in B8  fmt 0%
        values: B=0.4605666667
    C:D,H:K,M  entered values: C=0.4997, D=0.4402, H=0.3146, I=0.4732, J=0.4926, K=0.5431, M=0.25  fmt 0%
[9] A="Malaria Consortium pilot data" [note]
[10] B="n/a" | D:G="n/a" | I:L="n/a" | N="We don’t give any weight to the very low baseline coverage estimates from the Malaria Consortium pilots, because they’re out of step with the other sources we’ve seen and only cover a very small number of local government areas (which might have been specifically targeted for low coverage)."
    C,H,M  entered values: C=0.012, H=0.02, M=0  fmt 0%
[11] A="Malaria Consortium baseline VAS coverage data, August 2023" [note]
[12] I:L="n/a" | N="Data was collected in Malaria Consortium's end of cycle surveys in the August 2023 survey round (details in cell note)" [note]
    B  =AVERAGE(C12:H12)   <- as written in B12  fmt 0%
        values: B=0.5103333333
    C:H,M  entered values: C=0.438, D=0.444, E=0.588, F=0.555, G=0.602, H=0.435, M=0.65  fmt 0%
[13] A="Overall best guess of counterfactual VAS coverage"
[14] A="Weighted average of sources" | M="n/a" | N="Subjectively assigned the following weight to each source: 1. Malaria Consortium baseline VAS coverage data, August 2023: 65% 2. New Incentives coverage data: 25% 3. DHS 2018: 5% 4. NNHS 2018: 5%" [note]
    B  =Average(C14:L14)   <- as written in B14  (pattern 1 of 5 in this row)  fmt 0%
        values: B=0.4796365476
    C:D,H  =average.weighted(C4, $M$4, C6, $M$6, C8, $M$8, C12, $M$12)   <- Google-only formula recovered from the export wrapper, as in C14; the stored result is all the export keeps  (pattern 2 of 5 in this row)  fmt 0%
        values: C=0.434525, D=0.43315, H=0.3869
    E:G  =average.weighted(E4, $M$4, E6, $M$6, E12, $M$12)   <- Google-only formula recovered from the export wrapper, as in E14; the stored result is all the export keeps  (pattern 3 of 5 in this row)  fmt 0%
        values: E=0.572, F=0.5357333333, G=0.5772
    I:K  =average.weighted(I4, $M$4, I6, $M$6, I8, $M$8)   <- Google-only formula recovered from the export wrapper, as in I14; the stored result is all the export keeps  (pattern 4 of 5 in this row)  fmt 0%
        values: I=0.431, J=0.4232857143, K=0.5960714286
    L  =average.weighted(L4, $M$4, L6, $M$6)   <- Google-only formula recovered from the export wrapper, as in L14; the stored result is all the export keeps  (pattern 5 of 5 in this row)  fmt 0%
        values: L=0.4065
[15] A="Weighted average of sources, adjusting for self-report bias" | M="n/a" | N="Reasoning in cell note" [note]
    B  =Average(C15:L15)   <- as written in B15  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4316728929
    C:L  =sum(C14*0.9)   <- as written in C15  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.3910725, D=0.389835, E=0.5148, F=0.48216, G=0.51948, H=0.34821, I=0.3879, J=0.3809571429, K=0.5364642857, L=0.36585
[16] A="Weighted average of sources, adjusting for treated children being more likely to receive VAS in the counterfactual" | M="n/a" | N="Reasoning in cell note" [note]
    B  =Average(C16:L16)   <- as written in B16  (pattern 1 of 2 in this row)  fmt 0%
        values: B=0.4748401821
    C:L  =sum(C15*1.1)   <- as written in C16  (pattern 2 of 2 in this row)  fmt 0%
        values: C=0.43017975, D=0.4288185, E=0.56628, F=0.530376, G=0.571428, H=0.383031, I=0.42669, J=0.4190528571, K=0.5901107143, L=0.402435
```
