# VAD where HKI works (or plans t

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country (data in this spreadsheet is nationally-representative, unless stated otherwise)" | B="Year of most recent VAD survey" | C="VAD prevalence among children aged 6-59 months in most recent survey" [note] | D="VAD prevalence severity level" [note] | E="Vitamin A biomarker used in survey" [note] | F="Were vitamin A biomarkers adjusted for inflammation in most recent survey?" [note] | H="Vitamin A-fortified foods" | I="Year fortification began" [note] | J="Household or market-level survey of fortified foods implemented?" | K="Results of survey of fortified foods" | M="VAD prevalence among children aged 6 to 59 months, calculated using 2017 GBD data" [note]
[2] A="Burkina Faso" | B="N/A" [note] | C:F="N/A" | H="Oil (mandatory)" [note] | J="None found" [note] | K="N/A"
    I  entered values: I=2012
    M  entered values: M=0.3068666667  fmt 0%
[3] A="Cameroon" | D="Severe" [note] | E="Retinol-binding protein" [note] | F="Yes" [note] | H="Oil (mandatory)" [note] | J="None found" [note] | K="N/A"
    B,I  entered values: B=2009, I=2011
    C,M  entered values: C=0.35, M=0.3083888889  fmt 0%
    G,L  EMPTY (no value, no formula)
[4] A="Cameroon - cities of Yaoundé and Douala only" | D="Severe" [note] | E="Retinol-binding protein" [note] | F="Yes" [note] | H="Oil (mandatory)" [note] | J="Yes; 2012" [note] | K="44% of oil samples in surveyed households contained detectable levels of vitamin A" [note] | M="-"
    B,I  entered values: B=2012, I=2011
    C  entered values: C=0.266  fmt 0%
    G  EMPTY (no value, no formula)
[5] A="Côte d'Ivoire" | D="Severe" [note] | E="Retinol-binding protein" [note] | F="Yes" [note] | H="Oil (mandatory)" [note] | J="Yes; 2014 (city of Abidjan only)" [note] | K="98% of oil samples in surveyed markets were fortified with vitamin A" [note]
    B,I  entered values: B=2007, I=2007
    C,M  entered values: C=0.241, M=0.3005  fmt 0%
    G,L  EMPTY (no value, no formula)
[6] A="Democratic Republic of the Congo" | B="1998-99" [note] | D="Severe" [note] | E="Serum retinol" [note] | F="No" [note] | H="None" [note] | I:K="N/A"
    C,M  entered values: C=0.611, M=0.328  fmt 0%
[7] A="Guinea" | B="N/A" [note] | C:F="N/A" | H="Oil (mandatory)" [note] | J="None found" [note] | K="N/A"
    I  entered values: I=2012
    M  entered values: M=0.2774777778  fmt 0%
[8] A="Kenya" | D="Mild" [note] | E="Retinol-binding protein" [note] | F="Yes" [note] | H="Oil (mandatory); sugar (voluntary)" [note] | J="None found" [note] | K="N/A"
    B,I  entered values: B=2012, I=2012
    C,M  entered values: C=0.092, M=0.3636777778  fmt 0%
    G,L  EMPTY (no value, no formula)
[9] A="Mali" | B="N/A" [note] | C:F="N/A" | H="Oil (voluntary)" [note] | I="Unclear" [note] | J="None found" [note] | K="N/A"
    M  entered values: M=0.3055222222  fmt 0%
[10] A="Niger" | B:F="N/A" [note] | H="Oil (mandatory); sugar (mandatory)" [note] | I="Unclear" [note] | J="None found" [note] | K="N/A"
    M  entered values: M=0.3227777778  fmt 0%
[11] A="Nigeria" | D="Severe" [note] | E="Serum retinol" [note] | F="No" [note] | H="Oil (mandatory); wheat flour (mandatory)" | I="Oil: 2002; wheat flour: unclear" [note] | J="Yes; 2015 (Kano and Lagos states only)" [note] | K="7.6% of oil samples in surveyed households were fortified in Kano state, and 7.2% of oil samples were fortified in Lagos state. 22.7% of wheat flour samples in surveyed households were fortified in Kano state, and 5.4% were fortified in Lagos state." [note]
    B  entered values: B=2001
    C,M  entered values: C=0.295, M=0.2462  fmt 0%
    G,L  EMPTY (no value, no formula)
```
