# IR Mapper Synergist assays

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Source:" | B="Email communication with https://www.irmapper.com/, October 14, 2021"
[2] A="Country" | B="Locality" | C="Latitude" | D="Longitude" | E="Mosquito_collection_period" | F="Mosquito_collection_Year_start" | G="Mosquito_collection_year_end" | H="Vector_species" | I="Molecular_forms" | J="IR_Test_Method" | K="Chemical_class" | L="Chemical_type" | M="Insecticide_dosage" | N="IRAC_MoA" | O="IRAC_MoA_Code" | P="IR_Test_NumExposed" | Q="IR_Test_mortality" | R="Resistance_status" | S="R_Code" | T="IR_Mechanism_Name" | U="Kdr_frequency" | V="IR_Mechanism_Status" | W="IR_Mechanism_Status_Code" | X="Reference_Type" | Y="Reference_Name" | Z="URL"
[3] A="Nigeria" | B="Nassarawa" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=8.570515, D=8.308844, E=2015, F=2015, G=2015, Q=100
[4] A="Nigeria" | B="Lagos" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=6.524392, D=3.379219, E=2015, F=2015, G=2015, Q=90
[5] A="Nigeria" | B="Doma" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=8.1211, D=8.1816, E=2015, F=2015, G=2015, Q=100
[6] A="Nigeria" | B="Akaka-Remo" | E="October 2014-April 2015" | H="Anopheles funestus ss" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Djouaka et al. 2016" | Z="https://malariajournal.biomedcentral.com/articles/10.1186/s12936-016-1615-9"
    C:D,F:G,P:Q  entered values: C=6.949997, D=3.716666, F=2014, G=2015, P=70, Q=100
[7] A="Uganda" | B="Wakiso" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=0.097728, D=32.55562, E=2015, F=2015, G=2015, Q=100
[8] A="Uganda" | B="Wakiso" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=0.097728, D=32.55562, E=2015, F=2015, G=2015, Q=100
[9] A="Uganda" | B="Tororo" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,P:Q  entered values: C=0.61646, D=34.1453, E=2014, F=2014, G=2014, P=108, Q=98
[10] A="Uganda" | B="Tororo" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=0.61646, D=34.1453, E=2015, F=2015, G=2015, Q=98
[11] A="Uganda" | B="Soroti" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=1.713215, D=33.60634, E=2015, F=2015, G=2015, Q=100
[12] A="Uganda" | B="Jinja" | E="July-October 2011" | H="Anopheles gambiae ss" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Mawejje et al. 2012" | Z="http://onlinelibrary.wiley.com/doi/10.1111/j.1365-2915.2012.01055.x/abstract;jsessionid=AC17E478171005732F2BBECDAF8D2C5F.f03t04"
    C:D,F:G,M,P:Q  entered values: C=0.43095, D=33.22898, F=2011, G=2011, M=0.05, P=93, Q=33
[13] A="Uganda" | B="Jinja" | E="July-October 2011" | H="Anopheles gambiae ss" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Mawejje et al. 2012" | Z="http://onlinelibrary.wiley.com/doi/10.1111/j.1365-2915.2012.01055.x/abstract;jsessionid=AC17E478171005732F2BBECDAF8D2C5F.f03t05"
    C:D,F:G,M,P:Q  entered values: C=0.43095, D=33.22898, F=2011, G=2011, M=0.75, P=166, Q=24.7
[14] A="Uganda" | B="Jinja" | E="July-October 2011" | H="Anopheles arabiensis" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Mawejje et al. 2012" | Z="http://onlinelibrary.wiley.com/doi/10.1111/j.1365-2915.2012.01055.x/abstract;jsessionid=AC17E478171005732F2BBECDAF8D2C5F.f03t07"
    C:D,F:G,M,P:Q  entered values: C=0.43095, D=33.22898, F=2011, G=2011, M=0.05, P=208, Q=84.6
[15] A="Uganda" | B="Jinja" | E="July-October 2011" | H="Anopheles arabiensis" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Mawejje et al. 2012" | Z="http://onlinelibrary.wiley.com/doi/10.1111/j.1365-2915.2012.01055.x/abstract;jsessionid=AC17E478171005732F2BBECDAF8D2C5F.f03t08"
    C:D,F:G,M,P:Q  entered values: C=0.43095, D=33.22898, F=2011, G=2011, M=0.75, P=325, Q=56.9
