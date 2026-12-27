# Petry et al. WRA

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Region" | C="Presumed and confirmed malaria cases per 100 in 20131 (0-<5% = 0; 5%-<15%= 1; 15%-<25%= 2; ≥ 25%=3)" | E="HIV prevalence in adults2 (0= <1%; 1= 1-9.9%; 2= 10-19.9%; 3= ≥ 20%)" | G="Obesity (BMI>30kg/m2) females 15+, 20103 (<20%= 0; 20-35%= 1; >35-50%= 2; >50%= 3)" | I="Proportion of population using improved drinking water sources (%), 20114 (>90%= 0; 76-90%= 1; 75-50%= 2; < 50%= 3)" | K="Proportion of population using improved sanitation facilities (%) 20114 (>90%= 0; 76-90%= 1; 75-50%= 2; < 50%= 3)" | M="Overall hygene infection score" | N="Schistosomiasis prevalence5 (0%= 0; <10%= 1; 10-49%= 2; > 50%=3)" | P="Total points (max15points)" | Q="Inflammation exposure: L=low (0-1.5); M= medium (>1.5-4); H= high (>4-7) VH= very high (>7)"
[2] C="Prevalence (%)" | D="Category" | E="Prevalence" | F="Category" | G="Prevalence (%)" | H="Category" | I="Proportion (%)" | J="Category" | K="Proportion (%)" | L="Category" | N="Prevalence" | O="Category"
[3] A="Afghanistan" | B="Asia, South, East and South East" | E="<0,1" | I="50-75" | K="<50" | Q="M"
    C:D,F:H,J,L:P  entered values: C=1, D=0, F=0, G=2.1, H=0, J=2, L=3, M=2.5, N=0, O=0, P=2.5
[4] A="Albania" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=23.8, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[5] A="Algeria" | B="North Africa/ Middle East" | C="<1" | E="<0,1" | I="76-90" | K=">90" | N="<10" | Q="L"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=16.2, H=0, J=1, L=0, M=0.5, O=1, P=1.5
[6] A="Andorra" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I=">90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=31.2, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[7] A="Angola" | B="Sub-Saharan Africa" | I="50-75" | K="50-75" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=14, D=1, E=2.4, F=1, G=8.7, H=0, J=2, L=2, M=2, O=2, P=6
[8] A="Antigua and Barbuda" | B="Latin America and Caribbean" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=25.3, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[9] A="Argentinia" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K=">90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.5, F=0, G=37.8, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[10] A="Armenia" | B="Central Asia and Europe" | C="0*" | I="> 90" | K="76-90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.2, F=0, G=19.8, H=0, J=0, L=1, M=0.5, N=0, O=0, P=0.5
[11] A="Australia" | B="Australasia" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=29.1, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[12] A="Austria" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=21.8, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[13] A="Azerbaijan" | B="Central Asia and Europe" | C="<1" | I="50-75" | K="76-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.2, F=0, G=24.9, H=1, J=2, L=1, M=1.5, N=0, O=0, P=2.5
[14] A="Bahamas" | B="Latin America and Caribbean" | C="0*" | I="> 90" | K=">90**" | Q="M"
    D:H,J,L:P  entered values: D=0, E=3.3, F=1, G=29.5, H=1, J=0, L=0, M=0, N=0, O=0, P=2
[15] A="Bahrain" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=37.9, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[16] A="Bangladesh" | B="Asia, South, East and South East" | C="<1" | E="<0,1" | I="76-90" | K="50-75" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=0.2, H=0, J=1, L=2, M=1.5, N=0, O=0, P=1.5
[17] A="Barbados" | B="Latin America and Caribbean" | C="0*" | I="> 90" | K=">90**" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.9, F=0, G=57.2, H=3, J=0, L=0, M=0, N=0, O=0, P=3
[18] A="Belarus" | B="Central Asia and Europe" | C="0*" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.4, F=0, G=32.2, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[19] A="Belgium" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=10.7, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[20] A="Belize" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K="76-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=1.2, F=1, G=21, H=1, J=0, L=1, M=0.5, N=0, O=0, P=2.5
[21] A="Benin" | B="Sub-Saharan Africa" | I="76-90" | K="<50" | N=">50" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=29, D=3, E=1.1, F=1, G=12.1, H=0, J=1, L=3, M=2, O=3, P=9
[22] A="Bhutan" | B="Asia, South, East and South East" | C="<1" | I="> 90" | K="<50" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.2, F=0, G=16.5, H=0, J=0, L=3, M=1.5, N=0, O=0, P=1.5
[23] A="Bolivia" | B="Latin America and Caribbean" | C="<1" | I="76-90" | K="<50" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=40.2, H=2, J=1, L=3, M=2, N=0, O=0, P=4
[24] A="Bosnia and Herzegovina" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=21.5, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[25] A="Botswana" | B="Sub-Saharan Africa" | C="<1" | I=">90" | K="50-75" | N="<10" | Q="H"
    D:H,J,L:M,O:P  entered values: D=0, E=25.2, F=3, G=17.7, H=0, J=0, L=2, M=1, O=1, P=5
