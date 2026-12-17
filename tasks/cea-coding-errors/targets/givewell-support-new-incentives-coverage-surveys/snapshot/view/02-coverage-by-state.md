# Coverage by state

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D:AN="Nigeria"
[2] D="Abia" | E="Adamawa" | F="Akwa Ibom" | G="Anambra" | H="Bauchi" | I="Bayelsa" | J="Benue" | K="Borno" | L="Cross River" | M="Delta" | N="Ebonyi" | O="Edo" | P="Ekiti" | Q="Enugu" | R="FCT" | S="Gombe" | T="Imo" | U="Jigawa" | V="Kaduna" | W="Kano" | X="Katsina" | Y="Kebbi" | Z="Kogi" | AA="Kwara" | AB="Lagos" | AC="Nasarawa" | AD="Niger" | AE="Ogun" | AF="Ondo" | AG="Osun" | AH="Oyo" | AI="Plateau" | AJ="Rivers" | AK="Sokoto" | AL="Taraba" | AM="Yobe" | AN="Zamfara"
[4] B="Estimated vaccination coverage, based on New Incentives' rapid coverage assessments"
[5] C="BCG"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$Q$3:$Q$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=-, E=0.8902492296, F=-, G=-, H=0.5520788102, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.7283714579, T=-, U=0.6073818859, V=0.7737795663, W=0.6148665764, X=0.4236314444, Y=0.4004461079, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$Q$3:$Q$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD5; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.6645086576
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$Q$3:$Q$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE5; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.3495442678, AL=0.7636265782, AM=0.6277632344, AN=0.214021317
[6] C="1st dose of PENTA"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$R$3:$R$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=-, E=0.8611205942, F=-, G=-, H=0.4930724952, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.6763681547, T=-, U=0.5719687118, V=0.7426636294, W=0.5620683518, X=0.3916155852, Y=0.337879452, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$R$3:$R$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD6; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.6285427289
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$R$3:$R$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE6; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.271178265, AL=0.7278585349, AM=0.5898523103, AN=0.137574398
[7] C="2nd dose of PENTA"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$S$3:$S$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=-, E=0.7903911572, F=-, G=-, H=0.4471307279, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.6331657127, T=-, U=0.5154396627, V=0.6701563268, W=0.4823505572, X=0.3739699177, Y=0.2427631617, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$S$3:$S$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD7; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.5276395682
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$S$3:$S$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE7; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.2598265652, AL=0.659585768, AM=0.4776553113, AN=0.125610376
[8] C="3rd dose of PENTA"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$T$3:$T$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=-, E=0.6962143629, F=-, G=-, H=0.3540432096, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.5015122401, T=-, U=0.3966315246, V=0.5767117722, W=0.3687477833, X=0.2962840029, Y=0.1543315076, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$T$3:$T$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD8; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.3906072214
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$T$3:$T$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE8; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.1880925866, AL=0.5581433762, AM=0.3791137868, AN=0.087618811
[9] C="1st dose of measles vaccine"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$U$3:$U$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0.00%
        values: D=-, E=0.5883752184, F=-, G=-, H=0.3525504815, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.4885715237, T=-, U=0.3737714119, V=0.5370904137, W=0.3228112709, X=0.2629315735, Y=0.2325640672, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$U$3:$U$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD9; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.355288486
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$U$3:$U$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE9; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.2126164656, AL=0.5085520005, AM=0.3495245098, AN=0.140494088
```
