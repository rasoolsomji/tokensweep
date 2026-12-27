# Petry et al. PSAC

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Country" | B="Region" | C="Presumed and confirmed malaria cases per 100 in 20131 (0-<5% = 0; 5%-<15%= 1; 15%-<25%= 2; ≥ 25%=3)" | E="Proportion of population using improved drinking water sources (%), 20113 (>90%= 0; 76-90%= 1; 75-50%= 2; < 50%= 3)" | G="Proportion of population using improved sanitation facilities (%) 20113 (>90%= 0; 76-90%= 1; 75-50%= 2; < 50%= 3)" | I="Overall hygene inflammation score" | J="Schistosomiasis prevalence4 (0%= 0; <10%= 1; 10-49%= 2; > 50%= 3)" | L="Total score (max 9)" | M="Inflammation exposure: L=low (0-1.0); M= medium (>1-2.5); H= high (>2.5-6) VH= very high (>6)"
[2] C="Prevalence (%)" | D="Category" | E="Proportion (%)" | F="Category" | G="Proportion (%)" | H="Category" | J="Prevalence (%)" | K="Category"
[4] A="Afghanistan" | B="Asia, South, East and South East" | E="50-75" | G="<50" | M="M"
    C:D,F,H:L  entered values: C=1, D=0, F=2, H=3, I=2.5, J=0, K=0, L=2.5
[5] A="Albania" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[6] A="Algeria" | B="North Africa/ Middle East" | C="<1" | E="76-90" | G=">90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=1, H=0, I=0.5, K=1, L=1.5
[7] A="Andorra" | B="Central Asia and Europe" | C="0*" | E=">90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[8] A="Angola" | B="Sub-Saharan Africa" | E="50-75" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=14, D=1, F=2, H=2, I=2, K=2, L=5
[9] A="Antigua and Barbuda" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[10] A="Argentinia" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[11] A="Armenia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[12] A="Australia" | B="Australasia" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[13] A="Austria" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[14] A="Azerbaijan" | B="Central Asia and Europe" | C="<1" | E="50-75" | G="76-90" | M="M"
    D,F,H:L  entered values: D=0, F=2, H=1, I=1.5, J=0, K=0, L=1.5
[15] A="Bahamas" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[16] A="Bahrain" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[17] A="Bangladesh" | B="Asia, South, East and South East" | C="<1" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[18] A="Barbados" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[19] A="Belarus" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[20] A="Belgium" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[21] A="Belize" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[22] A="Benin" | B="Sub-Saharan Africa" | E="76-90" | G="<50" | J=">50" | M="VH"
    C:D,F,H:I,K:L  entered values: C=29, D=3, F=1, H=3, I=2, K=3, L=8
[23] A="Bhutan" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G="<50" | M="M"
    D,F,H:L  entered values: D=0, F=0, H=3, I=1.5, J=0, K=0, L=1.5
[24] A="Bolivia" | B="Latin America and Caribbean" | C="<1" | E="76-90" | G="<50" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=3, I=2, J=0, K=0, L=2
[25] A="Bosnia and Herzegovina" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[26] A="Botswana" | B="Sub-Saharan Africa" | C="<1" | E=">90" | G="50-75" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=2, I=1, K=1, L=2
[27] A="Brazil" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="76-90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=1, I=0.5, K=1, L=1.5
[28] A="Brunei" | B="Asia, South, East and South East" | C="0*" | E=">90**" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[29] A="Bulgaria" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[30] A="Burkina Faso" | B="Sub-Saharan Africa" | E="76-90" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=40, D=3, F=1, H=3, I=2, K=2, L=7
[31] A="Burundi" | B="Sub-Saharan Africa" | E="50-75" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=13, D=1, F=2, H=2, I=2, K=2, L=5
[32] A="Cambodia" | B="Asia, South, East and South East" | E="50-75" | G="<50" | J="<10" | M="H"
    C:D,F,H:I,K:L  entered values: C=1, D=0, F=2, H=3, I=2.5, K=1, L=3.5