[16] A="Uganda" | B="Lira" | H="Anopheles funestus sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,P:Q  entered values: C=2.258083, D=32.88741, E=2014, F=2014, G=2014, P=105, Q=100
[17] A="Uganda" | B="Lira" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=2.258083, D=32.88741, E=2015, F=2015, G=2015, Q=97.5
[18] A="Uganda" | B="Lira" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,P:Q  entered values: C=2.258083, D=32.88741, E=2014, F=2014, G=2014, P=40, Q=53
[19] A="Uganda" | B="Kanungu" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=-0.81931, D=29.72745, E=2015, F=2015, G=2015, Q=96
[20] A="Uganda" | B="Kanungu" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=-0.81931, D=29.72745, E=2015, F=2015, G=2015, Q=84
[21] A="Uganda" | B="Apac" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=1.98021, D=32.53182, E=2015, F=2015, G=2015, Q=79
[22] A="Uganda" | B="Apac" | H="Anopheles funestus sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | P="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2016" | Z="NA"
    C:G,Q  entered values: C=1.98021, D=32.53182, E=2015, F=2015, G=2015, Q=77
[23] A="Uganda" | B="Apac" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+12.5" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Okia et al. 2018" | Z="https://malariajournal.biomedcentral.com/articles/10.1186/s12936-018-2293-6"
    C:G,P:Q  entered values: C=1.873044, D=32.62764, E=2015, F=2015, G=2015, P=61, Q=78.7
[24] A="Uganda" | B="Lira" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+12.5" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Okia et al. 2018" | Z="https://malariajournal.biomedcentral.com/articles/10.1186/s12936-018-2293-6"
    C:G,P:Q  entered values: C=2.258083, D=32.88741, E=2015, F=2015, G=2015, P=30, Q=100
[25] A="Uganda" | B="Soroti" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+12.5" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Okia et al. 2018" | Z="https://malariajournal.biomedcentral.com/articles/10.1186/s12936-018-2293-6"
    C:G,P:Q  entered values: C=1.713181, D=33.60639, E=2015, F=2015, G=2015, P=29, Q=100
[26] A="Uganda" | B="Tororo" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+12.5" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Okia et al. 2018" | Z="https://malariajournal.biomedcentral.com/articles/10.1186/s12936-018-2293-6"
    C:G,P:Q  entered values: C=0.673599, D=34.18541, E=2015, F=2015, G=2015, P=29, Q=97.7
[27] A="Uganda" | B="Tororo" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+12.5" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Okia et al. 2018" | Z="https://malariajournal.biomedcentral.com/articles/10.1186/s12936-018-2293-6"
    C:G,P:Q  entered values: C=0.673599, D=34.18541, E=2015, F=2015, G=2015, P=44, Q=98.9
[28] A="Togo" | B="Kolokope" | E="June-December 2013" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ketoh et al. 2018" | Z="http://journals.plos.org/plosone/article?id=10.1371/journal.pone.0192492"
    C:D,F:G,P:Q  entered values: C=7.796695, D=1.291864, F=2013, G=2013, P=83, Q=92.8
[29] A="Togo" | B="Kolokope" | E="June-December 2013" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ketoh et al. 2018" | Z="http://journals.plos.org/plosone/article?id=10.1371/journal.pone.0192492"
    C:D,F:G,P:Q  entered values: C=7.796695, D=1.291864, F=2013, G=2013, P=87, Q=100
[30] A="Togo" | B="Kolokope" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published data" | Y="WHO Malaria Threats Map. 22nd January 2019" | Z="http://apps.who.int/malaria/maps/threats/"
    C:G,P:Q  entered values: C=7.796692, D=1.291877, E=2013, F=2013, G=2013, P=83, Q=92
[31] A="Togo" | B="Kolokope" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published data" | Y="WHO Malaria Threats Map. 22nd January 2019" | Z="http://apps.who.int/malaria/maps/threats/"
    C:G,P:Q  entered values: C=7.796692, D=1.291877, E=2013, F=2013, G=2013, P=87, Q=100
