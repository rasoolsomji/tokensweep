# Papers

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="Papers which estimate economic mutlipliers"
[2] A="Source: Gassmann et al. 2023"
[3] A="Author(s)" | B="Country" [note] | C="Program Name" | D="Time Range of Study" | E="Method" | F="Multiplier Channel" | G="Outcome Indicator" | H="Multiplier" | I="Measurement Unit" | J="Macro/Meso/Micro" | K="Headline finding" | L="Best-guess" | M="Notes"
[4] A="Neri et al., 2013" | B="Brazil" | C="Bolsa Familia" | E="SAM" | F="Consumption, production" | G="National GDP" | I="1.78% GDP growth for 1% increase in BF spending" | J="Macro" | K=""The Programa Bolsa Família has the highest effect by a large margin: according to the model, if the government increased Bolsa Família expenditures by 1 per cent of GDP, overall economic activity would grow by 1.78 per cent"" | M="I don't understand where the 0.78 figure comes from; 1.78% GDP growth from a 1% injection should imply a multiplier of >1"
    D,H,L  entered values: D=2009, H=0.78, L=1.78
[5] A="Freire et al., 2018" | B="Brazil" | C="Bolsa Familia" | D="2008-2015" | E="CGE" | F="Consumption, investment" | G="National GDP" | I="Real GDP growth per 1 $ spent" | J="Macro" | K=""We figured out that each Brazilian Real spent with the BF program generates an increase of 1.04 Brazilian Reais on GDP in the period considered in this study""
    H,L  entered values: H=1.04, L=1.04
[6] A="Filipiski & Taylor, 2012" | B="Ghana" | C="Livelihood Empowerment Against Poverty" | E="CGE" | F="Consumption, production" | G="Transfer efficiency" | H="1-1.42" | I="Additional rural welfare per 1$ spent" | J="Macro" | K="Table 5" | M="Model E seems the most relevant: "Base model with unemployment and constrained input use""
    D,L  entered values: D=2007, L=1.42
[7] A="Lehmann & Masterson, 2014" | B="Lebanon" | C="Winter Cash Assistance Program for Syrian Refugees" | E="Econometric techniques and back-of-the-envelope calculation" | F="Consumption" | G="National GDP" | H="2.13*" | I="Additional GDP" | J="Macro" | K=""Each dollar that beneficiaries spend generates 2.13 dollars of GDP for the Lebanese economy""
    D,L  entered values: D=2014, L=2.13
[8] A="Filipiski & Taylor, 2012" | B="Malawi" | C="Social Cash Transfer Program" | E="CGE" | F="Consumption" | G="Transfer efficiency" | H="1-1.47" | I="Additional rural welfare per 1$ spent" | J="Macro" | K="Table 3" | M="Model E seems the most relevant: "Base model with unemployment and constrained input use""
    D,L  entered values: D=2004, L=1.47
[9] A="Tiberti et al., 2018" | B="South Africa" | C="Child Support Grant" | E="CGE (integrated micro-macro model)" | F="Consumption, labor supply, production" | G="National GDP" | H="0.26%-0.28%" | I="Change in real GDP for 20% increase in CSG spending" | J="Macro" | K="Table 2" | M="I don't think this estimate is analogous to a multiplier; can't easily make an apples-to-apples comparison"
    D  entered values: D=2009
[10] A="Cunha, et al., 2022" | B="Brazil" | C="Emergency Aid" | E="Econometric techniques (IV regression)" | F="Private formal employment" | G="Regional GDP" | H="0.5-1.5" | I="Increase in GDP per 1 $ spent" | J="Meso" | K=""Using two-stage least squares regressions we estimate a formal employment multiplier and then apply an analytical transformation to recover an implied GDP multiplier in the range of 0.5-1.5. The lower bound of this range lies below most estimates in the literature"" | M="Take the midpoint of the range of estimates"
    D  entered values: D=2020
    L  entered values: L=1  fmt 0.00
