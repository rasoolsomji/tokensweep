# Calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Incremental cost per participant"
[2] A="Cost per participant" | B="Source"
[3] B="Igbokwe et al (2016)" [note]
    A  =553252/(4*10333)   <- as written in A3  fmt 0.00
        values: A=13.38556082
[4] B="COMBAT/RRS, Rwanda"
    A  entered values: A=3.79  fmt 0.00
[5] B="Indashyikirwa (Rwanda)"
    A  entered values: A=17.38  fmt 0.00
[6] B="AVG"
    A  =AVERAGE(A3:A5)   <- as written in A6  fmt 0.00
        values: A=11.51852027
[8] A="Reduction in IPV from intervention"
[9] A="% reduction over program" | B="% reduction per year" | C="Source" | D="Notes"
[10] C="Abramsky et al., 2014" | D="A 48 month program ran by CEDOVIP using Raising Voices’ SASA! activist toolkit in Uganda. The baseline prevalence of physical intimate partner violence was 25%, which decreased to 9% at follow-up."
    A  =((9-25)/25)   <- as written in A10  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.64
    B  =A10/4   <- as written in B10  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.16
[11] C="Dunkle et al., 2020" | D="A 24 month community based couples intervention in Rwanda which is very similar to SASA! in implementation. The baseline prevalence of intimate partner violence was 49.8%, which decreased to 34.7% at follow-up."
    A  =(34.7-49.8)/49.8   <- as written in A11  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.3032128514
    B  =A11/2   <- as written in B11  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.1516064257
[12] C="Wagman et al., 2015" | D="A 24 month community based mobilisation intervention in Uganda which is very similar to SASA! in implementation. The baseline prevalence of physical IPV was 17%, which decreased to 15% at follow-up 1 (after 16 months), and 12% at follow-up 2 (after 35 months)."
    A  =(15-17)/17   <- as written in A12  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.1176470588
    B  =A12/1.33333   <- as written in B12  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.08823551471
[13] C="Wagman et al., 2015" | D="A 24 month community based mobilisation intervention in Uganda which is very similar to SASA! in implementation. The baseline prevalence of physical IPV was 17%, which decreased to 15% at follow-up 1 (after 16 months), and 12% at follow-up 2 (after 35 months)."
    A  =(12-17)/17   <- as written in A13  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.2941176471
    B  =A13/2.91667   <- as written in B13  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.1008402209
[14] C="Ogum Alangea et al., 2020" | D="A 24 month Rural Response System program in Ghana. The baseline prevalence of intimate partner violence was 16.5%, which decreased to 8.3% at follow-up, 2 years later."
    A  =(8.3-16.5)/16.5   <- as written in A14  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.496969697
    B  =A14/2   <- as written in B14  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.2484848485
[15] C="Le Roux et al., 2020" | D="A 12 month, faith leader lead community activist intervention in the Democratic Republic of the Congo. The baseline prevalence of intimate partner violence was 30.3%, which decreased to 16.6% at follow-up."
    A  =(16.6-30.3)/30.3   <- as written in A15  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.4521452145
    B  =A15/1   <- as written in B15  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.4521452145
[16] C="Chatterji et al., 2020" | D="A 24 month program ran by CEDOVIP using Raising Voices’ SASA! activist toolkit in Rwanda. The baseline prevalence of physical intimate partner violence was 31.7%, which increased to 34.7% at follow-up."
    A  =(34.7-31.7)/31.7   <- as written in A16  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=0.09463722397
    B  =A16/2   <- as written in B16  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=0.04731861199
[17] C="AVG"
    A  =AVERAGE(A10:A16)   <- as written in A17  (pattern 1 of 2 in this row)  fmt 0.00%
        values: A=-0.3156364635
    B  =AVERAGE(B9:B16)   <- as written in B17  (pattern 2 of 2 in this row)  fmt 0.00%
        values: B=-0.1648562303
```