[33] A="Cameroon" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=23, D=2, F=2, H=3, I=2.5, K=2, L=6.5
[34] A="Canada" | B="North America" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[35] A="Cape Verde" | B="Sub-Saharan Africa" | C="<1" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[36] A="Central African Republic" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=31, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[37] A="Chad" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=14, D=1, F=2, H=3, I=2.5, K=2, L=5.5
[38] A="Chile" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[39] A="China" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G="50-75" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=2, I=1, J=0, K=0, L=1
[40] A="Colombia" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[41] A="Comoros" | B="Sub-Saharan Africa" | E="50-75**" | G="<50**" | M="H"
    C:D,F,H:L  entered values: C=16, D=2, F=2, H=3, I=2.5, J=0, K=0, L=4.5
[42] A="Congo" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=18, D=2, F=2, H=3, I=2.5, K=2, L=6.5
[43] A="Costa Rica" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[44] A="Cote d'Ivoire" | B="Sub-Saharan Africa" | E="76-90" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=37, D=3, F=1, H=3, I=2, K=2, L=7
[45] A="Croatia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[46] A="Cuba" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[47] A="Cyprus" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[48] A="Czech Republic" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[49] A="Denmark" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[50] A="Djibouti" | B="Sub-Saharan Africa" | E=">90" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=1, D=0, F=0, H=2, I=1, K=2, L=3
[51] A="Dominica" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G="76-90**" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=1, I=0.5, K=1, L=1.5
[52] A="Dominican Republic" | B="Latin America and Caribbean" | C="<1" | E="76-90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=1, H=1, I=1, J=5, K=0, L=1
[53] A="DRC" | B="Sub-Saharan Africa" | E="<50" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=28, D=3, F=3, H=3, I=3, K=2, L=8
[54] A="Ecuador" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[55] A="Egypt" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[56] A="El Salvador" | B="Latin America and Caribbean" | C="<1" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[57] A="Equatorial Guinea" | B="Sub-Saharan Africa" | E="76-90**" | G="<50**" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=20, D=2, F=1, H=3, I=2, K=2, L=6
[58] A="Eritrea" | B="Sub-Saharan Africa" | E="50-75**" | G="<50**" | J="<10" | M="H"
    C:D,F,H:I,K:L  entered values: C=1, D=0, F=2, H=3, I=2.5, K=1, L=3.5
[59] A="Estonia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[60] A="Ethiopia" | B="Sub-Saharan Africa" | E="<50" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=4, D=0, F=3, H=3, I=3, K=2, L=5
[61] A="Federated States of Micronesia" | B="Oceania" | C="0*" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[62] A="Fiji" | B="Oceania" | C="0*" | E="> 90" | G="75-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[63] A="Finnland" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[64] A="France" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[65] A="Gabon" | B="Sub-Saharan Africa" | E="76-90" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=21, D=2, F=1, H=3, I=2, K=2, L=6
[66] A="Georgia" | B="Central Asia and Europe" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[67] A="Germany" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[68] A="Ghana" | B="Sub-Saharan Africa" | E="76-90" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=31, D=3, F=1, H=3, I=2, K=2, L=7
[69] A="Greece" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[70] A="Grenada" | B="Latin America and Caribbean" | C="0*" | E=">90**" | G="76-90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[71] A="Guatemala" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[72] A="Guinea" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=39, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[73] A="Guinea-Bissau" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=11, D=1, F=2, H=3, I=2.5, K=2, L=5.5
[74] A="Guyana" | B="Latin America and Caribbean" | E="> 90" | G="76-90" | M="M"
    C:D,F,H:L  entered values: C=8, D=1, F=0, H=1, I=0.5, J=0, K=0, L=1.5
[75] A="Haiti" | B="Latin America and Caribbean" | E="50-75" | G="<50" | M="M"
    C:D,F,H:L  entered values: C=1, D=0, F=2, H=3, I=2.5, J=0, K=0, L=2.5
[76] A="Honduras" | B="Latin America and Caribbean" | C="<1" | E="76-90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=1, H=1, I=1, J=0, K=0, L=1
[77] A="Hungary" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[78] A="Iceland" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[79] A="India" | B="Asia, South, East and South East" | E="> 90" | G="<50" | M="M"
    C:D,F,H:L  entered values: C=1, D=0, F=0, H=3, I=1.5, J=0, K=0, L=1.5
[80] A="Indonesia" | B="Asia, South, East and South East" | E="76-90" | G="50-75" | M="M"
    C:D,F,H:L  entered values: C=2, D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[81] A="Iran" | B="North Africa/ Middle East" | C="<1" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[82] A="Iraq" | B="North Africa/ Middle East" | C="<1" | E="76-90" | G="76-90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=1, H=1, I=1, K=1, L=2