[26] A="Brazil" | B="Latin America and Caribbean" | C="<1" | E="<0,1" | I="> 90" | K="76-90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=24.5, H=1, J=0, L=1, M=0.5, O=1, P=2.5
[27] A="Brunei" | B="Asia, South, East and South East" | C="0*" | E="<0,1" | I=">90**" | K=">90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=29.7, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[28] A="Bulgaria" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=19, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[29] A="Burkina Faso" | B="Sub-Saharan Africa" | I="76-90" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=40, D=3, E=0.9, F=0, G=1.7, H=0, J=1, L=3, M=2, O=2, P=7
[30] A="Burundi" | B="Sub-Saharan Africa" | I="50-75" | K="50-75" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=13, D=1, E=1.1, F=1, G=2.2, H=0, J=2, L=2, M=2, O=2, P=6
[31] A="Cambodia" | B="Asia, South, East and South East" | I="50-75" | K="<50" | N="<10" | Q="M"
    C:H,J,L:M,O:P  entered values: C=1, D=0, E=0.6, F=0, G=0.4, H=0, J=2, L=3, M=2.5, O=1, P=3.5
[32] A="Cameroon" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=23, D=2, E=4.8, F=1, G=13.8, H=0, J=2, L=3, M=2.5, O=2, P=7.5
[33] A="Canada" | B="North America" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=25.7, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[34] A="Cape Verde" | B="Sub-Saharan Africa" | C="<1" | I="76-90" | K="50-75" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.2, F=0, G=15.1, H=0, J=1, L=2, M=1.5, N=0, O=0, P=1.5
[35] A="Central African Republic" | B="Sub-Saharan Africa" | E="<0,1" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:D,F:H,J,L:M,O:P  entered values: C=31, D=3, F=0, G=1.5, H=0, J=2, L=3, M=2.5, O=2, P=7.5
[36] A="Chad" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=14, D=1, E=2.5, F=1, G=2.6, H=0, J=2, L=3, M=2.5, O=2, P=6.5
[37] A="Chile" | B="Latin America and Caribbean" | C="0*" | I="> 90" | K=">90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.4, F=0, G=39.1, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[38] A="China" | B="Asia, South, East and South East" | C="<1" | E="<0,1" | I="> 90" | K="50-75" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=3.6, H=0, J=0, L=2, M=1, N=0, O=0, P=1
[39] A="Colombia" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K="76-90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.4, F=0, G=26.1, H=1, J=0, L=1, M=0.5, N=0, O=0, P=1.5
[40] A="Comoros" | B="Sub-Saharan Africa" | I="50-75**" | K="<50**" | Q="H"
    C:H,J,L:P  entered values: C=16, D=2, E=2.1, F=1, G=9.6, H=0, J=2, L=3, M=2.5, N=0, O=0, P=5.5
[41] A="Congo" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=18, D=2, E=2.8, F=1, G=3.5, H=0, J=2, L=3, M=2.5, O=2, P=7.5
[42] A="Costa Rica" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=30.5, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[43] A="Cote d'Ivoire" | B="Sub-Saharan Africa" | I="76-90" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=37, D=3, E=3.5, F=1, G=6.2, H=0, J=1, L=3, M=2, O=2, P=8
[44] A="Croatia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=17.6, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[45] A="Cuba" | B="Latin America and Caribbean" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=31.5, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[46] A="Cyprus" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=24.7, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[47] A="Czech Republic" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=22.1, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[48] A="Denmark" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=8.3, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[49] A="Djibouti" | B="Sub-Saharan Africa" | I=">90" | K="50-75" | N="10-49" | Q="M"
    C:H,J,L:M,O:P  entered values: C=1, D=0, E=1.6, F=1, G=7.4, H=0, J=0, L=2, M=1, O=2, P=4