[32] A="Uganda" | B="Akibua Stadium" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=2.250408, D=32.90047, E=2017, F=2017, G=2017, P=100, Q=100
[33] A="Uganda" | B="Alelpec" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=1.79696, D=32.6351, E=2017, F=2017, G=2017, P=100, Q=100
[34] A="Uganda" | B="Araki" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=2.23961, D=32.95589, E=2017, F=2017, G=2017, P=100, Q=100
[35] A="Uganda" | B="Ocukuru" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=2.23961, D=32.95589, E=2017, F=2017, G=2017, P=100, Q=100
[36] A="Uganda" | B="Awanya" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=0.76417, D=34.02102, E=2017, F=2017, G=2017, P=101, Q=100
[37] A="Uganda" | B="Jiako" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=3.051475, D=30.90218, E=2017, F=2017, G=2017, P=100, Q=100
[38] A="Uganda" | B="Kirongo" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=0.55205, D=33.67842, E=2017, F=2017, G=2017, P=107, Q=100
[39] A="Uganda" | B="Kochkweyo" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=2.6955, D=32.2239, E=2017, F=2017, G=2017, P=100, Q=100
[40] A="Uganda" | B="Nankoma" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=0.438824, D=33.69866, E=2017, F=2017, G=2017, P=127, Q=100
[41] A="Uganda" | B="Patuda" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Acetylcholinesterase inhibitors" | O="1A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Moyes et al. 2019" | Z="https://www.nature.com/articles/s41597-019-0134-2"
    C:G,P:Q  entered values: C=2.75769, D=32.25821, E=2017, F=2017, G=2017, P=100, Q=98
[42] A="Uganda" | B="Bugiri" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.567136, D=33.74619, F=2018, G=2018, P=100, Q=100
[43] A="Uganda" | B="Gulu" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=2.772053, D=32.28831, F=2018, G=2018, P=100, Q=80
[44] A="Uganda" | B="Soroti" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.713195, D=33.60637, F=2018, G=2018, P=100, Q=99
[45] A="Uganda" | B="Kitgum" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=3.288407, D=32.87899, F=2018, G=2018, P=100, Q=100
[46] A="Uganda" | B="Bugiri" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.567136, D=33.74619, F=2018, G=2018, P=100, Q=100
[47] A="Uganda" | B="Gulu" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=2.772053, D=32.28831, F=2018, G=2018, P=100, Q=100
[48] A="Uganda" | B="Lira" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=2.258073, D=32.88744, F=2018, G=2018, P=100, Q=100
[49] A="Uganda" | B="Soroti" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.713195, D=33.60637, F=2018, G=2018, P=100, Q=97
[50] A="Uganda" | B="Hoima" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.339459, D=31.66485, F=2018, G=2018, P=100, Q=95
[51] A="Uganda" | B="Kamwenge" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.186068, D=30.45121, F=2018, G=2018, P=100, Q=86
[52] A="Uganda" | B="Katakwi" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.914109, D=33.95817, F=2018, G=2018, P=100, Q=100
[53] A="Uganda" | B="Kitgum" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=3.288407, D=32.87899, F=2018, G=2018, P=100, Q=100
[54] A="Uganda" | B="Nakaseke" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.224593, D=32.08433, F=2018, G=2018, P=100, Q=100
[55] A="Uganda" | B="Wakiso" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.063019, D=32.44672, F=2018, G=2018, P=100, Q=100
[56] A="Uganda" | B="Bugiri" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.567136, D=33.74619, F=2018, G=2018, P=100, Q=97
[57] A="Uganda" | B="Gulu" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=2.772053, D=32.28831, F=2018, G=2018, P=100, Q=79
[58] A="Uganda" | B="Soroti" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.713195, D=33.60637, F=2018, G=2018, P=100, Q=100
[59] A="Uganda" | B="Kamwenge" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.186068, D=30.45121, F=2018, G=2018, P=100, Q=42
[60] A="Uganda" | B="Kitgum" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=3.288407, D=32.87899, F=2018, G=2018, P=100, Q=100
[61] A="Uganda" | B="Nakaseke" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=1.224593, D=32.08433, F=2018, G=2018, P=100, Q=79
[62] A="Uganda" | B="Wakiso" | E="May-October 2018" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:D,F:G,P:Q  entered values: C=0.063019, D=32.44672, F=2018, G=2018, P=100, Q=100
[63] A="Nigeria" | B="Abak" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.003284, D=7.77428, E=2018, F=2018, G=2018, P=100, Q=93
    M  EMPTY (no value, no formula)