[83] A="Ireland" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[84] A="Israel" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[85] A="Italy" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[86] A="Jamaica" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[87] A="Japan" | B="Asia, South, East and South East" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[88] A="Jordan" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[89] A="Kazakhstan" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[90] A="Kenya" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=14, D=1, F=2, H=3, I=2.5, K=2, L=5.5
[91] A="Kiribati" | B="Oceania" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[92] A="Kuwait" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[93] A="Kyrgyzstan" | B="Central Asia and Europe" | C="<1" | E="76-90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=1, H=0, I=0.5, J=0, K=0, L=0.5
[94] A="Laos" | B="Asia, South, East and South East" | E="50-75" | G="50-75" | J="<10" | M="H"
    C:D,F,H:I,K:L  entered values: C=1, D=0, F=2, H=2, I=2, K=1, L=3
[95] A="Latvia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[96] A="Lebanon" | B="North Africa/ Middle East" | C="0*" | E="76-90" | G=">90**" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=1, H=0, I=0.5, K=1, L=1.5
[97] A="Lesotho" | B="Sub-Saharan Africa" | C="<1" | E="76-90" | G="<50" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=3, I=2, J=0, K=0, L=2
[98] A="Liberia" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=36, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[99] A="Libya" | B="North Africa/ Middle East" | C="0*" | E="76-90**" | G=">90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=1, H=0, I=0.5, K=1, L=1.5
[100] A="Lithuania" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[101] A="Luxembourg" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[102] A="Macedonia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[103] A="Madagascar" | B="Sub-Saharan Africa" | E="<50" | G="<50" | J=">50" | M="VH"
    C:D,F,H:I,K:L  entered values: C=5, D=1, F=3, H=3, I=3, K=3, L=7
[104] A="Malawi" | B="Sub-Saharan Africa" | E="76-90" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=21, D=2, F=1, H=2, I=1.5, K=2, L=5.5
[105] A="Malaysia" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[106] A="Maledives" | B="Asia, South, East and South East" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[107] A="Mali" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=43, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[108] A="Malta" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[109] A="Marshall Island" | B="Oceania" | C="0*" | E="50-75" | G="<50" | M="M"
    D,F,H:L  entered values: D=0, F=2, H=3, I=2.5, J=0, K=0, L=2.5
[110] A="Mauritania" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=2, D=0, F=2, H=3, I=2.5, K=2, L=4.5
[111] A="Mauritius" | B="Sub-Saharan Africa" | C="0*" | E="76-90**" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=1, H=0, I=0.5, J=0, K=0, L=0.5
[112] A="Mexico" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[113] A="Moldova" | B="Central Asia and Europe" | C="0*" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[114] A="Mongolia" | B="Central Asia and Europe" | C="0*" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[115] A="Montenegro" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[116] A="Morocco" | B="North Africa/ Middle East" | C="0*" | E="76-90" | G="50-75" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=1, H=2, I=1.5, K=1, L=2.5
[117] A="Mozambique" | B="Sub-Saharan Africa" | E="<50" | G="<50" | J=">50" | M="VH"
    C:D,F,H:I,K:L  entered values: C=34, D=3, F=3, H=3, I=3, K=3, L=9
[118] A="Myanmar" | B="Asia, South, East and South East" | C="<1" | E="76-90" | G="75-90" | M="L"
    D,F,H:L  entered values: D=0, F=1, H=1, I=1, J=0, K=0, L=1
[119] A="Namibia" | B="Sub-Saharan Africa" | C="<1" | E=">90" | G="<50" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=3, I=1.5, K=1, L=2.5
[120] A="Nepal" | B="Asia, South, East and South East" | C="<1" | E="76-90" | G="<50" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=3, I=2, J=0, K=0, L=2
[121] A="Netherlands" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[122] A="New Zealand" | B="Australasia" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[123] A="Nicaragua" | B="Latin America and Caribbean" | C="<1" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[124] A="Niger" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=26, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[125] A="Nigeria" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=33, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[126] A="North Korea" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G="75-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[127] A="Norway" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[128] A="Oman" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[129] A="Pakistan" | B="Asia, South, East and South East" | E="> 90" | G="<50" | M="M"
    C:D,F,H:L  entered values: C=1, D=0, F=0, H=3, I=1.5, J=0, K=0, L=1.5