[50] A="Dominica" | B="Latin America and Caribbean" | C="0*" | E="<0,1" | I="> 90" | K="76-90**" | N="<10" | Q="H"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=52.6, H=3, J=0, L=1, M=0.5, O=1, P=4.5
[51] A="Dominican Republic" | B="Latin America and Caribbean" | C="<1" | I="76-90" | K="76-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=1, F=0, G=38.7, H=2, J=1, L=1, M=1, N=0, O=0, P=3
[52] A="DRC" | B="Sub-Saharan Africa" | I="<50" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=28, D=3, E=1, F=1, G=1.1, H=0, J=3, L=3, M=3, O=2, P=9
[53] A="Ecuador" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.6, F=0, G=19.1, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[54] A="Egypt" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=48, H=2, J=0, L=0, M=0, O=1, P=3
[55] A="El Salvador" | B="Latin America and Caribbean" | C="<1" | I="76-90" | K="50-75" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.6, F=0, G=20.2, H=1, J=1, L=2, M=1.5, N=0, O=0, P=2.5
[56] A="Equatorial Guinea" | B="Sub-Saharan Africa" | I="76-90**" | K="<50**" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=20, D=2, E=6.2, F=1, G=18.4, H=0, J=1, L=3, M=2, O=2, P=7
[57] A="Eritrea" | B="Sub-Saharan Africa" | I="50-75**" | K="<50**" | N="<10" | Q="M"
    C:H,J,L:M,O:P  entered values: C=1, D=0, E=0.7, F=0, G=0.1, H=0, J=2, L=3, M=2.5, O=1, P=3.5
[58] A="Estonia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=8.4, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[59] A="Ethiopia" | B="Sub-Saharan Africa" | I="<50" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=4, D=0, E=1.2, F=1, G=0, H=0, J=3, L=3, M=3, O=2, P=6
[60] A="Federated States of Micronesia" | B="Oceania" | C="0*" | E="<0,1" | I="76-90" | K="50-75" | Q="H"
    D,F:H,J,L:P  entered values: D=0, F=0, G=75.3, H=3, J=1, L=2, M=1.5, N=0, O=0, P=4.5
[61] A="Fiji" | B="Oceania" | C="0*" | I="> 90" | K="75-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.2, F=0, G=37.1, H=2, J=0, L=1, M=0.5, N=0, O=0, P=2.5
[62] A="Finnland" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=19.4, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[63] A="France" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=7.6, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[64] A="Gabon" | B="Sub-Saharan Africa" | I="76-90" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=21, D=2, E=3.9, F=1, G=19.2, H=0, J=1, L=3, M=2, O=2, P=7
[65] A="Georgia" | B="Central Asia and Europe" | C="<1" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=17.1, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[66] A="Germany" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=22.1, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[67] A="Ghana" | B="Sub-Saharan Africa" | I="76-90" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=31, D=3, E=1.5, F=1, G=5.9, H=0, J=1, L=3, M=2, O=2, P=8
[68] A="Greece" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=26.4, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[69] A="Grenada" | B="Latin America and Caribbean" | C="0*" | E="<0,1" | I=">90**" | K="76-90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=23.6, H=1, J=0, L=1, M=0.5, N=0, O=0, P=1.5
[70] A="Guatemala" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K="76-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.5, F=0, G=36.8, H=2, J=0, L=1, M=0.5, N=0, O=0, P=2.5
[71] A="Guinea" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=39, D=3, E=1.6, F=1, G=7.1, H=0, J=2, L=3, M=2.5, O=2, P=8.5
[72] A="Guinea-Bissau" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=11, D=1, E=3.7, F=1, G=3.7, H=0, J=2, L=3, M=2.5, O=2, P=6.5
[73] A="Guyana" | B="Latin America and Caribbean" | I="> 90" | K="76-90" | Q="M"
    C:H,J,L:P  entered values: C=8, D=1, E=1.8, F=1, G=19.4, H=0, J=0, L=1, M=0.5, N=0, O=0, P=2.5