[64] A="Nigeria" | B="Abak" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.003284, D=7.77428, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[65] A="Nigeria" | B="Ikot Ekpene" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.174261, D=7.71458, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[66] A="Nigeria" | B="Ikot Ekpene" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.174261, D=7.71458, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[67] A="Nigeria" | B="Itu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.155122, D=8.02421, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[68] A="Nigeria" | B="Itu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.155122, D=8.02421, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[69] A="Nigeria" | B="Mkpat Enin" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=4.699963, D=7.768856, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[70] A="Nigeria" | B="Mkpat Enin" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=4.699963, D=7.768856, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[71] A="Nigeria" | B="Nsit Ubium" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=4.744118, D=7.93724, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[72] A="Nigeria" | B="Nsit Ubium" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=4.744118, D=7.93724, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[73] A="Nigeria" | B="Oron" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=4.807348, D=8.237631, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[74] A="Nigeria" | B="Oron" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=4.807348, D=8.237631, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[75] A="Nigeria" | B="Bauchi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=10.30078, D=9.8236, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[76] A="Nigeria" | B="Bauchi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=10.30078, D=9.8236, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[77] A="Nigeria" | B="Dass" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=10.10235, D=9.461074, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[78] A="Nigeria" | B="Dass" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=10.10235, D=9.461074, E=2018, F=2018, G=2018, P=100, Q=94
    M  EMPTY (no value, no formula)
[79] A="Nigeria" | B="Misau" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=11.31398, D=10.46523, E=2018, F=2018, G=2018, P=100, Q=97
    M  EMPTY (no value, no formula)
[80] A="Nigeria" | B="Misau" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=11.31398, D=10.46523, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[81] A="Nigeria" | B="Ningi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=11.07164, D=9.572935, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[82] A="Nigeria" | B="Ningi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=11.07164, D=9.572935, E=2018, F=2018, G=2018, P=100, Q=91
    M  EMPTY (no value, no formula)
[83] A="Nigeria" | B="Shira" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=11.46149, D=10.04573, E=2018, F=2018, G=2018, P=100, Q=97
    M  EMPTY (no value, no formula)
[84] A="Nigeria" | B="Shira" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=11.46149, D=10.04573, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[85] A="Nigeria" | B="Toro" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=10.05959, D=9.070932, E=2018, F=2018, G=2018, P=100, Q=97
    M  EMPTY (no value, no formula)
[86] A="Nigeria" | B="Toro" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=10.05959, D=9.070932, E=2018, F=2018, G=2018, P=100, Q=94
    M  EMPTY (no value, no formula)
[87] A="Nigeria" | B="Ebonyi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.177987, D=7.95929, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[88] A="Nigeria" | B="Ebonyi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.177987, D=7.95929, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[89] A="Nigeria" | B="Ezza North" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.282925, D=7.981084, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[90] A="Nigeria" | B="Ezza North" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.282925, D=7.981084, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[91] A="Nigeria" | B="Ezza South" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.113969, D=8.024687, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[92] A="Nigeria" | B="Ezza South" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.113969, D=8.024687, E=2018, F=2018, G=2018, P=100, Q=76
    M  EMPTY (no value, no formula)
[93] A="Nigeria" | B="Izzi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.552894, D=8.265058, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[94] A="Nigeria" | B="Izzi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.552894, D=8.265058, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[95] A="Nigeria" | B="Ohaozara" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.993151, D=7.764673, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[96] A="Nigeria" | B="Ohaozara" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=5.993151, D=7.764673, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[97] A="Nigeria" | B="Ohaukwu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.472537, D=8.002889, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[98] A="Nigeria" | B="Ohaukwu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.472537, D=8.002889, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[99] A="Nigeria" | B="Makurdi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.732339, D=8.539144, E=2018, F=2018, G=2018, P=100, Q=96
    M  EMPTY (no value, no formula)
[100] A="Nigeria" | B="Makurdi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.732339, D=8.539144, E=2018, F=2018, G=2018, P=100, Q=84
    M  EMPTY (no value, no formula)
[101] A="Nigeria" | B="Otukpo" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.198232, D=8.139332, E=2018, F=2018, G=2018, P=100, Q=97
    M  EMPTY (no value, no formula)
[102] A="Nigeria" | B="Otukpo" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.198232, D=8.139332, E=2018, F=2018, G=2018, P=100, Q=90
    M  EMPTY (no value, no formula)