[130] A="Palestine" | B="North Africa/ Middle East" | C="0*" | E=">90**" | G=">90**" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[131] A="Panama" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="50-75" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=2, I=1, J=0, K=0, L=1
[132] A="Papua New Guinea" | B="Oceania" | E="<50" | G="<50" | M="H"
    C:D,F,H:L  entered values: C=17, D=2, F=3, H=3, I=3, J=0, K=0, L=5
[133] A="Paraguay" | B="Latin America and Caribbean" | C="<1" | E=">90" | G="50-75**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=2, I=1, J=0, K=0, L=1
[134] A="Peru" | B="Latin America and Caribbean" | C="<1" | E="76-90" | G="50-75" | M="M"
    D,F,H:L  entered values: D=0, F=1, H=2, I=1.5, J=0, K=0, L=1.5
[135] A="Philipines" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G="50-75" | J="10-49" | M="H"
    D,F,H:I,K:L  entered values: D=0, F=0, H=2, I=1, K=2, L=3
[136] A="Poland" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[137] A="Portugal" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[138] A="Qatar" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[139] A="Romania" | B="Central Asia and Europe" | C="0*" | E=">90**" | G=">90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[140] A="Russia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G="50-75" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=2, I=1, J=0, K=0, L=1
[141] A="Rwanda" | B="Sub-Saharan Africa" | E="50-75" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=11, D=1, F=2, H=2, I=2, K=2, L=5
[142] A="Saint Lucia" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G="76-90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[143] A="Saint Vincent and the Grenadines" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G="76-90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[144] A="Samoa" | B="Oceania" | C="0*" | E="> 90" | G="76-90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[145] A="Sao Tomé and Principe" | B="Sub-Saharan Africa" | E=">90" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=9, D=1, F=0, H=3, I=1.5, K=2, L=4.5
[146] A="Saudi Arabia" | B="North Africa/ Middle East" | C="<1" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[147] A="Senegal" | B="Sub-Saharan Africa" | E="50-75" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=12, D=1, F=2, H=2, I=2, K=2, L=5
[148] A="Serbia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[149] A="Seychelles" | B="Sub-Saharan Africa" | C="0*" | E=">90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[150] A="Sierra Leone" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J=">50" | M="VH"
    C:D,F,H:I,K:L  entered values: C=40, D=3, F=2, H=3, I=2.5, K=3, L=8.5
[151] A="Singapore" | B="Asia, South, East and South East" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[152] A="Slovakia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[153] A="Slovenia" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[154] A="Solomon Islands" | B="Oceania" | E="76-90" | G="50-75" | M="M"
    C:D,F,H:L  entered values: C=7, D=1, F=1, H=2, I=1.5, J=0, K=0, L=2.5
[155] A="Somalia" | B="Sub-Saharan Africa" | E="<50" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=7, D=1, F=3, H=3, I=3, K=2, L=6
[156] A="South Africa" | B="Sub-Saharan Africa" | C="<1" | E=">90" | G="50-75" | J="10-49" | M="H"
    D,F,H:I,K:L  entered values: D=0, F=0, H=2, I=1, K=2, L=3
[157] A="South Korea" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[158] A="South Sudan" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=15, D=2, F=2, H=3, I=2.5, K=2, L=6.5
[159] A="Spain" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[160] A="Sri Lanka" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[161] A="Sudan" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=3, D=0, F=2, H=3, I=2.5, K=2, L=4.5
[162] A="Suriname" | B="Latin America and Caribbean" | C="<1" | E="> 90" | G="76-90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=1, I=0.5, K=1, L=1.5
[163] A="Swaziland" | B="Sub-Saharan Africa" | C="<1" | E="50-75" | G="50-75" | J="10-49" | M="H"
    D,F,H:I,K:L  entered values: D=0, F=2, H=2, I=2, K=2, L=4
[164] A="Sweden" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[165] A="Switzerland" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[166] A="Syria" | B="North Africa/ Middle East" | C="0*" | E="76-90" | G=">90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=1, H=0, I=0.5, K=1, L=1.5
[167] A="Taiwan" | B="Asia, South, East and South East" | C="0*" | E="> 90" | G="50-75" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=2, I=1, J=0, K=0, L=1
[168] A="Tajikistan" | B="Central Asia and Europe" | C="<1" | E="50-75" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=2, H=0, I=1, J=0, K=0, L=1
[169] A="Tanzania" | B="Sub-Saharan Africa" | C="<1" | E="50-75" | G="<50" | J=">50" | M="VH"
    D,F,H:I,K:L  entered values: D=3, F=2, H=3, I=2.5, K=3, L=8.5