[11] A="Jorge & da Graca, 2019" | B="Brazil" | C="Bolsa Familia" | D="2004-2012" | E="Econometric techniques (panel data, OLS)" | F="Consumption" | G="GDP of municipalities in Sergipe" | H="0*" | I="Estimated impact on municipal GDP (regression coefficient)" | J="Meso" | K=""Employing the methodology of panel data analysis we conclude that results does not prove the PBF influence on GDP of the investigated municipalities"" | M="I can't back out the point estimate of this null result"
[12] A="Rougier et al., 2018" | B="Brazil" | C="Bolsa Familia" | D="2003-2010" | E="Econometric techniques (reduced form local (structural) growth model with IV" | F="Consumption, local productive structures" | G="Municipal GDP in Ceará" | H="0.0011 – 0.0017 12-18%" | I="pp increase in local growth per 1 pp increase in BFP/GDP ratio" | J="Meso" | M="I don't think this estimate is analogous to a multiplier; can't easily make an apples-to-apples comparison"
[13] A="Villa, 2016" | B="Colombia" | C="Familias an Accion" | D="2000-2004" | E="Econometric techniques (DID with fixed effects; luminosity data)" | F="Consumption" | G="Municipal GDP" | H="0.7 pp" | I="Additional GDP growth" | J="Meso" | M="I don't think this estimate is analogous to a multiplier; can't easily make an apples-to-apples comparison"
[14] A="Kagin et al., 2014" | B="Ethiopia" | C="Social Cash Transfer Pilot Program" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="1.35-2.52 1.26-1.84" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K=""Simulations incorporating such constraints find a “real” income multiplier of 1.84 birr for Hintalo-Wajirat and 1.26 birr for Abi-Adi"" | M="This is the same as the Thome et al. estimate; I don't think we should be including it separately"
    D  entered values: D=2012
[15] A="Thome et al, 2016" | B="Ethiopia" | C="Social Cash Transfer Program Pilot" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="1.35-2.52 1.23-1.81" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K="Figure 5" | M="Take the midpoint of the two localities"
    D,L  entered values: D=2011, L=1.54
[16] A="Thome et al., 2014" | B="Ghana" | C="Livelihood Empowerment Against Poverty" | D="2010-2012" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="2.5 1.5" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K=""However, if labour, capital and land markets do not function well, upward pressure on prices could result. This would raise consumption costs for all households and lead to a real income multiplier as low as GHS 1.50""
    L  entered values: L=1.5
[17] A="Thome et al., 2013" | B="Kenya" | C="Cash Transfers for Orphans and Vulnerable Children" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="1.81 1.22 1.58" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K=""This raises consumption costs for all households and results in a real-income multiplier of 1.22 (CI: 1.14 to 1.30) that, although significantly greater than 1.0, is lower than the nominal impact""
    D,L  entered values: D=2011, L=1.22
[18] A="Egger et al 2022" | B="Kenya" | C="GiveDirectly Cash Transfer Program" | D="2014-2017" | E="Econometric techniques (macro-experimental approach)" | F="Consumption, investment" | G="Local economy multiplier" | H="2.3-2.5" | I="Real expenditure-income based multiplier per 1$ transferred" | J="Meso" | K=""We estimate a local transfer multiplier of 2.5""
    L  entered values: L=2.5
[19] A="Thome et al, 2016" | B="Kenya" | C="Program for Orphans and Vulnerable Children" | D="2009-2011" | E="LEWIE" | F="Consumption, production" | G="Local economy multiplier" | H="1.34 1.08" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K="Figure 5" | M="Take the real rather than nominal multiplier"
    L  entered values: L=1.08
[20] A="Thome et al, 2016" | B="Lesotho" | C="Child Grant" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="2.23 1.36" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K="Figure 5" | M="Take the real rather than nominal multiplier"
    D,L  entered values: D=2009, L=1.36
[21] A="Filipiski et al., 2015" | B="Lesotho" | C="Child Grant" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="2.21 1.53" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K=""For example, if capital in crops and livestock is allowed to increase by 10 percent, the real multiplier rises to 1.57""
    D,L  entered values: D=2009, L=1.53
