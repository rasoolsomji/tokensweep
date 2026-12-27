# Uganda calculations

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[2] B="This sheet is a back of the envelope calculation of our expected value of governments spending funds on health, education or social security. This is a rough heuristic, which we expect to do further work in the future to improve."
[3] A="Useful World Bank parameters"
[5] B="Government expenditure on education, total (% of government expenditure)"
    C  =index('World bank data'!$E$2:$E$1554,match(B5,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C5  fmt 0%
        values: C=0.1170491028
[6] B="Health expenditure, public (% of government expenditure)"
    C  =index('World bank data'!$E$2:$E$1554,match(B6,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C6  fmt 0%
        values: C=0.1096659876
[7] B="Expenditure on primary education (% of government expenditure on education)"
    C  =index('World bank data'!$E$2:$E$1554,match(B7,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C7  fmt 0%
        values: C=0.5915504074
[8] B="Expenditure on secondary education (% of government expenditure on education)"
    C  =index('World bank data'!$E$2:$E$1554,match(B8,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C8  fmt 0%
        values: C=0.2454994965
[9] B="Expenditure on tertiary education (% of government expenditure on education)"
    C  =index('World bank data'!$E$2:$E$1554,match(B9,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C9  fmt 0%
        values: C=0.1629500961
[10] B="Military expenditure (% of central government expenditure)"
    C  =index('World bank data'!$E$2:$E$1554,match(B10,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C10  fmt 0%
        values: C=0.1409014461
[11] B="General government final consumption expenditure (% of GDP)"
    C  =index('World bank data'!$E$2:$E$1554,match(B11,'World bank data'!$C$2:$C$1554,0))/100   <- as written in C11  fmt 0%
        values: C=0.08291751724
[13] A="Useful parameters from main CEA" | D="Andrew" | E="Chelsea" | F="Chris" | G="Elie" | H="Holden" | I="Isabel" | J="James" | K="Josh" | L="Natalie" | M="Sophie" | N="Median"
[15] B="Units of increase in ln(consumption) for each dollar donated" | C="Imported from main CEA"
    D:M  =index(importrange('Spreadsheet settings'!$B$4,"'Cash'!$A$1:$Z$100"),match($B15,importrange('Spreadsheet settings'!$B$4,"'Cash'!$A$1:$A$100"),0),match(D$13,importrange('Spreadsheet settings'!$B$4,"'Cash'!$A$1:$Z$1"),0))   <- Google-only formula recovered from the export wrapper, as in D15; the stored result is all the export keeps  (pattern 1 of 2 in this row)  fmt 0.0000
        values: D=#REF!, E=#REF!, F=#REF!, G=#REF!, H=#REF!, I=#REF!, J=#REF!, K=#REF!, L=#REF!, M=#REF!
    N  =median(D15:M15)   <- as written in N15  (pattern 2 of 2 in this row)
        values: N=#REF!
[18] A="Health" | C="% of health expenditure" | D="Cost per unit X" | E="Unit" | F="Included?" | G="Rescaled percentage" | H="How much of $10,000 is spent on X?" | I="How many units achieved with $10,000?"
[19] B="Source:" | C="Uganda Health Accounts 2013-14 (http://health.go.ug/sites/default/files/Uganda%20Health%20Accounts_-%20FINAL%20%20REPORT-2013-14.pdf)" | D="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain" | G="Rescaling to only include activities for which we've included guesses"
[21] A="Guess" | B="HIV / Aids" | E="Adult lives"
    C  entered values: C=0.3145  fmt 0.00%
    D  entered values: D=30000
    F  =if(E21=0,0,1)   <- as written in F21  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F21=1,C21/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G21  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.4113799869
    H  =10000*G21   <- as written in H21  (pattern 3 of 4 in this row)  fmt 0
        values: H=4113.799869
    I  =iferror(H21/D21,0)   <- as written in I21  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.1371266623
[22] A="Guess" | B="Malaria" | E="U5 lives"
    C  entered values: C=0.2194  fmt 0.00%
    D  entered values: D=10000
    F  =if(E22=0,0,1)   <- as written in F22  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F22=1,C22/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G22  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.2869849575
    H  =10000*G22   <- as written in H22  (pattern 3 of 4 in this row)  fmt 0
        values: H=2869.849575
    I  =iferror(H22/D22,0)   <- as written in I22  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.2869849575
[23] B="Other diseases / conditions"
    C  entered values: C=0.0996  fmt 0.00%
    F  =if(E23=0,0,1)   <- as written in F23  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F23=1,C23/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G23  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G23   <- as written in H23  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H23/D23,0)   <- as written in I23  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[24] A="Guess" | B="Maternal conditions" | E="Adult lives"
    C  entered values: C=0.0716  fmt 0.00%
    D  entered values: D=30000
    F  =if(E24=0,0,1)   <- as written in F24  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F24=1,C24/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G24  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.0936559843
    H  =10000*G24   <- as written in H24  (pattern 3 of 4 in this row)  fmt 0
        values: H=936.559843
    I  =iferror(H24/D24,0)   <- as written in I24  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.03121866143
[25] B="Non-disease specific"
    C  entered values: C=0.0443  fmt 0.00%
    F  =if(E25=0,0,1)   <- as written in F25  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F25=1,C25/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G25  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G25   <- as written in H25  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H25/D25,0)   <- as written in I25  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[26] A="Guess" | B="Respiratory infections" | E="U5 lives"
    C  entered values: C=0.0436  fmt 0.00%
    D  entered values: D=20000
    F  =if(E26=0,0,1)   <- as written in F26  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F26=1,C26/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G26  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.05703073905
    H  =10000*G26   <- as written in H26  (pattern 3 of 4 in this row)  fmt 0
        values: H=570.3073905
    I  =iferror(H26/D26,0)   <- as written in I26  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.02851536952
[27] A="Guess" | B="Perinatal conditions" | E="U5 lives"
    C  entered values: C=0.0404  fmt 0.00%
    D  entered values: D=20000
    F  =if(E27=0,0,1)   <- as written in F27  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F27=1,C27/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G27  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.05284499673
    H  =10000*G27   <- as written in H27  (pattern 3 of 4 in this row)  fmt 0
        values: H=528.4499673
    I  =iferror(H27/D27,0)   <- as written in I27  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.02642249836
[28] A="Guess" | B="Injuries" | E="Adult lives"
    C  entered values: C=0.0313  fmt 0.00%
    D  entered values: D=30000
    F  =if(E28=0,0,1)   <- as written in F28  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F28=1,C28/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G28  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.04094179202
    H  =10000*G28   <- as written in H28  (pattern 3 of 4 in this row)  fmt 0
        values: H=409.4179202
    I  =iferror(H28/D28,0)   <- as written in I28  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.01364726401
[29] B="Oral diseases"
    C  entered values: C=0.0304  fmt 0.00%
    F  =if(E29=0,0,1)   <- as written in F29  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F29=1,C29/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G29  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G29   <- as written in H29  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H29/D29,0)   <- as written in I29  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[30] A="Guess" | B="Nutritional deficiencies" | E="U5 lives"
    C  entered values: C=0.0267  fmt 0.00%
    D  entered values: D=20000
    F  =if(E30=0,0,1)   <- as written in F30  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F30=1,C30/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G30  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.03492478744
    H  =10000*G30   <- as written in H30  (pattern 3 of 4 in this row)  fmt 0
        values: H=349.2478744
    I  =iferror(H30/D30,0)   <- as written in I30  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.01746239372
[31] A="Guess" | B="Diarrhoeal diseases" | E="U5 lives"
    C  entered values: C=0.017  fmt 0.00%
    D  entered values: D=20000
    F  =if(E31=0,0,1)   <- as written in F31  (pattern 1 of 4 in this row)
        values: F=1
    G  =IF(F31=1,C31/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G31  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0.02223675605
    H  =10000*G31   <- as written in H31  (pattern 3 of 4 in this row)  fmt 0
        values: H=222.3675605
    I  =iferror(H31/D31,0)   <- as written in I31  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0.01111837802
[32] B="Contraceptive management"
    C  entered values: C=0.0108  fmt 0.00%
    F  =if(E32=0,0,1)   <- as written in F32  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F32=1,C32/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G32  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G32   <- as written in H32  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H32/D32,0)   <- as written in I32  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[33] B="Tuberculosis"
    C  entered values: C=0.0107  fmt 0.00%
    F  =if(E33=0,0,1)   <- as written in F33  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F33=1,C33/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G33  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G33   <- as written in H33  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H33/D33,0)   <- as written in I33  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[34] B="Vaccine preventable diseases"
    C  entered values: C=0.0093  fmt 0.00%
    F  =if(E34=0,0,1)   <- as written in F34  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F34=1,C34/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G34  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G34   <- as written in H34  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H34/D34,0)   <- as written in I34  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[35] B="Neoplasms"
    C  entered values: C=0.0076  fmt 0.00%
    F  =if(E35=0,0,1)   <- as written in F35  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F35=1,C35/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G35  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G35   <- as written in H35  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H35/D35,0)   <- as written in I35  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[36] B="Other infectious and parasitic diseases"
    C  entered values: C=0.0068  fmt 0.00%
    F  =if(E36=0,0,1)   <- as written in F36  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F36=1,C36/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G36  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G36   <- as written in H36  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H36/D36,0)   <- as written in I36  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[37] B="Other reproductive health conditions (n.e.c.)"
    C  entered values: C=0.0067  fmt 0.00%
    F  =if(E37=0,0,1)   <- as written in F37  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F37=1,C37/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G37  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G37   <- as written in H37  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H37/D37,0)   <- as written in I37  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[38] B="Mental & behavioural disorders, and eurologicalitions"
    C  entered values: C=0.0059  fmt 0.00%
    F  =if(E38=0,0,1)   <- as written in F38  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F38=1,C38/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G38  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G38   <- as written in H38  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H38/D38,0)   <- as written in I38  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[39] B="Cardiovascular diseases"
    C  entered values: C=0.0025  fmt 0.00%
    F  =if(E39=0,0,1)   <- as written in F39  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F39=1,C39/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G39  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G39   <- as written in H39  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H39/D39,0)   <- as written in I39  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[40] B="Other and unspecified noncommunicable"
    C  entered values: C=0.0006  fmt 0.00%
    F  =if(E40=0,0,1)   <- as written in F40  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F40=1,C40/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G40  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G40   <- as written in H40  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H40/D40,0)   <- as written in I40  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[41] B="Endocrine disorders"
    C  entered values: C=0.0005  fmt 0.00%
    F  =if(E41=0,0,1)   <- as written in F41  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F41=1,C41/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G41  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G41   <- as written in H41  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H41/D41,0)   <- as written in I41  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[42] B="NTDs"
    C  entered values: C=0  fmt 0.00%
    F  =if(E42=0,0,1)   <- as written in F42  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F42=1,C42/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G42  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G42   <- as written in H42  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H42/D42,0)   <- as written in I42  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[43] B="Sense organ disorders"
    C  entered values: C=0  fmt 0.00%
    F  =if(E43=0,0,1)   <- as written in F43  (pattern 1 of 4 in this row)
        values: F=0
    G  =IF(F43=1,C43/SUMPRODUCT($F$21:$F$43,$C$21:$C$43),0)   <- as written in G43  (pattern 2 of 4 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G43   <- as written in H43  (pattern 3 of 4 in this row)  fmt 0
        values: H=0
    I  =iferror(H43/D43,0)   <- as written in I43  (pattern 4 of 4 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[44]
    C,G:H  =sum(C21:C43)   <- as written in C44  (pattern 1 of 2 in this row)  fmt 0.00%
        values: C=1.0002, G=1, H=10000
    F  =SUMPRODUCT(F21:F43,C21:C43)   <- as written in F44  (pattern 2 of 2 in this row)  fmt 0.00%
        values: F=0.7645
    D:E  EMPTY (no value, no formula)
[46] B="$10,000 allocated to health achieves" | D="Proportion of health spending" | F="Average cost-effectiveness"
[47] B="U5 lives"
    C  =sumifs($I$21:$I$43,$E$21:$E$43,B47)   <- as written in C47  (pattern 1 of 4 in this row)  fmt 0.00
        values: C=0.3705035971
    D  =sumifs($G$21:$G$43,$E$21:$E$43,B47)   <- as written in D47  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.4540222368
    E  =D47*10000   <- as written in E47  (pattern 3 of 4 in this row)  fmt 0
        values: E=4540.222368
    F  =E47/C47   <- as written in F47  (pattern 4 of 4 in this row)  fmt 0
        values: F=12254.19241
[48] B="Adult lives"
    C  =sumifs($I$21:$I$43,$E$21:$E$43,B48)   <- as written in C48  (pattern 1 of 4 in this row)  fmt 0.00
        values: C=0.1819925877
    D  =sumifs($G$21:$G$43,$E$21:$E$43,B48)   <- as written in D48  (pattern 2 of 4 in this row)  fmt 0.00%
        values: D=0.5459777632
    E  =D48*10000   <- as written in E48  (pattern 3 of 4 in this row)  fmt 0
        values: E=5459.777632
    F  =E48/C48   <- as written in F48  (pattern 4 of 4 in this row)  fmt 0
        values: F=30000
[51] A="Education" | C="% of GDP" | D="Cost per unit X (guess)" | E="Unit" | F="Included?" | G="Rescaled percentage" | H="How much of $10,000 is spent on X?" | I="How many units achieved with $10,000?"
[52] A="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain" | C="World Bank" | D="Intuitive guess based on GiveDirectly" | G="Rescaling to only include activities for which we've included guesses"
[54] A="100% of GD" | B="Primary education" | E="increase in ln(income)"
    C  =C7*$C$5   <- as written in C54  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.06924044445
    D  =1/$N$15   <- as written in D54  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E54=0,0,1)   <- as written in F54  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F54=1,C54/SUMPRODUCT($F$54:$F$56,$C$54:$C$56),0)   <- as written in G54  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.5915504074
    H  =10000*G54   <- as written in H54  (pattern 5 of 6 in this row)  fmt 0
        values: H=5915.504074
    I  =iferror(H54/D54,0)   <- as written in I54  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[55] A="70% of GD" | B="Secondary education" | E="increase in ln(income)"
    C  =C8*$C$5   <- as written in C55  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.0287354958
    D  =1/$N$15*(1/70%)   <- as written in D55  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E55=0,0,1)   <- as written in F55  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F55=1,C55/SUMPRODUCT($F$54:$F$56,$C$54:$C$56),0)   <- as written in G55  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.2454994965
    H  =10000*G55   <- as written in H55  (pattern 5 of 6 in this row)  fmt 0
        values: H=2454.994965
    I  =iferror(H55/D55,0)   <- as written in I55  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[56] A="50% of GD" | B="Tertiary education" | E="increase in ln(income)"
    C  =C9*$C$5   <- as written in C56  (pattern 1 of 6 in this row)  fmt 0%
        values: C=0.01907316255
    D  =1/$N$15*(1/50%)   <- as written in D56  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E56=0,0,1)   <- as written in F56  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F56=1,C56/SUMPRODUCT($F$54:$F$56,$C$54:$C$56),0)   <- as written in G56  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.1629500961
    H  =10000*G56   <- as written in H56  (pattern 5 of 6 in this row)  fmt 0
        values: H=1629.500961
    I  =iferror(H56/D56,0)   <- as written in I56  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[58] B="$10,000 allocated to education achieves" | D="Cost per unit"
