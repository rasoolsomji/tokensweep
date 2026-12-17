# Coverage by state

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] D:AN="Nigeria"
[2] D="Abia" | E="Adamawa" | F="Akwa Ibom" | G="Anambra" | H="Bauchi" | I="Bayelsa" | J="Benue" | K="Borno" | L="Cross River" | M="Delta" | N="Ebonyi" | O="Edo" | P="Ekiti" | Q="Enugu" | R="FCT" | S="Gombe" | T="Imo" | U="Jigawa" | V="Kaduna" | W="Kano" | X="Katsina" | Y="Kebbi" | Z="Kogi" | AA="Kwara" | AB="Lagos" | AC="Nasarawa" | AD="Niger" | AE="Ogun" | AF="Ondo" | AG="Osun" | AH="Oyo" | AI="Plateau" | AJ="Rivers" | AK="Sokoto" | AL="Taraba" | AM="Yobe" | AN="Zamfara"
[4] B="Estimated vaccination coverage, based on New Incentives' rapid coverage assessments"
[5] C="BCG"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$Q$3:$Q$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D5; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: D=-, E=0.8916488467, F=-, G=-, H=0.5502363136, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.7189704094, T=-, U=0.6075433665, V=0.7710627895, W=0.6251741645, X=0.4251700066, Y=0.3896808179, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$Q$3:$Q$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD5; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.6689286058
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$Q$3:$Q$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE5; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.3470976648, AL=0.7686799827, AM=0.6370755264, AN=0.2098
[6] C="1st dose of PENTA"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$R$3:$R$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D6; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: D=-, E=0.8639256873, F=-, G=-, H=0.4926270291, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.6692973742, T=-, U=0.5704219195, V=0.7371747655, W=0.5760809449, X=0.3911478452, Y=0.3239420152, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$R$3:$R$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD6; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.6294551218
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$R$3:$R$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE6; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.2673644654, AL=0.7370228863, AM=0.5977443146, AN=0.1367
[7] C="2nd dose of PENTA"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$S$3:$S$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D7; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: D=-, E=0.789181551, F=-, G=-, H=0.4492415649, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.6277278342, T=-, U=0.5143891975, V=0.6663528424, W=0.495631969, X=0.375029218, Y=0.2329882783, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$S$3:$S$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD7; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.5192234721
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$S$3:$S$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE7; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.2564787416, AL=0.6708010529, AM=0.496135711, AN=0.1248
[8] C="3rd dose of PENTA"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$T$3:$T$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D8; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: D=-, E=0.6961860456, F=-, G=-, H=0.3592127946, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.4989944767, T=-, U=0.3944388533, V=0.5759027359, W=0.3795747413, X=0.2981813727, Y=0.1404533408, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$T$3:$T$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD8; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.3873416828
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$T$3:$T$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE8; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.184735926, AL=0.5698358172, AM=0.391955049, AN=0.0871
[9] C="1st dose of measles vaccine"
    D:AC  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$U$3:$U$35,'Coverage by cohort'!$B$3:$B$35=D$2),FILTER('Coverage by cohort'!$Z$3:$Z$35,'Coverage by cohort'!$B$3:$B$35=D$2)),"-")   <- Google-only formula recovered from the export wrapper, as in D9; the stored result is all the export keeps  (pattern 1 of 3 in this row)  fmt 0%
        values: D=-, E=0.5973075457, F=-, G=-, H=0.3507535811, I=-, J=-, K=-, L=-, M=-, N=-, O=-, P=-, Q=-, R=-, S=0.4871845347, T=-, U=0.376108654, V=0.5342955914, W=0.3414507107, X=0.2677252942, Y=0.2166915684, Z=-, AA=-, AB=-, AC=-
    AD  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$U$3:$U$40,'Coverage by cohort'!$B$3:$B$40=AD$2),FILTER('Coverage by cohort'!$Z$3:$Z$40,'Coverage by cohort'!$B$3:$B$40=AD$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AD9; the stored result is all the export keeps  (pattern 2 of 3 in this row)  fmt 0%
        values: AD=0.3643565808
    AE:AN  =IFERROR(SUMPRODUCT(FILTER('Coverage by cohort'!$U$3:$U$38,'Coverage by cohort'!$B$3:$B$38=AE$2),FILTER('Coverage by cohort'!$Z$3:$Z$38,'Coverage by cohort'!$B$3:$B$38=AE$2)),"-")   <- Google-only formula recovered from the export wrapper, as in AE9; the stored result is all the export keeps  (pattern 3 of 3 in this row)  fmt 0%
        values: AE=-, AF=-, AG=-, AH=-, AI=-, AJ=-, AK=0.2129808569, AL=0.5068136052, AM=0.3645399924, AN=0.1393
```
