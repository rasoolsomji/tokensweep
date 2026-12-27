# Summary

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="This table summarizes how malaria burden in currently unfunded health zones (or least funded provinces for data sources that do not offer health zone-level granularity) compares to national averages."
[2] A="This adjustment was calculated by assigning equal weight to three methodologies of calculating how much lower burden might be in currently unfunded/underfunded targeted subnational areas of the DRC: (1) using health-zone level malaria burden data shared by AMF, comparing unfunded health zones with the national average; (2) using less granular province-level malaria burden data observed in the same…"
[4] B="Prevalence (%)" | C="Incidence (per 1k)" | D="Mortality (per 100k)"
[5] A="Method 1: Using health-zone level malaria burden data shared by AMF, comparing unfunded health zones with the national average"
[6] A="National average, AMF"
    B:D  ='AMF Source Data'!O17   <- as written in B6  fmt 0%
        values: B=0.3085019807, C=223.5678459, D=15.79003865
[7] A="Average in funded health zones (1a - 2b), AMF"
    B:D  ='AMF Source Data'!O18   <- as written in B7  fmt 0%
        values: B=0.3868616528, C=258.2639853, D=20.96395731
[8] A="Average in unfunded health zones (2b - 5), AMF"
    B:D  ='AMF Source Data'!O19   <- as written in B8  fmt 0%
        values: B=0.1764381605, C=165.0925538, D=7.070151935
[9] A="Funded as % of national average"
    B:D  =B7/B6   <- as written in B9  fmt 0%
        values: B=1.254000548, C=1.155192887, D=1.327669791
[10] A="Unfunded as % of national average, AMF"
    B:D  =B8/B6   <- as written in B10  fmt 0%
        values: B=0.5719190526, C=0.7384449813, D=0.4477602677
[11] A="Method 2: Using province-level malaria burden data observed in the same AMF dataset, comparing the currently least funded provinces with the national average"
[12] A="Average in least-funded provinces, AMF" [note]
    B:D  =average.weighted('Malaria burden (MAP vs AMF)'!D2:D6,'Malaria burden (MAP vs AMF)'!$C2:$C6)   <- Google-only formula recovered from the export wrapper, as in B12; the stored result is all the export keeps  fmt 0.0%
        values: B=0.1743851218, C=168.0050127, D=9.287776064
[13] A="Average in other provinces, AMF" [note]
    B:D  =average.weighted('Malaria burden (MAP vs AMF)'!D7:D27,'Malaria burden (MAP vs AMF)'!$C7:$C27)   <- Google-only formula recovered from the export wrapper, as in B13; the stored result is all the export keeps  fmt 0.0%
        values: B=0.3887966136, C=256.8328459, D=19.68288846
[14] A="Other as % of national average, AMF"
    B:D  =B13/B6   <- as written in B14  fmt 0%
        values: B=1.260272666, C=1.148791521, D=1.246538333
[15] A="Least funded as % of national average, AMF"
    B:D  =B12/B6   <- as written in B15  fmt 0%
        values: B=0.5652641886, C=0.7514721625, D=0.5882047706
[16] A="Method 3: Using province-level malaria burden data modeled by MAP, comparing the currently least funded provinces with the national average"
[17] A="National average, MAP"
    B:D  ='Malaria burden (MAP vs AMF)'!G28   <- as written in B17  fmt 0%
        values: B=0.3031668942, C=290.3687648, D=59.16721526
[18] A="Average, least funded provinces (MAP)"
    B:D  =average.weighted('Malaria burden (MAP vs AMF)'!G2:G6,'Malaria burden (MAP vs AMF)'!$C2:$C6)   <- Google-only formula recovered from the export wrapper, as in B18; the stored result is all the export keeps  fmt 0.0%
        values: B=0.162204891, C=189.5248039, D=38.13070957
[19] A="Average, other provinces (MAP)"
    B:D  =average.weighted('Malaria burden (MAP vs AMF)'!G7:G27,'Malaria burden (MAP vs AMF)'!$C7:$C27)   <- Google-only formula recovered from the export wrapper, as in B19; the stored result is all the export keeps  fmt 0.0%
        values: B=0.3875596573, C=350.7431942, D=71.76159389
[20] A="Other as % of national average (MAP)"
    B:D  =B19/B17   <- as written in B20  fmt 0%
        values: B=1.278370642, C=1.207923292, D=1.212860764
[21] A="Least funded as % of national average (MAP)"
    B:D  =B18/B17   <- as written in B21  fmt 0%
        values: B=0.5350349728, C=0.6527038263, D=0.6444567215
[22] A="Straight average of three metrics for least-funded areas"
    B:D  =AVERAGE(B10,B15,B21)   <- as written in B22  fmt 0%
        values: B=0.5574060713, C=0.71420699, D=0.5601405866
[23] A="Adjustments for targeted subnational areas in DRC compared to national average"
    B:D  =-FLOOR(1 - B22, 0.05)   <- as written in B23  fmt 0%
        values: B=-0.4, C=-0.25, D=-0.4
```