[59] B="increase in ln(income)"
    C  =sumifs(I54:I56,E54:E56,B59)   <- as written in C59  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=0
    D  =10000/C59   <- as written in D59  (pattern 2 of 2 in this row)
        values: D=#DIV/0!
[61] A="Social security" | C="% of GDP" | D="Cost per unit X (guess)" | E="Unit" | F="Included?" | G="Rescaled percentage" | H="How much of $10,000 is spent on X?" | I="How many units achieved with $10,000?"
[62] A="Guesstimate based on accumulated GiveWell knowledge. We recognize this parameter is highly uncertain"
[64] A="70% of GD" | B="In-Kind" | E="increase in ln(income)"
    C  =index('Social security spending'!$A$3:$K$3,,match(B64,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C64  (pattern 1 of 6 in this row)  fmt 0.00%
        values: C=0.00286539
    D  =1/$N$15*(1/70%)   <- as written in D64  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E64=0,0,1)   <- as written in F64  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F64=1,C64/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G64  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.5325508782
    H  =10000*G64   <- as written in H64  (pattern 5 of 6 in this row)  fmt 0
        values: H=5325.508782
    I  =iferror(H64/D64,0)   <- as written in I64  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[65] A="70% of GD" | B="Social Pension" | E="increase in ln(income)"
    C  =index('Social security spending'!$A$3:$K$3,,match(B65,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C65  (pattern 1 of 6 in this row)  fmt 0.00%
        values: C=0.00103609
    D  =1/$N$15*(1/70%)   <- as written in D65  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E65=0,0,1)   <- as written in F65  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F65=1,C65/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G65  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.1925638881
    H  =10000*G65   <- as written in H65  (pattern 5 of 6 in this row)  fmt 0
        values: H=1925.638881
    I  =iferror(H65/D65,0)   <- as written in I65  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[66] A="100% of GD" | B="Conditional Cash Transfers" | E="increase in ln(income)"
    C  =index('Social security spending'!$A$3:$K$3,,match(B66,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C66  (pattern 1 of 6 in this row)  fmt 0.00%
        values: C=0.00099451
    D  =1/$N$15   <- as written in D66  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E66=0,0,1)   <- as written in F66  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F66=1,C66/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G66  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.1848359818
    H  =10000*G66   <- as written in H66  (pattern 5 of 6 in this row)  fmt 0
        values: H=1848.359818
    I  =iferror(H66/D66,0)   <- as written in I66  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[67] A="100% of GD" | B="Cash Transfers" | E="increase in ln(income)"
    C  =index('Social security spending'!$A$3:$K$3,,match(B67,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C67  (pattern 1 of 6 in this row)  fmt 0.00%
        values: C=0.00048451
    D  =1/$N$15   <- as written in D67  (pattern 2 of 6 in this row)  fmt 0
        values: D=#REF!
    F  =if(E67=0,0,1)   <- as written in F67  (pattern 3 of 6 in this row)
        values: F=1
    G  =IF(F67=1,C67/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G67  (pattern 4 of 6 in this row)  fmt 0.00%
        values: G=0.09004925193
    H  =10000*G67   <- as written in H67  (pattern 5 of 6 in this row)  fmt 0
        values: H=900.4925193
    I  =iferror(H67/D67,0)   <- as written in I67  (pattern 6 of 6 in this row)  fmt 0.00
        values: I=0
[68] B="Other Social Assistance"
    C  =index('Social security spending'!$A$3:$K$3,,match(B68,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C68  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.00041964
    F  =if(E68=0,0,1)   <- as written in F68  (pattern 2 of 5 in this row)
        values: F=0
    G  =IF(F68=1,C68/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G68  (pattern 3 of 5 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G68   <- as written in H68  (pattern 4 of 5 in this row)  fmt 0
        values: H=0
    I  =iferror(H68/D68,0)   <- as written in I68  (pattern 5 of 5 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[69] B="Public Works"
    C  =index('Social security spending'!$A$3:$K$3,,match(B69,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C69  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0.00033907
    F  =if(E69=0,0,1)   <- as written in F69  (pattern 2 of 5 in this row)
        values: F=0
    G  =IF(F69=1,C69/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G69  (pattern 3 of 5 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G69   <- as written in H69  (pattern 4 of 5 in this row)  fmt 0
        values: H=0
    I  =iferror(H69/D69,0)   <- as written in I69  (pattern 5 of 5 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[70] B="Fee Waivers"
    C  =index('Social security spending'!$A$3:$K$3,,match(B70,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C70  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=4.044e-05
    F  =if(E70=0,0,1)   <- as written in F70  (pattern 2 of 5 in this row)
        values: F=0
    G  =IF(F70=1,C70/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G70  (pattern 3 of 5 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G70   <- as written in H70  (pattern 4 of 5 in this row)  fmt 0
        values: H=0
    I  =iferror(H70/D70,0)   <- as written in I70  (pattern 5 of 5 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[71] B="School Feeding"
    C  =index('Social security spending'!$A$3:$K$3,,match(B71,'Social security spending'!$A$2:$K$2,0))/100   <- as written in C71  (pattern 1 of 5 in this row)  fmt 0.00%
        values: C=0
    F  =if(E71=0,0,1)   <- as written in F71  (pattern 2 of 5 in this row)
        values: F=0
    G  =IF(F71=1,C71/SUMPRODUCT($F$64:$F$71,$C$64:$C$71),0)   <- as written in G71  (pattern 3 of 5 in this row)  fmt 0.00%
        values: G=0
    H  =10000*G71   <- as written in H71  (pattern 4 of 5 in this row)  fmt 0
        values: H=0
    I  =iferror(H71/D71,0)   <- as written in I71  (pattern 5 of 5 in this row)  fmt 0.00
        values: I=0
    D:E  EMPTY (no value, no formula)
[72]
    F  =sumproduct(F64:F71,C64:C71)/sum($C$64:$C$71)   <- as written in F72  (pattern 1 of 2 in this row)  fmt 0.00%
        values: F=0.8706803783
    G:H  =sum(G64:G71)   <- as written in G72  (pattern 2 of 2 in this row)  fmt 0.00%
        values: G=1, H=10000
[73] B="$10,000 allocated to social security achieves" | D="Cost per unit"
[74] B="increase in ln(income)"
    C  =sumifs(I64:I71,E64:E71,B74)   <- as written in C74  (pattern 1 of 2 in this row)  fmt 0.0
        values: C=0
    D  =10000/C74   <- as written in D74  (pattern 2 of 2 in this row)
        values: D=#DIV/0!
[76] E="Per $10,000"
[77] A="Summary of different areas" | C="% of gov spending" | E="U5 lives" | F="Adult lives" | G="Increases in ln(income)"
[78] B="Social security"
    C  =sum(C64:C71)/C11   <- as written in C78  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.07452767769
    E:F  entered values: E=0, F=0
    G  =C74   <- as written in G78  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=0
    D  EMPTY (no value, no formula)
[79] B="Education"
    C  =C5   <- as written in C79  (pattern 1 of 2 in this row)  fmt 0%
        values: C=0.1170491028
    E:F  entered values: E=0, F=0
    G  =C59   <- as written in G79  (pattern 2 of 2 in this row)  fmt 0.0
        values: G=0
    D  EMPTY (no value, no formula)
[80] B="Health"
    C  =C6   <- as written in C80  (pattern 1 of 3 in this row)  fmt 0%
        values: C=0.1096659876
    E  =C47   <- as written in E80  (pattern 2 of 3 in this row)  fmt 0.00
        values: E=0.3705035971
    F  =C48   <- as written in F80  (pattern 3 of 3 in this row)  fmt 0.00
        values: F=0.1819925877
    G  entered values: G=0
    D  EMPTY (no value, no formula)
```