[103] A="Nigeria" | B="Gboko" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.336842, D=9.001842, E=2018, F=2018, G=2018, P=100, Q=90
    M  EMPTY (no value, no formula)
[104] A="Nigeria" | B="Gboko" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.336842, D=9.001842, E=2018, F=2018, G=2018, P=100, Q=89
    M  EMPTY (no value, no formula)
[105] A="Nigeria" | B="Kwande" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.912555, D=9.456155, E=2018, F=2018, G=2018, P=100, Q=89
    M  EMPTY (no value, no formula)
[106] A="Nigeria" | B="Kwande" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.912555, D=9.456155, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[107] A="Nigeria" | B="Katsina-ala" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.165781, D=9.284106, E=2018, F=2018, G=2018, P=100, Q=90
    M  EMPTY (no value, no formula)
[108] A="Nigeria" | B="Katsina-ala" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.165781, D=9.284106, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[109] A="Nigeria" | B="Oju" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.890709, D=8.352656, E=2018, F=2018, G=2018, P=100, Q=90
    M  EMPTY (no value, no formula)
[110] A="Nigeria" | B="Oju" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=6.890709, D=8.352656, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[111] A="Nigeria" | B="Afijio" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.792333, D=3.904167, E=2018, F=2018, G=2018, P=100, Q=85
    M  EMPTY (no value, no formula)
[112] A="Nigeria" | B="Afijio" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.792333, D=3.904167, E=2018, F=2018, G=2018, P=100, Q=62
    M  EMPTY (no value, no formula)
[113] A="Nigeria" | B="Afijio" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.792333, D=3.904167, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[114] A="Nigeria" | B="Akinyele" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.5503, D=3.947, E=2018, F=2018, G=2018, P=100, Q=87
    M  EMPTY (no value, no formula)
[115] A="Nigeria" | B="Akinyele" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.5503, D=3.947, E=2018, F=2018, G=2018, P=100, Q=89
    M  EMPTY (no value, no formula)
[116] A="Nigeria" | B="Akinyele" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.5503, D=3.947, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[117] A="Nigeria" | B="Atiba" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.877833, D=3.944667, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[118] A="Nigeria" | B="Atiba" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.877833, D=3.944667, E=2018, F=2018, G=2018, P=100, Q=54
    M  EMPTY (no value, no formula)
[119] A="Nigeria" | B="Atiba" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.877833, D=3.944667, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[120] A="Nigeria" | B="Egbeda" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.992, D=4.208833, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[121] A="Nigeria" | B="Egbeda" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.992, D=4.208833, E=2018, F=2018, G=2018, P=100, Q=47
    M  EMPTY (no value, no formula)
[122] A="Nigeria" | B="Egbeda" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.992, D=4.208833, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[123] A="Nigeria" | B="Ibarapa East" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.541167, D=3.4195, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[124] A="Nigeria" | B="Ibarapa East" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.541167, D=3.4195, E=2018, F=2018, G=2018, P=100, Q=85
    M  EMPTY (no value, no formula)
[125] A="Nigeria" | B="Ibarapa East" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.541167, D=3.4195, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[126] A="Nigeria" | B="Oluyole" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.2225, D=3.8575, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[127] A="Nigeria" | B="Oluyole" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.2225, D=3.8575, E=2018, F=2018, G=2018, P=100, Q=94
    M  EMPTY (no value, no formula)
[128] A="Nigeria" | B="Oluyole" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Alphacypermethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=7.2225, D=3.8575, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[129] A="Nigeria" | B="Akwanga" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.901, D=8.412, E=2018, F=2018, G=2018, P=100, Q=81
    M  EMPTY (no value, no formula)
[130] A="Nigeria" | B="Doma" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.4, D=8.35, E=2018, F=2018, G=2018, P=100, Q=85
    M  EMPTY (no value, no formula)
[131] A="Nigeria" | B="Karu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.132, D=7.895, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[132] A="Nigeria" | B="Karu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.132, D=7.895, E=2018, F=2018, G=2018, P=100, Q=88
    M  EMPTY (no value, no formula)
[133] A="Nigeria" | B="Keana" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.147, D=8.798, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[134] A="Nigeria" | B="Keana" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.147, D=8.798, E=2018, F=2018, G=2018, P=100, Q=82
    M  EMPTY (no value, no formula)