[74] A="Haiti" | B="Latin America and Caribbean" | I="50-75" | K="<50" | Q="H"
    C:H,J,L:P  entered values: C=1, D=0, E=1.9, F=1, G=21.1, H=1, J=2, L=3, M=2.5, N=0, O=0, P=4.5
[75] A="Honduras" | B="Latin America and Caribbean" | C="<1" | I="76-90" | K="76-90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.5, F=0, G=16.7, H=0, J=1, L=1, M=1, N=0, O=0, P=1
[76] A="Hungary" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=16.1, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[77] A="Iceland" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=25.3, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[78] A="India" | B="Asia, South, East and South East" | I="> 90" | K="<50" | Q="L"
    C:H,J,L:P  entered values: C=1, D=0, E=0.3, F=0, G=2, H=0, J=0, L=3, M=1.5, N=0, O=0, P=1.5
[79] A="Indonesia" | B="Asia, South, East and South East" | I="76-90" | K="50-75" | Q="L"
    C:H,J,L:P  entered values: C=2, D=0, E=0.4, F=0, G=3.9, H=0, J=1, L=2, M=1.5, N=0, O=0, P=1.5
[80] A="Iran" | B="North Africa/ Middle East" | C="<1" | I="> 90" | K=">90" | N="<10" | Q="M"
    D:H,J,L:M,O:P  entered values: D=0, E=0.2, F=0, G=29.5, H=1, J=0, L=0, M=0, O=1, P=2
[81] A="Iraq" | B="North Africa/ Middle East" | C="<1" | E="<0,1" | I="76-90" | K="76-90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=19.1, H=0, J=1, L=1, M=1, O=1, P=2
[82] A="Ireland" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=10.4, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[83] A="Israel" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=25.9, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[84] A="Italy" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=13.7, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[85] A="Jamaica" | B="Latin America and Caribbean" | C="0*" | I="> 90" | K="76-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=1.6, F=1, G=48.3, H=2, J=0, L=1, M=0.5, N=0, O=0, P=3.5
[86] A="Japan" | B="Asia, South, East and South East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=1.1, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[87] A="Jordan" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=37.9, H=2, J=0, L=0, M=0, O=1, P=3
[88] A="Kazakhstan" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=11, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[89] A="Kenya" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=14, D=1, E=5.3, F=1, G=2.2, H=0, J=2, L=3, M=2.5, O=2, P=6.5
[90] A="Kiribati" | B="Oceania" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=46.1, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[91] A="Kuwait" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=55.2, H=3, J=0, L=0, M=0, N=0, O=0, P=3
[92] A="Kyrgyzstan" | B="Central Asia and Europe" | C="<1" | I="76-90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=14.2, H=0, J=1, L=0, M=0.5, N=0, O=0, P=0.5
[93] A="Laos" | B="Asia, South, East and South East" | I="50-75" | K="50-75" | N="<10" | Q="M"
    C:H,J,L:M,O:P  entered values: C=1, D=0, E=0.3, F=0, G=12.6, H=0, J=2, L=2, M=2, O=1, P=3
[94] A="Latvia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=15, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[95] A="Lebanon" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="76-90" | K=">90**" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=27.4, H=1, J=1, L=0, M=0.5, O=1, P=2.5
[96] A="Lesotho" | B="Sub-Saharan Africa" | C="<1" | I="76-90" | K="<50" | Q="H"
    D:H,J,L:P  entered values: D=0, E=23.4, F=3, G=36.1, H=2, J=1, L=3, M=2, N=0, O=0, P=7
[97] A="Liberia" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=36, D=3, E=1.2, F=1, G=13.4, H=0, J=2, L=3, M=2.5, O=2, P=8.5
[98] A="Libya" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="76-90**" | K=">90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=24.9, H=1, J=1, L=0, M=0.5, O=1, P=2.5
[99] A="Lithuania" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=13.9, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[100] A="Luxembourg" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=17.8, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[101] A="Macedonia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=24.3, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[102] A="Madagascar" | B="Sub-Saharan Africa" | I="<50" | K="<50" | N=">50" | Q="H"
    C:H,J,L:M,O:P  entered values: C=5, D=1, E=0.3, F=0, G=2.9, H=0, J=3, L=3, M=3, O=3, P=7