[170] A="Thailand" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[171] A="The Gambia" | B="Sub-Saharan Africa" | E="76-90" | G="50-75" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=23, D=2, F=1, H=2, I=1.5, K=2, L=5.5
[172] A="Timor-Leste" | B="Asia, South, East and South East" | E="50-75" | G="<50" | M="H"
    C:D,F,H:L  entered values: C=8, D=1, F=2, H=3, I=2.5, J=0, K=0, L=3.5
[173] A="Togo" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=37, D=3, F=2, H=3, I=2.5, K=2, L=7.5
[174] A="Tonga" | B="Oceania" | C="0*" | E="> 90" | G="76-90**" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=1, I=0.5, J=0, K=0, L=0.5
[175] A="Trinidad and Tobago" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[176] A="Tunisia" | B="North Africa/ Middle East" | C="0*" | E="> 90" | G="76-90" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=1, I=0.5, K=1, L=1.5
[177] A="Turkey" | B="North Africa/ Middle East" | C="<1" | E="> 90" | G=">90" | J="<10" | M="L"
    D,F,H:I,K:L  entered values: D=0, F=0, H=0, I=0, K=1, L=1
[178] A="Turkmenistan" | B="Central Asia and Europe" | C="0*" | E="50-75" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=2, H=0, I=1, J=0, K=0, L=1
[179] A="Uganda" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=21, D=2, F=2, H=3, I=2.5, K=2, L=6.5
[180] A="Ukraine" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[181] A="United Arab Emirates" | B="North Africa/ Middle East" | C="0*" | E=">90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[182] A="United Kingdom" | B="Central Asia and Europe" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[183] A="United States" | B="North America" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[184] A="Uruguay" | B="Latin America and Caribbean" | C="0*" | E="> 90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=0, I=0, J=0, K=0, L=0
[185] A="Uzbekistan" | B="Central Asia and Europe" | C="<1" | E="76-90" | G=">90" | M="L"
    D,F,H:L  entered values: D=0, F=1, H=0, I=0.5, J=0, K=0, L=0.5
[186] A="Vanuatu" | B="Oceania" | E="> 90" | G="50-75" | M="L"
    C:D,F,H:L  entered values: C=3, D=0, F=0, H=2, I=1, J=0, K=0, L=1
[187] A="Venezuela" | B="Latin America and Caribbean" | C="<1" | E=">90**" | G="76-90**" | J="<10" | M="M"
    D,F,H:I,K:L  entered values: D=0, F=0, H=1, I=0.5, K=1, L=1.5
[188] A="Vietnam" | B="Asia, South, East and South East" | C="<1" | E="> 90" | G="50-75" | M="L"
    D,F,H:L  entered values: D=0, F=0, H=2, I=1, J=0, K=0, L=1
[189] A="Yemen" | B="North Africa/ Middle East" | E="50-75" | G="76-90" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=2, D=0, F=2, H=1, I=1.5, K=2, L=3.5
[190] A="Zambia" | B="Sub-Saharan Africa" | E="50-75" | G="<50" | J="10-49" | M="VH"
    C:D,F,H:I,K:L  entered values: C=21, D=2, F=2, H=3, I=2.5, K=2, L=6.5
[191] A="Zimbabwe" | B="Sub-Saharan Africa" | E="76-90" | G="<50" | J="10-49" | M="H"
    C:D,F,H:I,K:L  entered values: C=7, D=1, F=1, H=3, I=2, K=2, L=5
[194] A="*not malaria endemic country2"
[197] A="Source:"
[198] A="1WHO World Malaria Report 2015" | B="http://www.who.int/malaria/publications/world-malaria-report-2015/en/"
[199] A="2 Malaria Atlas Project" | B="http://www.map.ox.ac.uk/explore/countries/"
[200] A="3WHO 2013, Proportion of population using improved drinking water sources/sanitation facilities (2011)" | B="http://gamapserver.who.int/mapLibrary/"
[201] A="4 WHO 2011; Prevalence of Schistosomiasis" | B="http://gamapserver.who.int/mapLibrary/Files/Maps/Schistosomiasis_2011_global.png"
```