[135] A="Nigeria" | B="Keffi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.952, D=7.891, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[136] A="Nigeria" | B="Keffi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.952, D=7.891, E=2018, F=2018, G=2018, P=100, Q=80
    M  EMPTY (no value, no formula)
[137] A="Nigeria" | B="Kokona" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.847, D=7.893, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[138] A="Nigeria" | B="Kokona" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.847, D=7.893, E=2018, F=2018, G=2018, P=100, Q=92
    M  EMPTY (no value, no formula)
[139] A="Nigeria" | B="Lafia" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.594, D=8.557, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[140] A="Nigeria" | B="Lafia" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.594, D=8.557, E=2018, F=2018, G=2018, P=100, Q=92
    M  EMPTY (no value, no formula)
[141] A="Nigeria" | B="Nasaraw" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.536, D=7.674, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[142] A="Nigeria" | B="Nasaraw" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.536, D=7.674, E=2018, F=2018, G=2018, P=100, Q=94
    M  EMPTY (no value, no formula)
[143] A="Nigeria" | B="Eggon" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.775, D=8.531, E=2018, F=2018, G=2018, P=100, Q=90
    M  EMPTY (no value, no formula)
[144] A="Nigeria" | B="Obi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.502, D=8.543, E=2018, F=2018, G=2018, P=100, Q=99
    M  EMPTY (no value, no formula)
[145] A="Nigeria" | B="Obi" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.502, D=8.543, E=2018, F=2018, G=2018, P=100, Q=93
    M  EMPTY (no value, no formula)
[146] A="Nigeria" | B="Toto" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.436, D=7.283, E=2018, F=2018, G=2018, P=100, Q=98
    M  EMPTY (no value, no formula)
[147] A="Nigeria" | B="Toto" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.436, D=7.283, E=2018, F=2018, G=2018, P=100, Q=91
    M  EMPTY (no value, no formula)
[148] A="Nigeria" | B="Wamba" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.956, D=8.608, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[149] A="Nigeria" | B="Wamba" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.956, D=8.608, E=2018, F=2018, G=2018, P=100, Q=91
    M  EMPTY (no value, no formula)
[150] A="Nigeria" | B="Langtang North" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.133333, D=9.78333, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[151] A="Nigeria" | B="Langtang North" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.133333, D=9.78333, E=2018, F=2018, G=2018, P=100, Q=81
    M  EMPTY (no value, no formula)
[152] A="Nigeria" | B="Langtang South" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.64208, D=9.81349, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[153] A="Nigeria" | B="Langtang South" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.64208, D=9.81349, E=2018, F=2018, G=2018, P=100, Q=80
    M  EMPTY (no value, no formula)
[154] A="Nigeria" | B="Mikang" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.01693, D=9.5396, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[155] A="Nigeria" | B="Mikang" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.01693, D=9.5396, E=2018, F=2018, G=2018, P=100, Q=83
    M  EMPTY (no value, no formula)
[156] A="Nigeria" | B="Quanpan" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.97762, D=9.2641, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[157] A="Nigeria" | B="Quanpan" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.97762, D=9.2641, E=2018, F=2018, G=2018, P=100, Q=81
    M  EMPTY (no value, no formula)
[158] A="Nigeria" | B="Shendam" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.82552, D=9.45972, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[159] A="Nigeria" | B="Shendam" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=8.82552, D=9.45972, E=2018, F=2018, G=2018, P=100, Q=81
    M  EMPTY (no value, no formula)
[160] A="Nigeria" | B="Wase" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.09465, D=9.93068, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[161] A="Nigeria" | B="Wase" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Not detected" | W="ND" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=9.09465, D=9.93068, E=2018, F=2018, G=2018, P=100, Q=82
    M  EMPTY (no value, no formula)