[103] A="Malawi" | B="Sub-Saharan Africa" | I="76-90" | K="50-75" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=21, D=2, E=10, F=2, G=2.4, H=0, J=1, L=2, M=1.5, O=2, P=7.5
[104] A="Malaysia" | B="Asia, South, East and South East" | C="<1" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.5, F=0, G=11, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[105] A="Maledives" | B="Asia, South, East and South East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=25, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[106] A="Mali" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=43, D=3, E=0.9, F=0, G=8.4, H=0, J=2, L=3, M=2.5, O=2, P=7.5
[107] A="Malta" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=36.5, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[108] A="Marshall Island" | B="Oceania" | C="0*" | E="<0,1" | I="50-75" | K="<50" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=18.5, H=0, J=2, L=3, M=2.5, N=0, O=0, P=2.5
[109] A="Mauritania" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=2, D=0, E=0.7, F=0, G=26.9, H=1, J=2, L=3, M=2.5, O=2, P=5.5
[110] A="Mauritius" | B="Sub-Saharan Africa" | C="0*" | I="76-90**" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.9, F=0, G=22.3, H=1, J=1, L=0, M=0.5, N=0, O=0, P=1.5
[111] A="Mexico" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K="76-90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.2, F=0, G=41, H=2, J=0, L=1, M=0.5, N=0, O=0, P=2.5
[112] A="Moldova" | B="Central Asia and Europe" | C="0*" | I="> 90" | K="76-90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.7, F=0, G=14.8, H=0, J=0, L=1, M=0.5, N=0, O=0, P=0.5
[113] A="Mongolia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="76-90" | K="50-75" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=36.6, H=2, J=1, L=2, M=1.5, N=0, O=0, P=3.5
[114] A="Montenegro" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=20.7, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[115] A="Morocco" | B="North Africa/ Middle East" | C="0*" | I="76-90" | K="50-75" | N="<10" | Q="M"
    D:H,J,L:M,O:P  entered values: D=0, E=0.1, F=0, G=23.1, H=1, J=1, L=2, M=1.5, O=1, P=3.5
[116] A="Mozambique" | B="Sub-Saharan Africa" | I="<50" | K="<50" | N=">50" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=34, D=3, E=10.6, F=2, G=3.4, H=0, J=3, L=3, M=3, O=3, P=11
[117] A="Myanmar" | B="Asia, South, East and South East" | C="<1" | I="76-90" | K="75-90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.7, F=0, G=11.3, H=0, J=1, L=1, M=1, N=0, O=0, P=1
[118] A="Namibia" | B="Sub-Saharan Africa" | C="<1" | I=">90" | K="<50" | N="<10" | Q="H"
    D:H,J,L:M,O:P  entered values: D=0, E=16, F=2, G=6.1, H=0, J=0, L=3, M=1.5, O=1, P=4.5
[119] A="Nepal" | B="Asia, South, East and South East" | C="<1" | I="76-90" | K="<50" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=0.3, H=0, J=1, L=3, M=2, N=0, O=0, P=2
[120] A="Netherlands" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=16.1, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[121] A="New Zealand" | B="Australasia" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=39.9, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[122] A="Nicaragua" | B="Latin America and Caribbean" | C="<1" | I="76-90" | K="50-75" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=41.1, H=2, J=1, L=2, M=1.5, N=0, O=0, P=3.5
[123] A="Niger" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=26, D=3, E=0.5, F=0, G=3.4, H=0, J=2, L=3, M=2.5, O=2, P=7.5
[124] A="Nigeria" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=33, D=3, E=3.2, F=1, G=8.1, H=0, J=2, L=3, M=2.5, O=2, P=8.5
[125] A="North Korea" | B="Asia, South, East and South East" | C="<1" | E="<0,1" | I="> 90" | K="75-90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=12.9, H=0, J=0, L=1, M=0.5, N=0, O=0, P=0.5
[126] A="Norway" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=10.7, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[127] A="Oman" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | N="<10" | Q="L"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=17, H=0, J=0, L=0, M=0, O=1, P=1
[128] A="Pakistan" | B="Asia, South, East and South East" | E="<0,1" | I="> 90" | K="<50" | Q="L"
    C:D,F:H,J,L:P  entered values: C=1, D=0, F=0, G=5, H=0, J=0, L=3, M=1.5, N=0, O=0, P=1.5