[22] A="Thome et al, 2016" | B="Malawi" | C="Social Cash Transfer Program" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="1.27 1.18" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K="Figure 5" | M="Take the real rather than nominal multiplier"
    D,L  entered values: D=2006, L=1.18
[23] A="Davies & Davey, 2008" | B="Malawi" | C="Dowa Emergency Cash Transfer" | D="2006-2007" | E="SAM" | F="Consumption" | G="Regional economic multiplier" | H="2.02 - 2.45*" | I="(Nominal?) total income multiplier per 1$ transferred" | J="Meso" | K=""It uses a form of social accounting matrix to show that there are widespread benefits for the regional economy as a whole (with multiplier estimates of 2.02 to 2.45)"" | M="Since this is a nominal (rather than real) multiplier, select the low end of this range"
    L  entered values: L=2.02
[24] A="Taylor et al., 2016" | B="Rwanda" | C="WFP cash transfers to refugees" | D="n.a." | E="LEWIE" | F="Consumption" | G="Local income multiplier (10km radius camps)" | H="1.51-1.95" | I="Real income increase per 1$ transferred" | J="Meso" | K=""Each additional dollar in aid to refugees in the two cash camps increases income in the local economy by $1.51 and $1.95"" | M="Take the midpoint of these estimates"
    L  entered values: L=1.73
[25] A="Thome et al., 2014" | B="Zambia" | C="Child Grant" | D="2010-2012" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="1.79 1.34" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K="Table 10"
    L  entered values: L=1.34
[26] A="Thome et al, 2016" | B="Zimbabwe" | C="Harmonized Social Cash Transfer" | E="LEWIE" | F="Consumption, production" | G="Local income multiplier" | H="1.73 1.4" | I="Nominal and real total income multiplier per 1$ transferred" | J="Meso" | K="Figure 5" | M="Take the real rather than nominal multiplier"
    D,L  entered values: D=2011, L=1.4
[27] A="Staunton, 2011" | B="Zimbabwe" | C="Emergency Cash Transfers" | D="2009-2010" | E="SAM" | F="Consumption" | G="Local economy multiplier" | H="2.59*" | I="(Nominal?) total income multiplier per 1$ transferred" | J="Meso" | K="Table 11"
    L  entered values: L=2.59
[28] A="Barrientos & Sabates & Wheeler, 2010" | B="Mexico" | C="Progresa" | D="1998-2000" | E="Econometric techniques (RCT, ITE, ATE)" | F="Consumption, loans and transfers" | G="Adult equivalent food consumption and assets for non-beneficiaries" | H="4.5-12.3% 5.1-9.7% 10.7-16.7%" | I="Higher food consumption Land ownership Livestock ownership" | J="Micro" | M="I don't think this estimate is analogous to a multiplier; can't easily make an apples-to-apples comparison"
[29] A="Angelucci & De Giorgi, 2009" | B="Mexico" | C="Progresa" | D="1998-1999" | E="Econometric techniques (RCT, ITE and ATE)" | F="Consumption, loans, transfers" | G="Adult equivalent food consumption for nonbeneficiaries" | I="Increase in food consumption per 100$ transferred" | J="Micro" | M="I don't think this estimate is analogous to a multiplier; can't easily make an apples-to-apples comparison"
    H  entered values: H=0.11
[30] A="Cord & Wodon, 2001" | B="Mexico" | C="PROCAMPO" | D="1994-1997" | E="Econometric techniques (panel regression with IV, 3SLS)" | F="Consumption" | G="Income multiplier for beneficiary households" | I="Additional income per 1$ transferred" | J="Micro"
    H,L  entered values: H=2, L=2
[31] A="Sadoulet & de Janvry, 2001" | B="Mexico" | C="PROCAMPO" | D="1994-1997" | E="Econometric techniques (robust regression models)" | F="Consumption" | G="Income multiplier for beneficiary households" | H="1.97-2.24" | I="Additional income per 1$ transferred" | J="Micro" | K=""We find that the multiplier among ejido sector recipients is in the range 1.5–2.6"" | M="Take the midpoint of these estimates"
    L  entered values: L=2.05
