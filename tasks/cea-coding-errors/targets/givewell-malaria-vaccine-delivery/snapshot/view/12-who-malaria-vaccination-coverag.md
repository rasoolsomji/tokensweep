# WHO Malaria vaccination coverag

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Malaria vaccination coverage"
[2] A="Source: WHO/UNICEF ("WUENIC") These data represent administrative and official Malaria vaccination coverage reported annually through the WHO/UNICEF Joint Reporting Form on Immunization (JRF). Data is updated as country data is received."
[3] A="GROUP" | B="CODE" | C="NAME" | D="YEAR" | E="ANTIGEN" | F="ANTIGEN_DESCRIPTION" | G="COVERAGE_CATEGORY" | H="COVERAGE_CATEGORY_DESCRIPTION" | I="TARGET_NUMBER" | J="DOSES" | K="COVERAGE" | M="Relative coverage rates (calculated)" | N="Modeled rates (GW estimated)"
[4] A="COUNTRIES" | B="BFA" | C="Burkina Faso" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=885971, J=454274, K=51.27
[5] A="COUNTRIES" | B="BFA" | C="Burkina Faso" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=885971, J=266141, K=30.04
    M  =K5/K4   <- as written in M5  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.5859176907
    N  =INDEX('Children vaccinated'!$63:$63,MATCH(C5,'Children vaccinated'!$2:$2,0))   <- as written in N5  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.612173913
    L  EMPTY (no value, no formula)
[6] A="COUNTRIES" | B="BFA" | C="Burkina Faso" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=859815, J=152053, K=17.68
    M  =K6/K5   <- as written in M6  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.5885486019
    N  =INDEX('Children vaccinated'!$58:$58,MATCH(C6,'Children vaccinated'!$2:$2,0))   <- as written in N6  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.4662529833
    L  EMPTY (no value, no formula)
[7] A="COUNTRIES" | B="BFA" | C="Burkina Faso" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=51.27
[8] A="COUNTRIES" | B="BFA" | C="Burkina Faso" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=30.04
[9] A="COUNTRIES" | B="BFA" | C="Burkina Faso" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=17.68
[10] A="COUNTRIES" | B="COD" | C="DRC" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=1202686, J=1032544, K=85.85
[11] A="COUNTRIES" | B="COD" | C="DRC" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=1202686, J=512975, K=42.65
    M  =K11/K10   <- as written in M11  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.4967967385
    N  =INDEX('Children vaccinated'!$63:$63,MATCH(C11,'Children vaccinated'!$2:$2,0))   <- as written in N11  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.5148603352
    L  EMPTY (no value, no formula)
[12] A="COUNTRIES" | B="COD" | C="DRC" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=41663, J=9912, K=23.79
    M  =K12/K11   <- as written in M12  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.5577960141
    N  =INDEX('Children vaccinated'!$58:$58,MATCH(C12,'Children vaccinated'!$2:$2,0))   <- as written in N12  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.4266666667
    L  EMPTY (no value, no formula)
[13] A="COUNTRIES" | B="COD" | C="DRC" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=85.85
[14] A="COUNTRIES" | B="COD" | C="DRC" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=42.65
[15] A="COUNTRIES" | B="COD" | C="DRC" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=23.79
[16] A="COUNTRIES" | B="MOZ" | C="Mozambique" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=239591, J=251942, K=105.16
[17] A="COUNTRIES" | B="MOZ" | C="Mozambique" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=239591, J=193350, K=80.7
    M  =K17/K16   <- as written in M17  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.767402054
    N  =INDEX('Children vaccinated'!$63:$63,MATCH(C17,'Children vaccinated'!$2:$2,0))   <- as written in N17  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.4732247557
    L  EMPTY (no value, no formula)
[18] A="COUNTRIES" | B="MOZ" | C="Mozambique" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=227647, J=87106, K=38.26
    M  =K18/K17   <- as written in M18  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.4741016109
    N  =INDEX('Children vaccinated'!$58:$58,MATCH(C18,'Children vaccinated'!$2:$2,0))   <- as written in N18  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.399853211
    L  EMPTY (no value, no formula)
[19] A="COUNTRIES" | B="MOZ" | C="Mozambique" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=105.16
[20] A="COUNTRIES" | B="MOZ" | C="Mozambique" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=80.7
[21] A="COUNTRIES" | B="MOZ" | C="Mozambique" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=38.26
[22] A="COUNTRIES" | B="NGA" | C="Nigeria" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=336641, J=265988, K=79.01
[23] A="COUNTRIES" | B="NGA" | C="Nigeria" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=336641, J=189050, K=56.16
    M  =K23/K22   <- as written in M23  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.7107961018
    N  =INDEX('Children vaccinated'!$63:$63,MATCH(C23,'Children vaccinated'!$2:$2,0))   <- as written in N23  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.5699368421
    L  EMPTY (no value, no formula)
[24] A="COUNTRIES" | B="NGA" | C="Nigeria" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=336641, J=89243, K=26.51
    M  =K24/K23   <- as written in M24  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.4720441595
    N  =INDEX('Children vaccinated'!$58:$58,MATCH(C24,'Children vaccinated'!$2:$2,0))   <- as written in N24  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.4512
    L  EMPTY (no value, no formula)
[25] A="COUNTRIES" | B="NGA" | C="Nigeria" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="OFFICIAL" | H="Official coverage"
    D  entered values: D=2025
[26] A="COUNTRIES" | B="NGA" | C="Nigeria" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="OFFICIAL" | H="Official coverage"
    D  entered values: D=2025
[27] A="COUNTRIES" | B="NGA" | C="Nigeria" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="OFFICIAL" | H="Official coverage"
    D  entered values: D=2025
[28] A="COUNTRIES" | B="UGA" | C="Uganda" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=1027950, J=1056999, K=102.83
[29] A="COUNTRIES" | B="UGA" | C="Uganda" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="ADMIN" | H="Administrative coverage"
    D,I:K  entered values: D=2025, I=1027950, J=492316, K=47.89
    M  =K29/K28   <- as written in M29  (pattern 1 of 2 in this row)  fmt 0%
        values: M=0.4657201206
    N  =INDEX('Children vaccinated'!$63:$63,MATCH(C29,'Children vaccinated'!$2:$2,0))   <- as written in N29  (pattern 2 of 2 in this row)  fmt 0%
        values: N=0.576744186
    L  EMPTY (no value, no formula)
[30] A="COUNTRIES" | B="UGA" | C="Uganda" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="ADMIN" | H="Administrative coverage"
    D  entered values: D=2025
[31] A="COUNTRIES" | B="UGA" | C="Uganda" | E="MALARIA1" | F="Malaria vaccine, 1st dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=103
[32] A="COUNTRIES" | B="UGA" | C="Uganda" | E="MALARIA3" | F="Malaria vaccine, 3rd dose" | G="OFFICIAL" | H="Official coverage"
    D,K  entered values: D=2025, K=48
[33] A="COUNTRIES" | B="UGA" | C="Uganda" | E="MALARIA4" | F="Malaria vaccine, 4th dose" | G="OFFICIAL" | H="Official coverage"
    D  entered values: D=2025
[34] A="Exported: 2026-11-9 21:19 UTC"
```