[129] A="Palestine" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I=">90**" | K=">90**" | N="<10" | Q="L"
    D,F,J,L:M,O:P  entered values: D=0, F=0, J=0, L=0, M=0, O=1, P=1
    G:H  EMPTY (no value, no formula)
[130] A="Panama" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K="50-75" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.6, F=0, G=22.2, H=1, J=0, L=2, M=1, N=0, O=0, P=2
[131] A="Papua New Guinea" | B="Oceania" | I="<50" | K="<50" | Q="H"
    C:H,J,L:P  entered values: C=17, D=2, E=0.5, F=0, G=6.1, H=0, J=3, L=3, M=3, N=0, O=0, P=5
[132] A="Paraguay" | B="Latin America and Caribbean" | C="<1" | I=">90" | K="50-75**" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=19.6, H=0, J=0, L=2, M=1, N=0, O=0, P=1
[133] A="Peru" | B="Latin America and Caribbean" | C="<1" | I="76-90" | K="50-75" | Q="M"
    D:H,J,L:P  entered values: D=0, E=0.4, F=0, G=37.7, H=2, J=1, L=2, M=1.5, N=0, O=0, P=3.5
[134] A="Philipines" | B="Asia, South, East and South East" | C="<1" | E="<0,1" | I="> 90" | K="50-75" | N="10-49" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=5.5, H=0, J=0, L=2, M=1, O=2, P=3
[135] A="Poland" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=18, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[136] A="Portugal" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=17.7, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[137] A="Qatar" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=31.6, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[138] A="Romania" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I=">90**" | K=">90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=12, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[139] A="Russia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K="50-75" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=23.6, H=1, J=0, L=2, M=1, N=0, O=0, P=2
[140] A="Rwanda" | B="Sub-Saharan Africa" | I="50-75" | K="50-75" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=11, D=1, E=2.8, F=1, G=1.6, H=0, J=2, L=2, M=2, O=2, P=6
[141] A="Saint Lucia" | B="Latin America and Caribbean" | C="0*" | E="<0,1" | I="> 90" | K="76-90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=41.7, H=2, J=0, L=1, M=0.5, N=0, O=0, P=2.5
[142] A="Saint Vincent and the Grenadines" | B="Latin America and Caribbean" | C="0*" | E="<0,1" | I="> 90" | K="76-90**" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=21.6, H=1, J=0, L=1, M=0.5, N=0, O=0, P=1.5
[143] A="Samoa" | B="Oceania" | C="0*" | E="<0,1" | I="> 90" | K="76-90**" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=60.9, H=3, J=0, L=1, M=0.5, N=0, O=0, P=3.5
[144] A="Sao Tomé and Principe" | B="Sub-Saharan Africa" | I=">90" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=9, D=1, E=1, F=1, G=5.7, H=0, J=0, L=3, M=1.5, O=2, P=5.5
[145] A="Saudi Arabia" | B="North Africa/ Middle East" | C="<1" | E="<0,1" | I="> 90" | K=">90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=36.4, H=2, J=0, L=0, M=0, O=1, P=3
[146] A="Senegal" | B="Sub-Saharan Africa" | I="50-75" | K="50-75" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=12, D=1, E=0.5, F=0, G=11.8, H=0, J=2, L=2, M=2, O=2, P=5
[147] A="Serbia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=20.6, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[148] A="Seychelles" | B="Sub-Saharan Africa" | C="0*" | E="<0,1" | I=">90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=43.2, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[149] A="Sierra Leone" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N=">50" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=40, D=3, E=1.4, F=1, G=16, H=0, J=2, L=3, M=2.5, O=3, P=9.5
[150] A="Singapore" | B="Asia, South, East and South East" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=2.9, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[151] A="Slovakia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=25.3, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[152] A="Slovenia" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=27.6, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[153] A="Solomon Islands" | B="Oceania" | E="<0,1" | I="76-90" | K="50-75" | Q="M"
    C:D,F:H,J,L:P  entered values: C=7, D=1, F=0, G=17.1, H=0, J=1, L=2, M=1.5, N=0, O=0, P=2.5
