# HKI Coverage Surveys

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] H="Routine"
[3] B="Country" | C="Semester" | D="Year" | E="Location" | F="VAS coverage" | G="% at home" | H="% at health facility" | I="% other" | J="Source" | K="Notes"
[4] B="DRC" | E="Kasai Oriental province" | J="PECS, pp. 23 - 24"
    C:D  entered values: C=1, D=2022
    F:H  entered values: F=0.911, G=0.963, H=0.019  fmt 0.00%
    I  =100%-SUM(G4:H4)   <- as written in I4  fmt 0.00%
        values: I=0.018
[5] B="Cameroon" | E="Central and Littoral regions" | J="PECS (pp. 45 - 47)" | K="At the time of the campaign"
    C:D  entered values: C=1, D=2022
    F:G  entered values: F=0.677, G=0.753  fmt 0.00%
    H  =5.9%+2.4%   <- as written in H5  (pattern 1 of 2 in this row)  fmt 0.00%
        values: H=0.083
    I  =100%-SUM(G5:H5)   <- as written in I5  (pattern 2 of 2 in this row)  fmt 0.00%
        values: I=0.164
[6] B="Burkina Faso" | E="Kombisirri (in Centre-Sud region; HKI-supported), as well as another UNICEF district" | J="PECS (pp. 35 - 37)" | K="Specifically evaluating the coverage of campaign days"
    C:D  entered values: C=2, D=2021
    F:H  entered values: F=0.861, G=0.964, H=0.006  fmt 0.00%
    I  =100%-SUM(G6:H6)   <- as written in I6  fmt 0.00%
        values: I=0.03
[7] B="Guinea" | E="Kinda and Labe regions, as well as other non-HKI regions" | J="PECS (pp. 28 - 30)" | K="Specifically evaluating the campaign - based on questionnaire; conducted by NI"
    C:D  entered values: C=2, D=2021
    F:H  entered values: F=0.862, G=0.911, H=0.034  fmt 0.00%
    I  =100%-SUM(G7:H7)   <- as written in I7  fmt 0.00%
        values: I=0.055
[8] B="Mali" | E="Kayes, Ségou, Sikasso, Koulikoro and in the district of Bamako." | K="Specifically evaluating the campaign - based on questionnaire"
    C:D  entered values: C=1, D=2021
[9] B="Niger" | E="All regions except Diffa; HKI support Zinder, Dosso, Maradi, and Tahoua regions" | J="PECS" | K="Specifically evaluating the campaign - based on questionnaire"
    C:D  entered values: C=2, D=2021
[10] B="Cote d'Ivoire" | E="72 districts" | J="PECS (p. 27)" | K="Specifically evaluating the campaign - based on description of results"
    C:D  entered values: C=2, D=2020
[11] B="Mali" | E="Kayes, Ségou, Sikasso, Koulikoro and in the district of Bamako - results shared for HKI only" | J="PECS (pp. 33 - 35)" | K="Specifically evaluating the campaign - based on description of only targeting households with children who would be 6-59 months at the time of the camapign (p. 12)"
    C:D  entered values: C=2, D=2020
    F,H  entered values: F=0.688, H=0.032  fmt 0.00%
    G  entered values: G=0.89  fmt 0%
    I  =100%-SUM(G11:H11)   <- as written in I11  fmt 0%
        values: I=0.078
[25] B="Not sure how to incorporate - need to read more about Kenya context"
[26] B="Kenya" | E="Taita Taveta County" | J="PECS (p. 31)" | K=""At home" = Malezi Bora, "Any other time" = routine"
    C:D  entered values: C=1, D=2022
    F  entered values: F=0.9  fmt 0%
    G  =80.5%/F26   <- as written in G26  (pattern 1 of 2 in this row)  fmt 0.00%
        values: G=0.8944444444
    H  =9.5%/F26   <- as written in H26  (pattern 2 of 2 in this row)  fmt 0.00%
        values: H=0.1055555556
[27] G="^ also information about where during Malezi Bora (June)"
```