[32] A="Mendes et al., 2024" | B="Brazil" | C="Bolsa Familia" | D="2004-2019" | G="Regional GDP" | K=""A state receiving 1% of GDP in extra transfers grows 2.2ppts faster in the first year... Our multiplier estimates are also almost as large as those in Egger et al. (2022), but apply to state-level GDP rather than activity at the village level”"
    H,L  entered values: H=2.2, L=2.2
[34] B="Multiplier"
[35] A="Cunha, et al., 2022"
    B  =L10   <- as written in B35  fmt 0.0
        values: B=1
[36] A="Freire et al., 2018"
    B  =L5   <- as written in B36  fmt 0.0
        values: B=1.04
[37] A="Thome et al, 2016 (Kenya)"
    B  =L19   <- as written in B37  fmt 0.0
        values: B=1.08
[38] A="Thome et al, 2016 (Malawi)"
    B  =L22   <- as written in B38  fmt 0.0
        values: B=1.18
[39] A="Thome et al., 2013"
    B  =L17   <- as written in B39  fmt 0.0
        values: B=1.22
[40] A="GW multiplier (Malawi)"
    B  =GE!C17   <- as written in B40  fmt 0.0
        values: B=1.28986312
[41] A="Thome et al., 2014"
    B  =L25   <- as written in B41  fmt 0.0
        values: B=1.34
[42] A="Thome et al, 2016 (Zambia)"
    B  =L20   <- as written in B42  fmt 0.0
        values: B=1.36
[43] A="Thome et al, 2016 (Lesotho)"
    B  =L26   <- as written in B43  fmt 0.0
        values: B=1.4
[44] A="Filipiski & Taylor, 2012"
    B  =L6   <- as written in B44  fmt 0.0
        values: B=1.42
[45] A="GW multiplier (Kenya)"
    B  =GE!B17   <- as written in B45  fmt 0.0
        values: B=1.36812928
[46] A="Filipiski & Taylor, 2012"
    B  =L8   <- as written in B46  fmt 0.0
        values: B=1.47
[47] A="Thome et al., 2014"
    B  =L16   <- as written in B47  fmt 0.0
        values: B=1.5
[48] A="Filipiski et al., 2015"
    B  =L21   <- as written in B48  fmt 0.0
        values: B=1.53
[49] A="Thome et al, 2016 (Ethiopia)"
    B  =L15   <- as written in B49  fmt 0.0
        values: B=1.54
[50] A="Taylor et al., 2016"
    B  =L24   <- as written in B50  fmt 0.0
        values: B=1.73
[51] A="Neri et al., 2013"
    B  =L4   <- as written in B51  fmt 0.0
        values: B=1.78
[52] A="Cord & Wodon, 2001"
    B  =L30   <- as written in B52  fmt 0.0
        values: B=2
[53] A="Davies & Davey, 2008"
    B  =L23   <- as written in B53  fmt 0.0
        values: B=2.02
[54] A="Sadoulet & de Janvry, 2001"
    B  =L31   <- as written in B54  fmt 0.0
        values: B=2.05
[55] A="Lehmann & Masterson, 2014"
    B  =L7   <- as written in B55  fmt 0.0
        values: B=2.13
[56] A="Mendes et al., 2024"
    B  =L32   <- as written in B56  fmt 0.0
        values: B=2.2
[57] A="Egger et al 2022"
    B  =L18   <- as written in B57  fmt 0.0
        values: B=2.5
[58] A="Staunton, 2011"
    B  =L27   <- as written in B58  fmt 0.0
        values: B=2.59
[60] A="Min"
    B  =MIN($B$35:$B$58)   <- as written in B60  fmt 0.0
        values: B=1
[61] A="Max"
    B  =MAX($B$35:$B$58)   <- as written in B61  fmt 0.0
        values: B=2.59
[62] A="Mean"
    B  =AVERAGE($B$35:$B$58)   <- as written in B62  fmt 0.0
        values: B=1.614083017
[63] A="Median"
    B  =MEDIAN($B$35:$B$58)   <- as written in B63  fmt 0.0
        values: B=1.485
```