[162] A="Nigeria" | B="Bodinga" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=12.825, D=5.0221, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[163] A="Nigeria" | B="Bodinga" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=12.825, D=5.0221, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[164] A="Nigeria" | B="Gudu" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=13.4116, D=5.48, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[165] A="Nigeria" | B="IIIela" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=13.43, D=5.15, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[166] A="Nigeria" | B="IIIela" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=13.43, D=5.15, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[167] A="Nigeria" | B="Rabah" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=13.12254, D=5.50531, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[168] A="Nigeria" | B="Rabah" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=13.12254, D=5.50531, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[169] A="Nigeria" | B="Tambawal" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=12.698, D=4.859, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[170] A="Nigeria" | B="Tambawal" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=12.698, D=4.859, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[171] A="Nigeria" | B="Wamakko" | H="Anopheles gambiae sl" | I="NA" | J="CDC bottle bioassay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published report" | Y="PMI 2018" | Z="https://www.pmi.gov/resource-library/partner-reports"
    C:G,P:Q  entered values: C=13.23126, D=5.1176, E=2018, F=2018, G=2018, P=100, Q=100
    M  EMPTY (no value, no formula)
[172] A="Nigeria" | B="Hadiyau" | H="Anopheles coluzzii" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="DEF+Deltamethrin" | M="0.25+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Esterases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ibrahim et al. 2019" | Z="https://www.nature.com/articles/s41598-019-43634-4"
    C:D,F:G,P:Q  entered values: C=12.36056, D=9.9875, F=2017, G=2017, P=83, Q=56
    E  entered values: E=42948  fmt mmmm yyyy
[173] A="Nigeria" | B="Hadiyau" | H="Anopheles coluzzii" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ibrahim et al. 2019" | Z="https://www.nature.com/articles/s41598-019-43634-4"
    C:D,F:G,P:Q  entered values: C=12.36056, D=9.9875, F=2017, G=2017, P=87, Q=86
    E  entered values: E=42948  fmt mmmm yyyy
[174] A="Nigeria" | B="Kosofe LGA" | E="June 2017-May2018" | H="Anopheles gambiae ss" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Deltamethrin" | M="4+0.05" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Fagbohun et al. 2019" | Z="https://www.ncbi.nlm.nih.gov/pubmed/30753574"
    C:D,F:G,P:Q  entered values: C=6.6, D=3.4166, F=2017, G=2018, P=100, Q=80
[175] A="Nigeria" | B="Sharada" | E="June-September 2018" | H="Anopheles coluzzii" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ononamadu et al. 2020" | Z="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6958648/"
    C:D,F:G,P:Q  entered values: C=11.949, D=8.4897, F=2018, G=2018, P=100, Q=50
[176] A="Nigeria" | B="Wailari" | E="June-September 2018" | H="Anopheles coluzzii" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ononamadu et al. 2020" | Z="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6958648/"
    C:D,F:G,P:Q  entered values: C=11.888, D=8.503, F=2018, G=2018, P=100, Q=60
[177] A="Nigeria" | B="Gajerar Giwa" | H="Anopheles funestus sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N:O="NA" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Ibrahim et al. 2020" | Z="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7230678/"
    C:G,P:Q  entered values: C=13.19919, D=7.764861, E=43405, F=2018, G=2018, P=93, Q=78.73
[178] A="Nigeria" | B="Alimosho" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Fagbohun et al. 2020" | Z="https://www.nature.com/articles/s41598-020-64412-7"
    C:G,P:Q  entered values: C=6.574446, D=3.256987, E=2019, F=2019, G=2019, P=100, Q=88
[179] A="Nigeria" | B="Ibeju-Lekki" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Fagbohun et al. 2020" | Z="https://www.nature.com/articles/s41598-020-64412-7"
    C:G,P:Q  entered values: C=6.500076, D=3.804483, E=2019, F=2019, G=2019, P=100, Q=96
[180] A="Nigeria" | B="Badagry" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Fagbohun et al. 2020" | Z="https://www.nature.com/articles/s41598-020-64412-7"
    C:G,P:Q  entered values: C=6.43158, D=2.887652, E=2019, F=2019, G=2019, P=100, Q=98
[181] A="Nigeria" | B="Kosofe" | H="Anopheles gambiae sl" | I="NA" | J="WHO tube assay with synergist" | K="Pyrethroids" | L="PBO+Permethrin" | M="4+0.75" | N="Sodium channel modulators" | O="3A" | R:S="NA" | T="Oxidases" | U="NA" | V="Detected" | W="D" | X="Published article" | Y="Fagbohun et al. 2020" | Z="https://www.nature.com/articles/s41598-020-64412-7"
    C:G,P:Q  entered values: C=6.598781, D=3.409463, E=2019, F=2019, G=2019, P=100, Q=87
```