[154] A="Somalia" | B="Sub-Saharan Africa" | I="<50" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=7, D=1, E=0.5, F=0, G=3.4, H=0, J=3, L=3, M=3, O=2, P=6
[155] A="South Africa" | B="Sub-Saharan Africa" | C="<1" | I=">90" | K="50-75" | N="10-49" | Q="H"
    D:H,J,L:M,O:P  entered values: D=0, E=18.9, F=2, G=36.8, H=2, J=0, L=2, M=1, O=2, P=7
[156] A="South Korea" | B="Asia, South, East and South East" | C="<1" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=14.6, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[157] A="South Sudan" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:F,J,L:M,O:P  entered values: C=15, D=2, E=2.7, F=1, J=2, L=3, M=2.5, O=2, P=7.5
    G:H  EMPTY (no value, no formula)
[158] A="Spain" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=17.3, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[159] A="Sri Lanka" | B="Asia, South, East and South East" | C="<1" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=0.2, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[160] A="Sudan" | B="Sub-Saharan Africa" | E="<0,1" | I="50-75" | K="<50" | N="10-49" | Q="H"
    C:D,F:H,J,L:M,O:P  entered values: C=3, D=0, F=0, G=6.5, H=0, J=2, L=3, M=2.5, O=2, P=4.5
[161] A="Suriname" | B="Latin America and Caribbean" | C="<1" | I="> 90" | K="76-90" | N="<10" | Q="L"
    D:H,J,L:M,O:P  entered values: D=0, E=1, F=0, G=19.6, H=0, J=0, L=1, M=0.5, O=1, P=1.5
[162] A="Swaziland" | B="Sub-Saharan Africa" | C="<1" | I="50-75" | K="50-75" | N="10-49" | Q="H"
    D:H,J,L:M,O:P  entered values: D=0, E=27.7, F=3, G=16.5, H=0, J=2, L=2, M=2, O=2, P=7
[163] A="Sweden" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=12.4, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[164] A="Switzerland" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=20.6, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[165] A="Syria" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="76-90" | K=">90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=24.6, H=1, J=1, L=0, M=0.5, O=1, P=2.5
[166] A="Taiwan" | B="Asia, South, East and South East" | C="0*" | E="<0,1" | I="> 90" | K="50-75" | Q="L"
    D,F,J,L:P  entered values: D=0, F=0, J=0, L=2, M=1, N=0, O=0, P=1
    G:H  EMPTY (no value, no formula)
[167] A="Tajikistan" | B="Central Asia and Europe" | C="<1" | I="50-75" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.3, F=0, G=12.6, H=0, J=2, L=0, M=1, N=0, O=0, P=1
[168] A="Tanzania" | B="Sub-Saharan Africa" | C="<1" | I="50-75" | K="<50" | N=">50" | Q="VH"
    D:H,J,L:M,O:P  entered values: D=3, E=5.3, F=1, G=3.6, H=0, J=2, L=3, M=2.5, O=3, P=9.5
[169] A="Thailand" | B="Asia, South, East and South East" | C="<1" | I="> 90" | K=">90" | N="<10" | Q="M"
    D:H,J,L:M,O:P  entered values: D=0, E=1.1, F=1, G=11.1, H=0, J=0, L=0, M=0, O=1, P=2
[170] A="The Gambia" | B="Sub-Saharan Africa" | I="76-90" | K="50-75" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=23, D=2, E=1.8, F=1, G=3.6, H=0, J=1, L=2, M=1.5, O=2, P=6.5
[171] A="Timor-Leste" | B="Asia, South, East and South East" | E="<0,1" | I="50-75" | K="<50" | Q="M"
    C:D,F:H,J,L:P  entered values: C=8, D=1, F=0, G=17.7, H=0, J=2, L=3, M=2.5, N=0, O=0, P=3.5
