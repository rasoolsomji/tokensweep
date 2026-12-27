# Vaccination Benefits (Scratch)

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Baseline Vaccination Rates (not currently used in CEA)" | C="Modeled on 'Vaccination' sheet of main GW model." | L="Key"
[2] B="Nigeria (UNICEF Data)" | C="Nigeria (GW)" | L="Came from GW CEA"
[3] A="Percentage of live births who received BCG vaccine, 2020" | E="So weirdly, GW says they get their data from the UNICEF source I pulled the data from in column B (like I literally pulled the URL from their sheet), but their data is different in a few key places. It seems like they just copied it wrong? Anyways, I'm opting to use the UNICEF raw data b/c I can't see a reason why GW's would be more correct." | L="Came from Taimaka program data"
    B:C  entered values: B=0.74, C=0.75  fmt 0%
[4] A="Percentage of surviving infants who received the first dose of DTP-containing vaccine, 2020" | L="Came from Taimaka research"
    B:C  entered values: B=0.7, C=0.7  fmt 0%
[5] A="Percentage of surviving infants who received the third dose of DTP-containing vaccine, 2020" | L="Calculation"
    B:C  entered values: B=0.62, C=0.56  fmt 0%
[6] A="Percentage of surviving infants who received the third dose of Hib-containing vaccine, 2020" | L="Used on another sheet"
    B:C  entered values: B=0.62, C=0.56  fmt 0%
[7] A="Percentage of surviving infants who received the first dose of measles-containing vaccine, 2020"
    B:C  entered values: B=0.6, C=0.59  fmt 0%
[8] A="Percentage of children who received the 2nd dose of measles-containing vaccine, 2020"
    B:C  entered values: B=0.38, C=0.36  fmt 0%
[9] A="Percentage of surviving infants who received the third dose of pneumococcal conjugate-containing vaccine (PCV), 2020"
    B:C  entered values: B=0.6, C=0.52  fmt 0%
[10] A="Percentage of surviving infants who received the last dose of rotavirus-containing vaccine (2nd or 3rd dose), 2020" | B:C="ND"
[11] A="Average of vaccination rates"
    B:C  =average(B3:B9)   <- as written in B11  fmt 0.00%
        values: B=0.6085714286, C=0.5771428571
[14] A="Double-counting adjustments" | B="Value" | E="In GW's words, this "accounts for the fact that vaccination probably' saves some of the same lives' as malnutrition treatment." For details on logic underlying these calculations, see 'Vaccination' sheet of main GW model, lines 26-40."
[15] A="Percentage of total deaths in children under 5 that causally require malnutrition"
    B  entered values: B=0.309  fmt 0.0%
[16] A="% of deaths prevented by vaccination that would also be prevented by malnutrition treatment (starting assumption)"
    B  =B15   <- as written in B16  fmt 0.0%
        values: B=0.309
[17] A="Adjustment for vaccine-preventable and malnutrition treatment-preventable deaths overlapping more commonly than by chance"
    B  entered values: B=1.5  fmt 0%
[18] A="Adjustment for some vaccine-preventable deaths occurring prior to malnutrition treatment"
    B  entered values: B=0.5  fmt 0%
[19] A="% of vaccine-preventable deaths that would also be prevented by malnutrition treatment, adjusted" | E="GW calculation"
    B  =B16*B17*B18   <- as written in B19  fmt 0.00%
        values: B=0.23175
[20] A="Double-counting adjustment for vaccination benefits in children who receive malnutrition treatment" | E="GW calculation. Used on main sheet."
    B  =1-B19   <- as written in B20  fmt 0.00%
        values: B=0.76825
[21] E="GW then subsequently further adjusts this figure to account for the fact that only some of the children they are modeling vaccination benefits for (b/c they model whole catchment area) will actually get malnutrition treatment (and thus only need to adjust for double counting for this fraction of population), buit I leave this out b/c we are only modeling program beneficiaries, and so double count …"
```
