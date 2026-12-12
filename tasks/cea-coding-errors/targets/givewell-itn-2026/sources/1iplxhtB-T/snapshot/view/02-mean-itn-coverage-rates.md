# Mean ITN coverage rates

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Name" | B="ISO3" | C="ID" | D="Year" | E="Age" | F="Pop" | G="Mean_ITN_coverage_rate" | H="Country average"
[2] A="Chad" | B="TCD" | E="all_ages" | I="Added by GiveWell"
    C:D  entered values: C=10000823, D=2017
    F  entered values: F=15262520.46  fmt #,##0
    G  entered values: G=0.4188940523  fmt 0.0%
    H  =AVERAGE(G2:G6)   <- as written in H2  fmt 0.0%
        values: H=0.3872509554
[3] A="Chad" | B="TCD" | E="all_ages" | H="-"
    C:D  entered values: C=10000823, D=2018
    F  entered values: F=15847131.78  fmt #,##0
    G  entered values: G=0.3631356103  fmt 0.0%
[4] A="Chad" | B="TCD" | E="all_ages" | H="-"
    C:D  entered values: C=10000823, D=2019
    F  entered values: F=16456862.22  fmt #,##0
    G  entered values: G=0.1907388975  fmt 0.0%
[5] A="Chad" | B="TCD" | E="all_ages" | H="-"
    C:D  entered values: C=10000823, D=2020
    F  entered values: F=17086794.34  fmt #,##0
    G  entered values: G=0.4612286678  fmt 0.0%
[6] A="Chad" | B="TCD" | E="all_ages" | H="-"
    C:D  entered values: C=10000823, D=2021
    F  entered values: F=17748179.77  fmt #,##0
    G  entered values: G=0.5022575492  fmt 0.0%
[7] A="DRC" | B="COD" | E="all_ages"
    C:D  entered values: C=10000839, D=2017
    F  entered values: F=82984113.63  fmt #,##0
    G  entered values: G=0.5641482201  fmt 0.0%
    H  =AVERAGE(G7:G11)   <- as written in H7  fmt 0.0%
        values: H=0.5507520449
[8] A="DRC" | B="COD" | E="all_ages" | H="-"
    C:D  entered values: C=10000839, D=2018
    F  entered values: F=85194377.87  fmt #,##0
    G  entered values: G=0.5181410108  fmt 0.0%
[9] A="DRC" | B="COD" | E="all_ages" | H="-"
    C:D  entered values: C=10000839, D=2019
    F  entered values: F=87412490.47  fmt #,##0
    G  entered values: G=0.578159144  fmt 0.0%
[10] A="DRC" | B="COD" | E="all_ages" | H="-"
    C:D  entered values: C=10000839, D=2020
    F  entered values: F=89647669.87  fmt #,##0
    G  entered values: G=0.5386808981  fmt 0.0%
[11] A="DRC" | B="COD" | E="all_ages" | H="-"
    C:D  entered values: C=10000839, D=2021
    F  entered values: F=91918800.89  fmt #,##0
    G  entered values: G=0.5546309516  fmt 0.0%
[12] A="Guinea" | B="GIN" | E="all_ages"
    C:D  entered values: C=10000873, D=2017
    F  entered values: F=11923101.93  fmt #,##0
    G  entered values: G=0.3804461695  fmt 0.0%
    H  =AVERAGE(G12:G16)   <- as written in H12  fmt 0.0%
        values: H=0.4550810664
[13] A="Guinea" | B="GIN" | E="all_ages" | H="-"
    C:D  entered values: C=10000873, D=2018
    F  entered values: F=12206708.48  fmt #,##0
    G  entered values: G=0.2455788548  fmt 0.0%
[14] A="Guinea" | B="GIN" | E="all_ages" | H="-"
    C:D  entered values: C=10000873, D=2019
    F  entered values: F=12498769.71  fmt #,##0
    G  entered values: G=0.6425708309  fmt 0.0%
[15] A="Guinea" | B="GIN" | E="all_ages" | H="-"
    C:D  entered values: C=10000873, D=2020
    F  entered values: F=12799861.67  fmt #,##0
    G  entered values: G=0.6334707937  fmt 0.0%
[16] A="Guinea" | B="GIN" | E="all_ages" | H="-"
    C:D  entered values: C=10000873, D=2021
    F  entered values: F=13110254.06  fmt #,##0
    G  entered values: G=0.3733386833  fmt 0.0%
[17] A="Nigeria" | B="NGA" | E="all_ages"
    C:D  entered values: C=10000939, D=2017
    F  entered values: F=206067535.6  fmt #,##0
    G  entered values: G=0.3587058512  fmt 0.0%
    H  =AVERAGE(G17:G21)   <- as written in H17  fmt 0.0%
        values: H=0.4244283793