[172] A="Togo" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=37, D=3, E=2.4, F=1, G=7.3, H=0, J=2, L=3, M=2.5, O=2, P=8.5
[173] A="Tonga" | B="Oceania" | C="0*" | E="<0,1" | I="> 90" | K="76-90**" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=78.1, H=3, J=0, L=1, M=0.5, N=0, O=0, P=3.5
[174] A="Trinidad and Tobago" | B="Latin America and Caribbean" | C="0*" | I="> 90" | K=">90" | Q="M"
    D:H,J,L:P  entered values: D=0, E=1.6, F=1, G=52.7, H=3, J=0, L=0, M=0, N=0, O=0, P=4
[175] A="Tunisia" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I="> 90" | K="76-90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=32.6, H=1, J=0, L=1, M=0.5, O=1, P=2.5
[176] A="Turkey" | B="North Africa/ Middle East" | C="<1" | E="<0,1" | I="> 90" | K=">90" | N="<10" | Q="M"
    D,F:H,J,L:M,O:P  entered values: D=0, F=0, G=32.5, H=1, J=0, L=0, M=0, O=1, P=2
[177] A="Turkmenistan" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="50-75" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=15, H=0, J=2, L=0, M=1, N=0, O=0, P=1
[178] A="Uganda" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=21, D=2, E=7.3, F=1, G=1.9, H=0, J=2, L=3, M=2.5, O=2, P=7.5
[179] A="Ukraine" | B="Central Asia and Europe" | C="0*" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.9, F=0, G=19.4, H=0, J=0, L=0, M=0, N=0, O=0, P=0
[180] A="United Arab Emirates" | B="North Africa/ Middle East" | C="0*" | E="<0,1" | I=">90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=42, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[181] A="United Kingdom" | B="Central Asia and Europe" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="L"
    D,F:H,J,L:P  entered values: D=0, F=0, G=26.3, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[182] A="United States" | B="North America" | C="0*" | E="<0,1" | I="> 90" | K=">90" | Q="M"
    D,F:H,J,L:P  entered values: D=0, F=0, G=48.3, H=2, J=0, L=0, M=0, N=0, O=0, P=2
[183] A="Uruguay" | B="Latin America and Caribbean" | C="0*" | I="> 90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.7, F=0, G=29.8, H=1, J=0, L=0, M=0, N=0, O=0, P=1
[184] A="Uzbekistan" | B="Central Asia and Europe" | C="<1" | I="76-90" | K=">90" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.1, F=0, G=17.6, H=0, J=1, L=0, M=0.5, N=0, O=0, P=0.5
[185] A="Vanuatu" | B="Oceania" | E="<0,1" | I="> 90" | K="50-75" | Q="M"
    C:D,F:H,J,L:P  entered values: C=3, D=0, F=0, G=31.4, H=1, J=0, L=2, M=1, N=0, O=0, P=2
[186] A="Venezuela" | B="Latin America and Caribbean" | C="<1" | I=">90**" | K="76-90**" | N="<10" | Q="M"
    D:H,J,L:M,O:P  entered values: D=0, E=0.6, F=0, G=33, H=1, J=0, L=1, M=0.5, O=1, P=2.5
[187] A="Vietnam" | B="Asia, South, East and South East" | C="<1" | I="> 90" | K="50-75" | Q="L"
    D:H,J,L:P  entered values: D=0, E=0.4, F=0, G=0.7, H=0, J=0, L=2, M=1, N=0, O=0, P=1
[188] A="Yemen" | B="North Africa/ Middle East" | I="50-75" | K="76-90" | N="10-49" | Q="M"
    C:H,J,L:M,O:P  entered values: C=2, D=0, E=0.1, F=0, G=6.2, H=0, J=2, L=1, M=1.5, O=2, P=3.5
[189] A="Zambia" | B="Sub-Saharan Africa" | I="50-75" | K="<50" | N="10-49" | Q="VH"
    C:H,J,L:M,O:P  entered values: C=21, D=2, E=12.4, F=2, G=1.5, H=0, J=2, L=3, M=2.5, O=2, P=8.5
[190] A="Zimbabwe" | B="Sub-Saharan Africa" | I="76-90" | K="<50" | N="10-49" | Q="H"
    C:H,J,L:M,O:P  entered values: C=7, D=1, E=16.7, F=2, G=16.7, H=0, J=1, L=3, M=2, O=2, P=7
```