[18] A="Nigeria" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10000939, D=2018
    F  entered values: F=211986786.5  fmt #,##0
    G  entered values: G=0.403094473  fmt 0.0%
[19] A="Nigeria" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10000939, D=2019
    F  entered values: F=217983196.2  fmt #,##0
    G  entered values: G=0.4173405759  fmt 0.0%
[20] A="Nigeria" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10000939, D=2020
    F  entered values: F=224055356.1  fmt #,##0
    G  entered values: G=0.4391706782  fmt 0.0%
[21] A="Nigeria" | B="NGA" | E="all_ages" | H="-"
    C:D  entered values: C=10000939, D=2021
    F  entered values: F=230214651.9  fmt #,##0
    G  entered values: G=0.5038303184  fmt 0.0%
[22] A="South Sudan" | B="SSD" | E="all_ages"
    C:D  entered values: C=10000990, D=2017
    F  entered values: F=11307090.69  fmt #,##0
    G  entered values: G=0.5141810205  fmt 0.0%
    H  =AVERAGE(G22:G26)   <- as written in H22  fmt 0.0%
        values: H=0.4257209513
[23] A="South Sudan" | B="SSD" | E="all_ages" | H="-"
    C:D  entered values: C=10000990, D=2018
    F  entered values: F=11613173.05  fmt #,##0
    G  entered values: G=0.3523501192  fmt 0.0%
[24] A="South Sudan" | B="SSD" | E="all_ages" | H="-"
    C:D  entered values: C=10000990, D=2019
    F  entered values: F=11926964.72  fmt #,##0
    G  entered values: G=0.3016344433  fmt 0.0%
[25] A="South Sudan" | B="SSD" | E="all_ages" | H="-"
    C:D  entered values: C=10000990, D=2020
    F  entered values: F=12249337.09  fmt #,##0
    G  entered values: G=0.4679992044  fmt 0.0%
[26] A="South Sudan" | B="SSD" | E="all_ages" | H="-"
    C:D  entered values: C=10000990, D=2021
    F  entered values: F=12581459.03  fmt #,##0
    G  entered values: G=0.4924399694  fmt 0.0%
[27] A="Togo" | B="TGO" | E="all_ages"
    C:D  entered values: C=10001006, D=2017
    F  entered values: F=7677254.221  fmt #,##0
    G  entered values: G=0.5498724773  fmt 0.0%
    H  =AVERAGE(G27:G31)   <- as written in H27  fmt 0.0%
        values: H=0.6509157657
[28] A="Togo" | B="TGO" | E="all_ages" | H="-"
    C:D  entered values: C=10001006, D=2018
    F  entered values: F=7863236.046  fmt #,##0
    G  entered values: G=0.6614703169  fmt 0.0%
[29] A="Togo" | B="TGO" | E="all_ages" | H="-"
    C:D  entered values: C=10001006, D=2019
    F  entered values: F=8048660.157  fmt #,##0
    G  entered values: G=0.561808953  fmt 0.0%
[30] A="Togo" | B="TGO" | E="all_ages" | H="-"
    C:D  entered values: C=10001006, D=2020
    F  entered values: F=8232825.922  fmt #,##0
    G  entered values: G=0.7484990226  fmt 0.0%
[31] A="Togo" | B="TGO" | E="all_ages" | H="-"
    C:D  entered values: C=10001006, D=2021
    F  entered values: F=8415751.236  fmt #,##0
    G  entered values: G=0.7329280587  fmt 0.0%
[32] A="Uganda" | B="UGA" | E="all_ages"
    C:D  entered values: C=10001015, D=2017
    F  entered values: F=39173946.95  fmt #,##0
    G  entered values: G=0.7756051113  fmt 0.0%
    H  =AVERAGE(G32:G36)   <- as written in H32  fmt 0.0%
        values: H=0.6584436881
[33] A="Uganda" | B="UGA" | E="all_ages" | H="-"
    C:D  entered values: C=10001015, D=2018
    F  entered values: F=40197156.94  fmt #,##0
    G  entered values: G=0.718150731  fmt 0.0%
[34] A="Uganda" | B="UGA" | E="all_ages" | H="-"
    C:D  entered values: C=10001015, D=2019
    F  entered values: F=41236009.72  fmt #,##0
    G  entered values: G=0.5320194543  fmt 0.0%
[35] A="Uganda" | B="UGA" | E="all_ages" | H="-"
    C:D  entered values: C=10001015, D=2020
    F  entered values: F=42285276.29  fmt #,##0
    G  entered values: G=0.6303532741  fmt 0.0%
[36] A="Uganda" | B="UGA" | E="all_ages" | H="-"
    C:D  entered values: C=10001015, D=2021
    F  entered values: F=43346456.65  fmt #,##0
    G  entered values: G=0.6360898697  fmt 0.0%
```
